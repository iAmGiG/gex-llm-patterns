# Paper A: work lists against the writing rules of issue #318 (read-only; nothing edited)

Scope: `docs/papers/electronics/latex/`. Article = `Regan_Xie_Electronics.tex` (M) + `01_Introduction` (01) … `07_Appendix_A_Data` (07). Line numbers are those of the files as they stand (unstripped); `%` comment lines are out of scope and ignored. Preprint branch is treated as the text; journal-only text is flagged "J".
File codes: M=Regan_Xie_Electronics.tex, 01 Intro, 02 Related_Work, 03 Methods, 0401 Inputs, 0402 Replay, 0403 Bridge, 0404 Complete, 0405 Scope, 0406 Fidelity, 0407 Dated, 05 Discussion, 06 Conclusion, 07 Appendix A.

Baseline measures (counted, not from the PDF): abstract 198 words (M:123); `\ident{}` tokens in the article 196 (66 distinct): 03 has 112, 07 has 15, 0405 19, 0406 14, 0402 10, 0404 10, 0401 7, 05 5, 0407 2, 01 1, 0403 1; `\path{}` tokens 38 (03: 20, 07: 16, 01: 1, 0401: 1); `\texttt{}`: M:178 (x2), 03:164, 03:170 (x3). "Phase 3/4/4A" occurs 26 times in the article text (03: 19, 0407: 5, 01: 2, 0401: 2, 0403: 2, 05: 2; counts by `grep -o`, so tables/captions included).

---------------------------------------------------------------------------------------------------
## 1. Code names, paths, issue numbers, software/draft talk (ARTICLE)

### 1a. Distinct identifiers and one proposed plain name each

Series keys (11 distinct, appear in text, tables and captions; Table `tab:series` is the main place, 03:43-56):

| identifier | n tokens (article) | proposed plain name | note |
|---|---|---|---|
| new_full | 33 | "the complete series" | primary; keep this phrase everywhere (already used in prose) |
| new_ex0dte | 18 | "the series without same-day expiries" (short: "the ex-same-day series") | must stay distinguishable from "complete series"; both are complete in legs, so say "complete series" vs "complete series without same-day expiries" |
| jan2026_phase4a | 7 | "the published inputs" (recovered inputs of the published run) | already used in prose |
| call_only | 6 | "the call-only series" | |
| old_bs | 7 | "the earlier-table series" / "the Black-Scholes-gamma series" | say "the series with Black-Scholes gamma"; "pre-rebuild archive" is software talk |
| new_full_scaled | 6 | "the scaled complete series (QQQ, IWM)" | |
| intraday_late | 3 | "the late-session series" | |
| p3_2024 | 4 | "the 2024 baseline series (relative labels)" | |
| p3_2024_dated | 3 | "the 2024 baseline series (dated labels)" | |
| p4_2020 | 4 | "the 2020 baseline series (relative labels)" | |
| p4_2020_dated | 3 | "the 2020 baseline series (dated labels)" | |

Arm keys (20 distinct): need a name for "arm" itself ("experimental condition" or "run condition"); the arm table 03:137-155 can be re-keyed by Roman letters or by (model, input, symbol) in words.

| identifier | n | proposed plain name |
|---|---|---|
| r1_o4mini / r1_o4mini_all | 2 / 1 | "the published o4-mini answers" / "... including the 64 re-parsed answers" |
| r1_p3_o4mini, r1_p4_o4mini | 2, 2 | "the published o4-mini answers on the 2024 / 2020 baselines" |
| bridge_jan | 9 | "the bridge run (gpt-6-luna on the published inputs)" |
| bridge_old | 4 | "gpt-6-luna on the Black-Scholes-gamma series" |
| full_spy | 10 | "gpt-6-luna on the complete SPY series" |
| ex0dte_spy | 9 | "gpt-6-luna on the SPY series without same-day expiries" |
| full_qqq, full_iwm | 1, 1 | "... complete QQQ / IWM series" |
| full_qqq_scaled, full_iwm_scaled | 3, 3 | "... scaled QQQ / IWM series" |
| ex0dte_qqq, ex0dte_iwm | 1, 1 | "... QQQ / IWM without same-day expiries" |
| p34_obf_2024 / p34_dated_2024 / p34_obf_2020 / p34_dated_2020 | 3 / 2 / 2 / 2 | "2024 baseline, relative labels" / "2024 baseline, dated" / "2020 baseline, relative labels" / "2020 baseline, dated" |
| intraday_spy | 1 | "the late-session check" |
| pilot_bridge_jan | 1 | "the 40-window pilot" |

Collisions to resolve (two keys that need names a reader can still tell apart):
- new_full vs new_ex0dte vs call_only vs old_bs: all four are "SPY GEX series"; names must carry the one difference each (legs / same-day expiries / gamma model). Suggest a fixed vocabulary set once in Methods: *complete*, *without same-day expiries*, *call-only*, *Black-Scholes-gamma*, *published inputs*.
- full_spy vs new_full (arm vs series): the prose often says "the windows of full_spy" (0404:8, 0406:6, 05:38). In plain text both are "the complete series"; the model/rule distinction must come from the sentence ("the model on the complete series" vs "the rule on the complete series").
- bridge_jan vs jan2026_phase4a vs r1_o4mini (all about the published inputs; three different things: model run, inputs, stored answers): "bridge run" / "published inputs" / "published answers".
- p3_2024 vs p3_2024_dated and p34_obf_* vs p34_dated_*: obf = relative labels (the prose calls them "Day T"); name by label type, not by key.
- r1_o4mini vs r1_o4mini_all (1,412 vs 1,476 answers): "headline set" vs "all re-parsed answers".

Field, column, setting and storage names (35 distinct; all should be removed or turned into words):
window_end, symbol, series_key, arm, model, prompt_version (07:8), regime_detected, clf_should_detect (03:19), regime_type, positive_days, negative_days, avg_magnitude_billions, sign_flips, persistence_pct, confidence, reasoning (03:105 "nine fields" listing), nyse_missing_days (03:96), total_weighted_oi (03:121), detection_metadata.supersedes (03:175), reasoning_effort, medium (03:105), v2.0_postgresql (03:105), finish_reason, length (03:109, 164), model_not_found (01:16), final_rush (03:50), alpha_vantage (03:65), `expiration > trading_date` (03:48), gpt-6-luna as \ident (03:105), schema `backups` (03:170, 07:17), and the five table/view names gex_llm_regime_{series,windows,runs,detections,rates_summary} (03:5, 03:170, 07:17).

### 1b. Occurrence list (file:line, item, replacement)

