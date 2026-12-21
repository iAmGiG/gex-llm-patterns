# Electronics (MDPI) extension: regime detection under temporal obfuscation, re-run on the complete inputs

Extended version of *Validating LLM Structural Reasoning: Detecting Persistent Market Regimes Through Temporal
Obfuscation* (AIAI 2026, Springer IFIP AICT, pp. 127-140, doi:10.1007/978-3-032-30801-6_10), for the MDPI *Electronics* Special Issue "Timely AI Advancements and
Interdisciplinary Synergies for Intelligent Modeling". Authors: Christopher Regan and Ying Xie (Kennesaw State
University). Tracking issue: [#261](https://github.com/iAmGiG/gex-llm-patterns/issues/261), open until submission. Work reaches `main` by pull request (#263 to #265 first; the latest is #280, merged 2026-11-18).

The extension has to consist of new experiments beyond the AIAI paper and the JRFM article (MDPI, manuscript
jrfm-4256551), and it cites both. While it was being prepared, the exact inputs of the published Phase 4A run were
recovered and found to lack the put leg of dealer gamma exposure (GEX) from 2023-09-29 onward, and the inputs of the
published 2024-versus-2020 baselines turned out to carry calendar dates. The article is therefore framed as a
**re-run on the complete data (both option legs) with a rule-following test of a current model and a plain data statement**, not as an incremental
extension; it is not titled a correction, but since 2026-11-24 it says in Section 1 (the paragraph on the published results) which published results it supersedes (the authors' decision of that day: the article serves as the public notice for now). No correction has been filed with the publishers; a formal notice to the journals follows later (decisions log D-20).

## Paper A of a two-paper split

Since 2026-11-23 (co-author agreed) this folder holds **Paper A**, the invited extension. It asks whether the published
regime result holds on complete inputs (both the call and the put leg) and whether a current hosted model (gpt-6-luna)
reproduces the published answers of the retired o4-mini. The language-model arms test rule-following on criteria that the
prompt states; they cannot separate recall from reasoning, and the paper says so. The title no longer says "controlled",
and the regime label is called a GEX label, not a demonstrated price regime.

- **Kept:** Sections 4.1 inputs, 4.2 replay, 4.3 bridge, 4.4 complete series, 4.5 robustness and scope (4.5.1
  same-day-expiry ablation, 4.5.2 deep baseline, 4.5.3 post-publication period), 4.6 fidelity and 4.7 dated versus
  obfuscated labels (numbered after the split and the cut of 2026-11-24; the files are `04_01`..`04_07`); Supplement S1
  (series SQL) and S2 (the hosted run ledger); S7 to S9 hold the per-year tables, the detail figures and the stored-data analyses.
- **Moved to the supplement:** the cross-asset replication with the scaled QQQ and IWM series (S3, Table S3 and S4,
  Figure S1), the intraday check (S4, Table S5, Figure S2) and the fidelity table by arm (S5, Table S6). Two body tables
  moved too: the per-year table of gpt-6-luna on SPY is Supplement Table S9, and the QQQ and IWM columns are Table S4.
- **Left for the companion paper:** Section 4.12, Supplement S3 of the old numbering, the local run ledgers, the
  open-weights protocol of Methods 3.5 and 3.6 and the open-weights rows of the arms table. Paper A cites the companion
  paper (`regan2026openweights`, a manuscript in preparation) in the Introduction, the Discussion and the conclusions and
  says that the shared deposit holds those answers as well. Nothing is reported as new in both papers.
- **Companion paper:** `docs/papers/openweights/` (Paper B: its own README, `build.sh`, `check_numbers.py`, five figures and a supplement; 17 pages + 10 of supplement; one data deposit serves both papers).
- **Totals for this paper** (as of 2026-11-10, from the condensed tables): 18 arms (15 gpt-6-luna, 3 backfills), 36,706
  stored answers (34,784 + 1,922), 46 runs, 35,833 gpt-6-luna requests, an estimated $10.02 at list price; the 38,592
  windows and the 39,027 daily rows are unchanged. The earlier totals of 39 arms, 179 runs and 73,846 answers covered
  both papers. The two later-date repeats of the hosted model (2026-11-24, `full_spy#rep2` with 300 requests and `bridge_jan#rep2` with 200, $0.14 together) are a separate dated addition: with them 36,333 requests, $10.16 and 37,206 stored answers.
- **Number check for the added analyses:** `check_numbers.py` ties the numbers of Supplement S9, the changed inference sentences, the later-date repeat, the counts and the cost to files and columns in `results/` (`~/miniconda3/envs/AutoGex/bin/python docs/papers/electronics/check_numbers.py`; `--emit` prints the S9 table rows); it exits 1 on a mismatch and does not cover the rest of the manuscript.

## Status (2026-12-07)

| Part | State |
|---|---|
| Manuscript, [`latex/`](latex/) | Paper A of the two-paper split (decided 2026-11-23; see the next section): the article (31 pages; it was 51 before the split) and a separate supplement (27 pages, parts S1 to S8), one `.tex` file per part. `build.sh --strict` passes; `build.sh --final` fails while a `TODO(authors)` remains and lists the markers. One `% TODO(authors)` line remains in the main file (the Zenodo DOI and the access date, added at submission) and one in `submission/cover_letter.md` (the DOI). The author roles, the statement on the AI assistant, the venue of the companion paper and the cover-letter choices were decided on 2026-11-25 (decision D-37). The article states in Section 1 which AIAI and JRFM results it supersedes (decision D-35). `check_numbers.py` ties the numbers added since the split to `results/`. `docs/papers/build_all.sh --overleaf` writes one Overleaf zip per paper. Dr. Xie's review has not started. The text was revised in PRs #302, #306, #307, #308, #310 and #314 (see the row "Pre-submission check"). |
| Preprint (arXiv) | Decision D-39 (2026-12-07): both papers go to arXiv first, and the journal submission and the Zenodo deposit follow later (issue #316). `\preprinttrue` in the main file gives the preprint layout and wording, `\preprintfalse` the journal version. `docs/papers/arxiv_package.py` writes `arxiv/Regan_Xie_Electronics_arxiv.zip` (git-ignored) from the Overleaf zip: no comments, only the preprint branch, article and supplement as two top-level files, text checked page by page against the unstripped build. The text for the arXiv form is in [`submission/arxiv_metadata.md`](submission/arxiv_metadata.md). |
| Figures, [`figures/`](figures/) | 12 figure scripts, `run_all.py`, `theme.py`, `figdata.py`, `figllm.py`; all 12 figures drawn from `results/` into `figures/output/` (PNG, PDF and a provenance manifest each). |
| Results, `results/` | Written by `scripts/validation/electronics/05_report.py` from the parquet tables: detection rates by arm and year, bridge agreement, series comparison, 0DTE decomposition, post-publication period, intraday check, overlap-aware statistics, cost ledger, disagreements, parse statistics, the gaps of the published inputs, the stored-data analyses of Supplement S9 (`stored_*.csv`), the later-date repeats (`drift_*.csv`), the direction of departures and, for the companion paper, the unanswered-window analyses (`unanswered_*.csv`). `report.yaml` records repository-relative paths. Re-run after every ingest. |
| Model runs | 18 Batch-era arms stored: 15 run with gpt-6-luna and three backfills of the stored o4-mini answers (no API call); 35,833 gpt-6-luna requests, including the 1,121 windows asked again after the database fill of 2026-11-03, estimated at $10.02 at list price; 36,706 stored answers of these arms (34,784 + 1,922), as of 2026-11-10. Two later-date repeats of 2026-11-24 (`full_spy#rep2`, 300 windows; `bridge_jan#rep2`, 200 windows; $0.14) are a dated addition: 36,333 requests and $10.16 in all, 37,206 stored answers. Bridge gate passed: gpt-6-luna agrees with the published o4-mini labels on 99.6 % of 1,412 windows (kappa 0.99). The open-weights runs belong to the companion paper (`docs/papers/openweights/`); their answers are in the same tables and in the same Zenodo deposit but are not used or reported here. |
| Pipeline, [`scripts/validation/electronics/`](../../../scripts/validation/electronics/) | `common.py` (the contract, shared with the companion paper: 11 series and 48 arms, 18 of them hosted or backfilled and the other 30 open-weights arms of the companion paper), `00` to `08` (environment check, series, windows, backfill, runner, report, condensed copies, database load, Zenodo package), the analysis modules `stored_analyses.py` and `unanswered_analyses.py` with their check files, the schema SQL and the README. |
| Database tables | `backups.gex_llm_regime_*` exist (documentation PR #165 of the database repository merged; schema applied 2026-10-30 20:32 UTC) and hold the parquet copies (`07_load_tables.py`; first load 2026-10-30 21:02 UTC, reloaded 2026-11-03 21:28 UTC after the database fill, 2026-11-07 23:15 UTC after the gpt-oss-20b runs 2026-11-10 02:44 UTC after the Llama and Qwen runs, 2026-11-24 03:43 UTC after the protocol variants of the companion paper and 2026-11-25 01:20 UTC after the later-date repeats: 38,592 windows, 204 runs, 89,904 answers, the latest per window; schema comments applied 2026-11-10). Checked on 2026-11-04 against the database's notice of data changes (gex-database-infrastructure #211): the stored SPY, QQQ and IWM series equal the live daily table on every day through 2026-10-09. The parquet copies are the system of record: `results/report.yaml` records `source.kind: parquet`, and the database holds a loaded copy (`07_load_tables.py` only upserts). Nothing raw is in git: the full tables and the Batch JSONL live in the database and on this machine; git keeps `data/backups/gex_llm/condensed/` (with the run provenance as two compressed files since 2026-11-09) and `results/`. |
| Database provenance, [`provenance/`](provenance/) | Eleven tables and `provenance.yaml` written by `09_db_provenance.py` on 2026-11-30, read-only from the database, and on 2026-12-01 from the extract (the windows that hold a Saturday-expiry Friday; where the stored gamma comes from, the open-interest vintage, coverage by year, Saturday expiries, the intraday open interest, the stored series against the database by value, the recomputation of the series from a git-ignored extract of the per-contract rows); decision D-38; packaged under `provenance/` in the deposit; `check_numbers.py` ties the Methods and Supplement S1 numbers to them. |
| Published results | The findings about the published numbers are recorded in [`docs/papers/CORRECTIONS.md`](../CORRECTIONS.md) (issue [#262](https://github.com/iAmGiG/gex-llm-patterns/issues/262), closed). No correction has been filed with the publishers yet; a formal notice follows later. Until then this article (Section 1) and that page are the public record. This paper carries the re-run on its own terms. Nothing in this folder edits `docs/papers/jrfm/`. |
| Zenodo deposit | `08_package_release.py` (PR #280, 2026-11-18) keeps booleans and dates typed, writes the folder layout `05_report.py` reads (`series/ windows/ runs/ detections/`) and has `--check <zip>`, which regenerates every file of `results/` from the zip alone. `regan_xie_electronics_tables_20261125.zip` (204 runs, 89,904 answers, both papers) passes `--check` (2026-11-25); the 20261110 zip does not. The zip is git-ignored; the Zenodo record and DOI do not exist yet (issue #274). |
| Pre-submission check (2026-11-12 to 2026-11-18) | The authors checked `main` at `46c17ca` before submission. The numbers reproduce: an independent re-implementation of the rule gives the stored verdict on 38,592 of 38,592 windows, `results/` regenerates byte for byte, and no stored result was wrong. The text was revised afterwards (PRs #302 to #314): the framing of the LLM arms as a test of rule-following on stated criteria, the no-rise claim with a margin and a moving-block interval, the statement of what is superseded with the 39 earlier call-only days, the stored-data analyses (Supplement S9), corrected sentences, the cut of the body from 51 to 33 pages, the one-copy inputs in the deposit with a table of the stamped commits (#305), `build.sh --final`, and the statement of where the vendor's gamma values and the open-interest vintage come from (#314, decision D-38). Still open, all for the authors: the written basis for the deposit licence is kept on file (see #274) before the Zenodo record and DOI; Dr. Xie's read and approval of the submission (issues #261 and #284); the formal notices to the publishers. |
| Poster | The C-Day poster (`CDayfiles/`, built by `build_cday_poster.py` from Dr. Xie's template; PR #279 added the project ID 1339-GRP and a Data Atlas QR code) was accepted at the Fall 2026 CCSE Computing Showcase. |
| Submission | Not submitted; #261 stays open until it is. Deadline unconfirmed: the invitation gives none and MDPI's Special Issue page returns 403 to automated fetches, so it must be read in a browser; one unofficial source says 15 March 2027 and an expansion of at least 50% over the conference paper. Open before submission: Dr. Xie's review (not started), what is left of issue #292 (Dr. Xie's approval and the email on the MDPI submission form), the Zenodo record (issue #274) and the deadline. Decisions so far are in [`planning/02_decisions_log.md`](planning/02_decisions_log.md) (D-01 to D-37). |

## What is new relative to AIAI 2026 and the JRFM article

The JRFM article combines the IEEE BigData 2025 paper and the AIAI 2026 paper. This article cites all three and adds:

1. **A data statement.** The published inputs are reconstructed from the surviving batch file and compared
   with five other daily GEX series; the published 2024 and 2025 inputs turn out to be call-only (next section), and
   every result is recomputed on the complete series.
2. **A model bridge.** `gpt-6-luna` re-labels the exact published inputs (the published `o4-mini` is retired), so the
   effect of the model is separated from the effect of the data.
3. **Convention sensitivity.** The rebuilt series with and without same-day expiries (same-day-expiry ablation), the
   pre-rebuild archive and the call leg alone are compared by deterministic replay and by model.
4. **Wider scope.** 2008 to 2019, before weekly and daily expirations; the post-publication period (windows ending in
   2026); and, in the supplement, QQQ and IWM, unscaled (the fixed $5 B threshold is a floor for them) and with a
   disclosed per-symbol scaling of the input series (`new_full_scaled`), and a late-session intraday check.
5. **A date-effect rerun.** The 2024 and 2020 baselines behind the published 81.2% versus 12.1% contrast were run with
   ISO dates as day labels and on two sign conventions. `gpt-6-luna` re-runs the identical values with the dates and
   with relative labels (arms `p34_*`) next to the stored `o4-mini` answers (`r1_p3_o4mini`, `r1_p4_o4mini`).
6. **Overlap-aware statistics.** Windows have stride one, so every p-value comes with a calendar-quarter block
   bootstrap (enumerated exactly up to ten quarters, otherwise 2,000 draws with seed 261; D-25) and a non-overlapping 30-day subsample; the AIAI and JRFM p-values treated the
   windows as independent.
7. **Stored inputs and answers.** Every series value, window, deterministic label, request and model answer is stored,
   so each table and figure is regenerated from stored data.

## The data statement: what the published inputs were

Evidence (command-level, with the per-day comparison files) is in [`planning/forensics/`](planning/forensics/): the
[first memo](planning/forensics/2026-10-28_memo_published_inputs.md) (put-row loss) and the
[second-audit memo](planning/forensics/2026-10-28_memo_second_audit.md) (dated prompts and sign conventions of the
baselines, synthetic figures, headline numbers).

- The exact Phase 4A inputs (1,476 SPY 30-day windows sent to `o4-mini` on 2026-01-04) survive in
  `reports/validation/paper2_regime_windows/batch_jobs/` and are read by `common.load_phase4a_inputs()`.
- From 2023-09-29 through 2025-12-31 (565 of 565 trading days) the daily value shown to the model equals the call leg of
  the option chain alone, same-day expiries included, to within 0.005 B: the puts contributed nothing. Through
  2023-09-28, 900 of 940 days equal today's full net GEX, 39 scattered days (the first on 2021-09-17, the last on
  2023-09-27) are call-only, and one (2022-05-31) equals neither series (published -1.33 B, complete -1.23 B). The 39 days
  lie in 332 of the 911 published windows that end before 2023-09-29; replacing them by the complete values changes 46
  verdicts of the rule (2022: 32.3% to 40.6%; 2023 before the break: 1.6% to 14.6%). Reproduced by section
  `published_input_gaps` of `05_report.py`, which writes `results/published_input_gaps.csv` (one row per day) and
  `results/published_input_gaps_by_year.csv`; the definition of an affected day is in `report.yaml`.
- Cause: upstream issue #24 of gex-database-infrastructure (fix commit `2c16a4d`, 2026-02-03). The PostgreSQL loader
  read `option_type` from a column the vendor data does not have, labelled every contract a call, and the table's unique
  key discarded the put of each call and put pair. The raw table was reloaded on 2026-02-03.
- The pre-rebuild daily table (archived as `backups.options_daily_summary_pre_rebuild_20261004`) was built on 2026-01-15
  from the same put-less raw table, so it is put-less on the same dates and is not a clean "old convention".
- Replaying the paper's criteria (at least 21 of 30 days of one sign, mean |GEX| of at least $5 B, at most 5 sign flips)
  gives 100% and 100% for 2024 and 2025 on the January inputs and 10.3% and 13.6% on the complete series. The `o4-mini`
  labels equal the rule on every parsed window, so the model followed its inputs: the defect is in the data.
- January's trading-day list lacks 2023-07-12 and 2024-03-11, so 58 published windows span 31 trading days.
- The Phase 3 (2024) and Phase 4 (2020) baselines of 2025-11-20 (223 windows each, 81.2% and 12.1%) sent ISO dates, not
  "Day T-k" labels, and the two series are on different conventions (2024: gross call-plus-put magnitude with a negative
  sign imposed, negative on 242 of 252 days; 2020: magnitude only). phi of the published contrast is 0.692, not the
  0.672 printed in AIAI. The inputs and answers survive; `common.load_phase34_inputs()` reads them, and
  `common.obfuscate(..., labels="dated")` plus `build_prompt()` reproduces all 223 + 223 dated prompts byte for byte
  (checked 2026-10-29), so the dated and the obfuscated arms differ in the day labels only.

The article states the defect and the convention differences in its data section, says in Section 1 which published
results it supersedes, and reports the re-run on its own terms. No notice has gone to the editors of AIAI or JRFM; the
authors will file one, and until then the article and [`docs/papers/CORRECTIONS.md`](../CORRECTIONS.md) are the record
(decisions log D-20 and Q-02, revised 2026-11-02; decision of 2026-11-24).

## Layout

```
docs/papers/electronics/
  README.md           this file
  build.sh            build the PDFs and the Overleaf package (below)
  latex/              Regan_Xie_Electronics.tex and one file per part: 01_Introduction, 02_Related_Work, 03_Methods,
                      04_01_Inputs ... 04_07_Dated (04_05_Scope merges the three scope checks), 05_Discussion,
                      06_Conclusion, 07_Appendix_A_Data; references.bib
                      Regan_Xie_Electronics_Supplement.tex with S1_Provenance, S2_Cross_Asset, S3_Intraday, S4_Fidelity,
                      S5_Prompt (the prompt), S6_Tables (per-year tables), S7_Detail (one window, threshold sensitivity and
                      2008-2019 figures, ablation, post-publication and windows tables) and S8_Stored_Analyses
                      (renumbered on 2026-12-21, issue #318: the old S2 run ledger, the SQL of the old S1 and the configuration,
                      schema and request of the old S6 are re-run documentation in extra/supplement_*.tex)
  ../openweights/     the companion paper (Paper B), a separate folder
  overleaf/           the Overleaf zip written by build.sh --overleaf (not tracked by git)
  provenance/         eleven CSV tables and provenance.yaml written by 09_db_provenance.py on 2026-11-30 and 2026-12-01 (gamma source, open-interest vintage, coverage, Saturday expiries, series against the database, recomputation from the extract); packaged under provenance/ in the deposit
  submission/         cover_letter.md
  CDayfiles/          the C-Day poster (.pptx, PDF) and build_cday_poster.py
  figures/scripts/    figNN_<name>.py (12), run_all.py, theme.py, figdata.py, figllm.py
  figures/output/     figNN_<name>.png (300 dpi), .pdf and a provenance manifest .json; written by the scripts
  results/            CSV and YAML tables written by 05_report.py; the only numbers the manuscript may quote
  planning/           00_design.md (design memo v2), 01_issue_261_archive.md, 02_decisions_log.md, forensics/
```

## Build

```bash
docs/papers/electronics/build.sh            # pdflatex, bibtex, pdflatex, pdflatex; page count and warning summary
docs/papers/electronics/build.sh --strict   # as above, then exit 1 unless the manuscript is submission-ready
docs/papers/electronics/build.sh --final    # --strict, and fail while a TODO(authors) marker remains (in journal mode also a TODO(journal) marker: the Zenodo DOI)
docs/papers/electronics/build.sh --overleaf # as --strict, then write the self-contained Overleaf zip, compiled in a clean folder first
docs/papers/electronics/build.sh --clean    # remove the TeX build files (the PDFs are kept)
python docs/papers/arxiv_package.py         # after docs/papers/build_all.sh --overleaf: the arXiv source packages of both papers
```

Both papers at once: `docs/papers/build_all.sh` (`--strict` by default; `--final`, `--overleaf` and `--clean` are passed on). It runs this script and `docs/papers/openweights/build.sh`, prints one summary line per paper (pages, STRICT or FINAL result, open TODO markers) and exits 1 if either build fails.

- The MDPI class is `\documentclass[electronics,article,submit,moreauthors,pdftex]{Definitions/mdpi}`. `build.sh` puts
  `../../jrfm` on `TEXINPUTS` and `BSTINPUTS` so that `Definitions/` resolves to `docs/papers/jrfm/Definitions`;
  nothing in `docs/papers/jrfm/` is modified. The Overleaf zip carries its own `Definitions/` and `figures/`, and the
  main file finds `figures/` when it exists, so the sources do not change. On Overleaf, render one part by commenting out
  the other `\input` lines of the main file.
- TeX Live is the shared install named in the script; set `TEXLIVE_BIN` to use another one. The build stops at the first
  failing pass and prints the tail of its log. The output is `latex/Regan_Xie_Electronics.pdf` plus
  `latex/build_*.log` (the TeX auxiliary files and logs are git-ignored, the PDF is not).
- The sections are included as `./NN_Name` and `build.sh` refuses to run when one of them is missing, because the JRFM
  folder has files of the same names (`01_Introduction.tex`, `05_Discussion.tex`, ...) that TeX would otherwise find on the
  search path and typeset silently.
- A figure whose PNG does not exist yet is drawn as a boxed placeholder and logged as `Missing figure file`.
- The summary prints the undefined references and citations, the bibtex warnings, the missing figures, the unresolved
  `\tbd` placeholders (in total, for the main file and for every file; comments do not count), a working title left in
  `\Title`, the open `% TODO(` markers, the `TODO(authors)` markers and the overfull boxes (article and supplement; the
  supplement parts are scanned too). `--strict` fails on the first five of these, on a reference that still changed in
  the last pass and on a hand-typed number that does not match the `.aux` files: the supplement names sections and tables
  of the article, and the article names sections, tables and figures of the supplement, by number, and the script checks
  both directions. The TODO markers and the overfull boxes are only reported by `--strict` and `--overleaf`; `--final`
  also fails while a `TODO(authors)` marker remains. The sources hold no live `\tbd` now.

## Figures

```bash
source ~/miniconda3/etc/profile.d/conda.sh && conda activate AutoGex
export PYTHONNOUSERSITE=1 PYTHONPATH=$(pwd)          # from the repository root
python docs/papers/electronics/figures/scripts/run_all.py              # all twelve figures
python docs/papers/electronics/figures/scripts/run_all.py fig04 fig10  # a selection
python docs/papers/electronics/figures/scripts/run_all.py --check      # which outputs exist and which are stale
python docs/papers/electronics/figures/scripts/fig02_convention_window.py --window-end 2024-03-15   # one script, its own options
```

Every script reads only `results/*.csv|yaml` and the parquet copies of the result tables, draws at the printed text
width of the class (6.14 in, 8 to 9 pt, light theme), and writes the PNG, a PDF and a manifest (inputs with sha256 and
row counts, git sha, library versions). A missing input stops the figure with a message that names it: there is no
synthetic fallback. The manuscript includes `figures/output/<stem>.png` through the registry at the top of
`latex/Regan_Xie_Electronics.tex`, which `run_all.py` reads, so a renamed script and a stale registry are reported.
Manuscript figure numbers follow the text, file numbers follow the figure list of the data audit: Figures 5, 7, 9 and 10
of the manuscript are `fig12_threshold_sensitivity`, `fig05_llm_arms_by_year`, `fig10_post_publication_2026` and
`fig07_llm_classifier_fidelity`. `fig09_cross_asset` and `fig11_intraday_vs_eod` are Figures S1 and S2 of the supplement,
which registers them in its own preamble; `run_all.py --check` reads the registry of the article and of the supplement.
Two scripts have options for the split: `fig01_study_design.py --exclude-local` draws the hosted and backfilled arms only
and names the date of the counts (the date of `results/report.yaml`), and `fig04_classifier_replay.py` draws every series
on the windows that end from 2020-02-13 on, the span of the published inputs, so that the bars of 2020 share their windows
(`--all-windows` draws every window of each series, as before).

## Data provenance

**Tables.** Four tables and one view, defined in `scripts/validation/electronics/sql/gex_llm_regime_schema.sql` (every
column commented): `backups.gex_llm_regime_series` (the daily values shown to the model), `_windows` (30-day windows
with the exact input vector, its sha256 and the deterministic label), `_runs` (one row per OpenAI Batch job or pilot,
written at submit time so the batch id is never lost), `_detections` (one row per window and run) and the view
`_rates_summary`. They are standalone: no foreign keys into the core tables. The DDL was applied on 2026-10-30. The same columns
are kept as parquet in `data/backups/gex_llm/tables/{series,windows,runs,detections}/`, which is the system of record: the
scripts write the parquet, `07_load_tables.py` upserts it into the tables, and the paper's `05_report.py` run reads the
parquet (`--source parquet`; the default `--source auto` reads Postgres when all four tables exist, so state the source
when reproducing). Raw batch files and manifests
per run are in `data/backups/gex_llm/<run_id>/`. Nothing raw goes to the remote: every JSONL and the full series, windows
and detections tables are git-ignored and loaded into the database, and so are the per-run provenance files (`tables/runs/`,
`manifest.json`, `batch_<k>.json`); git keeps `data/backups/gex_llm/condensed/` (verdicts and labels without text, and the run
provenance as `runs.csv.gz` and `run_records.jsonl.gz`, all from `06_condense.py`) and `results/` (decisions log D-17). The archive tables `backups.*_pre_rebuild_20261004` are read, never written.

**Series and arms.** `common.SERIES` holds 11 series: the six of the study (`jan2026_phase4a`, `call_only`, `old_bs`,
`new_full`, `new_ex0dte`, `intraday_late`) and the derived inputs of the rerun arms (`new_full_scaled`, `p3_2024`,
`p3_2024_dated`, `p4_2020`, `p4_2020_dated`; the Phase 3/4 series use their own calendar, window rule J, and the
`_dated` ones carry the ISO dates sent in November 2025). `common.ARMS` holds 39 arms: 18 Batch-era arms (15 `gpt-6-luna` arms and three
backfills of stored `o4-mini` answers) and 21 open-weights arms (the seven `oss_*`, seven `llama_*` and seven `qwen_*` arms). The definitions are in Section S1 of the supplement, in the pipeline README
(section 3) and in the decisions log (D-04 to D-08).

**Run ids.** `<arm>_<model>_<mode>_<UTC timestamp>`, with `_c<k>` appended for each chunk of at most 1,500 requests; a
test-retest repeat is stored under the arm `<arm>#rep1` with a `custom_id` ending in `#rep1`. The three backfilled runs
carry fixed ids and make no API call:

| Run id | Arm | OpenAI batch | Windows |
|---|---|---|---|
| `r1_o4mini_phase4a_20260104` | `r1_o4mini` | `batch_695ab77d2fe8819084e397a55f10e6bc` (`o4-mini-2025-04-16`) | 1,476 (64 answers lost to a parsing error in January are re-parsed from the stored output) |
| `r1_p3_o4mini_20251120` | `r1_p3_o4mini` | `batch_691ea7f7b79481909f4667eaff640f26` | 223 (Phase 3, 2024, dated prompts) |
| `r1_p4_o4mini_20251120` | `r1_p4_o4mini` | `batch_691f37d94ef0819099136e88a69bef82` | 223 (Phase 4, 2020, dated prompts) |

Only runs paid in this study count as spend (`common.counts_toward_budget()`); the backfills are shown apart in the
ledger.

**Dates that define the data.**

| Date | Event |
|---|---|
| 2025-11-20 | Phase 3 (2024) and Phase 4 (2020) baseline batches (`o4-mini`, 223 windows each) with ISO dates as day labels |
| 2026-01-02 | SPY options re-collected through the PostgreSQL writer that dropped the puts (upstream #24) |
| 2026-01-04 | Phase 4A batch run: the published inputs (1,476 windows, ends 2020-02-13 to 2025-12-31) |
| 2026-01-15 | the pre-rebuild daily table is computed from the same put-less raw table |
| 2026-02-03 | fix of #24 (`2c16a4d`); the raw options table is reloaded with the puts |
| 2026-07-25 | equity intraday rows before this date carried the previous day's chain (upstream #64), so the intraday check starts on 2026-07-27 |
| 2026-09-14 | the `gpt-6-luna` model object is created (the API alias has no dated snapshot) |
| 2026-10-04 | the pre-rebuild daily table is archived as `backups.options_daily_summary_pre_rebuild_20261004` |
| 2026-10-08 | `gex.options_daily_summary` is rebuilt from stored per-contract gamma, same-day expiries included |
| 2026-10-12 | equity options move from Alpha Vantage to Cboe delayed quotes, so every window ends on or before 2026-10-09 |
| 2026-11-19 | last session of options, intraday and price data in the database (Cboe refuses the node from that evening; no replacement source); no effect on the windows of this study |

### The condensed files (moved from Appendix A of the article, issue #318)

The repository keeps the condensed tables in `data/backups/gex_llm/condensed/` (counts of the hosted and backfilled arms of Paper A as
of 2026-11-10; the files also hold the answers and runs of Paper B):

- `detections.csv.gz`: one row per stored model answer (36,706 for the arms behind Paper A's results and 500 for the two later-date
  repeats of 2026-11-24), with the verdict, the reported metrics and the parse status, without the reasoning or the raw text. Key:
  `arm`, `series_key`, `symbol`, `window_end`, `model`, `prompt_version`.
- `windows.csv.gz`: 38,592 rows, one per 30-day window, with the labels, the sha256 of the input as sent and the verdict of the
  deterministic rule, without the sequences.
- `series_index.csv`: 16 rows, one per series and symbol, with the row count, the first and last date, the source table and the hash
  of the builder.
- `runs.csv.gz`: 46 rows for the arms behind Paper A's results and two for the later-date repeats, one per Batch job, pilot or
  backfilled run (and further rows for the local runs of Paper B), with the batch and file identifiers, the sha256 of the input and
  output files, the token counts and the cost.
- `run_records.jsonl.gz`: the manifest and the batch record of every run folder (`manifest.json` and `batch_<k>.json`), one line per file.

Every detection rate and agreement figure can be recomputed from the first two files (join on `series_key`, `symbol` and
`window_end`); the other numbers are in `results/`. The per-run files (`tables/runs/`, `manifest.json`, `batch_<k>.json`), the raw
request and answer files (`input_<k>.jsonl`, `output_<k>.jsonl`) and the full tables stay on the authors' machine. The full tables are
also loaded into the schema `backups` of the authors' PostgreSQL database (`gex_llm_regime_series`, `_windows`, `_runs`,
`_detections` and the view `gex_llm_regime_rates_summary`); the parquet files are the record and the database holds a copy.

## Related issues and documents

- [#261](https://github.com/iAmGiG/gex-llm-patterns/issues/261): this extension (corrections to its first post are in
  its comments).
- [#260](https://github.com/iAmGiG/gex-llm-patterns/issues/260): upstream notice that the daily GEX convention changed
  on 2026-10-08 (same-day expiries now included); it stays open until the data section of this paper is
  final.
- [#262](https://github.com/iAmGiG/gex-llm-patterns/issues/262): record of the findings about the published results
  (IEEE BigData 2025, AIAI 2026, JRFM 2026), closed 2026-10-29; the public record is [`docs/papers/CORRECTIONS.md`](../CORRECTIONS.md).
- gex-database-infrastructure (private repository): [#164](https://github.com/iAmGiG/gex-database-infrastructure/issues/164),
  the follow-up from this side (the archive daily tables are put-less for SPY 2023-10 to 2025-12; proposes a put and
  call balance check at load); [#24](https://github.com/iAmGiG/gex-database-infrastructure/issues/24), the root cause of
  the put-row loss; [#64](https://github.com/iAmGiG/gex-database-infrastructure/issues/64), the intraday T-1 chain.
- gex-database-infrastructure `docs/009_PROJECT_BACKUP_STRATEGY.md`, which the storage follows (three copies:
  Postgres, parquet, raw JSONL; documentation before DDL); the documentation for these tables is
  `docs/gex-llm-patterns/backup-schema.md` (documentation PR #165 of that repository, merged).
- Sub-issues of #261: #273 (Llama 3.1 8B and Qwen3-8B arms) and #275 (environment lock files), both closed by #278; #274 (Zenodo record and DOI), open; #276 (pre-submission read-through), applied in #278, with the email on the MDPI form and the optional cuts for length remaining.
- [#164](https://github.com/iAmGiG/gex-llm-patterns/issues/164) of this repository (closed): the earlier upgrade of the
  Paper 1 revision to `o4-mini`, the model that is now retired and has to be bridged.

## Scripts

[`scripts/validation/electronics/`](../../../scripts/validation/electronics/) holds the pipeline; its
[README](../../../scripts/validation/electronics/README.md) has the run order, flags, cost and safety rules.

| Script | Purpose |
|---|---|
| `common.py` | the shared contract: registries of series and arms, model configuration, obfuscation, prompt and classifier bridge, JSON schema, cost, paths |
| `00_env_check.py` | read-only check of environment, database, Phase 4A files and model object |
| `01_build_series.py` | the daily GEX series, one (series, symbol) per run |
| `02_build_windows.py` | 30-day windows and deterministic labels (no model, no cost) |
| `03_backfill_round1.py` | the published `o4-mini` answers as arms `r1_o4mini`, `r1_p3_o4mini` and `r1_p4_o4mini` (no API call) |
| `04_llm_runner.py` | `gpt-6-luna` Batch runs (generate, submit, poll, retrieve, ingest, pilot, retry, requeue, status, with a cost ledger) and the local open-weights runs (`local`) |
| `05_report.py` | every table and number of the manuscript, written to `results/` |
| `06_condense.py` | the condensed copies git tracks (`data/backups/gex_llm/condensed/`); run after every ingest |
| `07_load_tables.py` | upserts the parquet tables into `backups.gex_llm_regime_*` |
| `08_package_release.py` | the Zenodo zip (git-ignored); `--check <zip>` regenerates `results/` from it |
| `sql/gex_llm_regime_schema.sql` | the DDL, idempotent, applied only after approval |

## Before posting, and before the journal submission

The pipeline steps, the runs, the figures, the report and the text of both manuscripts are done. What remains are author
items (decision D-39: arXiv first, journal later).

Preprints (issue #316):

1. Review: Dr. Xie reads both preprint versions on Overleaf.
2. `docs/papers/build_all.sh --final` ends with `FINAL ok (preprint version)` for both papers; `docs/papers/build_all.sh --overleaf`, then `python docs/papers/arxiv_package.py`.
3. Upload each `arxiv/<Main>_arxiv.zip` with the text of `submission/arxiv_metadata.md`; mark both `.tex` files as top-level. Once both are announced, a second version of each adds the other's arXiv identifier.

Journal version (later; issues #261, #284 and #274):

1. `\preprintfalse` in both main files.
2. Data deposit: `scripts/validation/electronics/08_package_release.py` writes the zip (full tables, `provenance/`, README, checksums; no raw Batch JSONL), and `08_package_release.py --check <zip>` confirms that the zip alone regenerates `results/` (`regan_xie_electronics_tables_20261201.zip` passes). The written basis for the deposit licence is kept on file (see #274). After the review, create the Zenodo record and reserve its DOI (step-by-step in issue #274), add the DOI and the access date to the Data Availability Statement and the cover letter of each paper, and publish the record at submission. The parquet tables are the system of record, the database tables a loaded copy. The zip also carries the input and output of the three backfilled o4-mini runs (`raw_backfill/`, hashed in `MANIFEST.csv`), and its README names both papers (the deposit is shared with Paper B). `--tables` and `--raw-root` read the tables and the `r1_*` folders from another root. The git commits stamped in the provenance, with their status and the one local tag `archive/run-744e6cc`, are in [`planning/stamped_commits.md`](planning/stamped_commits.md); a draft of the Zenodo metadata and the steps are in `submission/zenodo_metadata.json` and `submission/zenodo_steps.md`.
3. Submission form: the corresponding author's email on the MDPI form; the Special Issue deadline from MDPI's page (read in a browser).
4. `docs/papers/build_all.sh --final` must end with `FINAL ok (journal version)` for both papers (in journal mode it fails while the `TODO(journal)` marker of the DOI remains, and it checks the numbers that the supplement cites from the article). Strip the `% src:` comments from the submitted sources.

## Keeping the prompt and the re-run documentation in step with the code

The prompt of Section S5 of the supplement (`latex/S5_Prompt.tex`) is transcribed from `MechanicsPromptBuilder.build_regime_prompt`.
The schema and the request body (`common.REGIME_JSON_SCHEMA`, `common.chat_body`) and the model configuration are re-run documentation in
`extra/supplement_prompt_configuration.tex`; the four read-only statements run on 2026-10-28 and the statement of the scaling factor
(tested read-only on 2026-10-29) are in `extra/supplement_series_sql.tex`, and the run ledger in `extra/supplement_run_ledger.tex`
(all three moved out of the supplement on 2026-12-21, issue #318). After any change to the prompt, the schema or the model configuration,
re-check them from the repository root (the typeset symbols are written `<=`, `>=` and `->` in the `.tex` file and set as symbols by the
`prompt` listing style):

```bash
python - <<'PY'
import json, re, sys
sys.path.insert(0, "scripts/validation/electronics")
import common

prompt_tex = open("docs/papers/electronics/latex/S5_Prompt.tex").read()
config_tex = open("docs/papers/electronics/extra/supplement_prompt_configuration.tex").read()
listing = re.search(r"\\begin\{lstlisting\}\[style=prompt[^\]]*\]\n(.*?)\n\\end\{lstlisting\}", prompt_tex, re.S).group(1)
seq = common.obfuscate([float(i) * 1e8 - 1.5e9 for i in range(30)])
real = common.build_prompt(seq)
table = "\n".join(l for l in real.split("\n") if l.startswith("Day T"))
rebuilt = listing.replace("<=", "\u2264").replace(">=", "\u2265").replace("->", "\u2192").replace("{gex_data_table}", table)
print("prompt (S5) matches the code:", rebuilt == real)
schema = json.loads(re.findall(r"\\begin\{lstlisting\}\[style=appcode\]\n(.*?)\n\\end\{lstlisting\}", config_tex, re.S)[0])
print("schema (extra) matches the code:", schema == common.chat_body("x")["response_format"])
PY
```

## Conventions

- Numbers in the manuscript come from `results/` or the stored tables and are never typed by hand; a number that is
  not available yet is `\tbd{}`.
- Windows ending in 2026 are the *post-publication period*, never "out-of-sample": `gpt-6-luna` was created on
  2026-09-14 and its training cutoff is undocumented.
- Detection is reported as the binary label `regime_detected` (model) and `clf_should_detect` (rule); the fixed $5 B
  and $3 B thresholds are not rescaled, so QQQ and IWM show the floor effect as it is. The scaled arms change the input
  series, not the thresholds or the prompt, and are labelled as a protocol change.
- The published `o4-mini` result is the 1,412 answers without the `recovered_2026` flag; the 64 re-parsed answers are
  reported separately (`r1_o4mini_all`).
- `docs/papers/jrfm/` (the JRFM article) is never edited from here.
- Commits for this paper are made by Chris, without attribution lines, on short branches from `main` merged by PR.
