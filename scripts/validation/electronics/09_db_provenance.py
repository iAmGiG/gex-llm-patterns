#!/usr/bin/env python3
"""Read-only provenance step: secure what exists only in the PostgreSQL database (gex-llm-patterns issue #261).

The parquet tables under data/backups/gex_llm/tables are the system of record of the papers.  Three things were
never copied out of the database ``gex_options`` and may not stay reachable once collection has ended (2026-11-19):
the per-contract option rows behind the daily series, the two pre-rebuild archive tables in full, and the facts the
Methods state (where the stored gamma comes from, which open-interest value a day's chain carries, coverage by
year).  This script reads them and writes

    A. small tracked files (default docs/papers/electronics/provenance/):
       gamma_source.csv, coverage_by_year.csv, oi_vintage.csv, gamma_bs_check.csv, intraday_oi_gamma.csv,
       saturday_expiry.csv, saturday_expiry_windows.csv, series_vs_db.csv, series_from_extract.csv and provenance.yaml (the SQL of every file,
       the run date, the server version, a description of every file and column);
    B. large extracts (default data/backups/gex_llm/db_extract_<UTC date>/, git-ignored, vendor data: never in git and
       never in the Zenodo deposit): daily_summary/, archive/, chains/<SYMBOL>/<year>.parquet, spot_fill_log.parquet,
       intraday/, each file listed in MANIFEST.csv (file, query, rows, bytes, sha256, min and max date).

Sub-steps (``--only``, comma separated; default all)::

    gamma_source coverage oi_vintage gamma_bs intraday saturday series_vs_db      (tracked, section A)
    summary archive chains spotfill intraday_extract verify                        (extracts, section B)
    sufficiency                                                                    (recomputes the series from the extract)
    saturday_windows                                                               (windows that hold a Saturday-expiry Friday; extract and parquet only)

Rules the script keeps: SELECT only (and COPY/cursor reads of SELECTs), every session read-only
(``conn.set_session(readonly=True)``, as 01_build_series.py does), one connection, symbol by symbol and year by year
(never a chain scan without symbol and date range), no query from 21:50 to 22:57 UTC (it refuses to start and checks
again before every statement), the index plan without parallel workers for chain scans.  The connection is
``common.connect``; on ``fe_sendauth: no password supplied`` it falls back to the socket (``host=/tmp``).  No password is
read or written anywhere.

Run from the repository root with the AutoGex env::

    PYTHONNOUSERSITE=1 PYTHONPATH=$(pwd) ~/miniconda3/envs/AutoGex/bin/python \\
        scripts/validation/electronics/09_db_provenance.py --only all \\
        --extract-dir data/backups/gex_llm/db_extract_$(date -u +%Y%m%d)
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import logging
import math
import os
import shutil
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402

log = logging.getLogger("electronics.db_provenance")

SYMBOLS = ("SPY", "QQQ", "IWM")
FIRST_YEAR = 2008
END = common.WINDOW_END_CAP  # 2026-10-09, the last day before the vendor switch
YEARS = list(range(FIRST_YEAR, END.year + 1))
DEFAULT_OUT = common.PAPER_DIR / "provenance"
MIN_FREE_GB = 50
STATEMENT_TIMEOUT = "1800s"
APPLICATION_NAME = "gex-llm-patterns 09_db_provenance"
SAMPLE_MONTHS = (3, 6, 9, 12)
SAMPLE_AFTER_DAY = 10
BS_DTE = (7, 120)
BS_MONEYNESS = 0.08
BS_RATES = (0.0, 0.05)
TOLERANCE = 3e-7  # supplement S1: stored summary ties to the raw chains within a relative 3e-7
SATURDAY_LAST_YEAR = 2018  # the rule is asked through 2015; later years are scanned to show where it ends
ENTERS_GEX = "gamma IS NOT NULL AND open_interest > 0"
RAW_PLANNER = {"enable_seqscan": "off", "max_parallel_workers_per_gather": "0"}

STEPS_TRACKED = ("gamma_source", "coverage", "oi_vintage", "gamma_bs", "intraday", "saturday", "series_vs_db")
STEPS_EXTRACT = ("summary", "archive", "chains", "spotfill", "intraday_extract", "verify")
STEPS_NO_DB = ("sufficiency", "saturday_windows")  # read the extract and the parquet tables only
STEPS_ALL = STEPS_TRACKED + STEPS_EXTRACT + STEPS_NO_DB


# --------------------------------------------------------------------------- pure functions (db_provenance_check.py)
def year_span(year: int, last: date = END) -> Tuple[date, date]:
    """Inclusive span of one calendar year, cut at the cap."""
    return date(year, 1, 1), min(date(year, 12, 31), last)


def sample_pairs(first_year: int = FIRST_YEAR, last: date = END,
                 months: Sequence[int] = SAMPLE_MONTHS, after_day: int = SAMPLE_AFTER_DAY) -> List[Tuple[date, date]]:
    """Fixed sample of consecutive NYSE trading-day pairs (T-1, T): for each year and each month in ``months`` the first
    trading day strictly after day ``after_day`` of that month and the next trading day.  Pairs whose second day lies
    after ``last`` are left out (so 2026 has March, June and September)."""
    out: List[Tuple[date, date]] = []
    for year in range(first_year, last.year + 1):
        for month in months:
            start = date(year, month, after_day + 1)
            days = common.nyse_trading_days(start, start + timedelta(days=10))
            if len(days) >= 2 and days[1] <= last:
                out.append((days[0], days[1]))
    return out


def bs_gamma(spot, strike, years, sigma, rate: float = 0.0):
    """Black-Scholes gamma (same for calls and puts), no dividend yield: phi(d1) / (S sigma sqrt(T)); arrays or scalars."""
    spot, strike, years, sigma = (np.asarray(x, dtype="float64") for x in (spot, strike, years, sigma))
    root = sigma * np.sqrt(years)
    d1 = (np.log(spot / strike) + (rate + 0.5 * sigma ** 2) * years) / root
    return np.exp(-0.5 * d1 ** 2) / math.sqrt(2.0 * math.pi) / (spot * root)


def is_saturday_expiry(trading_date: date, expiration: date) -> bool:
    """A Saturday-dated monthly seen on its Friday: trading_date is a Friday and expiration the next day."""
    return trading_date.weekday() == 4 and expiration == trading_date + timedelta(days=1)


def contract_gex(option_type: pd.Series, gamma, open_interest, spot) -> np.ndarray:
    """Per-contract dollar GEX per 1% move in the multiplication order of 01_build_series.SQL_RAW_GEX (float8)."""
    sign = np.where(np.asarray(option_type) == "call", 1.0, -1.0)
    g, oi, s = (np.asarray(x, dtype="float64") for x in (gamma, open_interest, spot))
    return sign * g * oi * 100.0 * s * s * 0.01


def daily_from_chain(chain: pd.DataFrame, fill: Optional[pd.DataFrame] = None) -> pd.DataFrame:
    """Daily series of one symbol recomputed from per-contract rows (the extract), with the formulas of
    01_build_series.py: rows with gamma not null, open_interest > 0 and a positive spot (the chain's, else
    gex.spot_fill_log.spot_used on days flagged in_summary); values in float64.

    Returns one row per trading date with new_full (``full_*``: all expiries, as gex.options_daily_summary),
    new_ex0dte (``ex_*``: expiration > trading_date; ``gex_0dte``/``n_0dte``: same day) and call_only (``co_*``)."""
    c = chain
    spot = c["underlying_price"].astype("float64")
    if fill is not None and len(fill):
        used = fill.loc[fill["in_summary"].astype(bool)].set_index("trading_date")["spot_used"].astype("float64")
        spot = spot.where(spot.notna(), c["trading_date"].map(used))
    keep = c["gamma"].notna() & (c["open_interest"] > 0) & (spot > 0)
    c, spot = c.loc[keep], spot.loc[keep]
    gex = contract_gex(c["option_type"], c["gamma"], c["open_interest"], spot)
    work = pd.DataFrame({"trading_date": c["trading_date"].to_numpy(), "gex": gex, "spot": spot.to_numpy(),
                         "call": (c["option_type"] == "call").to_numpy(),
                         "future": (c["expiration"] > c["trading_date"]).to_numpy(),
                         "same": (c["expiration"] == c["trading_date"]).to_numpy()})
    work["call_gex"] = np.where(work["call"], work["gex"], 0.0)
    work["put_gex"] = np.where(~work["call"], work["gex"], 0.0)
    out = {}
    for name, mask in (("full", np.ones(len(work), bool)), ("ex", work["future"].to_numpy())):
        part = work.loc[mask].groupby("trading_date")
        out[f"{name}_net"] = part["gex"].sum()
        out[f"{name}_call"] = part["call_gex"].sum()
        out[f"{name}_put"] = part["put_gex"].sum()
    out["ex_n"] = work.loc[work["future"]].groupby("trading_date").size()
    out["gex_0dte"] = work.loc[work["same"]].groupby("trading_date")["gex"].sum()
    out["n_0dte"] = work.loc[work["same"]].groupby("trading_date").size()
    calls = work.loc[work["call"]].groupby("trading_date")
    out["co_net"] = calls["gex"].sum()
    out["co_n"] = calls.size()
    out["co_0dte"] = work.loc[work["call"] & work["same"]].groupby("trading_date")["gex"].sum()
    out["co_n0"] = work.loc[work["call"] & work["same"]].groupby("trading_date").size()
    out["spot"] = work.groupby("trading_date")["spot"].max()
    frame = pd.DataFrame(out)
    for name in ("gex_0dte", "co_0dte"):
        frame[name] = frame[name].fillna(0.0)
    for name in ("n_0dte", "co_n0", "ex_n", "co_n"):
        frame[name] = frame[name].fillna(0).astype("int64")
    return frame.sort_index()


def rel_diff(a: np.ndarray, b: np.ndarray, basis: np.ndarray) -> np.ndarray:
    """|a - b| / basis, 0 where both are 0 and basis is 0."""
    a, b, basis = (np.asarray(x, dtype="float64") for x in (a, b, basis))
    diff = np.abs(a - b)
    with np.errstate(divide="ignore", invalid="ignore"):
        out = np.where(diff == 0, 0.0, diff / basis)
    return out


# --------------------------------------------------------------------------- guards and database access
CONN_INFO: Dict[str, str] = {}


def refuse_in_quiet_window() -> None:
    if common.in_quiet_window():
        (h0, m0), (h1, m1) = common.QUIET_WINDOW_UTC
        raise SystemExit(f"refusing to query between {h0:02d}:{m0:02d} and {h1:02d}:{m1:02d} UTC (the monitors' daily rebuild); "
                         f"it is {datetime.now(timezone.utc):%H:%M} UTC now")


def open_source(timeout: str = STATEMENT_TIMEOUT):
    """Read-only connection: common.connect, or the socket when libpq finds no password."""
    refuse_in_quiet_window()
    import psycopg2
    try:
        conn = common.connect()
        how = "common.connect (TCP 127.0.0.1)"
    except psycopg2.OperationalError as exc:
        if "no password supplied" not in str(exc):
            raise
        conn = psycopg2.connect(host="/tmp", dbname=common.DB_PARAMS["dbname"])
        conn.autocommit = False
        how = "socket /tmp (peer)"
    conn.set_session(readonly=True)
    with conn.cursor() as cur:
        cur.execute(f"SET statement_timeout = '{timeout}'")
        cur.execute(f"SET application_name = '{APPLICATION_NAME}'")
        cur.execute("SELECT version(), current_user")
        version, user = cur.fetchone()
    conn.commit()
    CONN_INFO.update({"connection": how, "server_version": version, "role": user})
    return conn


def run_sql(conn, sql: str, params: Optional[Dict[str, Any]] = None, *, index_scan: bool = False) -> pd.DataFrame:
    """One SELECT in its own read-only transaction (planner settings of 01_build_series for chain scans)."""
    refuse_in_quiet_window()
    try:
        with conn.cursor() as cur:
            if index_scan:
                for name, value in RAW_PLANNER.items():
                    cur.execute(f"SET LOCAL {name} = {value}")
            cur.execute(sql, params or {})
            cols = [c.name for c in cur.description]
            rows = cur.fetchall()
    finally:
        conn.rollback()
    return pd.DataFrame(rows, columns=cols)


def load_build_series():
    """01_build_series.py as a module (its SQL texts and builders are the contract this script reuses)."""
    spec = importlib.util.spec_from_file_location("build_series_01", HERE / "01_build_series.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["build_series_01"] = module  # dataclasses look the defining module up in sys.modules
    spec.loader.exec_module(module)
    return module


def squash(sql: str) -> str:
    return " ".join(sql.split())


class Recorder:
    """Collects the description and SQL of every output; merges with an existing provenance.yaml."""

    def __init__(self, out: Path):
        self.out = out
        self.path = out / "provenance.yaml"
        self.doc: Dict[str, Any] = {}
        if self.path.exists():
            import yaml
            self.doc = yaml.safe_load(self.path.read_text()) or {}
        self.doc.setdefault("files", {})
        self.doc.setdefault("quoted", {})

    def file(self, name: str, description: str, columns: Dict[str, str], queries: Dict[str, str], **extra: Any) -> None:
        self.doc["files"][name] = {"generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"), "description": description, "columns": columns,
                                   "queries": {k: squash(v) for k, v in queries.items()}, **extra}

    def quote(self, key: str, value: Any) -> None:
        self.doc["quoted"][key] = value

    def save(self, conn) -> None:
        import yaml
        if conn is not None:
            self.doc["run"] = {
                "date_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
                "script": "scripts/validation/electronics/09_db_provenance.py",
                "git_sha": common.git_sha()[:12],
                **CONN_INFO,
                "session": "read-only (conn.set_session(readonly=True)); SELECT only",
                "chain_scans": "one symbol-year per statement, SET LOCAL enable_seqscan=off and max_parallel_workers_per_gather=0",
                "end_cap": END.isoformat(),
            }
        self.out.mkdir(parents=True, exist_ok=True)
        self.path.write_text(yaml.safe_dump(self.doc, sort_keys=False, allow_unicode=True, width=110, default_flow_style=False))


def write_csv(frame: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False, lineterminator="\n")
    log.info("wrote %s (%d rows)", common.repo_relative(path), len(frame))


# --------------------------------------------------------------------------- A1 gamma_source
SQL_GAMMA_SOURCE = f"""
SELECT CASE WHEN GROUPING(data_source) = 0 THEN 'data_source'
            WHEN GROUPING(greeks_source) = 0 THEN 'greeks_source' ELSE 'all' END AS dimension,
       CASE WHEN GROUPING(data_source) = 0 THEN coalesce(data_source, '<NULL>')
            WHEN GROUPING(greeks_source) = 0 THEN coalesce(greeks_source::text, '<NULL>') ELSE 'all' END AS value,
       count(*) AS n_rows,
       count(*) FILTER (WHERE {ENTERS_GEX}) AS n_enter_gex,
       count(*) FILTER (WHERE gamma IS NULL) AS n_gamma_null,
       count(*) FILTER (WHERE gamma = 0) AS n_gamma_zero,
       min(created_at) AS created_at_min,
       max(created_at) AS created_at_max