Main file
- M:2 (comment, out of scope). M:68 macro `\ident` (definition; delete with the last use).
- M:123 abstract: no identifiers, but "gpt-6-luna", "o4-mini", kappa, counts (see section 5).
- M:169 "Section S1, series definitions in SQL", "Section S6, prompt, schema and API configuration" -> "series definitions", "prompt and output format" (SQL/API are software talk).
- M:178 `\texttt{provenance/}` folder (x2: preprint and J branch) -> "a set of tables that documents the stored series" (no folder name). Same sentence also says "All code, the condensed per-window tables and the result files are available at <github URL>" (URL is fine for data availability).
- M:180 "OpenAI Batch API" -> acceptable in acknowledgments; "Anthropic's Claude to write and run the analysis code" -> keep (MDPI/D-37 requires the statement) but it is code talk; owner to decide.
- M:186-199 abbreviation list: SQL (only used in Intro:67 and supplement), EOD (not used in body: verify), API, ISO, OI.

01 Introduction
- 01:10 `\path{docs/papers/CORRECTIONS.md}` "The repository's corrections page" -> "a corrections note kept with the data and code" (URL in Data Availability if wanted). Also "(AIAI Table 3, JRFM Table 5)" and "item" language fine; sentence "we will file one, and until then this article and that page are the record" is process talk (keep as a notice, shorten).
- 01:16 `\ident{model_not_found}` "(the endpoint returns model_not_found)" -> "(the provider no longer serves the model)". 01:16 "daily GEX table was rebuilt on 2026-10-08 from stored per-contract gamma" and "raw options table was reloaded on 2026-02-03" -> database-maintenance talk; plain: "the vendor-derived daily table was rebuilt in October 2026 from stored per-contract gamma" or move to the data paragraph (Methods lineage).
- 01:16 "recovers the exact inputs ... from the stored batch file" -> "from the stored requests".
- 01:29 "obfuscated-versus-dated rerun of the Phase 3 and 4 baselines" -> "of the earlier 2024 and 2020 baselines" (Phase numbers are project jargon; 26 uses).
- 01:61 "stores every input, prompt and response ... in result tables ... from which each table and figure of this article is generated" -> software/organisation talk; reword or move to the data statement.
- 01:67 "series definitions in SQL, the run ledger ... API configuration" (Organization) -> plain section topics.

02 Related Work: no code names. 02:23 "Section 3 describes how this paper records the input series and the model version for every arm" -> fine (reword "arm").

03 Methods (heaviest: 112 \ident, 20 \path)
- 03:5 (a) `parquet files` and `\path{backups.gex_llm_regime_*}`: "kept in parquet files (and loaded into the tables ...)" -> "stored as tables and released as a data deposit". (b) "15 gpt-6-luna arms and three o4-mini backfills; the 40-window pilot is listed beside them" (arm talk).
- 03:11 caption of Fig. 1: "Batch API", counts "3,532 pilot and repeat requests", "USD 10.16", "35,833 requests" -> keep cost once (see section 2).
- 03:19 `\ident{regime_detected}` (model) and `\ident{clf_should_detect}` (rule) -> "the model's detection label"/"the rule's label". Sentence "The detection label used throughout is the binary persistent or not-persistent verdict (...)" -> keep without names.
- 03:36-59 Table `tab:series`: column "Series key" with 11 `\ident`; paths in cells: 03:44,48 `gex.options_chains_partitioned`, 03:45 `backups.options_daily_summary_pre_rebuild_20261004`, 03:47 `gex.options_daily_summary`, 03:50 `gex.intraday_gex_summary`, `\ident{final_rush}`, 03:48 `\ident{expiration > trading_date}`. Replace by a plain description column (which legs, which expiries, gamma source, span). Also "Phase 4A batch file of 2026-01-04", "Phase 3 batch file of 2025-11-20" (03:43, 53, 55) -> "the inputs stored with the published run (January 2026)", "inputs of the November 2025 baseline run".
- 03:62 (paragraph "Each series answers one question") restates the table row by row with `\ident`; see section 2 (duplicate of table).
- 03:65 `\ident{new_full}, \ident{new_ex0dte}, ...` list; `\ident{alpha_vantage}` -> "a source tag other than the main vendor"; "The database marks all 59,280,272 rows" -> "all 59 million contract rows".
- 03:73 "raw options table was reloaded ... a defect of the earlier load (option type defaulting to call) had removed the put rows" -> "a data-load defect dropped the put rows". Sentence is about a fix/earlier defect (rule 1 "nothing about earlier drafts, the code or fixes"), but it is the scientific explanation of the published error, so keep as a data-defect statement without "load" code detail.
- 03:77-86 lineage list (nine dated events): events 2026-01-15, 2026-02-03, 2026-09-14, 2026-10-04, 2026-10-08, 2026-11-03 are database/vendor operations (software organisation). Keep only what a reader needs (when put rows were lost, when the table was rebuilt, vendor change) or move to repository documentation. 03:86 "the database team adds daily rows to `gex.options_daily_summary`" -> "missing daily rows were added".
- 03:89 "recorded in issue 24 of the database repository" (issue number) -> delete; "a reading of the loader code" -> "an inspection of the loading procedure" or delete.
- 03:96 `\ident{nyse_missing_days}` -> "a trading day of the exchange calendar that the series lacks".
- 03:100 "(rule J)", "a build stops unless it reproduces the surviving batch file byte for byte" -> software; delete or move to documentation.
- 03:105 "Batch API (`/v1/chat/completions`, 24-hour completion window) in chunks of at most 1,500 requests" -> path; plain "OpenAI's batch interface"; "`reasoning_effort` = `medium`" -> "medium reasoning effort"; "prompt version `v2.0_postgresql`" -> delete ("the prompt text is unchanged from the published run"); nine field names -> "the answer has nine fields (verdict, regime type, counts of positive and negative days, mean magnitude, number of sign flips, persistence share, confidence, free-text reasoning)"; "strict JSON schema" is fine in words; "second attempt tolerates raw control characters ... fallback extracts the JSON object" -> parsing code detail; move to documentation.
- 03:109 "all 40 answers parsed on the first strategy"; "`finish_reason` = `length`" -> "no answer was cut off by the length limit"; "retry at 8,000 tokens".
- 03:112 "the value of the project checklist" -> software/project talk; "kappa of at least about 0.6 (a common threshold for substantial agreement)" would be science.
- 03:117-121 arm descriptions with `\ident{r1_o4mini}`, `r1_o4mini_all`, `r1_p3_o4mini`, `r1_p4_o4mini`, `bridge_jan`, `p34_*`, `full_qqq_scaled`, `full_iwm_scaled`, `new_full_scaled`, `\ident{total_weighted_oi}`, `\path{gex.options_daily_summary}`, "from the surviving Phase 4A output file", "lost to a parsing error in January 2026".
- 03:128 caption of `tab:arms`: "come from the run ledger (Tables S1 and S2)" -> "the run records".
- 03:137-155 Table arms: 20 `\ident` arm keys, 11 series keys.
- 03:164 `\texttt{\#rep1}` -> "repeat", "duplicate sample of about 5%"; "`finish_reason`" again; "run order, budget ... Section S2".
- 03:170-175 Storage and Reproducibility (whole subsection is software organisation): four named tables, `\path{data/backups/gex_llm/tables/}`, `\path{data/backups/gex_llm/<run_id>/}`, `\texttt{<arm>_<model>_<mode>_<UTC timestamp>}`, `\path{r1_o4mini_phase4a_20260104}`, `\path{r1_p3_o4mini_20251120}`, `\path{r1_p4_o4mini_20251120}`, `\texttt{<arm>#rep1}`, `\texttt{<arm>#rep2}`, "`\path{report.yaml}` the hashes", "fingerprint (beginning 124ef02a140c)", "ignored by git; the repository keeps the condensed tables", "PostgreSQL database", "first loaded on 2026-10-30", "provenance/ folder of eleven tables", "On 2026-11-30 the stored series equalled their database sources", "After the database additions of 2026-11-03 the series and windows were rebuilt ... `detection_metadata.supersedes`" (03:175).  -> Replace by one short paragraph: what is stored (inputs, labels, answers with hashes), that it is released as a deposit, and that raw vendor data is not released. Everything else -> repository documentation (the data README). Candidate for the "extra material" folder of rule 8.
- 03:182 `p-value ... seed 261`: "seed 261" (03:180, 182) is a seed number; rule 2 bans seed counts in the abstract only, but a bare seed value is code-flavoured; keep in documentation, say "fixed seed".
- 03:185 "Order of the analyses": "decisions log on 2026-10-28 and 2026-10-29", "its first job completed at 23:16 UTC ... 16 Batch jobs with 15,106 requests had been submitted" -> draft/process talk; plain: "The analysis plan was fixed before the full bridge run was answered; analyses added afterwards (list) are exploratory". Keep the honesty statement; drop log and job details.
- 03:188 "Use of an AI assistant" paragraph (duplicate of M:180 acknowledgment): see section 2.

