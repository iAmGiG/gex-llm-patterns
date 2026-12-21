# Text cut from Paper A's Methods (issue #318, part A3)

Kept under rule 8. Source: `latex/03_Methods.tex` as of `origin/main` at `d3c602d` (2026-12-07). The section now names the series
and the conditions in words (Table 1 and Table 2 give the plain names) and leaves out the software detail below, which is re-run
documentation; the pipeline runbook (`scripts/validation/electronics/README.md`) holds it as well. No number of a result left the section.

## Plain names used in place of the identifiers

| Identifier (series) | Name in the article | Identifier (condition) | Name in the article |
|---|---|---|---|
| `jan2026_phase4a` | published inputs | `r1_o4mini` | o4-mini, published (the published answers) |
| `call_only` | call-only series | `r1_p3_o4mini`, `r1_p4_o4mini` | o4-mini, 2024 / 2020 (the baseline answers) |
| `old_bs` | Black–Scholes-gamma series (the earlier daily table) | `bridge_jan` | bridge |
| `new_full` | complete series | `full_spy`, `full_qqq`, `full_iwm` | complete (per symbol) |
| `new_ex0dte` | series without same-day expiries | `ex0dte_spy`, `ex0dte_qqq`, `ex0dte_iwm` | without same-day (per symbol) |
| `intraday_late` | late-session series | `intraday_spy` | intraday |
| `new_full_scaled` | scaled complete series | `full_qqq_scaled`, `full_iwm_scaled` | scaled |
| `p3_2024`, `p3_2024_dated` | 2024 baseline (relative labels / dated) | `p34_obf_2024`, `p34_dated_2024` | 2024 relative labels / 2024 dated |
| `p4_2020`, `p4_2020_dated` | 2020 baseline (relative labels / dated) | `p34_obf_2020`, `p34_dated_2020` | 2020 relative labels / 2020 dated |
| | | `bridge_old` | Black–Scholes |
| | | `pilot_bridge_jan` | pilot |

"Arm" is now "condition"; "Phase 4A" is "the published run"; "Phase 3" and "Phase 4" are "the 2024 baseline run" and "the 2020 baseline run".

## Software detail that left the section

- Storage: the four stored tables `gex_llm_regime_series`, `_windows`, `_runs`, `_detections` and the summary view; the parquet files under
  `data/backups/gex_llm/tables/`; the copy loaded into the `backups` schema of the authors' PostgreSQL database (first loaded on 2026-10-30);
  the per-run folders `data/backups/gex_llm/<run_id>/` with run identifiers `<arm>_<model>_<mode>_<UTC timestamp>`; the three backfilled runs
  `r1_o4mini_phase4a_20260104`, `r1_p3_o4mini_20251120`, `r1_p4_o4mini_20251120`; the suffixes `#rep1` (test-retest) and `#rep2` (later-date repeat);
  `report.yaml` with the hashes of all result files and the fingerprint of the stored tables (beginning 124ef02a140c); what git keeps and ignores.
- Model protocol: endpoint `/v1/chat/completions`, 24-hour completion window, chunks of at most 1,500 requests; `reasoning_effort = medium`;
  prompt version `v2.0_postgresql`; the nine schema field names `regime_detected`, `regime_type`, `positive_days`, `negative_days`,
  `avg_magnitude_billions`, `sign_flips`, `persistence_pct`, `confidence`, `reasoning`; `finish_reason = length`; the label fields
  `regime_detected` (model) and `clf_should_detect` (rule); `detection_metadata.supersedes` for the 1,049 replaced answers.
- Series sources: `gex.options_chains_partitioned`, `gex.options_daily_summary`, `backups.options_daily_summary_pre_rebuild_20261004`,
  `gex.intraday_gex_summary` with snapshot type `final_rush`, the filter `expiration > trading_date`, the source tag `alpha_vantage`,
  `nyse_missing_days`, `total_weighted_oi`, "rule J" for the calendars of the recovered inputs.
- Lineage: "recorded in issue 24 of the database repository"; "the database team adds daily rows"; "the value of the project checklist" (the kappa gate of about 0.6).
- Navigation sentences cut (rule 6): "Figure 1 gives an overview. The daily series are defined in Section 3.2 ..." (kept: "Figure 1 gives an overview.");
  "Each p-value in Section 4 names the method it uses."
- Citations of the AIAI and JRFM papers in Methods (criteria, baselines, p-values): the papers are cited once, in the Introduction, and named in words here (rule 4).

## The section before the edit