FROM gex.options_chains_partitioned
WHERE symbol = %(symbol)s AND trading_date BETWEEN %(lo)s AND %(hi)s
GROUP BY GROUPING SETS ((), (data_source), (greeks_source))
ORDER BY 1, 2
"""
COMMENT_SQL = """
SELECT 'column' AS kind, c.relname || '.' || a.attname AS what, col_description(c.oid, a.attnum) AS comment
FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace JOIN pg_attribute a ON a.attrelid = c.oid
WHERE n.nspname = 'gex' AND ((c.relname = 'options_chains_partitioned' AND a.attname IN ('gamma','greeks_source','data_source','iv_status','open_interest','volume','underlying_price','implied_volatility'))
   OR (c.relname = 'options_daily_summary' AND a.attname IN ('total_gex','net_call_gex','net_put_gex','underlying_price','total_weighted_oi'))
   OR (c.relname = 'intraday_snapshots' AND a.attname IN ('open_interest','gamma','greeks_source','snapshot_type'))
   OR (c.relname = 'intraday_gex_summary' AND a.attname IN ('total_gex','snapshot_type')))
UNION ALL
SELECT 'table', c.relname, obj_description(c.oid)
FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'gex' AND c.relname IN ('options_chains_partitioned','options_daily_summary','v_options_daily_summary','spot_fill_log','intraday_snapshots','intraday_gex_summary')
ORDER BY 1, 2
"""
DOC_STATEMENTS = {
    "greeks_source_glossary": ("gex-database-infrastructure/docs/015_GLOSSARY.md:137: `greeks_source`: Per-row provenance column (smallint, migration 031): "
                               "NULL = vendor Greeks, 0 = vendor, 1 = Black-Scholes on spot, 2 = Black-76 on parity forward (all index rows). NULL covers "
                               "every pre-031 row and every equity row since, because the equity path never writes the column."),
    "greeks_source_schema_map": ("gex-database-infrastructure/docs/012_DATABASE_SCHEMA_MAP.md:1143-1147: greeks_source: 0=vendor (Alpha Vantage), 1=bs_spot, "
                                 "2=black76_forward, 3=vendor_cboe (every other equity row from 2026-10-12). NULL = legacy vendor row (Alpha Vantage equity rows to 2026-10-09)."),
    "gamma_column": "gex-database-infrastructure/docs/012_DATABASE_SCHEMA_MAP.md:121 (options_chains_partitioned.gamma): 'Option gamma. Core input for GEX'. The database holds no comment on the column itself (col_description is NULL).",
    "gamma_era": ("gex-database-infrastructure/docs/021_RESEARCH_DATA_MAP.md (Era and provenance flags): view column gamma_era = vendor_av to 2026-10-09, "
                  "vendor_cboe from 2026-10-12 for equities."),
}


def step_gamma_source(conn, out: Path, rec: Recorder) -> None:
    frames = []
    for symbol in SYMBOLS:
        for year in YEARS:
            lo, hi = year_span(year)
            t0 = time.perf_counter()
            f = run_sql(conn, SQL_GAMMA_SOURCE, {"symbol": symbol, "lo": lo, "hi": hi}, index_scan=True)
            log.info("gamma_source %s %d: %d groups in %.1f s", symbol, year, len(f), time.perf_counter() - t0)
            if len(f):
                f.insert(0, "year", year)
                f.insert(0, "symbol", symbol)
                frames.append(f)
    table = pd.concat(frames, ignore_index=True)
    write_csv(table, out / "gamma_source.csv")
    comments = run_sql(conn, COMMENT_SQL)
    for row in comments.itertuples(index=False):
        rec.quote(f"{row.kind}_comment:{row.what}", row.comment)
    for key, text in DOC_STATEMENTS.items():
        rec.quote(f"doc:{key}", text)
    rec.file("gamma_source.csv",
             "Provenance of the stored per-contract gamma: per symbol and year (to 2026-10-09) the rows of gex.options_chains_partitioned, the rows that enter "
             "GEX (gamma IS NOT NULL AND open_interest > 0) and the same counts by data_source and by greeks_source (NULL is its own value, written <NULL>).",
             {"symbol": "SPY, QQQ or IWM", "year": "calendar year of trading_date (2026 to 2026-10-09)",
              "dimension": "'all' (whole year), 'data_source' or 'greeks_source': the rows below it split the year by that column",
              "value": "the data_source text or greeks_source code of the group, <NULL> for NULL, 'all' for the whole year",
              "n_rows": "rows of the group", "n_enter_gex": "rows with gamma IS NOT NULL AND open_interest > 0 (the rows 01_build_series.py sums, before its spot > 0 test)",
              "n_gamma_null": "rows with gamma NULL", "n_gamma_zero": "rows with gamma = 0",
              "created_at_min": "earliest created_at (insertion time, timestamp without time zone) in the group",
              "created_at_max": "latest created_at in the group"},
             {"counts": SQL_GAMMA_SOURCE, "comments": COMMENT_SQL})


# --------------------------------------------------------------------------- A2 coverage
SQL_COVERAGE_DAYS = f"""
SELECT trading_date,
       count(*) AS n_rows,
       count(*) FILTER (WHERE {ENTERS_GEX}) AS n_enter,
       count(DISTINCT strike) FILTER (WHERE {ENTERS_GEX}) AS n_strikes,
       count(DISTINCT expiration) FILTER (WHERE {ENTERS_GEX}) AS n_expiries