04 Results
- 0401:4 "Phase 4A batch file"; 0401:6 "batch file of 2026-01-04 stores the daily values"; 0401:9 `\ident{new_full}`; 0401:12 `\path{results/published_input_gaps.csv}` ("listed ... in") -> "a table in the data deposit" (or delete: caption of Table gaps already says it); `\ident{old_bs}` 0401:40; table headers 0401:52 (`new_full`, `call_only`, `old_bs`); 0401:43 "Phase 3 and 4 runs of November 2025 survive in the same way".
- 0402:6 "published labels follow from the published inputs"; 0402:11 Equation ref OK; 0402:18 "45 threshold sets of Figure S5"; 0402:22,28,49 table/figure headers with `jan2026_phase4a`, `call_only`, `old_bs`, `new_ex0dte`, `new_full` (6 keys in a header); 0402:49 "the pre-rebuild archive".
- 0403:4 none; 0403:15 `\ident{full_spy}`; 0403:22 caption "Phase 4A inputs"; 0403:66 caption "Phase 4A windows"; 0403:18 "Section S9".
- 0404:8, 16 `\ident{full_spy}`, `ex0dte_spy`, `bridge_jan`, `bridge_old`; 0404:10 "All 34,784 stored gpt-6-luna answers were parsed at the first attempt" (parsing detail; plus count duplicated with 03:109, 03:175).
- 0405:4, 8, 32, 39, 42, 44, 50: `\ident{new_full}`/`\ident{new_ex0dte}` x 12; 0405:39 "archive".
- 0406:6, 10 (list of seven arm keys), 24 (`\ident{ex0dte_spy}`); 0406:10 "listed in the result files of the repository (Appendix A)" -> "listed in the supplement"; 0406:19 "Section S5".
- 0407:4 "Phase 3 and 4 baselines"; 0407:24-26 table with `\ident{p3_2024}`, `\ident{p4_2020}`; 0407:6 "published o4-mini answers detect 181 of 223".
- 05:26 "alias gpt-6-luna has no dated snapshot, and we store the creation time of the model object and the response identifier" (API talk, but a reproducibility fact: keep as "the model is versioned by alias only"); 05:34, 36, 38, 40 `\ident{new_full}`, `new_ex0dte`, `full_spy`; 05:54 "Phase 3 and 4 baselines are replayed verbatim, including ... ten placeholder rows".
- 06: none.
- 07 Appendix A (entire section is repository/file-layout documentation; 15 `\ident`, 16 `\path`): `detections.csv.gz`, `windows.csv.gz`, `series_index.csv`, `runs.csv.gz`, `run_records.jsonl.gz`, `manifest.json`, `batch_<k>.json`, `input_<k>.jsonl`, `output_<k>.jsonl`, `tables/runs/`, `docs/papers/electronics/results/`, `provenance.yaml`, PostgreSQL schema `backups` and its four tables and view (07:17). Proposal: replace the appendix by a 4-5 line data-availability paragraph (what the deposit holds: inputs, labels, answers, provenance tables; what is withheld: vendor contract rows) and move the file-by-file description to the data README in the repository (rule 1, 8).

### 1c. Sentences about code, repository, parquet, scripts, database, earlier drafts, fixes (could move or be reworded)

| file:line | sentence topic | action |
|---|---|---|
| 01:10 | corrections page in the repository; "we will file one" | reword (notice stays, drop path) |
| 01:16 | endpoint returns model_not_found; table reloaded/rebuilt dates | reword to scientific cause; dates -> keep one |
| 01:32 | "The recap of the earlier design is limited to Section 3. Nothing that is reported as new here is reported as new in the companion paper." | filler / planning talk; cut or keep as one clause |
| 01:61 | "stores every input ... in result tables ... generated from" | software; move to data statement |
| 01:67 | Organization paragraph | cut (rule 6: announces what follows) |
| 03:5 | parquet files, database tables | reword/move |
| 03:73-74, 03:77-86 | reload, defect of earlier load, database team | reword (data-defect statement) or move |
| 03:89 | "loader code", "issue 24 of the database repository" | delete issue/code reference |
| 03:100 | "a build stops unless it reproduces the surviving batch file byte for byte" | move to documentation |
| 03:105 (parsing sentence) | JSON parsing fallbacks | move to documentation |
| 03:112 | "value of the project checklist" | reword |
| 03:164 | "run order, the budget and the cost of the backfills" in Supplement S2 | reword |
| 03:170-175 | whole storage paragraph, git, PostgreSQL, hashes, rebuild of tables | move to repository documentation; keep two sentences |
| 03:185 | "decisions log", jobs, UTC time | reword |
| 03:188 | AI assistant "wrote and ran the code of the pipeline" | duplicate of M:180; keep one |
| 0401:12 | csv path | delete |
| 0404:10 | "parsed at the first attempt" | move or cut (also in 03:109) |
| 0406:10 | "result files of the repository" | reword |
| 05:52 | "The raw option chains ... not deposited; the tables of the data deposit ... are the basis for reproduction" | duplicate of M:178 and 03:173; keep one |
| 05:54 | "replayed verbatim ... ten placeholder rows" | placeholder rows are a source-database artefact: reword "ten values that are source-database placeholders" |
| 07:6-17 | whole appendix | move to repository documentation; keep a short Data Availability |
| M:178 | `provenance/` folder name; "read-only extract" | reword; J branch has "accessed on 2 November 2026", "DOI added at submission", "terms permit this use" (J-only) |

