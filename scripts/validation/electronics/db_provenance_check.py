#!/usr/bin/env python3
"""Checks of the pure functions of 09_db_provenance.py (no database needed).

    PYTHONNOUSERSITE=1 PYTHONPATH=$(pwd) python scripts/validation/electronics/db_provenance_check.py

Covers: Black-Scholes gamma against a known value, the day-pair sampler, the Saturday-expiry rule, the per-contract GEX
formula, and the recomputation of the daily series (new_full, new_ex0dte, call_only) on a constructed chain.
Exit status 0 when every check passes.
"""
from __future__ import annotations

import importlib.util
import math
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location("db_provenance_09", HERE / "09_db_provenance.py")
prov = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prov)

FAILED = []


def check(name: str, ok: bool, detail: str = "") -> None:
    print(f"{'ok  ' if ok else 'FAIL'} {name}{(' ' + detail) if detail and not ok else ''}")
    if not ok:
        FAILED.append(name)


def test_bs_gamma() -> None:
    # S = K = 100, sigma = 0.2, T = 1, r = 0: d1 = 0.1, gamma = phi(0.1) / (100 * 0.2) = 0.39695254747701 / 20
    g = float(prov.bs_gamma(100.0, 100.0, 1.0, 0.2, 0.0))
    expected = math.exp(-0.005) / math.sqrt(2 * math.pi) / 20.0
    check("bs_gamma known value (S=K=100, sigma=0.2, T=1, r=0)", abs(g - expected) < 1e-15 and abs(g - 0.019847627373850) < 1e-12, repr(g))
    r5 = float(prov.bs_gamma(100.0, 100.0, 1.0, 0.2, 0.05))  # d1 = 0.35: phi(0.35)/20
    check("bs_gamma with r = 5 percent", abs(r5 - math.exp(-0.5 * 0.35 ** 2) / math.sqrt(2 * math.pi) / 20.0) < 1e-15)
    arr = prov.bs_gamma(np.array([100.0, 110.0]), np.array([100.0, 100.0]), np.array([1.0, 1.0]), np.array([0.2, 0.2]), 0.0)
    check("bs_gamma vectorised and symmetric about the money", arr.shape == (2,) and arr[0] > arr[1] > 0)


def test_sample_pairs() -> None:
    pairs = prov.sample_pairs()
    years = sorted({t.year for _, t in pairs})
    check("sampler covers 2008 to 2026", years[0] == 2008 and years[-1] == 2026)
    per_year = {y: sum(1 for _, t in pairs if t.year == y) for y in years}
    check("four pairs per year, three in 2026 (to 2026-10-09)", all(per_year[y] == 4 for y in years if y < 2026) and per_year[2026] == 3, str(per_year))
    check("a pair is two consecutive NYSE trading days after the 10th",
          all(a.day > 10 and prov.common.nyse_trading_days(a, b) == [a, b] for a, b in pairs))
    check("March 2008 pair is 2008-03-11 and 2008-03-12 (Tuesday, Wednesday)", pairs[0] == (date(2008, 3, 11), date(2008, 3, 12)), str(pairs[0]))
    # 2009-12-11 is a Friday: the pair crosses the weekend
    friday = [p for p in pairs if p[0] == date(2009, 12, 11)]
    check("Friday T-1 pairs with the next Monday", friday == [(date(2009, 12, 11), date(2009, 12, 14))], str(friday))
    check("the sample is deterministic", prov.sample_pairs() == pairs)


def test_saturday_rule() -> None:
    check("Friday 2012-06-15 with expiration 2012-06-16 is a Saturday expiry", prov.is_saturday_expiry(date(2012, 6, 15), date(2012, 6, 16)))
    check("Friday with Friday expiration is not", not prov.is_saturday_expiry(date(2012, 6, 15), date(2012, 6, 15)))
    check("Thursday with Friday expiration is not (day after, but not a Friday trading date)", not prov.is_saturday_expiry(date(2012, 6, 14), date(2012, 6, 15)))
    check("Friday with expiration eight days out is not", not prov.is_saturday_expiry(date(2012, 6, 15), date(2012, 6, 23)))