FROM gex.options_chains_partitioned
WHERE symbol = %(symbol)s AND trading_date BETWEEN %(lo)s AND %(hi)s
GROUP BY trading_date ORDER BY trading_date
"""
SQL_SUMMARY_DAYS = """
SELECT trading_date FROM gex.options_daily_summary
WHERE symbol = %(symbol)s AND trading_date BETWEEN %(lo)s AND %(hi)s ORDER BY trading_date
"""


def stats(values: pd.Series) -> Tuple[Any, Any, Any]:
    return (float(values.median()), int(values.min()), int(values.max())) if len(values) else (None, None, None)


def step_coverage(conn, out: Path, rec: Recorder) -> None:
    rows = []
    for symbol in SYMBOLS:
        start = common.SYMBOL_START[symbol]
        for year in YEARS:
            lo, hi = year_span(year)
            nyse = [d for d in common.nyse_trading_days(max(lo, start), hi)]
            summary = set(run_sql(conn, SQL_SUMMARY_DAYS, {"symbol": symbol, "lo": lo, "hi": hi})["trading_date"])
            chains = run_sql(conn, SQL_COVERAGE_DAYS, {"symbol": symbol, "lo": lo, "hi": hi}, index_scan=True)
            chain_days = set(chains["trading_date"])
            if not nyse and not summary and not chain_days:
                continue
            missing = sorted(set(nyse) - summary)
            row = {"symbol": symbol, "year": year, "nyse_days": len(nyse), "days_in_summary": len(summary),
                   "days_in_chains": len(chain_days),
                   "missing_in_summary": ";".join(d.isoformat() for d in missing),
                   "n_missing_in_summary": len(missing),
                   "missing_in_chains": ";".join(d.isoformat() for d in sorted(set(nyse) - chain_days)),
                   "in_summary_not_nyse": ";".join(d.isoformat() for d in sorted(summary - set(nyse))),
                   "chain_days_not_in_summary": ";".join(d.isoformat() for d in sorted(chain_days - summary))}
            for label, col in (("contracts", "n_enter"), ("strikes", "n_strikes"), ("expiries", "n_expiries")):
                med, lo_v, hi_v = stats(chains[col])
                row.update({f"{label}_median": med, f"{label}_min": lo_v, f"{label}_max": hi_v})
            rows.append(row)
            log.info("coverage %s %d: nyse %d summary %d chains %d", symbol, year, len(nyse), len(summary), len(chain_days))
    write_csv(pd.DataFrame(rows), out / "coverage_by_year.csv")
    rec.file("coverage_by_year.csv",
             "Coverage per symbol and year to 2026-10-09: NYSE trading days (common.nyse_trading_days, from common.SYMBOL_START of the symbol), days present in "
             "gex.options_daily_summary and in the chains, the dates missing, and per-day contract, strike and expiry counts of the rows that enter GEX.",
             {"symbol": "SPY, QQQ or IWM", "year": "calendar year", "nyse_days": "NYSE trading days of the year inside the symbol's registry range (QQQ starts 2011-01-01 in common.SYMBOL_START)",
              "days_in_summary": "distinct trading_date of the symbol in gex.options_daily_summary", "days_in_chains": "distinct trading_date in gex.options_chains_partitioned",
              "missing_in_summary": "NYSE days absent from the summary, ISO dates joined by ;", "n_missing_in_summary": "their number",
              "missing_in_chains": "NYSE days absent from the chains", "in_summary_not_nyse": "summary dates that are not NYSE days of the rule calendar",
              "chain_days_not_in_summary": "chain dates without a summary row",
              "contracts_median": "median over the days of the year of the rows entering GEX (gamma IS NOT NULL AND open_interest > 0)", "contracts_min": "minimum per day", "contracts_max": "maximum per day",
              "strikes_median": "median per day of distinct strikes among the rows entering GEX", "strikes_min": "minimum", "strikes_max": "maximum",
              "expiries_median": "median per day of distinct expirations among the rows entering GEX", "expiries_min": "minimum", "expiries_max": "maximum"},
             {"chain_days": SQL_COVERAGE_DAYS, "summary_days": SQL_SUMMARY_DAYS})


# --------------------------------------------------------------------------- A3 oi_vintage
SQL_OI_PAIR = """
SELECT count(*) AS n_common,
       count(*) FILTER (WHERE a.open_interest IS NULL OR b.open_interest IS NULL) AS n_oi_null,
       count(*) FILTER (WHERE a.volume > 0 AND a.open_interest IS NOT NULL AND b.open_interest IS NOT NULL) AS vol_pos_n,
       count(*) FILTER (WHERE a.volume > 0 AND a.open_interest <> b.open_interest) AS vol_pos_changed,
       count(*) FILTER (WHERE a.volume = 0 AND a.open_interest IS NOT NULL AND b.open_interest IS NOT NULL) AS vol_zero_n,
       count(*) FILTER (WHERE a.volume = 0 AND a.open_interest <> b.open_interest) AS vol_zero_changed,
       count(*) FILTER (WHERE a.volume IS NULL AND a.open_interest IS NOT NULL AND b.open_interest IS NOT NULL) AS vol_null_n,
       count(*) FILTER (WHERE a.volume IS NULL AND a.open_interest <> b.open_interest) AS vol_null_changed,
       count(*) FILTER (WHERE a.volume = 0 AND b.volume > 0 AND a.open_interest IS NOT NULL AND b.open_interest IS NOT NULL) AS zero_then_traded_n,
       count(*) FILTER (WHERE a.volume = 0 AND b.volume > 0 AND a.open_interest <> b.open_interest) AS zero_then_traded_changed,
       count(*) FILTER (WHERE a.volume = 0 AND b.volume = 0 AND a.open_interest IS NOT NULL AND b.open_interest IS NOT NULL) AS zero_zero_n,
       count(*) FILTER (WHERE a.volume = 0 AND b.volume = 0 AND a.open_interest <> b.open_interest) AS zero_zero_changed
FROM gex.options_chains_partitioned a
JOIN gex.options_chains_partitioned b
  ON b.symbol = a.symbol AND b.strike = a.strike AND b.option_type = a.option_type AND b.expiration = a.expiration
WHERE a.symbol = %(symbol)s AND a.trading_date = %(prev)s AND b.trading_date = %(day)s
"""
OI_DOC_STATEMENTS = {
    "019_EXPIRY_PIN_RISK.md:20-26": ("gex-database-infrastructure/docs/019_EXPIRY_PIN_RISK.md:22: `open_interest` on a chain dated T is the OCC figure as of the T-1 close. "
                                     "Confirmed on SPY 2026-09-18: OI was identical in every intraday slot and equal to the EOD chain (5,175,455)."),
    "021_RESEARCH_DATA_MAP.md:220-223": ("gex-database-infrastructure/docs/021_RESEARCH_DATA_MAP.md:220: Open interest is OCC's overnight figure, so a chain fetched during or at the end of "
                                         "session T carries the OI of the close BEFORE T; a chain with data_source = 'cboe_delayed_nextday' carries the OI of T's own close "
                                         "(owner decision 2026-11-08, migration 067: view column oi_as_of_close)."),
    "012_DATABASE_SCHEMA_MAP.md:168-172": ("gex-database-infrastructure/docs/012_DATABASE_SCHEMA_MAP.md:168-172 (intraday_snapshots): every equity snapshot on day T holds T-1's EOD chain; "
                                           "open_interest is correct as daily data (OI is published overnight, so T-1 EOD OI is the proper value for day T)."),
    "012_DATABASE_SCHEMA_MAP.md:743": "gex-database-infrastructure/docs/012_DATABASE_SCHEMA_MAP.md:743 (expiry_pin_risk): open_interest on the chain dated T is the OCC figure as of the T-1 close.",
    "006_DATA_SOURCES.md:240": "gex-database-infrastructure/docs/006_DATA_SOURCES.md:240: Alpaca trading API open interest is T-2 stale (AV equity OI is T-1); recorded per row.",
}


def step_oi_vintage(conn, out: Path, rec: Recorder) -> None:
    pairs = sample_pairs()
    rows = []
    for prev, day in pairs:
        r = run_sql(conn, SQL_OI_PAIR, {"symbol": "SPY", "prev": prev, "day": day}, index_scan=True).iloc[0].to_dict()
        rows.append({"symbol": "SPY", "year": day.year, "month": day.month, "date_prev": prev.isoformat(), "date_t": day.isoformat(), **r})
        log.info("oi_vintage %s -> %s: %s", prev, day, {k: int(v) for k, v in r.items() if k in ("n_common", "vol_pos_changed", "vol_zero_changed")})
    table = pd.DataFrame(rows)
    write_csv(table, out / "oi_vintage.csv")
    for key, text in OI_DOC_STATEMENTS.items():
        rec.quote(f"doc:oi_vintage:{key}", text)
    rec.file("oi_vintage.csv",
             "Open-interest vintage test on SPY. If the open interest of a chain dated T were the T-1 close, then a contract's open interest changes between the chain of "
             "T-1 and the chain of T only if it traded on T-1: contracts with volume 0 on T-1 would not change. If it were same-day, contracts that did not trade on T-1 would "
             "still change after trading on T. Sample: for each year 2008 to 2026 and each of March, June, September and December, the first NYSE trading day after the 10th "
             "(T-1) and the next trading day (T); 2026 has March, June and September.",
             {"symbol": "SPY", "year": "year of T", "month": "month of the sample rule", "date_prev": "T-1 (first trading day after the 10th)", "date_t": "T (next trading day)",
              "n_common": "contracts (strike, option_type, expiration) present on both chains", "n_oi_null": "of those, with open_interest NULL on either day (excluded below)",
              "vol_pos_n": "common contracts with volume > 0 on T-1 and open interest on both days", "vol_pos_changed": "of them, open_interest on T differs from T-1",
              "vol_zero_n": "common contracts with volume = 0 on T-1 and open interest on both days", "vol_zero_changed": "of them, open_interest differs",
              "vol_null_n": "volume NULL on T-1", "vol_null_changed": "of them, open_interest differs",
              "zero_then_traded_n": "volume = 0 on T-1 and volume > 0 on T", "zero_then_traded_changed": "of them, open_interest differs on T (the same-day reading predicts changes here)",
              "zero_zero_n": "volume = 0 on both days", "zero_zero_changed": "of them, open_interest differs"},
             {"pair": SQL_OI_PAIR, "rule": "pairs from 09_db_provenance.sample_pairs(): first NYSE trading day after day 10 of March/June/September/December, and the next trading day"})


# --------------------------------------------------------------------------- A4 gamma_bs_check
SQL_BS_ROWS = """
SELECT trading_date, strike::float8 AS strike, option_type, (expiration - trading_date) AS dte,
       gamma::float8 AS gamma, implied_volatility::float8 AS iv, underlying_price::float8 AS spot
FROM gex.options_chains_partitioned
WHERE symbol = 'SPY' AND trading_date = ANY(%(days)s)
  AND expiration - trading_date BETWEEN %(dte_lo)s AND %(dte_hi)s
  AND trading_date BETWEEN %(lo)s AND %(hi)s
  AND underlying_price > 0 AND abs(strike / underlying_price - 1) <= %(moneyness)s
  AND implied_volatility > 0 AND gamma IS NOT NULL
"""


def step_gamma_bs(conn, out: Path, rec: Recorder) -> None:
    days = sorted({d for pair in sample_pairs() for d in pair})
    by_year: Dict[int, List[date]] = {}
    for d in days:
        by_year.setdefault(d.year, []).append(d)
    parts = []
    for year, ds in by_year.items():
        f = run_sql(conn, SQL_BS_ROWS, {"days": ds, "lo": min(ds), "hi": max(ds), "dte_lo": BS_DTE[0], "dte_hi": BS_DTE[1], "moneyness": BS_MONEYNESS}, index_scan=True)
        parts.append(f)
        log.info("gamma_bs %d: %d contracts on %d days", year, len(f), len(ds))
    data = pd.concat(parts, ignore_index=True)
    for r in BS_RATES:
        data[f"ratio_r{int(r * 100)}"] = data["gamma"] / bs_gamma(data["spot"], data["strike"], data["dte"] / 365.0, data["iv"], r)
    data = data.replace([np.inf, -np.inf], np.nan)
    data["year"] = pd.to_datetime(data["trading_date"]).dt.year

    def summarize(level: str, key: str, g: pd.DataFrame) -> Dict[str, Any]:
        row: Dict[str, Any] = {"level": level, "key": key, "n_contracts": int(len(g)), "n_gamma_zero": int((g["gamma"] == 0).sum())}
        for r in BS_RATES:
            v = g[f"ratio_r{int(r * 100)}"].dropna()
            tag = f"r{int(r * 100)}"
            row[f"median_{tag}"], row[f"p05_{tag}"], row[f"p95_{tag}"] = (float(v.median()), float(v.quantile(0.05)), float(v.quantile(0.95))) if len(v) else (None, None, None)
        return row

    rows = [summarize("all", "all", data)]
    rows += [summarize("year", str(y), g) for y, g in data.groupby("year")]
    rows += [summarize("day", d.isoformat() if hasattr(d, "isoformat") else str(d), g) for d, g in data.groupby("trading_date")]
    write_csv(pd.DataFrame(rows), out / "gamma_bs_check.csv")
    rec.file("gamma_bs_check.csv",
             "INDICATIVE ONLY, not a validation of the vendor's gamma. Ratio of the stored per-contract gamma of SPY to Black-Scholes gamma phi(d1)/(S sigma sqrt(T)) computed "
             "from the stored implied volatility (a fraction, e.g. 0.11244), the row's underlying_price, T = days to expiry / 365 (ACT/365), a flat rate (r = 0 and r = 5 percent) "
             "and no dividend yield, for contracts 7 to 120 days to expiry within 8 percent of the money with implied volatility present, on the days of the open-interest sample "
             "(both T-1 and T of every pair). The stored implied volatility, spot and rate convention of the vendor are not known to this check, so a ratio away from 1 does not by "
             "itself say the stored gamma is wrong.",
             {"level": "'all' (pooled), 'year' (pooled over the sample days of the year) or 'day'", "key": "'all', the year or the date", "n_contracts": "contracts in the group",
              "n_gamma_zero": "of them with stored gamma exactly 0 (ratio 0)",
              "median_r0": "median of stored gamma / Black-Scholes gamma at r = 0", "p05_r0": "5th percentile at r = 0", "p95_r0": "95th percentile at r = 0",
              "median_r5": "median at r = 5 percent", "p05_r5": "5th percentile at r = 5 percent", "p95_r5": "95th percentile at r = 5 percent"},
             {"contracts": SQL_BS_ROWS},
             formula="gamma_BS = exp(-d1^2/2)/sqrt(2 pi) / (S sigma sqrt(T)), d1 = (ln(S/K) + (r + sigma^2/2) T)/(sigma sqrt(T))")


# --------------------------------------------------------------------------- A5 intraday_oi_gamma
SQL_INTRADAY_PAIR = """
WITH l AS (SELECT round(strike, 2) AS k, option_type AS t, expiration_date AS e, open_interest AS oi, gamma::float8 AS g
           FROM gex.intraday_snapshots
           WHERE symbol = 'SPY' AND snapshot_type = %(snapshot_type)s AND snapshot_timestamp = %(ts)s),
     d AS (SELECT round(strike::numeric, 2) AS k, option_type AS t, expiration AS e, open_interest AS oi, gamma::float8 AS g
           FROM gex.options_chains_partitioned WHERE symbol = 'SPY' AND trading_date = %(day)s)