---------------------------------------------------------------------------------------------------
## 2. Facts stated in more than one place (ARTICLE) and proposed single home

Rule 5: metric defined once in setup (Methods); data in one table + short paragraph; Results = question/result/reading; Discussion = insight, no repeated values; abstract/Conclusion may state the headline result once each (owner to decide whether abstract/conclusion count as "repeat"). The "home" below is where the number/claim lives; others become wording without the value, or are cut.

| # | fact / number | locations | proposed home |
|---|---|---|---|
| 1 | Published inputs held call leg only from 2023-09-29; defect, 565 days | M:123; 01:10; 03:73, 03:89; 0401:9; 0402:11; 05:60; 06:5 | Results 0401 (evidence); Methods keep one sentence of lineage; Intro keeps a plain statement of the problem |
| 2 | Rule: 100% on published (501/501) vs 12.0% (60/502) | M:123; 01:57; 0402:8; 0404:6; 0405:22, 50 (12.0%); 06:5; 05:10 | 0402 |
| 3 | Complete-series rates 10.3% (2024), 13.6% (2025) | 01:10; 0402:6, table 0402:39,41, fig caption 0402:49; 05:8; 0405:32 (10.3) | 0402 (table); Intro without values |
| 4 | Period shift -10.2 pp, interval -20.9 to 8.5, "5 points not ruled out" | M:123; 01:60; 0402:13; 05:8; 06:5 (5 places; also 04 S9) | 0402 (one place); abstract states conclusion only |
| 5 | Effective sample 29 to 42 / 7 episodes | M:123; 0402:8; 0405:34; 05:32 (also 05:32 repeats 502) | 0402; drop from abstract; 05:32 keeps statement without values |
| 6 | Bridge agreement 99.6%, kappa 0.993 on 1,412 windows | M:123; 03:112; 0403:6, table 0403:32-34; 0406:6 (99.6%); 05:60; 06:7 | 0403 (value); 03:112 gate only (definition of the gate) |
| 7 | Model follows rule 99.7% of 4,691 windows (kappa 0.985) | M:123; 0404:8; 0406:6; 05:16, 05:38; 06:7 | 0406 (fidelity) or 0404; 0404:8 and 0406:6 both give it |
| 8 | Dated vs relative labels: 180 vs 181 of 223, "no positive control", 69.1 pp | M:123; 01:62; 0407:6,8,10, table 0407:24-29; 05:18; 06:7 (also "no positive control" in 01:62, 0407:8, 05:18, 06:7) | 0407; Intro, Discussion, Conclusion keep one clause without counts |
| 9 | 39 call-only days before 2023-09-29; 332 of 911 windows; 46 verdicts; 2022 rate 32.3 -> 40.6 | 01:10 (full numbers); 03:73, 03:89; 0401:9, 0401:12, table 0401:27/34; 05:8 | 0401 (with Table gaps); Intro and Methods: one sentence without numbers |
| 10 | Counts of answers/requests/cost: 36,706; 35,833; 34,784; 1,121; 1,922; 10.02/10.16; 3,532 | 01:61 (36,706); 03:5 (36,706, 1,922); 03:11 (caption: 3,532, 10.16, 35,833, 10.02); 03:109 (35,833, 1,121, 34,784, 36,333); 03:128; 03:158 (35,833, 10.02); 03:164 (10.02, 10.16); 03:175 (35,833, 34,784, 36,706, 1,922, 1,121); 0404:10 (34,784); 07:8 (36,706) | One run-count table in Methods (data/setup) and one paragraph; delete the other 8 mentions |
| 11 | 38,592 windows; 39,027 rows | 03:5; 03:11; 03:21; 03:96; 07:9 | Methods windows paragraph once |
| 12 | 87 NYSE-flagged windows / 58 master-calendar windows / 29 windows spanning 2020-06-23 | 03:89, 03:100; 0401:6; 0405:34 (87); 05:34 | Methods 03:96 (flag definition) + 0401:6 one place; drop 03:89 and 03:100 repetition |
| 13 | Four days stay missing (2018-11-06, 2019-09-03, 2020-06-23, QQQ 2024-09-30) | 03:86; 05:34 (restated in full with all sensitivity numbers) | data paragraph in Methods; Discussion keeps one sentence |
| 14 | Same-day-expiry share 45.9% (2024), 22.1% (2019); 7.6%/3.6% gross | 0405:32, 0405:44 (22.1%); 05:10 | 0405 |
| 15 | 12.0% vs 14.7% (ablation) | 0405:22, 0405:32; 0401:40? (14.7 in 0401:40 is archive mean magnitude, unrelated); 05:10; 06:9 | 0405 |
| 16 | Mean |GEX| rose from $0.88B (2009) to $8.38B (2026) | 0405:42; 05:36 | 0405 |
| 17 | Mean |GEX| of baselines $31.24B vs $2.85B; windows $30.71B vs $2.56B | 0401:43 (31.24, 2.85); 0407:12 (31.24, 2.85, 30.71, 2.56); 05:18 (30.71, 2.56) | 0401 (description of the inputs); 0407 reading; 05 no values |
| 18 | Unit convention / thresholds (21 of 30 days, $5B, 5 flips) | 03:19; 0401? none; 0406:10-15 (restated with $5B); 0407:12 ($5 billion) | 03:19 only (definition) |
| 19 | Rounding: prompt rounds to 0.01B, rule uses unrounded values | 03:21; 03:105 ("`>`70%", ">$5B" wording); 05:30; 0401:9 (0.01B equality) | 03:21 |
| 20 | The prompt states the rule, so arms test rule-following, not recall vs reasoning | M:123; 01:4; 02:16; 0406:4; 05:16; 06:7 (also 01:59, 0407:12 "any model that follows the criteria") | one statement in Methods/Setup ("what the arms test"), one in Discussion; remove from abstract detail, Intro:4 and Related Work:16, Results 0406:4, Conclusion |
| 21 | o4-mini retired / hosted models can disappear | 01:4?, 01:16; 02:23; 03:105 | Intro motivation once |
| 22 | Companion paper repeats seven arms with open-weights models; the deposit holds those answers | 01:16; 03:5; 05:26; 06:11; 07:6 (5 places, each with "seven of the arms ... local hardware" in 01:16, 06:11, 07:6, 05:26) | one sentence in Intro; a citation elsewhere |
| 23 | No correction filed with publishers | M:123; 01:10; 06:7 | 01:10 (Relation to published results) and Abstract one clause; delete from Conclusion |
| 24 | GEX label is not a measured dealer position / not a price regime; dealer side imputed | 02:7; 02:9; 03:21; 05:26; 05:40; 05:49; 06:9; (also 0402:11) | one: Methods (definition) + Discussion Threats |
| 25 | QQQ/IWM floor effect from fixed dollar thresholds | 03:21; 03:121; 05:36 | Methods once (also covered in Supplement S3) |
| 26 | AI-assistant statement | M:180 (acknowledgments); 03:188 (Methods) | D-37 asked for both; owner to decide whether the Methods copy is dropped (MDPI wants it declared; arXiv needs one) |
| 27 | Overlapping windows (stride one, 29 of 30 days) -> Wilson intervals optimistic | 03:100; 03:180; 0402:8; 0402:49 (caption); 0403:66 (caption); 0404:16 (caption); 05:32 (full paragraph) | Methods Statistics once; captions: one clause "intervals ignore overlap" |
| 28 | Quarter-block bootstrap definition, p-value floors 5.0e-4, 1/k^k | 03:180-182; 0402:13; 0405:44; 0407:8 | 03:182 once; Results refer to "the bootstrap p" |
| 29 | Test-retest 99.3% (kappa 0.985), 11 windows differ | 0403:15, table 0403:52-53, caption 0403:66; 03:112 (kappa 0.98 vs first pass); 05:43 | 0403 |
| 30 | Later-date repeats 98.0%/99.0%; 6 and 2 differ | 0403:18, table 0403:57-58; 03:109 (300 and 200 requests); 03:128; 05:43 | 0403 |
| 31 | 60 departures from rule in 7 arms; 41 flips; 52 near thresholds; flips undercounted 6.0% | 0406:10-19; 05:16 (60, seven, 52); 05:45 (6.0%) | 0406 |
| 32 | Persistent-sign shares 52.1% (2008-13), 12.0% (2024-25), etc. | 0405:39, 0405:42; 0402/05 | 0405 |
| 33 | Detection signs: 60 detections 30 positive / 30 negative | 0402:11; 05:8 | 0402 |
| 34 | Summary of the six contributions and six RQs restate the Results with numbers | 01:57-62 (values 12.0%, 36,706, -10.2, 180/181) ; 01:37-46 | cut numbers from Contributions; Contributions largely duplicates the new-elements list 01:23-31 (two lists of "new elements") |
| 35 | Intro:4 states the question, then 01:34-46 states six RQs, then 01:48-62 six contributions; plus abstract: same content 4 times | 01:4, 01:23-31, 01:37-46, 01:57-62 | one RQ list (one sentence each) per rule 3; drop "Contributions" or merge |
| 36 | Section pointers "Section X reviews ..." (Organization) | 01:67 | cut (rule 6); roadmap of RQ->section at 01:46 also cut |
| 37 | Black-Scholes gamma on integer day counts for the archive | 03:45, 03:62, 03:79, 03:91; 0401:40 | Methods table only |
| 38 | Data defect timeline (put-less raw table reload) | 03:73; 03:79-83; 03:89 | Methods one paragraph |
| 39 | Post-publication period definition (194 windows, 165 entirely 2026; 2026-10-09) | 03:98; 0405:8 (caption); 0405:50; 05:47 | Methods 03:98 |
| 40 | Cboe move 2026-10-12 | 03:84; 0405:50; 05:28 | Methods |