def constructed_chain() -> pd.DataFrame:
    d1, d2 = date(2024, 3, 12), date(2024, 3, 13)
    rows = [  # trading_date, expiration, option_type, gamma, open_interest, underlying_price
        (d1, d1, "call", 0.05, 10, 100.0),   # same-day call
        (d1, d1, "put", 0.05, 20, 100.0),    # same-day put
        (d1, date(2024, 3, 15), "call", 0.02, 100, 100.0),
        (d1, date(2024, 3, 15), "put", 0.03, 50, 100.0),
        (d1, date(2024, 3, 15), "call", None, 70, 100.0),   # no gamma: out
        (d1, date(2024, 3, 15), "put", 0.03, 0, 100.0),     # no open interest: out
        (d2, date(2024, 3, 15), "call", 0.04, 10, np.nan),  # spot only from the fill log
        (d2, date(2024, 3, 15), "put", 0.01, 10, np.nan),
        (d2, d2, "call", 0.10, 5, np.nan),
    ]
    return pd.DataFrame(rows, columns=["trading_date", "expiration", "option_type", "gamma", "open_interest", "underlying_price"])


def test_daily_from_chain() -> None:
    chain = constructed_chain()
    fill = pd.DataFrame({"trading_date": [date(2024, 3, 13), date(2024, 3, 12)], "spot_used": [200.0, 999.0], "in_summary": [True, False]})
    out = prov.daily_from_chain(chain, fill)
    d1, d2 = date(2024, 3, 12), date(2024, 3, 13)
    k = 100.0 * 100.0 * 100.0 * 0.01  # 100 * S^2 * 0.01 at S = 100
    call0, put0 = 0.05 * 10 * k, -0.05 * 20 * k
    call1, put1 = 0.02 * 100 * k, -0.03 * 50 * k
    check("new_full net = all expiries incl. same-day", abs(out.at[d1, "full_net"] - (call0 + put0 + call1 + put1)) < 1e-6)
    check("new_full call and put legs (puts negative)", abs(out.at[d1, "full_call"] - (call0 + call1)) < 1e-6 and abs(out.at[d1, "full_put"] - (put0 + put1)) < 1e-6)
    check("new_ex0dte drops same-day expiries", abs(out.at[d1, "ex_net"] - (call1 + put1)) < 1e-6 and out.at[d1, "ex_n"] == 2)
    check("0dte leg and count", abs(out.at[d1, "gex_0dte"] - (call0 + put0)) < 1e-6 and out.at[d1, "n_0dte"] == 2)
    check("call_only keeps the call rows of every expiry", abs(out.at[d1, "co_net"] - (call0 + call1)) < 1e-6 and out.at[d1, "co_n"] == 2 and out.at[d1, "co_n0"] == 1)
    k2 = 100.0 * 200.0 * 200.0 * 0.01
    check("spot from the fill log where the chain has none (in_summary only)", out.at[d2, "spot"] == 200.0 and abs(out.at[d2, "ex_call"] - 0.04 * 10 * k2) < 1e-6)
    check("a fill-log row that is not in_summary is not used", out.at[d1, "spot"] == 100.0)
    nofill = prov.daily_from_chain(chain, None)
    check("without the fill log the spot-less day has no value", d2 not in nofill.index)
    check("rows without gamma or without open interest are excluded", out.at[d1, "ex_n"] == 2)


def test_rel_diff() -> None:
    r = prov.rel_diff(np.array([1.0, 2.0, 0.0]), np.array([1.0, 2.0000006, 0.0]), np.array([1.0, 2.0, 0.0]))
    check("rel_diff zero where equal, 3e-7 where 6e-7 over 2", r[0] == 0.0 and abs(r[1] - 3e-7) < 1e-12 and r[2] == 0.0)


def main() -> int:
    for fn in (test_bs_gamma, test_sample_pairs, test_saturday_rule, test_daily_from_chain, test_rel_diff):
        fn()
    print(f"{len(FAILED)} failed" if FAILED else "all checks passed")
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