SELECT (SELECT count(*) FROM l) AS n_late, (SELECT count(*) FROM d) AS n_eod, count(*) AS n_both,
       count(*) FILTER (WHERE l.oi IS DISTINCT FROM d.oi) AS n_oi_differs,
       count(*) FILTER (WHERE (l.g IS NULL) <> (d.g IS NULL)) AS n_gamma_null_mismatch,
       count(*) FILTER (WHERE l.g IS NOT NULL AND d.g IS NOT NULL AND abs(l.g - d.g) > 1e-9 * greatest(abs(l.g), abs(d.g))) AS n_gamma_differs_1e9,
       count(*) FILTER (WHERE l.g IS NOT NULL AND d.g IS NOT NULL AND abs(l.g - d.g) > 1e-6 * greatest(abs(l.g), abs(d.g))) AS n_gamma_differs_1e6,
       count(*) FILTER (WHERE l.g IS NOT NULL AND d.g IS NOT NULL AND l.g <> d.g) AS n_gamma_not_equal,
       count(*) FILTER (WHERE l.g IS NOT NULL AND d.g IS NOT NULL) AS n_gamma_both,
       avg(abs(l.g - d.g) / nullif(greatest(abs(l.g), abs(d.g)), 0)) FILTER (WHERE l.g IS NOT NULL AND d.g IS NOT NULL) AS mean_rel_gamma_diff
FROM l JOIN d ON d.k = l.k AND d.t = l.t AND d.e = l.e
"""


def step_intraday(conn, out: Path, rec: Recorder) -> None:
    series = pd.read_parquet(common.parquet_path("series", "intraday_late", "SPY"))
    full = pd.read_parquet(common.parquet_path("series", "new_full", "SPY")).set_index("trading_date")["net_gex"]
    rows = []
    for r in series.sort_values("trading_date").itertuples(index=False):
        day, ts = r.trading_date, r.source_timestamp.to_pydatetime()
        q = run_sql(conn, SQL_INTRADAY_PAIR, {"ts": ts, "day": day, "snapshot_type": common.INTRADAY_SNAPSHOT_TYPE}).iloc[0].to_dict()
        rows.append({"trading_date": day.isoformat(), "snapshot_timestamp_utc": ts.isoformat(), **q, "gex_late_snapshot": r.net_gex, "gex_end_of_day": full.get(day)})
    table = pd.DataFrame(rows)
    write_csv(table, out / "intraday_oi_gamma.csv")
    rec.file("intraday_oi_gamma.csv",
             "For each day of the intraday_late series (SPY, snapshot_type 'final_rush', the 51 days of tables/series/intraday_late_SPY.parquet): contracts present both in the late "
             "snapshot (gex.intraday_snapshots at the snapshot timestamp the series stores) and in the end-of-day chain of the same date (gex.options_chains_partitioned), and how many "
             "differ in open interest and in gamma. Contracts are matched on strike (rounded to 2 decimals), option_type and expiration.",
             {"trading_date": "ET date of the snapshot", "snapshot_timestamp_utc": "source_timestamp of the stored series row",
              "n_late": "contracts in the late snapshot", "n_eod": "contracts in the end-of-day chain", "n_both": "contracts in both",
              "n_oi_differs": "of those in both, open_interest differs (IS DISTINCT FROM)", "n_gamma_null_mismatch": "gamma NULL on exactly one side",
              "n_gamma_differs_1e9": "gamma on both sides, relative difference |a-b|/max(|a|,|b|) above 1e-9 (includes float4 versus numeric representation)",
              "n_gamma_differs_1e6": "same, above 1e-6 (beyond float4 representation)", "n_gamma_not_equal": "gamma on both sides and not exactly equal as float8",
              "n_gamma_both": "contracts with gamma on both sides", "mean_rel_gamma_diff": "mean relative gamma difference over those",
              "gex_late_snapshot": "net_gex of the stored intraday_late series (late-snapshot GEX)", "gex_end_of_day": "net_gex of the stored new_full series of that date (end-of-day chain)"},
             {"pair": SQL_INTRADAY_PAIR})


# --------------------------------------------------------------------------- A6 saturday_expiry
SQL_SATURDAY = f"""
WITH r AS (SELECT trading_date, expiration, option_type,
                  CASE WHEN option_type = 'call' THEN 1.0 ELSE -1.0 END * gamma::float8 * open_interest::float8 * 100.0
                    * underlying_price::float8 * underlying_price::float8 * 0.01 AS gex,
                  (expiration = trading_date + 1 AND extract(isodow FROM trading_date) = 5) AS sat
           FROM gex.options_chains_partitioned
           WHERE symbol = %(symbol)s AND trading_date BETWEEN %(lo)s AND %(hi)s
             AND {ENTERS_GEX} AND underlying_price > 0)
SELECT trading_date,
       count(*) FILTER (WHERE sat) AS n_sat,
       sum(gex) FILTER (WHERE sat) AS net_sat,
       sum(abs(gex)) FILTER (WHERE sat) AS gross_sat,
       sum(gex) AS net_day,
       sum(abs(gex)) AS gross_day
FROM r GROUP BY trading_date
HAVING count(*) FILTER (WHERE sat) > 0 OR extract(isodow FROM trading_date) = 5
ORDER BY trading_date
"""
SQL_SATURDAY_ANY = """
SELECT count(*) AS n FROM gex.options_chains_partitioned
WHERE symbol = %(symbol)s AND trading_date BETWEEN %(lo)s AND %(hi)s AND expiration = trading_date + 1
  AND extract(isodow FROM trading_date) = 5