Notes. (i) Rows 1-9 are the headline numbers repeated between Abstract, Introduction (01:10, 01:57-62), Results, Discussion (05:8-10, 05:16-18, 05:60) and Conclusion (06:5-9); the Discussion in particular restates values from Results in almost every paragraph (05:8, 05:10, 05:16, 05:18, 05:34, 05:36, 05:38, 05:43, 05:45). (ii) Rule 7: moving these changes no number; each deletion must leave one sentence carrying the claim.
(iii) Two figure/table captions carry "Read this figure as" paragraphs with numbers already in the text (0401:76, 0402:49, 0403:66, 0404:16, 0406:24, 03:11): candidates for cut or reduction.
(iv) Unsure: whether the abstract/conclusion are exempt from rule 5; I counted them as allowed one statement each.

---------------------------------------------------------------------------------------------------
## 3. References (ARTICLE)

references.bib has 45 entries. Article cites 41 keys; 4 entries are uncited by Paper A (openai2025gptoss, grattafiori2024llama3, yang2025qwen3, kwon2023vllm: the open-weights models, evidently for Paper B). The supplement cites none (`\cite` count 0). So today: 41 cited; 13 are older than 2015 (by bib year). Limit 40 (45 with reason): 41 is one over; the 4 uncited entries should leave this paper's bib (rule 8: keep them in the repository for Paper B).

Years are the `year` field of the bib entry (key year differs for four: nystrup2020regime=2018, fishman2023gamma=2020, dim2023odtes=2024, mccoy2023embers=2024; keys could be renamed).