```latex
\section{Methods}
\label{sec:methods}

% src: report.yaml inputs.series.rows (39{,}027), inputs.windows.rows (38{,}592); data/backups/gex_llm/condensed/detections.csv.gz (rows whose model is gpt-6-luna or o4-mini: 34{,}784 + 1{,}922 = 36{,}706, as of 2026-11-10; the 1{,}922 = 1{,}476 + 223 + 223 are the o4-mini backfills, cost_ledger.yaml totals.backfill.n_requests; the 500 answers of the two later-date repeats of 2026-11-24 (llm_parse_stats.csv arm=full_spy#rep2 n_rows 300, arm=bridge_jan#rep2 n_rows 200) make 35{,}284 and 37{,}206, and are counted apart); arms: the 15 gpt-6-luna and 3 backfill arms of Table tab:arms (the pilot is a 19th run label)
The study cuts six daily GEX series and the derived inputs of the rerun arms (39{,}027 stored daily rows) into 38{,}592 windows of 30 trading days. Each window is labelled by the deterministic rule and, for each of 18 arms (15 gpt-6-luna arms and three o4-mini backfills; the 40-window pilot is listed beside them in Table~\ref{tab:arms}), by a language model; the 36{,}706 stored answers of these arms (1{,}922 of them backfilled from earlier o4-mini runs; the 500 answers of the two later-date repeats of Section~\ref{sec:results:bridge} are counted apart) and all other results are kept in parquet files (and loaded into the tables \path{backups.gex_llm_regime_*}). The deposit of Appendix~\ref{app:data} also holds the answers of open-weights models that a companion paper reports \cite{regan2026openweights}; none of them enters this article.
Figure~\ref{fig:design} gives an overview. The daily series are defined in Section~\ref{sec:methods:series} and their lineage in Section~\ref{sec:methods:lineage}; windows and the rule follow in Section~\ref{sec:methods:windows}, the model protocol in Section~\ref{sec:methods:model} and the experimental arms in Section~\ref{sec:methods:arms}.

\begin{figure}[!htbp]
\centering
\resultfigure{\figDesign}
\caption{Study design. Six daily GEX series, one of them the call-only diagnostic, and the derived inputs of the rerun arms (Table~\ref{tab:series}) are cut into 30-trading-day windows, labelled by the deterministic classifier and, for each arm of Table~\ref{tab:arms}, by gpt-6-luna through the Batch API (the three o4-mini backfills are stored answers of earlier runs). Boxes give the stored counts as of 2026-11-25 for the hosted and backfilled arms, and every input, label and response is stored (Section~\ref{sec:methods:storage}). The 3{,}532 pilot and repeat requests and the cost of USD 10.16 include the two later-date repeats of Section~\ref{sec:results:bridge} (500 requests, USD 0.14); the other runs sent 35{,}833 requests for USD 10.02. \textbf{Read this figure as:} daily rows become 38{,}592 windows, every window carries a label from the rule, and each stored answer of these arms is compared with the label of its own window.}
% src: fig01_study_design.json extra.windows, extra.arms, extra.as_of (drawn with --exclude-local); report.yaml inputs
\label{fig:design}
\end{figure}

\subsection{Regime Criteria}
\label{sec:methods:criteria}

A 30-trading-day window is a persistent regime when three criteria hold \cite{regan2026regimes,regan2026jrfm}: (i)~persistence, at least 21 of the 30 days (70\%) share the sign of net GEX; (ii)~magnitude, the mean absolute net GEX is at least \$5~billion; and (iii)~stability, the sign changes at most five times. The deterministic classifier (the rule) labels every other window as low conviction (a persistent sign as in (i) and a mean magnitude of at least \$3~billion, but failing (ii) or (iii)) or transitional. The detection label used throughout is the binary persistent or not-persistent verdict (\ident{regime_detected} for the model, \ident{clf_should_detect} for the rule). The thresholds are those of the earlier studies and are not re-tuned.
% src: src/validation/regime_classifier.py (positive days are values > 0; classification order); report.yaml diagnostics.thresholds
Zero GEX counts as non-positive. A window with a persistent sign and a mean magnitude of at least \$5~billion but more than five sign changes fails the stability criterion and is labelled low conviction, because its mean still exceeds \$3~billion. The prompt shows values rounded to 0.01B, whereas the rule replays the unrounded USD values stored with each window. On 4 of the 38{,}592 windows the rounded values would give another four-way label, and on two of them (scaled QQQ, window ends 2021-03-05 and 2021-03-08) another verdict. The thresholds are fixed in dollars before the runs, for every symbol. This choice has a consequence for QQQ and IWM, whose gamma is smaller than that of SPY, and Section~S3 of the Supplementary Materials reports the resulting floor effect. The label that these criteria define is a GEX label: it is not a measured dealer position and not a demonstrated price regime.

\subsection{Daily GEX Series}
\label{sec:methods:series}

For each symbol and trading day $t$ the net dealer gamma exposure is
\begin{equation}
\mathrm{GEX}_t=\sum_{i\in\mathcal{C}_t} s_i\,\Gamma_i\,\mathrm{OI}_i\cdot 100\cdot S_t^{2}\cdot 0.01,
\qquad s_i=\begin{cases}+1 & \text{call,}\\ -1 & \text{put,}\end{cases}
\label{eq:gex}
\end{equation}
where $\mathcal{C}_t$ is the set of contracts listed on day $t$ with a defined gamma $\Gamma_i$, positive open interest $\mathrm{OI}_i$ and a positive underlying price $S_t$. The series of Table~\ref{tab:series} differ in how $\Gamma_i$ is obtained, in which expiries and legs enter $\mathcal{C}_t$, and in where the values come from.

\begin{table}[!htbp]
\centering
\caption{Daily GEX series. The first block holds the series of the published result and its diagnostics, the second the complete series, the third the intraday check, the fourth the derived inputs of the rerun arms (Section~\ref{sec:methods:arms}).}
\label{tab:series}
\footnotesize
\begin{tabularx}{\textwidth}{@{}l>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}p{3.1cm}>{\raggedright\arraybackslash}p{2.6cm}@{}}
\toprule
Series key & Source and gamma convention & Symbols and span & Role \\
\midrule
\ident{jan2026_phase4a} & Phase 4A batch file of 2026-01-04: the exact inputs sent to o4-mini, at 0.01B precision & SPY, 2020-01-02 to 2025-12-31 & Bridge to the published result \\
\ident{call_only} & Raw \path{gex.options_chains_partitioned}: call leg of every contract, same-day expiries included, put leg dropped & SPY, 2020 to 2026-10-09 & Reproduces the put-less inputs; no model arm \\
\ident{old_bs} & Archive \path{backups.options_daily_summary_pre_rebuild_20261004}: Black--Scholes gamma on integer day counts, same-day expiries zeroed; put-less from about October 2023 (the archive, not the published inputs) & SPY, 2008-01-02 to 2026-10-02, with holes & Diagnostic bridge to the pre-rebuild table \\
\midrule
\ident{new_full} & \path{gex.options_daily_summary} after the 2026-10-08 rebuild and the additions of 2026-11-03 (Section~\ref{sec:methods:lineage}): stored per-contract gamma, same-day expiries included, both legs & SPY, QQQ, IWM; 2008 (QQQ 2011) to 2026-10-09 & Primary complete series \\
\ident{new_ex0dte} & Raw \path{gex.options_chains_partitioned}, contracts with \ident{expiration > trading_date}; otherwise as \ident{new_full} & As \ident{new_full} & Same-day-expiry ablation \\
\midrule
\ident{intraday_late} & \path{gex.intraday_gex_summary}, snapshot type \ident{final_rush} (19:55:59 UTC), stored gamma & SPY, 2026-07-27 to 2026-10-09 & Intraday check \\
\midrule
\ident{new_full_scaled} & \ident{new_full} of QQQ and IWM times one fixed factor per symbol (Section~\ref{sec:methods:arms}) & QQQ, IWM; 2020 to 2026-10-09 & Scaled cross-asset arms of the Supplementary Materials (protocol change) \\
\ident{p3_2024} & Phase 3 batch file of 2025-11-20: 252 daily values, gross call-plus-put magnitude without same-day expiries and with a negative sign imposed (negative on 242 days; the ten positive values are placeholder rows of the source database) & SPY, 2024-01-02 to 2024-12-31 & 2024 baseline, Day-T labels \\
\ident{p3_2024_dated} & The same values with the ISO dates that were sent in November 2025 & As \ident{p3_2024} & 2024 baseline, dated labels \\
\ident{p4_2020} & Phase 4 batch file of 2025-11-20: 252 daily values, magnitude only (positive on every day) & SPY, 2020-01-02 to 2020-12-31 & 2020 baseline, Day-T labels \\
\ident{p4_2020_dated} & The same values with the ISO dates that were sent in November 2025 & As \ident{p4_2020} & 2020 baseline, dated labels \\
\bottomrule
\end{tabularx}
\end{table}

% src: series parquet files (series_metadata of new_full_scaled_QQQ/IWM: factor, factor_recomputed, n_days); report.yaml diagnostics.scaling; planning/02_decisions_log.md D-13 (market_close slot)
Each series answers one question. \ident{jan2026_phase4a} holds the numbers that o4-mini saw in January 2026, so it is the only input that can link the new runs to the published rates. \ident{call_only} is rebuilt from the raw chain with the call leg alone and tests whether the put-less inputs alone explain the published rates. \ident{old_bs} is the pre-rebuild daily table and shows how far a Black--Scholes \cite{black1973pricing} gamma on integer day counts moves the rates. \ident{new_full} is the complete series and the primary object of the study. \ident{new_ex0dte} removes same-day expiries and so isolates their contribution. Until 2015 the monthly expiries carry a Saturday date and stay in it on their last Friday, which changes no verdict of the rule (Section~S1 of the Supplementary Materials). \ident{intraday_late} supplies a late-session value for the last day of a window. The fourth block serves the cross-asset check of the Supplementary Materials and the baseline replays. \ident{new_full_scaled} rescales QQQ and IWM by one factor per symbol (Section~\ref{sec:methods:arms}), so that the fixed dollar thresholds are comparable across the three ETFs. The Phase 3 file carries a negative sign on 242 of its 252 days (the ten positive values are placeholder rows), the Phase 4 file is positive on all 252 days, and the dated twins differ from their obfuscated counterparts in the day labels only.

% src: provenance/gamma_source.csv (dimension=all, n_rows summed over SPY, QQQ, IWM and 2008 to 2026-10-09: 59{,}280{,}272; dimension=greeks_source, value=<NULL>, the same total; dimension=data_source, values other than alpha_vantage only in year 2026); provenance/provenance.yaml quoted column comment of options_chains_partitioned.greeks_source (NULL = legacy vendor rows); the vendor's model is undocumented (authors' statement, no vendor document in the files)
In the series built from stored per-contract gamma (\ident{new_full}, \ident{new_ex0dte}, \ident{call_only} and \ident{new_full_scaled}), $\Gamma_i$ is the gamma that the vendor, Alpha Vantage, delivers for each contract, used as stored; the vendor does not document its model, interest rate, dividend treatment or implied-volatility convention. The database marks all 59{,}280{,}272 rows of SPY, QQQ and IWM to 2026-10-09 as vendor values, and a source tag other than \ident{alpha_vantage} occurs only in 2026 (Section~S1 of the Supplementary Materials).
% src: provenance/oi_vintage.csv (75 SPY day pairs, 2008 to 2026; the shares of contracts whose open interest changed are in Supplement S1 and checked in check_numbers.py); provenance.yaml quoted doc:oi_vintage (the database documentation states the T-1 vintage for 2026)
A chain dated $t$ carries the open interest of the close of $t-1$ together with the gamma and spot of $t$, so $\mathrm{GEX}_t$ combines the two; the database documentation states this for 2026 only, and a test on SPY from 2008 to 2026 supports it (Section~S1). The rule and the models see the same values, so this describes the measure and changes no label. Days present and contracts per day, by symbol and year, are in Section~S1.


\subsection{Provenance of the Published Inputs}
\label{sec:methods:lineage}

The published inputs cannot be regenerated from today's database. The raw options table was reloaded on 2026-02-03, one month after the Phase 4A run, and a defect of the earlier load (option type defaulting to call) had removed the put rows of the raw table from 2023-09-29 to 2025-12-31. The published inputs also hold 39 earlier days, scattered from 2021-09-17 to 2023-09-27, whose values equal the call leg only (Section~\ref{sec:results:inputs}, Table~\ref{tab:gaps}). % src: results/report.yaml sections.published_input_gaps.summary (n_affected_days 39, first_affected_day 2021-09-17, last_affected_day 2023-09-27)
The exact inputs were therefore recovered from the surviving Phase 4A batch file (Section~\ref{sec:results:inputs}); the inputs of the Phase 3 and 4 baseline runs of November 2025 survive in the same way. Nine dated events fix the lineage:
% src: forensics/2026-10-28_memo_published_inputs.md; planning/00_design.md lines 41, 45; planning/02_decisions_log.md (luna created 2026-09-14)
\begin{itemize}
\item 2025-11-20: the Phase 3 (2024) and Phase 4 (2020) baseline batches are run on o4-mini with calendar dates as day labels, 223 windows each (Section~\ref{sec:methods:arms}).
\item 2026-01-04: Phase 4A batch run (o4-mini-2025-04-16) on 1{,}476 SPY windows with ends from 2020-02-13 to 2025-12-31.
\item 2026-01-15: the pre-rebuild daily table is computed from the same raw table with Black--Scholes gamma and same-day expiries zeroed.
\item 2026-02-03: the raw options table is reloaded, with the put rows restored.
\item 2026-09-14: the model object gpt-6-luna is created.
\item 2026-10-04: the pre-rebuild daily table is archived and treated as read-only.
\item 2026-10-08: the daily summary is rebuilt from stored per-contract gamma, same-day expiries included.
\item 2026-10-12: equity options move from Alpha Vantage to Cboe delayed quotes, so every window ends on or before 2026-10-09.
% src: database team note of 2026-11-03 (chain rows of 2026-05-06 carry data_source = 'av_t1_from_slot' in gex.options_chains_partitioned, the morning slot of 2026-05-07 holding the previous session's chain per database issues #64 and #194; the four days without a chain are listed in #194; gex.spot_fill_log lists the days; the counts SPY 19, QQQ 10, IWM 12 are the team's statement, not a result file); series parquet new_full_{SPY,QQQ,IWM} series_metadata spot_fill.days (19, 10, 12 days) and row 2026-05-06. The parity rule, its largest deviation and the relative tolerance of the raw-chain series that an earlier draft quoted had no stored source and are removed.
\item 2026-11-03: the database team adds daily rows to \path{gex.options_daily_summary} for SPY, QQQ and IWM that had been missing: 2026-05-06, recovered from the next morning's slot, and 41 symbol-days of 2008 to 2018 whose stored chain lacked the spot price, for which the summary uses the close of the day (the detail is in Section~S2 of the Supplementary Materials). Four days stay missing because no chain exists for them: 2018-11-06, 2019-09-03 and 2020-06-23 for all three symbols, and 2024-09-30 for QQQ.
\end{itemize}
% src: parquet series jan2026_phase4a, new_full, call_only (SPY), tolerance 0.006B as in 05_report.py EXACT_MATCH_TOL_USD, the 0.01B rounding of the prompt (the 565 days agree within 0.005B); forensics/2026-10-28_memo_published_inputs.md V1-V5; series_comparison.csv pair=jan2026_phase4a_vs_new_full symbol=SPY (per-year shares in Table tab:lineage / Section 4.1)
Two observations carry the evidence on the put-row loss; the others, including the share of days on which the January value equals the complete series in each year, are in Table~\ref{tab:lineage} and Section~\ref{sec:results:inputs}. First, on each of the 565 trading days from 2023-09-29 to 2025-12-31 the January value equals the call-only GEX of today's raw table, same-day expiries included, to within \$0.005~billion, and it equals the complete net GEX on none of them. Second, the January calendar lacks 2023-07-12 and 2024-03-11, two trading days that the reloaded table holds; the 58 January windows that span them are flagged by the master calendar, and 87 are flagged by the NYSE calendar, which adds the 29 windows that span 2020-06-23, a day that no series holds (Section~\ref{sec:methods:windows}). We did not observe the load itself: the cause (option type defaulting to call, so that the put rows were dropped) rests on a reading of the loader code and on this numerical identity, and is recorded in issue 24 of the database repository. For the 39 earlier days the same mechanism would explain the values, but we have not established why only these days were affected.

The pre-rebuild table is therefore not a clean old convention. The effect of Black--Scholes against stored gamma is identifiable only before about October 2023, when the archive becomes put-less, and the effect of same-day expiries is the difference between \ident{new_full} and \ident{new_ex0dte}.

\subsection{Windows and Deterministic Classifier}
\label{sec:methods:windows}

A window consists of 30 consecutive rows of a series (days $T{-}29$ to $T{+}0$), with one window per end date (stride one) and end dates up to 2026-10-09. Three detectors flag a window whose span covers a calendar gap of more than four days, a trading day of the symbol's master calendar that the series lacks, or a NYSE trading day that the series lacks (\ident{nyse_missing_days}). A flag marks a window but does not drop it, and flagged windows are kept in every rate. The detectors, and Table~S12 of the Supplementary Materials, which gives the 38{,}592 windows by series and flag, are described in Section~S8.
% src: condensed/windows.csv.gz series_key=new_full (window_end of the windows with nyse_missing_days > 0: 2018-11, 2018-12, 2019-09, 2019-10, 2020-06 to 2020-08 for SPY, plus 2024-10 and 2024-11 for QQQ); series parquet new_full_SPY (calendar gaps above four days: 2012-10-26 to 2012-10-31, 2019-08-30 to 2019-09-04)
Values are relabelled ``Day T-29'' to ``Day T+0'' with no dates or tickers, exactly as in Phase 4A, except in the two dated arms of Section~\ref{sec:methods:arms}, which carry the ISO dates of the November 2025 prompts. The rule of Section~\ref{sec:methods:criteria} labels every window independently of any model call, and its verdict is the reference label for each arm. The windows that end in 2026, up to 2026-10-09, form the post-publication period (Section~\ref{sec:results:post}): the published sample ends on 2025-12-31, so the 29 earliest of these windows still contain days of it, and those with ends from 2026-02-13 lie entirely after it.
% src: condensed/windows.csv.gz series_key=new_full symbol=SPY window_end >= 2026-01-01 (194 windows, 29 end before 2026-02-13)
The January inputs and the four Phase 3 and 4 inputs keep their own calendars (rule J), and a build stops unless it reproduces the surviving batch file byte for byte. Of the 1{,}476 January windows, 58 span one of the two dates that the January calendar lacks (the master-calendar flag) and 87 span a NYSE trading day that the series lacks (these 58 and the 29 windows that span 2020-06-23); all 87 are flagged and kept (Table~S12). Windows overlap in 29 of 30 days, which the statistics of Section~\ref{sec:methods:statistics} take into account.

\subsection{Model Protocol}
\label{sec:methods:model}

The main model is OpenAI's \ident{gpt-6-luna}, called through the Batch API (\path{/v1/chat/completions}, 24-hour completion window) in chunks of at most 1{,}500 requests. The model replaces the retired o4-mini; its API alias carries no dated snapshot, so the creation timestamp of the model object (2026-09-14) and the response identifier of every answer are stored. Requests use \ident{reasoning_effort} = \ident{medium}, the effort at which o4-mini ran in the published run, and the prompt text is unchanged from the Phase 4A run (prompt version \ident{v2.0_postgresql}); only the two dated arms of Section~\ref{sec:methods:arms} differ in the data lines, whose day labels are ISO dates. The wording of the prompt uses ``$>$70\%'' and ``$>$\$5B'', whereas the rule uses ``at least 21 of 30 days'' and ``$\geq$ \$5 billion''; the prompt is unchanged from the published run. The answer has nine fields (\ident{regime_detected}, \ident{regime_type}, \ident{positive_days}, \ident{negative_days}, \ident{avg_magnitude_billions}, \ident{sign_flips}, \ident{persistence_pct}, \ident{confidence} and \ident{reasoning}); the prompt, the schema and the request body are in Section~S6 of the Supplementary Materials, and the deposit (Appendix~\ref{app:data}) holds the input and the answer of every window. The one protocol change that bears on the answer is that these fields are enforced with a strict JSON schema, whereas the earlier runs requested JSON in the prompt text only; the change is disclosed here and does not alter the question asked. The published requests supplied neither a temperature nor a token limit (the AIAI Methods text states 1.0 and 16{,}384 tokens); the requests to gpt-6-luna supply no temperature either. They do cap completion at 4{,}000 tokens, reasoning tokens included, as a safety limit that no answer reached. An answer is read as JSON; a second attempt tolerates raw control characters inside strings (one Phase 4A answer needed it), a last fallback extracts the JSON object from free text, and the parse status of every answer is stored.

% src: cost_ledger.csv arm=pilot_bridge_jan (prompt_tokens_per_response, completion_tokens_per_response, est_cost_usd); llm_parse_stats.csv arm=pilot_bridge_jan; planning/02_decisions_log.md D-22 (balance 20/20, 40 of 40 verdicts equal to the rule and to o4-mini)
% src: cost_ledger.csv counts_toward_budget=True, run_id without a 20261124 timestamp (43 jobs, sum n_requests 35{,}833, sum est_cost_usd 10.020749; 1{,}121 = the eight runs of 2026-11-03); run_id 20261124T045255Z (full_spy, 300 requests, est_cost_usd 0.086477, status ingested) and 20261124T045259Z (bridge_jan, 200 requests, est_cost_usd 0.055499, status ingested; cost_ledger.yaml totals.counted.n_requests 36{,}333, status=ingested sum 36{,}333); cost_ledger.yaml budget.spent_usd 10.162725; llm_parse_stats.csv (sum of n_rows and n_parsed over the gpt-6-luna arms, 34{,}784; n_fallback, n_finish_length, max_completion_tokens_used, row-weighted mean_prompt_tokens and mean_completion_tokens); cost_ledger.yaml pricing_usd_per_mtok.gpt-6-luna.batch
A pilot of 40 windows, balanced on the label of the rule (20 detected, 20 not) and run synchronously at standard prices, measured length and cost before the Batch runs: all 40 answers parsed on the first strategy and all 40 verdicts equal the rule and the published o4-mini answer (the token counts are in Section~S2 of the Supplementary Materials). Over the gpt-6-luna runs behind the results, the pilot included, the study sent 35{,}833 requests, 1{,}121 of them for windows re-requested after the rebuild of 2026-11-03 (Section~\ref{sec:methods:storage}); two later-date repeats (300 and 200 requests, 2026-11-24; Section~\ref{sec:results:bridge}) are a dated addition, so that 36{,}333 requests were sent in all, and all are answered and stored. The 34{,}784 gpt-6-luna answers of the runs behind the results that are stored parsed (100.0\%), 0 needed the fallback parsers and 0 ended with \ident{finish_reason} = \ident{length}, so the retry at 8{,}000 tokens was never used. At Batch prices of \$0.05 and \$0.25 per million input and output tokens, 1{,}000 requests cost an estimated \$0.28.

% src: bridge_agreement.yaml gate (kappa, n_pairs, threshold), bridge[0] (confusion counts, agree_pct), test_retest (ref_arm=bridge_jan)
The bridge carries a gate. Cohen's kappa between \ident{bridge_jan} and the 1{,}412 published o4-mini answers has to be at least about 0.6, the value of the project checklist. The observed kappa is 0.99 (99.6\% agreement: 646 windows detected by both models, 5 by gpt-6-luna only, 0 by o4-mini only, 761 by neither), so the gate is passed. A full repeat of \ident{bridge_jan} gives a kappa of 0.98 against the first pass (1{,}476 pairs), which sets the scale of the run-to-run noise.

\subsection{Experimental Arms}
\label{sec:methods:arms}

Table~\ref{tab:arms} lists the arms. The arm \ident{r1_o4mini} holds the published o4-mini answers, backfilled from the surviving Phase 4A output file without an API call; 64 of its 1{,}476 answers were lost to a parsing error in January 2026 and are re-parsed from the stored raw output. Every headline number uses the 1{,}412 answers of the published result; the 64 re-parsed answers are reported separately (as \ident{r1_o4mini_all}). The arms \ident{r1_p3_o4mini} and \ident{r1_p4_o4mini} are backfilled in the same way from the 223 stored answers of each November 2025 baseline run. The arm \ident{bridge_jan} sends the exact published inputs to gpt-6-luna, which separates the effect of the model from the effect of the inputs. The other arms run gpt-6-luna on the complete series of each symbol; the ex-0DTE arms of QQQ and IWM start in 2020. The intraday arm uses composite windows whose last day is the late-session snapshot.

Two further groups of arms test the earlier results more directly. The Phase 3 (2024) and Phase 4 (2020) baselines of the earlier studies \cite{regan2026regimes,regan2026jrfm}, the 81.2\% versus 12.1\% contrast, were run on o4-mini in November 2025 with ISO calendar dates as day labels instead of relative labels. The arms \ident{p34_dated_2024} and \ident{p34_dated_2020} send the same 252 values per year, with the dates that were actually sent, to gpt-6-luna; the arms \ident{p34_obf_2024} and \ident{p34_obf_2020} send the identical values with Day-T labels. Within a year the two arms differ in the labels only, which isolates the effect of visible dates, and each is compared with the stored o4-mini answers. The two baselines are not on one convention (Table~\ref{tab:series}): the 2024 series is a gross call-plus-put magnitude with a negative sign imposed and the 2020 series is a magnitude without sign. We keep them verbatim because the aim is to replay the published contrast, which therefore cannot be read as one between a negative and a positive regime.

With the thresholds fixed in dollars, QQQ and IWM have no persistent window (Section~S3 of the Supplementary Materials), so the unscaled arms only test whether the model also rejects every window. As a disclosed protocol change, the arms \ident{full_qqq_scaled} and \ident{full_iwm_scaled} therefore run on \ident{new_full_scaled}: the \ident{new_full} values of QQQ and IWM multiplied by one fixed factor per symbol, the median over 2020-01-01 to 2026-10-09 of SPY's volume-weighted open-interest notional divided by the symbol's (\ident{total_weighted_oi} $\times$ 100 $\times$ underlying price, from \path{gex.options_daily_summary}; the quantity is built from volume times open interest, not from open interest alone; Section~S1 of the Supplementary Materials). % src: report.yaml diagnostics.scaling new_full_scaled:QQQ / :IWM (factor; n_days_in_factor now 1700 and 1701)
The factors are 4.22 for QQQ (over 1{,}699 days) and 11.43 for IWM (over 1{,}700 days), the values of the build of 2026-10-29, stored with the series and kept after the additions of 2026-11-03 because the scaled arms had run on them (Section~S3 of the Supplementary Materials gives the recomputed medians).
% src: series parquet new_full_scaled_QQQ / _IWM series_metadata (factor 4.224724 and 11.430940, factor_fixed, factor_recomputed 4.224013 and 11.423084, n_days 1700 and 1701); the day counts 1,699 and 1,700 of the fixed factors: results/report.yaml diagnostics.scaling as committed in a996099 (the build of the factors)
Prompt, thresholds and rule are unchanged, so scaled and unscaled arms are labelled by the same rule and run side by side.

\begin{table}[!htbp]
\centering
\caption{Experimental arms and run matrix. Windows, requests and cost come from the run ledger (Tables~S1 and~S2 of the Supplementary Materials). Requests include the test-retest repeats of the first submission and the 1{,}121 re-requests of 2026-11-03 (Section~\ref{sec:methods:storage}), and the pilot ran synchronously at standard prices; the two later-date repeats of 2026-11-24 (500 requests, USD 0.14) are not in the table. Costs are estimates at the list prices of \$0.05 and \$0.25 per million input and output tokens on Batch (token counts times price, not a billing statement). The three o4-mini backfills are not spend of this study.}
% src: llm_parse_stats.csv (n_rows of primary runs = windows); cost_ledger.yaml by_arm (n_requests, est_cost_usd_counted)
\label{tab:arms}
\footnotesize
\setlength{\tabcolsep}{3pt}
\begin{tabular}{@{}llllrrr@{}}
\toprule
Arm & Series & Symbol & Window ends & Windows & Requests & Cost (USD) \\
\midrule
\ident{r1_o4mini} & \ident{jan2026_phase4a} & SPY & 2020--2025 & 1{,}476 & 0 (backfill) & -- \\
\ident{r1_p3_o4mini} & \ident{p3_2024_dated} & SPY & 2024 & 223 & 0 (backfill) & -- \\
\ident{r1_p4_o4mini} & \ident{p4_2020_dated} & SPY & 2020 & 223 & 0 (backfill) & -- \\
\ident{bridge_jan} & \ident{jan2026_phase4a} & SPY & 2020--2025 & 1{,}476 & 2{,}952 & 0.82 \\
\ident{full_spy} & \ident{new_full} & SPY & 2008--2026 & 4{,}691 & 5{,}253 & 1.54 \\
\ident{ex0dte_spy} & \ident{new_ex0dte} & SPY & 2008--2026 & 4{,}691 & 5{,}237 & 1.50 \\
\ident{p34_obf_2024} & \ident{p3_2024} & SPY & 2024 & 223 & 234 & 0.06 \\
\ident{p34_dated_2024} & \ident{p3_2024_dated} & SPY & 2024 & 223 & 234 & 0.06 \\
\ident{p34_obf_2020} & \ident{p4_2020} & SPY & 2020 & 223 & 234 & 0.06 \\
\ident{p34_dated_2020} & \ident{p4_2020_dated} & SPY & 2020 & 223 & 234 & 0.06 \\
\ident{full_qqq} & \ident{new_full} & QQQ & 2011--2026 & 3{,}878 & 4{,}194 & 1.20 \\
\ident{full_iwm} & \ident{new_full} & IWM & 2008--2026 & 4{,}691 & 5{,}096 & 1.31 \\
\ident{full_qqq_scaled} & \ident{new_full_scaled} & QQQ & 2020--2026 & 1{,}671 & 1{,}785 & 0.54 \\
\ident{full_iwm_scaled} & \ident{new_full_scaled} & IWM & 2020--2026 & 1{,}672 & 1{,}785 & 0.50 \\
\ident{ex0dte_qqq} & \ident{new_ex0dte} & QQQ & 2020--2026 & 1{,}700 & 1{,}814 & 0.50 \\
\ident{ex0dte_iwm} & \ident{new_ex0dte} & IWM & 2020--2026 & 1{,}701 & 1{,}817 & 0.47 \\
\ident{intraday_spy} & \ident{intraday_late} & SPY & 2026-07 to 2026-10 & 51 & 54 & 0.02 \\
\ident{bridge_old} & \ident{old_bs} & SPY & 2008--2026 & 4{,}638 & 4{,}870 & 1.36 \\
\ident{pilot_bridge_jan} & \ident{jan2026_phase4a} & SPY & 2020--2025 & 40 & 40 (sync) & 0.02 \\
\midrule
% src: cost_ledger.yaml totals.counted (n_requests 35{,}833, est_cost_usd 10.02)
Total, gpt-6-luna & & & & & 35{,}833 & 10.02 \\
\bottomrule
\end{tabular}
\end{table}

% src: llm_parse_stats.csv arm_role=repeat (n_rows, sum 1{,}516 over the duplicate samples; arm=full_spy#rep2 n_rows 300, arm=bridge_jan#rep2 n_rows 200); cost_ledger.yaml budget (hard_stop_usd, spent_usd 10.162725 of which 10.020749 for the runs behind the results and 0.141976 for the two later-date repeats), totals.backfill.est_cost_usd, runs of 2026-11-03 (est_cost_usd sum 0.320173 = 10.020749 - 9.700576); planning/02_decisions_log.md D-10, D-18, D-22 (run order, scaling decision of 2026-10-28)
Test-retest duplicates carry the suffix \texttt{\#rep1}: \ident{bridge_jan} is repeated in full (1{,}476 requests), and every other arm carries a duplicate sample of about 5\% of its windows (1{,}516 requests in all). The first pass alone feeds every rate, and the duplicates feed the agreement of repeated runs. A request that ends with \ident{finish_reason} = \ident{length} is repeated once with 8{,}000 tokens; none was needed. The requests of the runs behind the results cost an estimated \$10.02 at list price (token counts times the Batch prices above), and the two later-date repeats add \$0.14 (\$10.16 in all); the run order, the budget and the cost of the backfills are in Section~S2 of the Supplementary Materials. % src: cost_ledger.yaml budget.not_spend.historical_backfill_usd 9.967462 (rows 7.904 + 1.119 + 0.944; rounded rows 7.90 + 1.12 + 0.94 in Table tab:ledger2)
 The scaling of QQQ and IWM was decided on 2026-10-28 and is disclosed as a protocol change, not a re-tuning of the thresholds.

\subsection{Storage and Reproducibility}
\label{sec:methods:storage}

Every series value, window, verdict of the rule, run and model answer is written to four tables, \path{gex_llm_regime_series}, \path{gex_llm_regime_windows}, \path{gex_llm_regime_runs} and \path{gex_llm_regime_detections}, with a summary view of detection rates per arm and year. The parquet files under \path{data/backups/gex_llm/tables/} are the record of the study; the same tables were loaded into the \ident{backups} schema of the authors' PostgreSQL database for querying (first loaded on 2026-10-30), and the database holds a copy of the parquet files. The raw batch input and output files, the batch object and a parquet copy of the detections are kept per run under \path{data/backups/gex_llm/<run_id>/}, with run identifiers of the form \texttt{<arm>\_<model>\_<mode>\_<UTC timestamp>}. The three backfilled o4-mini runs are \path{r1_o4mini_phase4a_20260104}, \path{r1_p3_o4mini_20251120} and \path{r1_p4_o4mini_20251120}. A test-retest repeat is stored under the arm \texttt{<arm>\#rep1} and a later-date repeat under \texttt{<arm>\#rep2}. All tables and figures of this article are generated from the stored tables and from the stored Phase 3, 4 and 4A files; no figure falls back to synthetic data.
% src: provenance/series_vs_db.csv (series_key=new_full, live_source=gex.options_daily_summary: days_compared 4{,}720 SPY, 3{,}907 QQQ, 4{,}720 IWM; days_differ_any 0 on every row; the parquet series are the record: scripts/validation/electronics/README.md section 5.6 and D-38); provenance/ files listed in provenance.yaml; series_from_extract.csv
% src: scripts/validation/electronics/README.md (state of 2026-10-31, section 5.5); planning/02_decisions_log.md D-14 addendum, D-17 (revised 2026-11-09: run provenance condensed); report.yaml inputs_fingerprint
Every window stores the SHA-256 of its input, every run row the hashes of its batch input and output files, and \path{report.yaml} the hashes of all result files and a fingerprint of the stored tables (beginning 124ef02a140c). The project keeps every result in the parquet files, a loaded copy of them in the database and the raw batch files on the local disk. Nothing raw is in the repository or on its remote. The raw files and the full tables, which hold the model text, are ignored by git; the repository keeps the condensed tables (detections without text, windows without sequences, a series index, and the run provenance as one table of runs and one file of run records) and the result files of this article. Every detection rate and agreement figure of the article can be recomputed from the condensed tables; the daily values behind the magnitudes and the exposure shares are in the full tables. The parquet files make up the data deposit (Data Availability Statement), with a \path{provenance/} folder of eleven tables: the origin of the stored gamma, the open-interest vintage, the coverage by year, the comparison of the stored series with their database sources and their recomputation from the option rows. On 2026-11-30 the stored series equalled their database sources by value on every day (for \ident{new_full}, 4{,}720 days of SPY, 3{,}907 of QQQ and 4{,}720 of IWM). The per-contract option rows are vendor data, kept by the authors as a read-only extract that is not public, and the series recompute from it (Section~S1 of the Supplementary Materials). The run ledger is in Tables~S1 and~S2 of the Supplementary Materials.
% src: cost_ledger.csv (eight runs with run_id timestamp 20261103T04..., n_requests 348+332+134+184+31+30+30+32 = 1{,}121); detection_metadata.supersedes (1{,}049 replaced answers, task statement 2026-11-03); condensed/detections.csv.gz 36{,}706 rows of the gpt-6-luna and o4-mini models = 34{,}784 + 1{,}922 (report.yaml inputs.detections.rows was 36{,}706 = 36{,}634 + 1{,}121 - 1{,}049 before the local runs of the companion paper); llm_parse_stats.csv (n_rows; arm=full_spy#rep2 300 rows, so 35{,}084 gpt-6-luna and 37{,}006 stored answers in all); 72 = 1{,}121 - 1{,}049 (68 first-pass and 4 repeat-pass windows that are new: n_rows 4{,}691 - 4{,}671 etc.)
After the database additions of 2026-11-03 the series and windows were rebuilt; every pre-existing day is unchanged. Each model answer whose 30-day input changed was requested again: 1{,}121 requests in eight Batch jobs on 2026-11-03. Of these, 1{,}049 replace earlier answers, which are recorded in \ident{detection_metadata.supersedes} and no longer enter any rate, and 72 belong to windows that did not exist before. The ledger counts 35{,}833 requests and the stored tables hold 34{,}784 current gpt-6-luna answers, 36{,}706 with the 1{,}922 backfilled o4-mini answers.

\subsection{Statistics}
\label{sec:methods:statistics}

Detection rates are reported with 95\% Wilson intervals \cite{brown2001interval}, and differences between rates with Newcombe--Wilson intervals \cite{newcombe1998interval}. Windows have stride one, so neighbouring windows share 29 of their 30 days and cannot be treated as independent. The primary interval for the rate of 2024 and 2025 and for the shift between periods is a moving-block bootstrap with blocks of 60 consecutive windows (95\% percentile interval, 5{,}000 draws, seed 261); other block lengths and an episode bootstrap are in Section~S9 of the Supplementary Materials. Every p-value is accompanied by two secondary checks: (i)~a calendar-quarter block bootstrap \cite{kunsch1989jackknife}, computed by enumerating all equally likely resamples when they are few (up to ten quarters, or for two independent periods up to 200{,}000 distinct pairs of resamples) and from 2{,}000 draws (seed 261) otherwise and (ii)~the same statistic on a non-overlapping 30-day subsample, the greedy chain of windows that share no day, starting at the first window of the period. We make no adjustment for multiplicity across arms, periods, series and thresholds. Agreement between models is measured with Cohen's kappa \cite{cohen1960coefficient}, and paired detection rates across series or arms with the exact McNemar test \cite{mcnemar1947note} (on the subsample; the stride-one value is reported as anti-conservative); effect sizes between years use $\varphi$. % src: stored_analyses.yaml parameters (seed 261, n_boot 5000, primary_block 60, block_lengths 30 to 120)
% src: stats.yaml meta (bootstrap_quarter, nonoverlap_30d, period_shift); rates entry labeller=classifier series_key=new_full symbol=SPY period=2024-2025 (nonoverlap_30d: k, n, rate_pct, rate_pct_range_over_starts)
The p-values of the AIAI and JRFM papers \cite{regan2026regimes,regan2026jrfm} were computed under independence of windows. The quarter-block bootstrap resamples the calendar quarters of the window end with replacement, and a paired contrast resamples the same quarters for both series. Its two-sided p-value is $2\min\{P(d\le 0),P(d\ge 0)\}$, bounded below by the probability of one resample ($1/k^k$ for $k$ quarters enumerated exactly, the product $1/(k_0^{k_0}k_1^{k_1})$ for two independent periods, and $1/2{,}001$ for draws). With $k$ quarters there are $k^k$ equally likely resamples, so the interval of a single year (four quarters, 256 resamples) is coarse. Enumeration makes the resampling distribution exact and independent of the seed; it does not make the coverage of the interval exact, which with four to eight blocks is not known to be nominal. A p-value that equals the bound above is printed as $p\le$ bound: it says that no resample reached the observed difference, not how small the p-value is, and for two series on the same windows it adds nothing to the difference itself. The period 2024 to 2025 gives 8 quarters. The non-overlapping subsample depends on its first window, so the 30 possible first windows give 30 chains, and the range of their rates is reported beside the rate of the chain that starts at the first window. For the rule on \ident{new_full} (SPY, window ends in 2024 and 2025), the chain holds 3 of 17 windows (17.6\%), and the rate ranges from 5.9\% to 25.0\% across the starts. Between periods, $\varphi$ is signed (late minus early) and the p-value comes from Fisher's exact test. Each p-value in Section~\ref{sec:results} names the method it uses.

% src: planning/02_decisions_log.md D-05, D-10, D-12, D-13, D-18, D-19, D-22 (2026-10-28 and 2026-10-29), Q-05 and Q-06 (open), D-24, D-25 (2026-11-03, 2026-11-04), D-26, D-27 (2026-11-07), D-35 (2026-11-24); cost_ledger.csv (completed_at of the first bridge_jan job 2026-10-29T23:16:00Z; 16 Batch jobs with 15{,}106 requests submitted before it, the 40-request pilot not counted; the pilot completed at 2026-10-29T20:35:54Z); stored_analyses.yaml (module and parameters; the analyses were added on 2026-11-24)
\paragraph{Order of the analyses.} We did not register the plan. The design, model, criteria, thresholds, scaled variants, dated rerun, agreement gate and statistics were fixed in the decisions log on 2026-10-28 and 2026-10-29, before the full \ident{bridge_jan} arm was answered (its first job completed at 23:16 UTC on 2026-10-29, when 16 Batch jobs with 15{,}106 requests had been submitted). Added after results were seen: the exact enumeration of the quarter bootstrap (2026-11-04), the sign of the detected regimes and the nominal-floor threats (2026-11-07), and on 2026-11-24 the replacement of the earlier call-only days, the later-date repeats and the analyses of Supplementary Section~S9, which we read as exploratory.

% src: the authors' declaration (decision D-37); Section sec:methods:storage
\paragraph{Use of an AI assistant.} Anthropic's Claude wrote and ran the code of the pipeline and helped to draft and check the text, under the authors' direction; it is not one of the models under study, and the reported numbers come from the result files, which regenerate from the tables of the data deposit (Section~\ref{sec:methods:storage}).
```