"""


def step_saturday(conn, out: Path, rec: Recorder) -> None:
    rows = []
    first_without: Dict[str, Optional[int]] = {}
    for symbol in SYMBOLS:
        first_without[symbol] = None
        for year in range(FIRST_YEAR, SATURDAY_LAST_YEAR + 1):
            if symbol == "QQQ" and year < 2011:
                continue
            lo, hi = year_span(year)
            f = run_sql(conn, SQL_SATURDAY, {"symbol": symbol, "lo": lo, "hi": hi}, index_scan=True)
            f["n_sat"] = f["n_sat"].astype(int)
            hit = f[f["n_sat"] > 0].copy()
            share_net = (hit["net_sat"].abs() / hit["net_day"].abs()).replace([np.inf, -np.inf], np.nan)
            share_gross = hit["gross_sat"] / hit["gross_day"]
            rows.append({"symbol": symbol, "year": year, "fridays_in_chains": int(len(f)), "fridays_with_saturday_expiry": int(len(hit)),
                         "saturday_contracts_entering_gex": int(hit["n_sat"].sum()),
                         "median_share_abs_net_gex": float(share_net.median()) if len(hit) else None,
                         "median_share_gross_gex": float(share_gross.median()) if len(hit) else None,
                         "max_share_abs_net_gex": float(share_net.max()) if len(hit) else None})
            log.info("saturday %s %d: %d of %d Fridays", symbol, year, len(hit), len(f))
            if len(hit) == 0 and first_without[symbol] is None and year > FIRST_YEAR:
                first_without[symbol] = year
    table = pd.DataFrame(rows)
    # all rows (incl. the Saturday contracts that do not enter GEX) are counted by SQL_SATURDAY_ANY for the first year without any
    any_rows = []
    for symbol in SYMBOLS:
        first_any = None
        for year in range(max(FIRST_YEAR, 2011 if symbol == "QQQ" else FIRST_YEAR), END.year + 1):
            lo, hi = year_span(year)
            n = int(run_sql(conn, SQL_SATURDAY_ANY, {"symbol": symbol, "lo": lo, "hi": hi}, index_scan=True)["n"].iloc[0])
            any_rows.append({"symbol": symbol, "year": year, "n": n})
            if n == 0 and first_any is None and year > FIRST_YEAR:
                first_any = year
        table.loc[table["symbol"] == symbol, "first_year_without_saturday_expiry"] = first_any
    scan = pd.DataFrame(any_rows)
    table["saturday_contracts_all_rows"] = [int(scan[(scan.symbol == r.symbol) & (scan.year == r.year)]["n"].iloc[0]) for r in table.itertuples()]
    write_csv(table, out / "saturday_expiry.csv")
    rec.quote("saturday_expiry:first_year_without_by_symbol_entering_gex", first_without)
    rec.quote("saturday_expiry:years_scanned_for_first_year_without", f"{FIRST_YEAR}..{END.year} (any row with expiration = Friday + 1 day on a Friday trading_date)")
    rec.quote("doc:saturday_expiry", "gex-database-infrastructure/docs/019_EXPIRY_PIN_RISK.md:35: monthlies before 2015-02 are stored as the Saturday after the third Friday "
              "(2008-09-20 ... 2015-01-17; 2015-12-19 too, listed before the switch).")
    rec.file("saturday_expiry.csv",
             "Saturday-dated monthly expiries (expiration = Friday + 1 day, seen on the Friday itself) per symbol and year, 2008 to 2018 (the rule is asked through 2015; later years show "
             "where it ends). Share of the day's GEX they carry, over the Fridays that have any.",
             {"symbol": "SPY, QQQ or IWM", "year": "calendar year", "fridays_in_chains": "Fridays (trading_date) with at least one row entering GEX",
              "fridays_with_saturday_expiry": "Fridays F with contracts expiring on F + 1 day (a Saturday) among the rows entering GEX",
              "saturday_contracts_entering_gex": "number of such contracts (gamma IS NOT NULL, open_interest > 0, underlying_price > 0)",
              "median_share_abs_net_gex": "median over those Fridays of |sum of the Saturday contracts' signed GEX| / |the day's net GEX|",
              "median_share_gross_gex": "median of sum |GEX| of the Saturday contracts / sum |GEX| of all contracts of the day", "max_share_abs_net_gex": "maximum of the net share",
              "first_year_without_saturday_expiry": "first year after 2008 in which no Friday has any contract expiring on the next day (any row of the chains, entering GEX or not; scanned 2008..2026-10-09)",
              "saturday_contracts_all_rows": "all rows with expiration = Friday + 1 day in that symbol-year, entering GEX or not"},
             {"per_day": SQL_SATURDAY, "any_row": SQL_SATURDAY_ANY})


# --------------------------------------------------------------------------- A7 series_vs_db
def value_hash(frame: pd.DataFrame, cols: Sequence[str]) -> str:
    """sha256 of the value sequence: one line per date (ISO date, then repr of each value; NULL and NaN as 'null' and 'nan')."""
    h = hashlib.sha256()
    for row in frame.sort_values("trading_date")[["trading_date", *cols]].itertuples(index=False):
        parts = [row[0].isoformat() if hasattr(row[0], "isoformat") else str(row[0])]
        for v in row[1:]:
            if v is None or v is pd.NA or (isinstance(v, float) and math.isnan(v)):
                parts.append("null")
            else:
                parts.append(repr(float(v)) if not isinstance(v, (str, datetime, date, pd.Timestamp)) else str(v))
        h.update(("|".join(parts) + "\n").encode())
    return h.hexdigest()


def same_value(a: Any, b: Any) -> bool:
    na = a is None or a is pd.NA or (isinstance(a, float) and math.isnan(a))
    nb = b is None or b is pd.NA or (isinstance(b, float) and math.isnan(b))
    if na or nb:
        return na and nb
    return a == b


def compare(series_key: str, symbol: str, live: str, db: pd.DataFrame, stored: pd.DataFrame, cols: Sequence[str]) -> Dict[str, Any]:
    d = db.set_index("trading_date")
    s = stored.set_index("trading_date")
    common_days = sorted(set(d.index) & set(s.index))
    row: Dict[str, Any] = {"series_key": series_key, "symbol": symbol, "live_source": live, "columns_compared": ",".join(cols),
                           "days_db": len(d), "days_parquet": len(s), "days_compared": len(common_days),
                           "days_only_in_db": len(set(d.index) - set(s.index)), "days_only_in_parquet": len(set(s.index) - set(d.index))}
    differs_any = set()
    max_abs = 0.0
    for c in cols:
        bad = [t for t in common_days if not same_value(d.at[t, c], s.at[t, c])]
        row[f"days_differ_{c}"] = len(bad)
        differs_any.update(bad)
        for t in bad:
            try:
                max_abs = max(max_abs, abs(float(d.at[t, c]) - float(s.at[t, c])))
            except (TypeError, ValueError):
                pass
    row["days_differ_any"] = len(differs_any)
    row["max_abs_diff"] = max_abs
    row["first_differing_day"] = min(differs_any).isoformat() if differs_any else ""
    row["sha256_db"] = value_hash(db[db["trading_date"].isin(common_days)], cols)
    row["sha256_parquet"] = value_hash(stored[stored["trading_date"].isin(common_days)], cols)
    row["hashes_equal"] = row["sha256_db"] == row["sha256_parquet"]
    return row


def stored_series(key: str, symbol: str) -> pd.DataFrame:
    return pd.read_parquet(common.parquet_path("series", key, symbol))


def finite(frame: pd.DataFrame) -> pd.DataFrame:
    return frame[np.isfinite(frame["net_gex"].astype("float64"))]


def step_series_vs_db(conn, out: Path, rec: Recorder) -> None:
    b = load_build_series()
    rows: List[Dict[str, Any]] = []
    cols_summary = ["net_gex", "call_gex", "put_gex", "spot"]
    # new_full: gex.options_daily_summary
    for symbol in SYMBOLS:
        series = common.SERIES["new_full"]
        lo = common.SYMBOL_START[symbol]
        frames = [run_sql(conn, b.SQL_DAILY_SUMMARY.format(table="gex.options_daily_summary"), {"symbol": symbol, "lo": a, "hi": z})
                  for a, z in b.year_spans(lo, series.end)]
        db = finite(pd.concat([f for f in frames if len(f)], ignore_index=True))
        rows.append(compare("new_full", symbol, "gex.options_daily_summary", db, stored_series("new_full", symbol), cols_summary))
        log.info("series_vs_db new_full %s: %s", symbol, {k: rows[-1][k] for k in ("days_compared", "days_differ_any", "hashes_equal")})
    # old_bs: archive
    series = common.SERIES["old_bs"]
    frames = [run_sql(conn, b.SQL_DAILY_SUMMARY.format(table=series.source_table), {"symbol": "SPY", "lo": a, "hi": z}) for a, z in b.year_spans(common.SYMBOL_START["SPY"], series.end)]
    db = finite(pd.concat([f for f in frames if len(f)], ignore_index=True))
    rows.append(compare("old_bs", "SPY", series.source_table, db, stored_series("old_bs", "SPY"), cols_summary))
    # new_full_scaled: summary times the fixed factor (as the builder does)
    for symbol in ("QQQ", "IWM"):
        series = common.SERIES["new_full_scaled"]
        frames = [run_sql(conn, b.SQL_DAILY_SUMMARY.format(table="gex.options_daily_summary"), {"symbol": symbol, "lo": a, "hi": z}) for a, z in b.year_spans(series.start, series.end)]
        db = pd.concat([f for f in frames if len(f)], ignore_index=True)
        for c in b.SCALED_COLUMNS:
            db[c] = db[c] * b.FIXED_SCALE_FACTORS[symbol]
        rows.append(compare("new_full_scaled", symbol, "gex.options_daily_summary x fixed factor", finite(db), stored_series("new_full_scaled", symbol), cols_summary))
    # intraday_late
    series = common.SERIES["intraday_late"]
    lo, hi = series.start, series.end
    params = {"symbol": "SPY", "snapshot_type": common.INTRADAY_SNAPSHOT_TYPE, "lo": lo, "hi": hi,
              "ts_lo": datetime.combine(lo - timedelta(days=1), datetime.min.time(), tzinfo=timezone.utc),
              "ts_hi": datetime.combine(hi + timedelta(days=2), datetime.min.time(), tzinfo=timezone.utc)}
    db = run_sql(conn, b.SQL_INTRADAY, params)
    db = finite(db[~db["trading_date"].isin(common.INTRADAY_EXCLUDE_DAYS)])
    rows.append(compare("intraday_late", "SPY", "gex.intraday_gex_summary (final_rush)", db,
                        stored_series("intraday_late", "SPY"), ["net_gex", "call_gex", "put_gex", "spot", "n_contracts"]))
    # raw series: one symbol-year per statement, the statement of 01_build_series
    sql_raw = b.raw_gex_sql(conn)
    for symbol in SYMBOLS:
        frames = []
        for a, z in b.year_spans(common.SYMBOL_START[symbol], END):
            frames.append(run_sql(conn, sql_raw, {"symbol": symbol, "lo": a, "hi": z}, index_scan=True))
        raw = pd.concat([f for f in frames if len(f)], ignore_index=True)
        ex = finite(raw[["trading_date", "net_gex", "call_gex", "put_gex", "gex_0dte", "n_contracts", "n_0dte", "spot"]])
        rows.append(compare("new_ex0dte", symbol, "gex.options_chains_partitioned (raw)", ex, stored_series("new_ex0dte", symbol),
                            ["net_gex", "call_gex", "put_gex", "gex_0dte", "n_contracts", "n_0dte", "spot"]))
        log.info("series_vs_db new_ex0dte %s: %s", symbol, {k: rows[-1][k] for k in ("days_compared", "days_differ_any", "hashes_equal")})
        if symbol == "SPY":
            co = raw[raw["trading_date"] >= common.SERIES["call_only"].start]
            co = finite(pd.DataFrame({"trading_date": co["trading_date"], "net_gex": co["call_all"], "call_gex": co["call_all"],
                                      "gex_0dte": co["call_0dte"], "n_contracts": co["n_call_all"], "n_0dte": co["n_call_0dte"], "spot": co["spot"]}))
            rows.append(compare("call_only", "SPY", "gex.options_chains_partitioned (raw, call rows)", co, stored_series("call_only", "SPY"),
                                ["net_gex", "call_gex", "gex_0dte", "n_contracts", "n_0dte", "spot"]))
    # the database copy of the series table against its parquet
    sql_tbl = ("SELECT series_key, symbol, trading_date, net_gex, call_gex, put_gex, gex_0dte, n_contracts, n_0dte, spot "
               "FROM backups.gex_llm_regime_series ORDER BY series_key, symbol, trading_date")
    table = run_sql(conn, sql_tbl)
    for (key, symbol), g in table.groupby(["series_key", "symbol"]):
        st = stored_series(key, symbol)
        cols = ["net_gex", "call_gex", "put_gex", "gex_0dte", "n_contracts", "n_0dte", "spot"]
        rows.append(compare(key, symbol, "backups.gex_llm_regime_series (database copy of the parquet)", g.drop(columns=["series_key", "symbol"]),
                            st.assign(**{c: st[c].astype(object).where(st[c].notna(), None) for c in ("n_contracts", "n_0dte")}), cols))
    write_csv(pd.DataFrame(rows), out / "series_vs_db.csv")
    rec.file("series_vs_db.csv",
             "Comparison of each stored series (tables/series/*.parquet) with its live database source, by value: the days present on both sides, the days that differ "
             "(exact equality of each column; NULL equals NULL), and a sha256 of the value sequence (one line per common date: ISO date and the repr of each compared column) on "
             "both sides. Written 2026-11-30; the check of 2026-11-04 was a calendar check, not a value check.",
             {"series_key": "stored series (common.SERIES) or a key of backups.gex_llm_regime_series", "symbol": "symbol", "live_source": "what the parquet was compared with",
              "columns_compared": "columns compared", "days_db": "days returned by the live source (finite net_gex)", "days_parquet": "days in the parquet", "days_compared": "days on both sides",
              "days_only_in_db": "days only in the live source", "days_only_in_parquet": "days only in the parquet",
              "days_differ_<column>": "days (among those compared) on which that column is not equal", "days_differ_any": "days on which any compared column differs",
              "max_abs_diff": "largest absolute difference over the differing cells", "first_differing_day": "earliest differing day, if any",
              "sha256_db": "sha256 of the value sequence of the live source over the common days", "sha256_parquet": "same for the parquet", "hashes_equal": "the two hashes agree"},
             {"daily_summary": b.SQL_DAILY_SUMMARY, "intraday": b.SQL_INTRADAY, "raw": b.SQL_RAW_GEX, "series_table": sql_tbl},
             hash_definition="sha256 over lines '<ISO date>|<repr(float(value))>|...' (null for NULL/NaN), dates ascending, common days only")


# --------------------------------------------------------------------------- B extracts
class Extract:
    """The extract folder: parquet files (zstd), MANIFEST.csv and the query of every file."""

    def __init__(self, root: Path, rec: Recorder):
        self.root = root
        self.rec = rec
        self.sidecar = root / "extract_queries.json"
        self.queries: Dict[str, Any] = json.loads(self.sidecar.read_text()) if self.sidecar.exists() else {}
        root.mkdir(parents=True, exist_ok=True)

    def check_space(self) -> None:
        free = shutil.disk_usage(self.root).free / 1e9
        log.info("free space on %s: %.0f GB", self.root, free)
        if free < MIN_FREE_GB:
            raise SystemExit(f"only {free:.0f} GB free on {self.root} (need {MIN_FREE_GB}); stopping")

    def note(self, rel: str, query: str, **extra: Any) -> None:
        self.queries[rel] = {"query": squash(query), **extra}
        self.sidecar.write_text(json.dumps(self.queries, indent=1, sort_keys=True, default=str))

    def manifest(self) -> pd.DataFrame:
        import pyarrow.parquet as pq
        rows = []
        for path in sorted(self.root.rglob("*.parquet")):
            rel = str(path.relative_to(self.root))
            meta = pq.ParquetFile(path).metadata
            note = self.queries.get(rel, {})
            lo = hi = None
            date_col = note.get("date_column")
            if date_col and meta.num_rows:
                idx = meta.schema.names.index(date_col) if date_col in meta.schema.names else None
                if idx is not None:
                    mins, maxs = [], []
                    for g in range(meta.num_row_groups):
                        st = meta.row_group(g).column(idx).statistics
                        if st is not None and st.has_min_max:
                            mins.append(st.min)
                            maxs.append(st.max)
                    lo, hi = (min(mins), max(maxs)) if mins else (None, None)
            rows.append({"file": rel, "query": note.get("query", ""), "rows": meta.num_rows, "bytes": path.stat().st_size,
                         "sha256": common.sha256_file(path), "min_date": lo, "max_date": hi, "date_column": date_col or ""})
        frame = pd.DataFrame(rows)
        frame.to_csv(self.root / "MANIFEST.csv", index=False, lineterminator="\n")
        return frame


def pa_type(data_type: str):
    import pyarrow as pa
    table = {"bigint": pa.int64(), "integer": pa.int32(), "smallint": pa.int16(), "real": pa.float32(), "double precision": pa.float64(),
             "text": pa.string(), "character varying": pa.string(), "date": pa.date32(), "boolean": pa.bool_(),
             "timestamp without time zone": pa.timestamp("us"), "timestamp with time zone": pa.timestamp("us", tz="UTC")}
    if data_type not in table:
        raise SystemExit(f"no arrow type for PostgreSQL type {data_type!r}")
    return table[data_type]


def arrow_schema(conn, schema: str, table: str):
    """pyarrow schema of a table from information_schema (real stays float32: the stored value is reproduced exactly)."""
    import pyarrow as pa
    f = run_sql(conn, "SELECT column_name, data_type FROM information_schema.columns "
                      "WHERE table_schema = %(s)s AND table_name = %(t)s ORDER BY ordinal_position", {"s": schema, "t": table})
    return pa.schema([pa.field(r.column_name, pa_type(r.data_type)) for r in f.itertuples(index=False)])


def stream_to_parquet(conn, sql: str, params: Dict[str, Any], schema, path: Path, *, index_scan: bool = True, chunk: int = 250_000) -> int:
    """Run one SELECT with a server-side cursor and write it to ``path`` (zstd) in chunks; returns the rows written."""
    import pyarrow as pa
    import pyarrow.parquet as pq
    refuse_in_quiet_window()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".parquet.tmp")
    written = 0
    writer = pq.ParquetWriter(tmp, schema, compression="zstd", compression_level=6)
    try:
        with conn.cursor(name=f"prov_{abs(hash(str(path))) % 10**9}") as cur:
            cur.itersize = chunk
            if index_scan:
                pass  # planner settings below need a plain cursor
            cur.execute(sql, params)
            while True:
                rows = cur.fetchmany(chunk)
                if not rows:
                    break
                cols = list(zip(*rows))
                arrays = [pa.array(cols[i], type=schema.field(i).type) for i in range(len(schema))]
                writer.write_table(pa.Table.from_arrays(arrays, schema=schema))
                written += len(rows)
                refuse_in_quiet_window()
    finally:
        writer.close()
        conn.rollback()
    tmp.replace(path)
    return written


def stream_chain_year(conn, symbol: str, year: int, schema, path: Path) -> int:
    sql = SQL_CHAIN_EXTRACT
    lo, hi = year_span(year)
    # planner settings must be set in the transaction that holds the cursor
    with conn.cursor() as cur:
        for name, value in RAW_PLANNER.items():
            cur.execute(f"SET LOCAL {name} = {value}")
    return stream_to_parquet(conn, sql, {"symbol": symbol, "lo": lo, "hi": hi}, schema, path)


SQL_CHAIN_EXTRACT = """
SELECT * FROM gex.options_chains_partitioned
WHERE symbol = %(symbol)s AND trading_date BETWEEN %(lo)s AND %(hi)s
ORDER BY trading_date, strike, option_type, expiration
"""


def step_chains(conn, ex: Extract, symbols: Sequence[str], years: Sequence[int], force: bool) -> None:
    schema = arrow_schema(conn, "gex", "options_chains_partitioned")
    total = 0
    for symbol in symbols:
        for year in years:
            rel = f"chains/{symbol}/{year}.parquet"
            path = ex.root / rel
            ex.check_space()
            if path.exists() and not force and rel in ex.queries:
                log.info("chains %s %d: exists, skipped", symbol, year)
                continue
            t0 = time.perf_counter()
            n = stream_chain_year(conn, symbol, year, schema, path)
            if n == 0:
                path.unlink(missing_ok=True)
                log.info("chains %s %d: no rows", symbol, year)
                continue
            total += n
            ex.note(rel, SQL_CHAIN_EXTRACT + f"  -- symbol={symbol}, trading_date {year_span(year)[0]} .. {year_span(year)[1]}", date_column="trading_date", rows_streamed=n)
            log.info("chains %s %d: %d rows, %.1f MB, %.0f s", symbol, year, n, path.stat().st_size / 1e6, time.perf_counter() - t0)
    log.info("chains: %d rows this run", total)


def typed_frame(conn, frame: pd.DataFrame, schema: str, table: str) -> pd.DataFrame:
    """Give a fetched frame the table's numeric types: ``real`` columns as float32 (psycopg2 hands them over as the decimal text parsed to
    float64, which is not the stored binary value: 97.66 is not float4(97.66) widened by ::float8), ``numeric`` columns as float64."""
    types = run_sql(conn, "SELECT column_name, data_type FROM information_schema.columns WHERE table_schema = %(s)s AND table_name = %(t)s",
                    {"s": schema, "t": table})
    out = frame.copy()
    for r in types.itertuples(index=False):
        if r.column_name not in out.columns:
            continue
        if r.data_type == "real":
            out[r.column_name] = out[r.column_name].astype("float32")
        elif r.data_type == "numeric":
            out[r.column_name] = pd.to_numeric(out[r.column_name], errors="coerce").astype("float64")
    return out


def step_summary(conn, ex: Extract, force: bool) -> None:
    import pyarrow as pa
    import pyarrow.parquet as pq
    flag_cols = ("gamma_era", "data_vendor", "is_index_root", "spot_from_close", "spot_is_official_close", "oi_next_morning",
                 "chain_rebuilt_from_slot", "knowable_at", "oi_as_of_close")
    sql_base = "SELECT * FROM gex.options_daily_summary WHERE symbol = %(symbol)s ORDER BY trading_date"
    sql_flags = (f"SELECT symbol, trading_date, {', '.join(flag_cols)} FROM gex.v_options_daily_summary "
                 "WHERE symbol = %(symbol)s AND trading_date BETWEEN %(lo)s AND %(hi)s ORDER BY trading_date")
    for symbol in SYMBOLS:
        rel = f"daily_summary/options_daily_summary_{symbol}.parquet"
        if (ex.root / rel).exists() and not force and rel in ex.queries:
            continue
        frame = run_sql(conn, sql_base, {"symbol": symbol})
        frame = typed_frame(conn, frame, "gex", "options_daily_summary")  # numerics (<= 15 digits) as float64, real as float32
        path = ex.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        frame.to_parquet(path, index=False, compression="zstd")
        ex.note(rel, sql_base, date_column="trading_date")
        log.info("summary %s: %d rows x %d columns", symbol, len(frame), frame.shape[1])
        # flag columns of the view, one year per statement (the view probes the chains for some flags)
        rel2 = f"daily_summary/view_flags_{symbol}.parquet"
        parts = []
        for year in range(FIRST_YEAR, 2027):
            lo, hi = date(year, 1, 1), date(year, 12, 31)
            f = run_sql(conn, sql_flags, {"symbol": symbol, "lo": lo, "hi": hi}, index_scan=True)
            if len(f):
                parts.append(f)
        flags = pd.concat(parts, ignore_index=True)
        flags.to_parquet(ex.root / rel2, index=False, compression="zstd")
        ex.note(rel2, sql_flags + "  -- one statement per calendar year", date_column="trading_date")
        log.info("summary view flags %s: %d rows", symbol, len(flags))


def step_archive(conn, ex: Extract, force: bool) -> None:
    names = run_sql(conn, "SELECT table_name FROM information_schema.tables WHERE table_schema = 'backups' AND table_name LIKE '%%pre_rebuild_20261004' ORDER BY 1")["table_name"].tolist()
    if sorted(names) != sorted([common.ARCHIVE_DAILY_TABLE.split(".")[1], common.ARCHIVE_INTRADAY_TABLE.split(".")[1]]):
        raise SystemExit(f"unexpected archive tables: {names}")
    for name in names:
        rel = f"archive/{name}.parquet"
        if (ex.root / rel).exists() and not force and rel in ex.queries:
            continue
        sql = f"SELECT * FROM backups.{name}"
        frame = run_sql(conn, sql)
        frame = typed_frame(conn, frame, "backups", name)
        path = ex.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        frame.to_parquet(path, index=False, compression="zstd")
        date_col = "trading_date" if "trading_date" in frame.columns else None
        if date_col is None:
            date_col = "snapshot_timestamp" if "snapshot_timestamp" in frame.columns else None
        ex.note(rel, sql, date_column=date_col or "")
        log.info("archive %s: %d rows x %d columns", name, len(frame), frame.shape[1])


def step_spotfill(conn, ex: Extract, force: bool) -> None:
    rel = "spot_fill_log.parquet"
    if (ex.root / rel).exists() and not force and rel in ex.queries:
        return
    sql = "SELECT * FROM gex.spot_fill_log WHERE symbol IN ('SPY', 'QQQ', 'IWM') ORDER BY symbol, trading_date"
    frame = typed_frame(conn, run_sql(conn, sql), "gex", "spot_fill_log")
    frame.to_parquet(ex.root / rel, index=False, compression="zstd")
    ex.note(rel, sql + "  -- superset of the rows 01_build_series reads (it takes in_summary rows)", date_column="trading_date")
    log.info("spot_fill_log: %d rows (%d in_summary)", len(frame), int(frame["in_summary"].sum()))


SQL_COUNT_CHAINS = """
SELECT count(*) AS n FROM gex.options_chains_partitioned
WHERE symbol = %(symbol)s AND trading_date BETWEEN %(lo)s AND %(hi)s
"""


def step_verify(conn, ex: Extract, out: Path, rec: Recorder) -> None:
    """Row counts of the extract against count(*) in the database, file by file (chains per symbol-year; summary, archive, spot log)."""
    import pyarrow.parquet as pq
    rows = []
    for symbol in SYMBOLS:
        for year in YEARS:
            path = ex.root / "chains" / symbol / f"{year}.parquet"
            lo, hi = year_span(year)
            n_db = int(run_sql(conn, SQL_COUNT_CHAINS, {"symbol": symbol, "lo": lo, "hi": hi}, index_scan=True)["n"].iloc[0])
            n_ex = pq.ParquetFile(path).metadata.num_rows if path.exists() else 0
            if n_db or n_ex:
                rows.append({"file": f"chains/{symbol}/{year}.parquet", "rows_in_database": n_db, "rows_in_extract": n_ex, "equal": n_db == n_ex})
    for symbol in SYMBOLS:
        n_db = int(run_sql(conn, "SELECT count(*) AS n FROM gex.options_daily_summary WHERE symbol = %(s)s", {"s": symbol})["n"].iloc[0])
        rows.append({"file": f"daily_summary/options_daily_summary_{symbol}.parquet", "rows_in_database": n_db,
                     "rows_in_extract": pq.ParquetFile(ex.root / f"daily_summary/options_daily_summary_{symbol}.parquet").metadata.num_rows})
        rows[-1]["equal"] = rows[-1]["rows_in_database"] == rows[-1]["rows_in_extract"]
    for name in (common.ARCHIVE_DAILY_TABLE, common.ARCHIVE_INTRADAY_TABLE):
        n_db = int(run_sql(conn, f"SELECT count(*) AS n FROM {name}")["n"].iloc[0])
        n_ex = pq.ParquetFile(ex.root / f"archive/{name.split('.')[1]}.parquet").metadata.num_rows
        rows.append({"file": f"archive/{name.split('.')[1]}.parquet", "rows_in_database": n_db, "rows_in_extract": n_ex, "equal": n_db == n_ex})
    n_db = int(run_sql(conn, "SELECT count(*) AS n FROM gex.spot_fill_log WHERE symbol IN ('SPY', 'QQQ', 'IWM')")["n"].iloc[0])
    n_ex = pq.ParquetFile(ex.root / "spot_fill_log.parquet").metadata.num_rows
    rows.append({"file": "spot_fill_log.parquet", "rows_in_database": n_db, "rows_in_extract": n_ex, "equal": n_db == n_ex})
    table = pd.DataFrame(rows)
    write_csv(table, out / "extract_verification.csv")
    log.info("verify: %d files, %d unequal", len(table), int((~table["equal"]).sum()))
    rec.file("extract_verification.csv", "Row counts of the extract files against count(*) in the database, taken after the extraction (2026-11-30). The chain table is counted per symbol-year to 2026-10-09.",
             {"file": "file in the extract folder", "rows_in_database": "count(*) of the same selection in the database", "rows_in_extract": "rows in the parquet file", "equal": "the two counts agree"},
             {"chains": SQL_COUNT_CHAINS})


def step_intraday_extract(conn, ex: Extract, force: bool) -> None:
    """The sources of intraday_late: SPY intraday_gex_summary rows of the series window and the per-contract final_rush snapshots."""
    rel = "intraday/intraday_gex_summary_SPY.parquet"
    if not ((ex.root / rel).exists() and not force and rel in ex.queries):
        sql = ("SELECT * FROM gex.intraday_gex_summary WHERE symbol = 'SPY' AND snapshot_timestamp >= %(lo)s AND snapshot_timestamp < %(hi)s "
               "ORDER BY snapshot_timestamp, snapshot_type")
        frame = run_sql(conn, sql, {"lo": datetime(2026, 7, 26, tzinfo=timezone.utc), "hi": datetime(2026, 10, 10, tzinfo=timezone.utc)})
        frame = typed_frame(conn, frame, "gex", "intraday_gex_summary")
        (ex.root / "intraday").mkdir(parents=True, exist_ok=True)
        frame.to_parquet(ex.root / rel, index=False, compression="zstd")
        ex.note(rel, sql + "  -- 2026-07-26 .. 2026-10-09 (UTC)", date_column="snapshot_timestamp")
        log.info("intraday_gex_summary SPY: %d rows", len(frame))
    rel = "intraday/intraday_snapshots_SPY_final_rush.parquet"
    if not ((ex.root / rel).exists() and not force and rel in ex.queries):
        series = pd.read_parquet(common.parquet_path("series", "intraday_late", "SPY"))
        stamps = sorted(ts.to_pydatetime() for ts in series["source_timestamp"])
        sql = ("SELECT * FROM gex.intraday_snapshots WHERE symbol = 'SPY' AND snapshot_type = 'final_rush' AND snapshot_timestamp = ANY(%(ts)s) "
               "ORDER BY snapshot_timestamp, strike, option_type, expiration_date")
        frame = run_sql(conn, sql, {"ts": stamps})
        frame = typed_frame(conn, frame, "gex", "intraday_snapshots")
        frame.to_parquet(ex.root / rel, index=False, compression="zstd")
        ex.note(rel, sql + "  -- the 51 snapshot timestamps of tables/series/intraday_late_SPY.parquet", date_column="snapshot_timestamp")
        log.info("intraday_snapshots final_rush: %d rows on %d timestamps", len(frame), frame["snapshot_timestamp"].nunique())


# --------------------------------------------------------------------------- B4 sufficiency proof
def step_sufficiency(ex: Extract, out: Path, rec: Recorder, symbols: Sequence[str] = SYMBOLS) -> None:
    fills = pd.read_parquet(ex.root / "spot_fill_log.parquet")
    columns = ["trading_date", "expiration", "option_type", "gamma", "open_interest", "underlying_price"]
    rows: List[Dict[str, Any]] = []
    for symbol in symbols:
        parts = []
        sym_fill = fills[fills["symbol"] == symbol]
        for path in sorted((ex.root / "chains" / symbol).glob("*.parquet")):
            chain = pd.read_parquet(path, columns=columns)
            chain["gamma"] = chain["gamma"].astype("float64")
            chain["underlying_price"] = chain["underlying_price"].astype("float64")
            parts.append(daily_from_chain(chain, sym_fill))
            log.info("sufficiency %s %s: %d days", symbol, path.stem, len(parts[-1]))
        daily = pd.concat(parts).sort_index()
        # (series key, stored column -> recomputed column, relative-difference basis)
        plan = {
            "new_full": {"net_gex": "full_net", "call_gex": "full_call", "put_gex": "full_put", "spot": "spot"},
            "new_ex0dte": {"net_gex": "ex_net", "call_gex": "ex_call", "put_gex": "ex_put", "gex_0dte": "gex_0dte", "n_contracts": "ex_n", "n_0dte": "n_0dte", "spot": "spot"},
            "call_only": {"net_gex": "co_net", "call_gex": "co_net", "gex_0dte": "co_0dte", "n_contracts": "co_n", "n_0dte": "co_n0", "spot": "spot"},
        }
        for key, mapping in plan.items():
            if (key == "call_only" and symbol != "SPY"):
                continue
            stored = stored_series(key, symbol)
            stored = stored[np.isfinite(stored["net_gex"].astype("float64"))].set_index("trading_date")
            common_days = [d for d in stored.index if d in daily.index]
            missing_extract = [d for d in stored.index if d not in daily.index]
            extra = [d for d in daily.index if d not in stored.index]
            gross = (stored.loc[common_days, "call_gex"].abs() + stored.loc[common_days, "put_gex"].abs()).to_numpy() if key == "new_full" else None
            for col, rc in mapping.items():
                a = stored.loc[common_days, col].astype("float64").to_numpy()
                if key == "new_full" and col == "spot":  # the series stores the decimal text of the real column: compare the real
                    a = a.astype("float32").astype("float64")
                r = daily.loc[common_days, rc].astype("float64").to_numpy()
                if col == "spot":
                    basis = np.abs(a)
                    tol_note = "relative to |spot|"
                elif key == "new_full":
                    basis = gross
                    tol_note = "relative to the day's gross exposure |call| + |put| of the stored series"
                else:
                    basis = np.abs(a)
                    tol_note = "relative to |stored value|"
                rel = rel_diff(a, r, basis)
                row = {"series_key": key, "symbol": symbol, "column": col, "days_stored": len(stored), "days_recomputed": len(daily),
                       "days_compared": len(common_days), "days_stored_not_in_extract": len(missing_extract), "days_extract_not_in_stored": len(extra),
                       "tolerance": TOLERANCE, "basis": tol_note,
                       "days_beyond_tolerance": int(np.nansum(rel > TOLERANCE)), "max_rel_diff": float(np.nanmax(rel)) if len(rel) else None,
                       "days_not_bit_equal": int(np.sum(a != r)), "max_abs_diff": float(np.nanmax(np.abs(a - r))) if len(a) else None}
                if key == "new_full" and col != "spot":
                    with np.errstate(divide="ignore", invalid="ignore"):
                        rel_own = rel_diff(a, r, np.abs(a))
                    row["max_rel_diff_to_own_value"] = float(np.nanmax(rel_own[np.isfinite(rel_own)])) if np.isfinite(rel_own).any() else None
                    row["days_beyond_tolerance_to_own_value"] = int(np.sum(rel_own[np.isfinite(rel_own)] > TOLERANCE))
                rows.append(row)
    write_csv(pd.DataFrame(rows), out / "series_from_extract.csv")
    rec.file("series_from_extract.csv",
             "Sufficiency proof: the daily series new_full (call, put, net), new_ex0dte and call_only recomputed from the chain extract alone (chains/<SYMBOL>/<year>.parquet and "
             "spot_fill_log.parquet) with the formulas of 01_build_series.py and Supplement S1, compared with the stored series parquet. new_full is the sum over all expiries "
             "(same-day included) and is compared with the float4 gex.options_daily_summary values the series stores, within the supplement's relative 3e-7 (of the day's gross exposure, "
             "|call| + |put|); new_ex0dte and call_only are float8 sums of the same rows as the stored ones and are compared the same way, relative to the stored value.",
             {"series_key": "new_full, new_ex0dte or call_only", "symbol": "symbol", "column": "stored column compared", "days_stored": "finite-net_gex days of the stored series",
              "days_recomputed": "days recomputed from the extract", "days_compared": "days on both sides", "days_stored_not_in_extract": "stored days with no recomputed value",
              "days_extract_not_in_stored": "recomputed days not in the stored series (for call_only the years 2008 to 2019, before the series starts on 2020-01-02)", "tolerance": "relative tolerance of Supplement S1 (3e-7)", "basis": "what the relative difference is divided by",
              "days_beyond_tolerance": "days whose relative difference exceeds the tolerance", "max_rel_diff": "maximum relative difference", "days_not_bit_equal": "days on which the two float64 values are not identical",
              "max_abs_diff": "maximum absolute difference", "max_rel_diff_to_own_value": "new_full only: maximum of |a-b|/|a| (relative to the value itself, not to the gross exposure)",
              "days_beyond_tolerance_to_own_value": "new_full only: days above the tolerance on that basis"},
             {"chains": SQL_CHAIN_EXTRACT},
             formulas="gex = sign * gamma * open_interest * 100 * spot^2 * 0.01 (float64, multiplication order of SQL_RAW_GEX); rows with gamma not null, open_interest > 0, spot > 0 (the chain's underlying_price, else spot_fill_log.spot_used on in_summary days); new_ex0dte over expiration > trading_date")


# --------------------------------------------------------------------------- B5 windows that hold a Saturday-expiry Friday
def step_saturday_windows(ex: Extract, out: Path, rec: Recorder) -> None:
    """Which windows of new_ex0dte (SPY, the only arm on that series before 2020) hold a Friday with a Saturday-dated expiry,
    and what the rule says when the contracts of those expiries are dropped on their Friday.

    The Fridays and the GEX of their Saturday-dated contracts come from the extract (the rows that enter GEX, as in
    saturday_expiry.csv, whose counts per year must be reproduced); the windows, their 30 values and the verdict of the
    rule come from the parquet tables. The rule (common.classify) is run again on the 30 values with the Saturday-dated
    contracts removed from the value of each such Friday. No database, no model call."""
    symbol = "SPY"
    sat_gex: Dict[date, float] = {}
    for year in range(FIRST_YEAR, SATURDAY_LAST_YEAR + 1):
        chain = pd.read_parquet(ex.root / "chains" / symbol / f"{year}.parquet",
                                columns=["trading_date", "expiration", "option_type", "gamma", "open_interest", "underlying_price"])
        chain = chain[chain["gamma"].notna() & (chain["open_interest"] > 0) & (chain["underlying_price"] > 0)]
        pairs = chain[["trading_date", "expiration"]].drop_duplicates()
        hits = {(t, e) for t, e in zip(pairs["trading_date"], pairs["expiration"]) if is_saturday_expiry(t, e)}
        for t, e in sorted(hits):
            rows = chain[(chain["trading_date"] == t) & (chain["expiration"] == e)]
            sat_gex[t] = float(contract_gex(rows["option_type"], rows["gamma"], rows["open_interest"], rows["underlying_price"]).sum())
    fridays = sorted(sat_gex)
    counted = pd.read_csv(out / "saturday_expiry.csv")
    counted = counted[counted["symbol"] == symbol].set_index("year")["fridays_with_saturday_expiry"]
    per_year = pd.Series([d.year for d in fridays]).value_counts()
    for year, n in counted.items():
        if int(per_year.get(year, 0)) != int(n):
            raise SystemExit(f"saturday_windows: {symbol} {year}: {int(per_year.get(year, 0))} Fridays in the extract, {int(n)} in saturday_expiry.csv")
    series = finite(stored_series("new_ex0dte", symbol)).sort_values("trading_date")
    dates = list(series["trading_date"])
    position = {d: k for k, d in enumerate(dates)}
    windows = pd.read_parquet(common.parquet_path("windows", "new_ex0dte", symbol), columns=["window_start", "window_end", "gex_sequence", "clf_should_detect"])
    windows = windows[[d.year <= SATURDAY_LAST_YEAR for d in windows["window_end"]]].sort_values("window_end")
    records = []
    for w in windows.itertuples():
        span = dates[position[w.window_start]: position[w.window_end] + 1]
        values = [float(item["net_gex_usd"]) for item in json.loads(w.gex_sequence)]
        if len(span) != len(values):
            raise SystemExit(f"saturday_windows: window ending {w.window_end} has {len(values)} values and {len(span)} series days")
        held = [d for d in span if d in sat_gex]
        again = common.classify(values)["should_detect"]
        if again != bool(w.clf_should_detect):
            raise SystemExit(f"saturday_windows: the rule does not reproduce the stored verdict of the window ending {w.window_end}")
        dropped = common.classify([v - sat_gex.get(d, 0.0) for d, v in zip(span, values)])["should_detect"] if held else again
        records.append({"year": w.window_end.year, "with_friday": bool(held), "detect": again, "detect_dropped": dropped})
    frame = pd.DataFrame(records)
    rows = []
    for year, g in frame.groupby("year"):
        own = [d for d in fridays if d.year == year]
        with_f = g[g["with_friday"]]
        rows.append({"series_key": "new_ex0dte", "symbol": symbol, "year": int(year), "fridays_with_saturday_expiry": len(own),
                     "n_windows": int(len(g)), "n_windows_with_friday": int(len(with_f)),
                     "n_detect": int(g["detect"].sum()), "n_detect_with_friday": int(with_f["detect"].sum()),
                     "n_detect_dropped": int(g["detect_dropped"].sum()),
                     "n_verdict_changed": int((g["detect"] != g["detect_dropped"]).sum()),
                     "n_gained": int((~g["detect"] & g["detect_dropped"]).sum()), "n_lost": int((g["detect"] & ~g["detect_dropped"]).sum()),
                     "first_friday": own[0] if own else None, "last_friday": own[-1] if own else None})
    write_csv(pd.DataFrame(rows), out / "saturday_expiry_windows.csv")
    rec.file("saturday_expiry_windows.csv",
             "Windows of the series new_ex0dte (SPY) by year of the window end, 2008 to 2018: how many hold at least one Friday with a Saturday-dated "
             "expiry (the Fridays of saturday_expiry.csv, taken from the extract of the per-contract rows; the counts per year are checked against that "
             "file), how many of them the rule detects, and the verdict of the rule when the Saturday-dated contracts are removed from the value of "
             "their Friday. Read from the extract and the parquet tables, no database and no model call; the stored verdict of every window is "
             "reproduced first.",
             {"series_key": "new_ex0dte", "symbol": "SPY", "year": "calendar year of window_end",
              "fridays_with_saturday_expiry": "Fridays of that year with contracts expiring the next day among the rows entering GEX",
              "n_windows": "windows of new_ex0dte ending in the year", "n_windows_with_friday": "of these, windows whose 30 days hold such a Friday",
              "n_detect": "windows the rule detects (stored clf_should_detect, reproduced)", "n_detect_with_friday": "detected windows that hold such a Friday",
              "n_detect_dropped": "windows the rule detects when the Saturday-dated contracts are removed from the value of their Friday",
              "n_verdict_changed": "windows whose verdict differs between the two", "n_gained": "not detected as stored, detected after the removal",
              "n_lost": "detected as stored, not detected after the removal",
              "first_friday": "first such Friday of the year", "last_friday": "last such Friday of the year"},
             {"source": "no SQL: chains/SPY/<year>.parquet of the extract, tables/series/new_ex0dte_SPY.parquet and tables/windows/new_ex0dte_SPY.parquet"})


def record_extract(rec: Recorder, ex: Extract, manifest: pd.DataFrame, out: Path) -> None:
    """Tracked copy of the extract's manifest (without the long query column) and the extract's description in provenance.yaml."""
    tracked = manifest.drop(columns=["query"])
    write_csv(tracked, out / "extract_manifest.csv")
    queries: Dict[str, str] = {}
    for row in manifest.itertuples(index=False):
        queries.setdefault(row.query.split("  -- ")[0] if row.query else "", []).append(row.file)  # type: ignore[arg-type]
    rec.doc["extract"] = {
        "location": common.repo_relative(ex.root) + "/ (git-ignored vendor data; same storage pool as the database; not in the Zenodo deposit)",
        "files": int(len(manifest)), "rows": int(manifest["rows"].sum()), "bytes": int(manifest["bytes"].sum()),
        "format": "parquet, zstd; real columns are float32 (the stored value), numeric columns are float64 (all hold <= 15 digits)",
        "manifest": "MANIFEST.csv in the extract folder (file, query, rows, bytes, sha256, min_date, max_date); tracked copy without the query column: extract_manifest.csv",
        "queries": {" ".join(q.split()): files if len(files) <= 3 else [files[0], f"... ({len(files)} files)"] for q, files in queries.items()},
    }
    rec.file("extract_manifest.csv",
             "Manifest of the git-ignored extract of the database (the files themselves are vendor data and are not in git or in the deposit): one row per parquet file.",
             {"file": "path inside the extract folder", "rows": "rows in the file", "bytes": "file size", "sha256": "sha256 of the file",
              "min_date": "smallest value of the file's date column (trading_date, or snapshot_timestamp)", "max_date": "largest value", "date_column": "which column the dates are from"},
             {})


# --------------------------------------------------------------------------- main
def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__.split("\n\n", 1)[1])
    parser.add_argument("--only", default="all", help="comma separated sub-steps (default all): " + ", ".join(STEPS_ALL))
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="folder of the small tracked files (default docs/papers/electronics/provenance)")
    parser.add_argument("--extract-dir", type=Path, default=None,
                        help="folder of the large extracts (default data/backups/gex_llm/db_extract_<UTC date>); git-ignored vendor data")
    parser.add_argument("--symbols", default=",".join(SYMBOLS), help="chains and sufficiency steps: symbols (default SPY,QQQ,IWM)")
    parser.add_argument("--years", default=None, help="chains step only: years, e.g. 2020,2021 (default all)")
    parser.add_argument("--force", action="store_true", help="redo extract files that already exist")
    args = parser.parse_args(argv)
    common.setup_logging()
    wanted = list(STEPS_ALL) if args.only == "all" else [s.strip() for s in args.only.split(",") if s.strip()]
    unknown = [s for s in wanted if s not in STEPS_ALL]
    if unknown:
        parser.error(f"unknown step(s) {unknown}; choose from {STEPS_ALL}")
    refuse_in_quiet_window()
    extract_dir = args.extract_dir or common.BACKUP_ROOT / f"db_extract_{datetime.now(timezone.utc):%Y%m%d}"
    rec = Recorder(args.out)
    needs_db = [s for s in wanted if s not in STEPS_NO_DB]
    conn = open_source() if needs_db else None
    ex = Extract(extract_dir, rec) if any(s in STEPS_EXTRACT or s in STEPS_NO_DB for s in wanted) else None
    for step in wanted:
        refuse_in_quiet_window()
        started = time.perf_counter()
        log.info("== %s", step)
        if step == "gamma_source":
            step_gamma_source(conn, args.out, rec)
        elif step == "coverage":
            step_coverage(conn, args.out, rec)
        elif step == "oi_vintage":
            step_oi_vintage(conn, args.out, rec)
        elif step == "gamma_bs":
            step_gamma_bs(conn, args.out, rec)
        elif step == "intraday":
            step_intraday(conn, args.out, rec)
        elif step == "saturday":
            step_saturday(conn, args.out, rec)
        elif step == "series_vs_db":
            step_series_vs_db(conn, args.out, rec)
        elif step == "summary":
            step_summary(conn, ex, args.force)
        elif step == "archive":
            step_archive(conn, ex, args.force)
        elif step == "chains":
            years = [int(y) for y in args.years.split(",")] if args.years else YEARS
            step_chains(conn, ex, [s for s in args.symbols.split(",")], years, args.force)
        elif step == "verify":
            step_verify(conn, ex, args.out, rec)
        elif step == "spotfill":
            step_spotfill(conn, ex, args.force)
        elif step == "intraday_extract":
            step_intraday_extract(conn, ex, args.force)
        elif step == "sufficiency":
            step_sufficiency(ex, args.out, rec, args.symbols.split(","))
        elif step == "saturday_windows":
            step_saturday_windows(ex, args.out, rec)
        rec.save(conn)
        log.info("== %s done in %.0f s", step, time.perf_counter() - started)
    if ex is not None and any(s in STEPS_EXTRACT for s in wanted):
        manifest = ex.manifest()
        log.info("MANIFEST.csv: %d files, %d rows, %.2f GB", len(manifest), manifest["rows"].sum(), manifest["bytes"].sum() / 1e9)
        record_extract(rec, ex, manifest, args.out)
        rec.save(conn)
    if conn is not None:
        conn.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