| key | year | cited at (file:line) | supports | <2015 | proposal |
|---|---|---|---|---|---|
| mcnemar1947note | 1947 | 03:180 | exact McNemar test | yes | keep: pivotal, original definition of the paired test used in Methods |
| cronbach1955construct | 1955 | 02:21 | construct validity | yes | keep: original definition of the concept the subsection is built on (or drop if the subsection is cut) |
| cohen1960coefficient | 1960 | 03:180 | Cohen's kappa | yes | keep: original definition of the agreement statistic |
| black1973pricing | 1973 | 03:62 | Black-Scholes gamma of archive series | yes | keep only if the archive series stays; pivotal (source of the model); else drop |
| grossman1988liquidity | 1988 | 02:7 | market makers supply immediacy | yes | drop (background, not pivotal) |
| hamilton1989new | 1989 | 02:9 | regime-switching models | yes | keep as the original regime-switching model, or drop and rely on nystrup2018 |
| kunsch1989jackknife | 1989 | 03:180 | block bootstrap | yes | keep: original block-bootstrap source used in Methods |
| frey1997feedback | 1997 | 02:7 | hedging feedback on volatility in models | yes | drop |
| newcombe1998interval | 1998 | 03:180 | Newcombe-Wilson difference interval | yes | keep: source of the interval used |
| brown2001interval | 2001 | 03:180 | Wilson interval | yes | keep: source of the interval used |
| ang2002regime | 2002 | 02:9 | regime-switching in asset allocation | yes | drop |
| ni2005stock | 2005 | 02:7 | option-expiration price effects | yes | drop |
| garleanu2009demand | 2009 | 02:7 | end-user demand moves option prices | yes | drop |
| nystrup2020regime | 2018 | 02:9 | regime detection | no | keep or drop (background) |
| fishman2023gamma | 2020 | 02:7 | practitioner definition of GEX | no | keep (only source of the GEX figure besides spotgamma); grey literature, owner to decide |
| ribeiro2020beyond | 2020 | 02:14 | CheckList behavioural tests | no | keep |
| baltussen2021hedging | 2021 | 02:7 | option hedging and intraday momentum | no | keep |
| spotgamma2021 | 2021 | 02:7 | practitioner GEX | no | keep or merge with fishman (grey literature) |
| anderegg2022impact | 2022 | 02:7 | negative gamma in FX options | no | keep |
| wei2022chain | 2022 | 02:14 | chain-of-thought | no | drop (generic; not needed) |
| kojima2022large | 2022 | 02:14 | zero-shot reasoners | no | drop (generic) |
| lopez2023can | 2023 | 02:14 | LLM return prediction | no | keep (finance LLM approach) |
| kapoor2023leakage | 2023 | 02:23 | ML leakage reproducibility | no | keep |
| cboe2024zero | 2024 | 02:9 | 0DTE growth | no | keep (one of the 0DTE sources) |
| dim2023odtes | 2024 | 02:9 | 0DTE trading and gamma risk | no | keep |
| horvath2024clustering | 2024 | 02:9 | model-free regime clustering | no | keep (one regime approach) |
| xiao2024tradingagents | 2024 | 02:14 | multi-agent LLM trading | no | keep (LLM finance approach) |
| mccoy2023embers | 2024 | 02:14 | accuracy depends on training-text probability | no | keep |
| dong2024generalization | 2024 | 02:14 | data contamination | no | keep |
| glasserman2024lookahead | 2024 | 02:14 | anonymised headlines | no | keep (closest prior test) |
| merrill2024timeseries | 2024 | 02:16 | LLMs struggle with time series | no | keep |
| chen2024chatgpt | 2024 | 02:23 | hosted model behaviour changes | no | keep |
| regan2025obfuscation | 2025 | 01:21; 02:14 | the authors' obfuscation test (BigData) | no | keep (cited twice: 01:21 and 02:14; rule: once) |
| adams2025zerodte | 2025 | 02:7; 02:9 | 0DTE dampens volatility | no | keep (cited twice in 02: once) |
| cboe2025spx0dte | 2025 | 02:9 | 0DTE share | no | drop or merge with cboe2024zero |
| lopezlira2025memorization | 2025 | 02:14 (twice, same line) | memorisation of economic forecasts | no | keep (cited twice on one line: once) |
| wu2025anonymization | 2025 | 02:14 | anonymisation loses information | no | keep |
| atil2025nondeterminism | 2025 | 02:23 | non-determinism of LLM settings | no | keep |
| regan2026regimes | 2026 | M:115; 01:10, 01:21; 03:19, 03:119, 03:182 | AIAI paper (own) | no | keep; cite once in Intro, Methods only where the rule's source is defined (03:19) |
| regan2026jrfm | 2026 | 01:10, 01:21; 03:19, 03:119, 03:182 | JRFM article (own) | no | keep; same |
| regan2026openweights | 2026 | 01:16; 03:5; 05:26; 06:11; 07:6 | companion paper | no | keep; cite once (Intro) |
| (uncited) openai2025gptoss, grattafiori2024llama3, yang2025qwen3, kwon2023vllm | 2025/2024/2025/2023 | none | open-weights model/software for Paper B | no | not for this paper's bib |

Counts. Total cited = 41; older than 2015 by bib year = 13 (mcnemar1947, cronbach1955, cohen1960, black1973, grossman1988, hamilton1989, kunsch1989, frey1997, newcombe1998, brown2001, ang2002, ni2005, garleanu2009).
Proposed drops: grossman1988, frey1997, ang2002, ni2005, garleanu2009 (5 pre-2015 background), wei2022chain, kojima2022large (generic), cboe2025spx0dte (redundant) = 8 drops; plus optional: hamilton1989 (if nystrup kept), black1973 (if the archive series is removed from the article), cronbach1955 (if "construct validity" subsection shortens), spotgamma2021 (grey literature duplicate of fishman). Remaining after the firm drops: 41 - 8 = 33 (optional drops would lower it to 29 to 32). Pre-2015 that remain: mcnemar1947, cohen1960, kunsch1989, newcombe1998, brown2001 (statistical sources, "method source where defined" under rule 4) plus black1973, cronbach1955 and hamilton1989 as owner's choice = 5 to 8.
Doubled citations to resolve under rule 4 (once only): regan2025obfuscation (01:21, 02:14), adams2025zerodte (02:7, 02:9), lopezlira2025memorization (02:14 twice), regan2026regimes/regan2026jrfm (6 and 5 places), regan2026openweights (5 places). Methods cites statistical sources (03:62, 03:180) in a way that is allowed; the own-paper citations in 01:10, 01:21, 03:19, 03:119, 03:182 and M:115 are the over-repetition.
Journal limit: MDPI sets no reference cap in the template that I could check; unsure.

---------------------------------------------------------------------------------------------------
## 4. Terms a reader outside finance/options would not know

First use is the first non-comment occurrence in reading order (abstract, then 01...). "Defined?" = whether that first use explains the term.

| term | first use | defined there? | where defined (if later) |
|---|---|---|---|
| dealer(-gamma) | M:94 title, M:123 | no | 02:7 ("market makers ... hedge option books") partly; never defined in plain words in the Intro |
| gamma exposure (GEX) | M:123 | acronym only | 02:7 describes ("practitioners summarise"); formula 03:28 |
| gamma (option Greek) | M:94 | no | 02:7 mentions "the gamma of the book"; never defined (second derivative of option value w.r.t. price) |
| option leg / call leg / put leg | M:123 | no | 01:4 "call leg and the put leg of the options chain" (no definition of call/put) |
| options chain | 01:4 | no | never |
| call / put | M:123 (call), 01:4 | no | eq. 03:29 sign convention only |
| open interest (OI) | M:197 (abbrev.), 02:7 | yes at 02:7 ("how many contracts are open") | |
| strike | not used in article text (SQL/supplement only) | n/a | |
| expiry / expiration / same-day expiry / 0DTE | M:126 keyword, 01:16 | 0DTE defined 01:42 (RQ4) | 02:9 repeats |
| contract(s) | 03:32 | no | |
| delta-neutral / hedging | 02:7 | no | |
| market makers / immediacy | 02:7 | partly | |
| net GEX sign / positive vs negative regime | 03:19 | partly (eq. gives sign) | |
| underlying (price), spot | 02:7; 03:32, 03:67, 03:86 | no | |
| SPY, QQQ, IWM, ETF | 01:27 | ETF expanded, SPY/QQQ/IWM described in parentheses | |
| S&P 500, Nasdaq-100, Russell 2000 | 01:27 | named only | |
| Black-Scholes gamma, implied volatility, interest rate/dividend | 03:62, 03:65 | no | |
| volume-weighted open-interest notional | 03:121 | no | |
| 0.01B precision ("B" = billions of dollars) | 03:21 (0.01B), 03:43 | "$ billion" elsewhere; "0.01B" never defined | |
| master calendar / NYSE calendar / trading day | 03:96 | partly | |
| realised volatility, price path, near the money | 05:49 | no | |
| volatility episode (2018), financial crisis | 0405:39 | no | |
| Cboe, Alpha Vantage (vendors) | 03:65, 03:84 | named, role stated | |
| regime (market regime) | M:94, 01:4 | in 03:19 as three criteria; the concept "regime" is not defined for a non-finance reader | |
| low conviction / transitional | 03:19 | defined by rule | |
| persistence / stability / magnitude criteria | 03:19 | yes | |
| stride one | 01:60 | not before 03:96 | |
| non-overlapping subsample, moving-block bootstrap | 01:60 | method named; defined 03:180-182 | |
| structured-output / strict JSON schema, Batch API, reasoning effort | 03:105 | no (LLM terms for field reviewers, fine) | |
| posting date / "Day T-29" labels | 03:98 | yes | |
| dated vs relative labels | M:123 | not defined | 03:119 |

Terms with no definition anywhere: gamma, call, put, option chain, delta-neutral, spot, implied volatility, "0.01B".

---------------------------------------------------------------------------------------------------
## 5. Structure check

### Abstract (M:123, 198 words; MDPI limit 200)
Current order: (1) obfuscation defined ("Temporal obfuscation removes dates and tickers ..."), (2) earlier work (rise after 2023) = prior claim, (3) re-run on complete inputs; published inputs had call leg only; supersedes (no correction filed), (4) bridge o4-mini to gpt-6-luna, two baselines rerun, (5) results with numbers, (6) rule-following statement, (7) shift -10.2 (interval, effective windows), (8) dated vs relative: no detectable difference.
Against rule 2 (problem -> why it matters -> what is missing -> what the paper presents -> results -> meaning): problem is only implied (a model labelling regimes may be recalling), no sentence says why it matters (why validation of LLM financial reasoning needs sound inputs); the "missing" (inputs unchecked, model retired) is mixed into the prior-results sentence; "what the paper presents" and "results" are interleaved; meaning is one clause ("tests rule-following, not recall").
Model names: o4-mini, gpt-6-luna (both). Domain terms not defined: dealer-gamma regimes, gamma exposure (GEX), option legs / call leg, SPY, "relative labels", "baselines", "moving-block interval", "nominal rule". Test statistics and counts: "501 windows", "60 of 502 (12.0%)", "63 (12.5%)", "99.6% (kappa 0.993)", "99.7% of 4,691 windows", "-10.2 points", "moving-block interval -20.9 to 8.5", "29 to 42 effective windows", "180 against 181 of 223", "a rise of 5 points". Seed counts: none. Journal-only: none in abstract.

### Introduction (01)
Structure now: an opening paragraph (01:4, one paragraph: problem + what this article asks + a rule-following caveat), then five subsections: Relation to the Published Results (01:6-10, 1 paragraph, heavy numbers), Motivation: Data-Definition Drift and Model Retirement (01:12-16, 1 paragraph), Relation to Prior Work (01:18-32, 2 paragraphs plus a six-item list), Research Questions (01:34-46, 1 lead sentence + 6 RQs + 1 paragraph mapping RQs to sections), Contributions (01:48-62, six contribution items with numbers), Organization (01:64-67, 1 paragraph). Total running text: 1 + 1 + 1 + 2(+list) + 1(+list) + 1(+list) + 1 = 8 paragraphs plus three lists.
Against rule 3: does not have the four paragraphs. (1) problem: present in 01:4 (but mixed with the article's questions). (2) two or three recent approaches and their limits: absent from the Introduction; prior approaches (LLM finance tests, anonymisation, regime detection) are in Related Work 02:7-16. (3) motivation: 01:16 plus 01:10 (but is about this paper's own data drift, not approaches). (4) approach, evaluation and overall result: 01:4 end, 01:57-62 (contributions with numbers), no single overall-result sentence. Then research questions: six RQs (01:39-44), each a question but not strictly one short sentence; RQ1 has two clauses ("Which daily series ..., and how do ...?"), RQ4 includes a definition ("zero-days-to-expiration (0DTE), i.e. same-day-expiry, gamma"), RQ6 is long. Contributions (six) and the "new elements" list (six items at 01:23-31) duplicate each other and the RQs (see section 2 rows 34-36). Organization paragraph 01:67 is an announcement (rule 6).
RQ list now: RQ1 (inputs and deterministic labels on complete series), RQ2 (gpt-6-luna reproduces o4-mini labels), RQ3 (model follows input series and stated criteria), RQ4 (share of persistence signal in 0DTE gamma), RQ5 (2008-2019 and 2026), RQ6 (2024-versus-2020 contrast with relative labels).

### Other structure notes
- Section order: 1 Introduction, 2 Background and Related Work, 3 Methods (8 subsections: criteria, series, provenance, windows, model protocol, arms, storage, statistics), 4 Results (7 subsections), 5 Discussion (What survives, What the model tracks, Threats, Implications), 6 Conclusions, Appendix A. Methods contain results-like items (03:112 bridge result kappa 0.99; 03:109 cost and parse stats; 03:182 chain 3 of 17 windows result; 03:89 evidence); Results 0401 carries data description (published inputs; Methods 03:73-89 duplicates).
- Related Work begins with GEX background that the Introduction never defines; 02 is the right place for the "recent approaches" content that the Introduction needs (rule 3 says references are cited in Introduction or Related Work, once).
- Journal-only text (J): M:178 else-branch (access date, "DOI is added at submission", "terms permit this use"), 05:60 else-branch (Special Issue sentence). No other \ifpreprint in the parts.

---------------------------------------------------------------------------------------------------
## 6. SUPPLEMENT (summarised by part; counts are non-comment lines/tokens)

| part | content | lines | \ident | \path | \texttt | main rule problems | representative lines |
|---|---|---|---|---|---|---|---|
| Regan_Xie_Electronics_Supplement.tex | wrapper, registry | 48 | 0 | 0 | 1 | build/file talk | |
| S1_Series_SQL | six SQL listings (old_bs, new_full, new_ex0dte, intraday_late, derived), "what the stored values rest on" | 191 | 29 | 11 | 11 | whole part is code (SQL) and database names; no `\cite` anywhere in the supplement | S1:1 title "Series Definitions in SQL"; S1:8,30,50,77 headings with `\texttt{old\_bs}` etc.; S1:6 "run on 2026-10-28 on the authors' PostgreSQL database"; S1:75 "the pipeline's statement also takes the spot from `gex.spot_fill_log`" |
| S2_Run_Ledger | run ledger tables (batch IDs, tokens, cost), run order, database additions of 2026-11-03 | 97 | 9 | 50 | 0 | run identifiers as `\path` (50), cost/budget, database additions | S2:18-21 `\path{bridge_jan_gpt-6-luna_batch_20261029T203742Z_c0}` ...; S2:91 "Run Order, Pilot and Budget"; S2:97 "Database Additions of 2026-11-03" |
| S3_Cross_Asset | QQQ/IWM replication, floor effect, scaling | 73 | 23 | 0 | 0 | arm keys; one decision-log style mention (S3:6) | S3:6 "The floor effect is complete ..." |
| S4_Intraday | intraday check | 31 | 3 | 0 | 0 | few | |
| S5_Fidelity | fidelity table by arm | 38 | 22 | 0 | 0 | arm keys in the table | |
| S6_Prompt | prompt text, output schema, request body, API config (6 listings) | 284 | 21 | 3 | 7 | code (JSON schema, request body), `\texttt{gex\_data\_table}` placeholder, `\ident{MechanicsPromptBuilder...}` style names (S6:12 refers to a class by name), field names | S6:12 "The prompt text is the output of \ident{Mech..." ; S6:20 `\path{/v1/chat/completions}`; S6:34 `\texttt{\{gex\_data\_table\}}`; S6:203 Output Schema; S6:268 Request Body |
| S7_Tables | per-year tables | 103 | 20 | 2 | 0 | series keys in headers | S7:6 |
| S8_Detail | published-input detail, scope checks, calendars, flagged windows | 124 | 40 | 1 | 0 | most identifiers per line (40); calendars/flags detail | S8:98 "Calendars, Flagged Windows and the Table of Windows"; S8:101 Hurricane Sandy gap |
| S9_Stored_Analyses | eight further analyses added after the runs | 246 | 8 | 3 | 0 | "added after the model runs, on 2026-11-24" (process talk, S9:7); reference to Methods paragraph by name | S9:7; S9:254 "Later-Date Repeats of the Hosted Model" |

Supplement totals: 1,235 non-comment lines in S1-S9; about 175 `\ident` tokens and 70 `\path`/`\texttt` tokens; zero `\cite`; 16 listings (S1: 10, S6: 6 by line match). Under rule 1/8 the SQL listings (S1), run-id ledger (S2) and request/response body (S6) are "detail that only a re-run needs" and belong in repository documentation as labelled extra material; the supplement text can keep the scientific definition of each series in words. No supplement part contains a reference list issue (it cites nothing).

---------------------------------------------------------------------------------------------------
## 10-line summary
1. Article: 196 `\ident` tokens (66 distinct: 11 series keys, 20 arm keys, about 35 field/setting/table names) and 38 `\path` tokens; 03 Methods has 112/20, Appendix A (07) is a file-by-file repository description (15/16); Phase 3/4/4A appears 26 times.
2. One plain name per identifier is proposed in 1a; collision risks: complete vs without-same-day-expiries vs call-only vs Black-Scholes series, and arm vs series (full_spy/new_full), bridge_jan/jan2026_phase4a/r1_o4mini, obf vs dated baselines.
3. Software/draft talk concentrates in Methods "Provenance" (03:70-91), "Storage and Reproducibility" (03:167-175), "Order of the analyses" (03:185), the Intro "Relation to the Published Results" (01:10), and Appendix A (07); issue number 24 at 03:89 and the corrections path at 01:10 are the only explicit issue/path in prose.
4. Repetition is heavy: the 100% vs 12.0%, -10.2 pp interval, 99.6%/kappa 0.993, 99.7%, 180/181 and "no positive control" statements appear 4-7 times each (Abstract, Intro, Results, Discussion, Conclusion); run/cost counts appear 10 times; companion-paper sentence 5 times; AI-assistant statement twice (M:180, 03:188). 40 repeated facts listed in section 2.
5. References: 45 in the bib, 41 cited, 4 uncited (Paper B models), 13 pre-2015; proposed drops 8 firm (5 pre-2015 background, 2 generic CoT, 1 redundant Cboe) -> 33 left, up to 5 optional more drops; pre-2015 keeps: McNemar, Cohen, Kunsch, Newcombe, Brown (statistical sources defined in Methods), plus Black-Scholes/Cronbach/Hamilton at owner's choice.
6. Several works are cited more than once (own papers 5-6 times, regan2025obfuscation, adams2025zerodte, lopezlira2025memorization).
7. Undefined for a non-finance reader: gamma, call, put, option chain, delta-neutral, spot, implied volatility, "0.01B", regime; defined at first use: open interest (02:7), 0DTE (01:42), ETF (01:27); "strike" never appears.
8. Abstract (198 words) has the order data-claim -> re-run -> results -> caveats; it lacks a "why it matters" and a "gap" sentence, contains both model names, nine counts/test statistics (incl. kappa, interval, effective windows) and undefined terms (dealer-gamma, GEX, call leg).
9. Introduction has one opening paragraph plus five subsections (8 paragraphs, 3 lists), not the four paragraphs of rule 3; prior approaches are in Related Work; six RQs are present but several are multi-clause; Contributions (01:48-62), the "new elements" list (01:23-31) and the Organization paragraph (01:67) duplicate each other and the abstract.
10. Supplement (1,235 lines): S1 (SQL), S2 (run ids, ledger), S6 (schema/request body) are code-level and fit "extra material in the repository"; S3, S5, S7, S8 are identifier-heavy but scientific; S9 states analysis dates; it cites nothing. Nothing in this file was edited in the repository.
