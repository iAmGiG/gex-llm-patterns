# Paper B work lists (issue #318, read-only). Source: docs/papers/openweights/latex/
Line numbers are those of the .tex files (comment lines excluded from scope). "Main" = Regan_Xie_OpenWeights.tex. Paper B is a draft/preprint (\preprinttrue, Main:37).
Measured: 22 bib entries, all cited; 3 older than 2015 (cohen1960, kunsch1989, mcnemar1947); abstract ≈ 200 words; \ident{} occurrences in article: 41 lines (Main:68 is the macro definition); \texttt{} in the article: only revision hashes in Table 1 (03_Methods:32-38).

---------------------------------------------------------------------
## 1. Code names, paths, issue numbers, software/draft talk (ARTICLE)

### 1a. Table of distinct identifiers (article only; supplement uses the same ones)
| Identifier | Occurrences (file:line) | Count | Proposed plain name |
|---|---|---|---|
| bridge_jan | 03_Methods:59,66,72; 04_01:10,20; 04_02 (none by key); 04_07:12,21-24; 04_08:11; 04_06:25 | ~10 (\ident) | "published-inputs set" (1,476 windows of the published run). Define once in Methods "Arms" |
| full_spy | 03:59; 04_01:10,21; 04_03:8; 04_06:26 | 6 | "complete series" (4,691 windows). Already the prose term; use it everywhere |
| ex0dte_spy | 03:59; 04_01:22; 04_06:27 | 3 | "complete series without same-day expiries" |
| p34_obf_2024 / p34_dated_2024 / p34_obf_2020 / p34_dated_2020 (+ wildcards p34_obf_*, p34_dated_* at 03:59) | 03:59; 04_01:23-26; 04_04:19; 04_06:28-31 | 2-3 each | "2024 baseline, relative day labels", "2024 baseline, dated", "2020 baseline, relative day labels", "2020 baseline, dated" (the four 223-window baseline samples) |
| oss_ / llama_ / qwen_ prefixes, oss_full_spy | 03:59; 04_02:8; 04_06:10 | 4 | drop; say "the arms of gpt-oss-20b" etc. |
| llamarf_*, llamarf_ ; osst0_, osst0_bridge_jan ; llamat0_, llamat0_bridge_jan | 03:59,72 | 6 | drop; name the variants by what they change: "reasoning-first variant", "temperature-0 control" |
| model labels llama-3.1-8b-instruct-rf, gpt-oss-20b-t0, llama-3.1-8b-instruct-t0 | 03:72 | 3 | drop (delete "carry their own model labels so that they never mix with them" -> software talk) |
| Schema fields regime_detected, reasoning, regime_type, positive_days, negative_days, sign_flips, avg_magnitude_billions, persistence_pct, confidence | 03:47; 07:8,13,14 | 3 each in the appendix + 2 in 03:47 | see 1c |
| reasoning_effort, medium | 03:13 | 2 | "reasoning effort set to medium" (plain words, no typewriter) |
| temperature (setting) | 03:72 | 1 | "temperature 0" |
| generation_config.json | 03:23 (Table 1 caption), 03:53 | 2 | "the generation defaults published with each model" |
| model_not_found | 01:10 | 1 | "its endpoint reports the model as not found" or just "can no longer be called" |
| \texttt revision hashes 6cee5e81, 0e9e39f2, b968826d | 03:32-38 | 6 | keep as hashes in a plain table cell (a revision identifier is data, not code); drop typewriter or move to the Supplement table S11 which already has full hashes |
| decision labels D-33, D-34, D-32 | 03:72; 04_04:5; 04_06:8; 04_07:12 caption; (Fig/Table captions) | 6 | delete label; say "the reasoning-first run", "the temperature-0 control", "the amended protocol" |

Supplement also carries ident (S1: 8 lines, S2: 38, S3: 2, Supplement.tex: macro) plus \path{} of repository and module names (see section 1e).

### 1b. Line-by-line list (article)
| file:line | Item | Plain replacement |
|---|---|---|
| Main:36-49, 78, 85-86, 155-157 etc. | \ifpreprint patch code, figure macros | not text; ignore (macros) |
| Main:68 | \ident macro | delete macro once no ident remain |
| Main:114 (abstract) | model names, kappa, counts (see section 5) | see 5 |
| Main:155 | "Tables S1–S3 ... engine settings" supplementary note | fine (describes content), no change |
| Main:165 | "All code, the condensed per-window tables and the result files are available at github.com/iAmGiG/gex-llm-patterns" | repository URL is allowed in data statement; wording "condensed per-window tables and the result files" = file talk, acceptable in Data Availability only. Journal branch (\else) says "DOI is added at submission" = journal-only |
| Main:167 | "run ... with vLLM" in acknowledgments; "Anthropic's Claude to write and run the analysis code..." | AI statement is mandated by D-37/MDPI; keep. "vLLM" duplicates Methods; delete here |
| 01:10 | "its endpoint returns \ident{model_not_found}" | "can no longer be called" |
| 01:10 | "A companion paper, called Paper A below" | OK; but "a number of Paper A is always labelled as such" is meta-talk: delete or move to Methods |
| 01:17 | "stored requests ... as long as the weights, the engine and a GPU exist" | plain; OK |
| 01:26-32 caption of Fig 1 | "Reproduction ladder ... GPU hours are engine time summed" | OK; duplicates Methods |
| 01:39 | "a fixed engine version and seed" | plain |
| 01:43 | "Every request and answer is stored and goes into one data deposit with Paper A" | data-availability talk; move to Data Availability statement only |
| 02:12 | "We therefore store the engine version, the seed ..." | method detail, move to Methods; fine as sentence about design |
| 03:7 | "It is byte-pinned: this paper rebuilds no request but reads the stored batch inputs of Paper A" | "Every model receives exactly the text that the hosted models received" (drop "byte-pinned", "stored batch inputs") |
| 03:13 | "request body ... response format, \ident{reasoning_effort} = \ident{medium} ... No temperature, top-p, top-k or seed is sent ... tolerant second attempt and a last fallback that extracts the object from free text, and the parse status of each answer is stored" | scientific: reasoning effort medium; no sampling parameter set; keep. "parse status stored", "tolerant second attempt/fallback" = software; shorten to "answers are read as JSON; a retry at 8,000 tokens ..."; move parser detail to repository docs |
| 03:13 | "the chat template of Qwen3 does not use it, and the field is sent anyway" | software detail; repository docs |
| 03:19 | "offline batch runner of vLLM 0.32.0 ... PyTorch sampler ... one worker runs per GPU and claims chunks ... GPUs are shared and have no scheduler ... engine takes 22% of GPU memory (27%-45% ...) which sets the cache and batch size ... are stored with every run (Table S11)" | keep: model, precision, GPU type, engine+version, seed (needed to repeat). Move to repository docs: worker/chunk claiming, scheduler talk, memory share (already in Table S11) |
| 03:23 | caption: "\ident{generation_config.json}, which vLLM applies when a request sends none" | "default sampling values published with each model, which the engine applies when none is sent" |
| 03:47 | "boolean verdict \ident{regime_detected} first, free-text \ident{reasoning} last. vLLM applies the schema by constrained decoding" | "the verdict field is first and the reasoning field last" (see 1c). "constrained decoding" is a method term, keep |
| 03:53 | "visible in the vLLM log of each run; not stored in the run metadata of the runs of the three models, and we read them from repository files and logs. The variants record what they send" | software/bookkeeping talk about metadata; reword to "the sampling values are those published with each model" and put the limitation once in Limitations (05:32 (iii)) or delete; the run-metadata story belongs in repository docs |
| 03:59 | arm keys, "the prefixes oss_, llama_, qwen_", "ISO dates" | plain names (table 1a). Delete the prefix sentences (03:59 last sentence and 2nd to last) |
| 03:66 | "Two reference columns of the tables are not results of this paper" | "tables"/"columns" talk is fine; keep as "Reference values from Paper A are labelled as such" |
| 03:72 | "decision D-33", "(D-34)", model labels, arm keys, "These runs record ... in their run metadata; the runs of the three models above do not", "two chunks did not start at first because two workers had chosen the same GPU; they were run later" | delete label talk, run-metadata sentence and the GPU-collision sentence (pure software/operations; repository docs) |
| 03:78 | "script compares the numbers of this article with the result files" (03:81 paragraph) | software; delete from paper (keep AI-use sentence only) |
| 04_01:5 | none code | fine |
| 04_01:10 caption | ident arm keys; "stored verdicts" | plain names |
| 04_02:5 | "published inputs are a fixed set of requests here; Paper A documents what they contain" | ok |
| 04_02:8 | "closes the reasoning field with a typographic quotation mark followed by control tokens of the model, so that no parser recovers the object (Table S4)" | "parser" ok; trim to "malformed output" |
| 04_02:8 | \ident{oss_full_spy} | "the complete series" |
| 04_04:5 | "decision D-32, disclosed ... the cap was kept by design after the gate failed" | delete "decision D-32"; keep protocol amendment in one sentence (the pilot gate fails, protocol amended) |
| 04_04:19 caption | \ident{p34_obf_2020} | "the 2020 baseline with relative labels" |
| 04_06:5 | "On 2026-11-08, after the 40-window pilot, ... That run is outside the stored arms ... its answers are kept with the deposit and not in the result tables" | date and "stored arms/result tables/deposit" = bookkeeping; reword "In a first exploratory pass on 40 balanced windows ..." and move storage note to repository docs |
| 04_06:8 | "The full run (decision D-33)" | "The full run" |
| 04_06:10 | \ident{llama_} arms | "the verdict-first arms" |
| 04_06 caption 14 | "(stored arms) ... (run D-33)" | "verdict first" / "reasoning first" |
| 04_06 table 25-31 | arm keys | plain names |
| 04_07:5 | "same job" (engine run), "(Section methods:repeats)" | ok but "job" = software; say "in the same batch run" |
| 04_07:8 | "temperature 0 in every request", "24 answers reached 4,000 tokens ..." | ok |
| 04_07:12 caption | "(\ident{bridge_jan}, ...)", "(run D-34)" | plain name, delete label |
| 04_08:11 caption | arm key; "process seconds, including the start of the engine" (04_08:7) | acceptable as method detail; arm key plain |
| 04_08:7 | "(the totals of the abstract count the three models only; ...)" | meta-talk about the abstract; delete |
| 05:32 (iii) | "not stored in the run metadata of these runs; ... they come from the repository files and the engine logs; the variants record the sampling they send, the three models do not" | software/bookkeeping; reduce to "sampling defaults were read from the model repositories, not recorded per request" |
| 05:26 | "at the repository defaults" | "at the models' default sampling" ("repository" = software ambiguity) |
| 07:8 | "strict JSON schema ... vLLM decodes the fields ... deposit holds every request ... Section S6 of the companion Supplement" | OK; "the deposit holds every request" is data talk |
| 07:13-14 | arm key \ident{llamarf_*}, decision D-33 | "the exploratory run of 40 windows and the full reasoning-first run" |
| 07:17 | "the reasoning parsers of vLLM separate it" | "the engine separates it" or delete |

### 1c. Schema field names: object of study or not?
- The *order* of the verdict field and the reasoning field is the object of study (RQ3, 04_06, 05:26). The *names* are not: describe as "the verdict field", "the reasoning field", "the count fields".
- Proposed presentation: in the text never use names; use "verdict first" and "reasoning first" (already the prose terms). The Appendix (07) is the only place that lists the nine fields; present it as a numbered list or a two-column table in ordinary type ("1. verdict (true/false); 2. regime type (one of four classes); ...") with an unnumbered note that the original field identifiers are in the repository documentation. Fields in the lists at 07:13-14 and 07:8 then use plain terms. If a reviewer should be able to reproduce the schema, the appendix may still show it once as a displayed code-like listing (the preamble loads `listings`, style appcode, Main:53,120, currently unused for this) — that is the single place typewriter is defensible; rule 1 forbids code names *in typewriter type in the text*, so listing only in the appendix is my reading; owner to confirm.
- Fields mentioned elsewhere only in prose: positive_days/negative_days (the counts of positive/negative days), sign_flips ("sign-change count"), avg_magnitude_billions ("mean absolute GEX in billions"), persistence_pct ("persistence share"). 04_03:8, 04_05 and 04_06 already use these plain phrases.

### 1d. Sentences about code, vLLM software organisation, repository, files, earlier drafts, fixes
| file:line | Sentence (short) | Could move to repo docs? / reword |
|---|---|---|
| 03:13 | tolerant second parse attempt, last fallback, parse status stored | repo docs |
| 03:13 | Qwen3 chat template ignores the field "and the field is sent anyway" | repo docs |
| 03:19 | "one worker runs per GPU and claims chunks of requests before it runs them"; "The engine takes 22% of GPU memory..." | repo docs (memory share in S3 table) |
| 03:19 | "vLLM version, revision, GPU, engine arguments and run time are stored with every run (Table S11)" | reword: "are listed in Table S11" |
| 03:53 | run-metadata/vLLM log sentence | repo docs / one limitation sentence |
| 03:59 | prefix sentences | delete |
| 03:72 | model labels; metadata; GPU collision | delete / repo docs |
| 03:81 | "a script compares the numbers of this article with the result files" | repo docs |
| 01:10 | "This paper uses that setting and does not report those findings as its own; a number of Paper A is always labelled as such." | reword to one sentence or delete (rule 6) |
| 01:43 | deposit statement | Data Availability only |
| 02:12 | store engine version etc. | reword as design principle |
| 04_06:5 | date, "stored arms", "kept with the deposit" | reword |
| 04_08:7 | "the totals of the abstract count the three models only" | delete |
| 05:32(iii) | metadata | reword |
| Main:167 | vLLM in acknowledgments | delete (repeat) |
Earlier drafts/fixes: none found by that wording in the article, except the 2026-11-08 date and "amended the protocol" (04_04:5; is science, keep) and the run "after the 40-window pilot" (fine).

### 1e. Supplement summary by part
- Regan_Xie_OpenWeights_Supplement.tex: title page; macro \ident (line 10) -> delete with idents.
- S1_Run_Ledger (145 lines, 3 tables): one row per chunk; 8 lines with \ident and D-33/D-34 labels (S1:43,86,105 etc.), run identifiers as timestamps ("20261107T205228Z"), chunk talk, "a second generation step added six repeats" (S1 caption ~12). It is essentially a software run log; best candidate to move wholesale to repository documentation ("labelled extra material") and keep only a one-table summary (requests, tokens, GPU hours by model).
- S2_Detail (203 lines, ~38 ident lines): per-arm tables keyed by arm names (oss_bridge_jan, oss_full_spy, llama_*, ...); replace by plain arm names; detail of Qwen unanswered windows contains logistic model, margins; same content partly repeated in article (see §2).
- S3_Engine (31 lines): paths (\path{vllm.entrypoints.openai.run_batch}, \path{VLLM_USE_FLASHINFER_SAMPLER=0}, \path{openai/gpt-oss-20b}, \path{meta-llama/...}, \path{Qwen/Qwen3-8B}), \ident{run_metadata.local}, \ident{gpu-memory-utilization}, reasoning parser names, revision hashes with \texttt. Module/env-variable/CLI-flag names must go to repo docs; the science part (model, revision, precision, licence, sampling default, max length) stays as a table with no code names. Model repository ids are public model identifiers (acceptable as the model's name/URL; owner decides).
Counts: ident lines S1 8, S2 38, S3 2; D-3x labels: S1 3.

---------------------------------------------------------------------
## 2. Facts stated in more than one section (ARTICLE)
Proposed homes: metric definitions -> Methods "Statistics" (03:78); data/arms -> one table in Methods (a table of arms with windows, rule rate) + short paragraph; Results: question / result / reading; Discussion: insight without values; Conclusion: no new values; Abstract: results in words with at most the headline figures only if owner allows (rule 2 says no seed counts or test statistics).

| Fact | Locations | Proposed single home |
|---|---|---|
| gpt-oss-20b 99.6% of 1,412 windows equal to o4-mini (kappa 0.991) | Abstract Main:114 (99.6%); 04_02:5; 05:8; 06:5; Fig 1? (no) ; Supplement | Results 04_02 (the numbers); Abstract keeps the claim in words/one rounded figure at most; Discussion and Conclusion delete value |
| gpt-oss-20b agrees with the rule 99.7% (complete series, 4,689) | Main:114; 04_01 table (99.7); 04_02:8; 05:8; 06:5; 04_07 (bridge 99.7%) | Table 04_01 + one sentence in 04_02; remove from 05, 06 |
| Qwen3-8B agrees 98.7% of answered, 88.5% if unanswered count as errors | Main:114; 04_01:5; 04_01 caption 10; 04_01 fig caption 34; 04_04:11; 05:8; 05:20; 05:32(vi); 06:5 | 04_04 (and table 04_01); remove from 04_01 text, captions (keep one), 05, 06 |
| 8.8% of windows unanswered (1,032 of 11,750) | Main:114; 04_04:5; 05:20; 06:5; 04_08 table (1,032); 04_08:7 | 04_04 + Table 04_08; Discussion/Conclusion in words |
| Qwen3-8B 2024-2025 rate bounds 14.5-35.1% (and 14.5-32.9%) | Main:114; 04_04:14; 04_04 fig caption 19 (35.1→32.9); 06:5 | 04_04 only |
| Llama verdict-first detects almost every window, kappa 0.000 | Main:114; 01:40; 04_01:5; 04_03:5; 04_06 table; 05:8; 06:5 | 04_03 + table; Intro contribution gives claim in words (no kappa) |
| Llama reasoning-first kappa 0.096 on the complete series (detects 47.1%, agrees 56.7%) | Main:114 (kappa 0.096); 04_06:8; 04_06 table; 06:5; (rates in 05:26 not) | 04_06 table + paragraph |
| Temperature 0 changes neither result (99.7% kappa 0.995; Llama same) | Main:114; 04_07:8; 04_07 table; 05:26; 06:5 | 04_07; Discussion words only |
| Total requests 47,176 and 111.8 GPU hours | Main:114; 04_08 table (twice with variants); 04_08:7 (text); 06:5; Fig 1 caption (GPU hours); 03 Table 1 (per-model hours, 10.0/3.3/98.5) | Table 1 per model + Table 04_08 totals; text once in 04_08; drop from abstract/conclusion |
| Per-model requests 12,398 / 12,378 / 22,400 and GPU hours | 03 Table 1; 04_02:5; 04_03:5; 04_04:5; 04_08 table; S1 | Table 1 only (Methods); Results refer to it. This also violates "data in one table" now, twice in tables (Table 1 and Table 04_08) |
| Tokens per answer 1,865 / 170 / 5,368 / 758 | 04_02:8; 04_03:5; 04_04:5; 04_08 table | Table 04_08; delete from the three per-model paragraphs |
| 10,022 Qwen requests reached 4,000-token limit; 14 for gpt-oss | 04_04:5; 04_08:7; 04_08 table | 04_08 table |
| Elapsed vs summed hours (31.7 vs 98.5; 4.9 vs 10.0) | 04_08:7; 05:32(vii); S1 caption | 04_08 only |
| Retry at 8,000 tokens; unanswered if not finished | 03:13; 04_04:5; 04_08:7; 04_08 caption; S2 | Methods 03:13 only |
| 1,011 of 1,032 unanswered are windows the rule rejects; 98.9% vs 88.3% answered | 04_04:8; Main abstract (mostly); 05:20; 06:5 | 04_04:8 |
| Rule rule definition (21 of 30 days, \$5 bn, 5 flips) | 03:7; 03:78 (margin sets); 04_05:5 (limit of five flips); 04_04 | Methods 03:7 (Paper A defines it; if the paper cites Paper A it could be shorter); contested windows defined at 03:78 and used at 04_04:11, 04_05:8 w/ numbers re-given |
| Contested windows 521 of 4,691 (11.1%) | 03:78; 04_04:11; 04_05:8; S2 | 03:78 (definition+count); results give only agreement |
| Qwen on 521 contested: 92.3%, 80.4%, gpt-oss 98.3%, gpt-6-luna 97.5% | 04_04:11; 04_05:8 | 04_04 only (or 04_05 only), the other refers |
| Unanswered windows counted three ways (definition) | 03:78; 04_01:5 and caption; 04_04:11 | 03:78 |
| Seven arms / what they are (windows 1,476; 4,691; 223) | 03:59; 04_01 table; 04_06 table (windows again); 04_07 caption (1,476) | one arms table in Methods (windows, rule rate); remove window columns from later tables |
| Rule/gpt-6-luna rate by arm (Paper A values) | 04_01 table cols 3-4; 04_02:8; 04_04:14; Fig captions | Paper A owns; Paper B quotes once in Table 04_01 |
| Paper A numbers: hosted alias kappa 0.993/0.985, 758 tokens, 99.3% repeat, 294/300 and 198/200, 93.4% flip exact, 37 differences, 97.5% | 04_02:5,8; 04_04:5,14; 04_05:8; 04_07:5; 05:8 | Paper B repeats Paper A's results in many places (labelled "Paper A"). Propose one "reference values from Paper A" table (rule rate, hosted alias agreement, tokens, repeat share, flip-exact) in Results overview; elsewhere refer to the table |
| Llama reasoning-first exploratory 40-window run (detected 40 → 32; agree 20 → 26) | 04_06:5 only | single (OK) |
| 2024-versus-2020 contrast (o4-mini 27 of 223; Llama 223) | 04_03:5; 04_04:14 (≥70.0 / 69.5 pp) | each states a different value; keep, but the sentence "passes the part of the test Llama fails" appears in both – state once in 04_04 |
| Llama's reported mean |GEX| within 5% (14.3–64.1%) and flip count exact (2.7–13.9%) | 04_03:8; 04_06 table; 04_06:8 (14.8–38.7%) | fine; different arms; but "wrong numbers" claim repeated 04_06:8 and 05:26 ("almost never right") |
| Direction of departures (one-sided, flip limit) | 04_05:5, 8; Fig 04_05 caption; 05:15 | 04_05 result; 05:15 insight only, no values (it already has none except "95% to 100%") |
| Agreement "about 95% to 100% where it answers" | 05:15; 04_01:5 | Discussion value is derived from Results: delete or cite |
| Claim "agreement = rule-following on stated criteria, not reasoning about GEX" | 01:12; 04_03? ; 05:10; 06:5; Main:114; 02:22 | Introduction 01:12 (state once) + Discussion 05:10; delete from 06 and shorten Abstract |
| Hosted alias "has no dated snapshot and cannot be run again" | 01:17; 05:8; 05:32(ii); Fig 1 caption | Intro once; Discussion refers back; delete from Limitations |
| Stride-one windows share 29 of 30 days → no interval | 03:78; 04_01 fig caption; 05:32(v) | 03:78 only |
| Same-job repeats measure within-job variation, not drift | 02:12; 03:66; 04_07:5 (last sentence); 05:32(iv) | 03:66 + one Limitations sentence |
| Sampling defaults differ by model; not stored in metadata; temperature 1.0/0.6/0.6 | 03 Table 1; 03:53; 04_07:8; 05:32(iii); S3 table | Table 1 (single); delete text repeats |
| Qwen3-8B pilot parsed 36 of 40 (<95%) protocol gate | 04_04:5 (only) | single; but "protocol amended after the failed pilot gate" repeated 05:32(vi) |
| Companion Paper A findings (complete series, gpt-6-luna follows rule) | 01:10; 03:7; 04_01 caption | Intro once (01:10), Methods refers |
| Open weights definition (pinned revision, run locally) | Main:114; 01:17; 01:39; 02:22; Fig 1; 06:5 | 01:17 once; Related Work 02:22 repeats |
| Obfuscation (dates and tickers hidden) | 01:10; 02:22; 03:7; 05:10 | Methods 03:7 only (Intro: one clause) |
| Windows with the rule's reference label | 03:7; 04_01 | fine |

### Facts repeated from Paper A (docs/papers/electronics)
Paper B restates: the rule thresholds and window construction (03:7), the prompt-pinning (03:7), the arms (03:59), the 521 contested definition (03:78; Paper A defines it), the block bootstrap (03:78; Paper A), the hosted alias results (04_02:5,8; 04_04:5,14; 04_05:8; 04_07:5; 05:8), the repeat results (04_07:5), rate by arm (04_01 table), the Appendix schema (07:8) and the AI-use statement. Rule 5 and the split rule ("nothing reported as new in both") suggest: define the setting in one paragraph in Methods citing Paper A (cite once), put Paper A's reference numbers in a single table labelled as such, and delete the rest.

---------------------------------------------------------------------
## 3. References (all 22; limit 40, so no problem)
Cite counts are by file:line. "Intro or Related Work" single-home rule: Intro/Related Work may hold the one citation; Methods may re-cite a method's source where defined.

| Key | Year | Cited at | Supports | <2015? | Proposal |
|---|---|---|---|---|---|
| regan2026rerun (Paper A) | 2026 | 01:10; 03:7; 04_02:5,8? (5); 04_03:5; 04_04:11,14; 07:8 (6 files: 01,03,04_02,04_03,04_04,07; 8 mentions) | companion paper, source of setting, hosted-alias numbers, schema | no | keep. Cite once at 01:10 (where Paper A is introduced as "Paper A"); in Methods 03:7 optionally once more "where defined" as method source; everywhere later write "Paper A" with no \cite (it is defined). Delete cites at 04_02:5, 04_03:5, 04_04:11, 04_04:14, 07:8 |
| regan2026regimes (AIAI) | 2026 | 01:10; 03:7; 03:59; 04_02:5; 04_03:5 | the published evaluation, o4-mini results, baseline samples | no | keep. Cite at 01:10 once; later "the published evaluation" |
| regan2025obfuscation | 2025 | 01:10; 02:22; 03:7 | obfuscation of dates/tickers design | no | keep, cite at 01:10 only; delete at 02:22 and 03:7 (Methods may keep it: "where the method is defined" — the obfuscation is defined in 03:7; I propose keeping it there and dropping 01:10 or 02:22; owner's choice) |
| regan2026jrfm | 2026 | 01:10; 03:7 | journal version of the published work | no | keep? Possibly drop: same evaluation as regan2026regimes; one cite in Intro enough; 03:7 delete. Owner may drop entirely if Paper A cites it |
| chen2024chatgpt | 2024 | 01:4; 02:7 | hosted GPT versions drift | no | keep; cite once (Related Work); Intro states without cite or cites once and Related Work refers back |
| atil2025nondeterminism | 2025 | 01:4; 02:12 | nondeterminism at temperature 0 | no | keep; one cite (Related Work) |
| biderman2024lessons | 2024 | 02:7 | reproducibility difficulties of LLM eval | no | keep |
| kapoor2023leakage | 2023 | 02:7 | leakage in ML-based science | no | weak link (leakage is not this paper's issue); drop or merge with dong2024 |
| ouyang2025nondeterminism | 2025 | 02:12 | nondeterminism at temperature zero | no | keep, merged with atil (one pair) |
| song2025greedy | 2025 | 02:12 | greedy vs sampling performance | no | keep (supports temp-0 control) |
| yuan2025nondeterminism | 2025 | 02:12 | numerics (batch size, GPU) change outputs | no | keep (supports repeats limitation) |
| tam2024format | 2024 | 02:17 | structured formats lower reasoning | no | keep (RQ3) |
| wei2022chain | 2022 | 02:17 | chain-of-thought, working first | no | keep (pivotal for order) |
| turpin2023unfaithful | 2023 | 02:17 | reasoning can rationalise | no | keep |
| openai2025gptoss | 2025 | 02:22 | model gpt-oss-20b | no | keep; move cite to Methods Table 1 (method/model source) |
| grattafiori2024llama3 | 2024 | 02:22 | Llama 3.1 | no | keep; same |
| yang2025qwen3 | 2025 | 02:22 | Qwen3 | no | keep; same |
| kwon2023vllm | 2023 | 02:22; 03:19 | vLLM engine | no | keep; one cite, in Methods 03:19 (engine defined there); delete 02:22 |
| dong2024generalization | 2024 | 02:22 | benchmark contamination | no | keep |
| cohen1960coefficient | 1960 | 03:78 | kappa | **yes** | keep: pivotal (defines kappa). Reason: original definition; alternative is to drop the cite as kappa is standard — owner decides |
| kunsch1989jackknife | 1989 | 03:78 | block bootstrap | **yes** | keep: pivotal (source of the block bootstrap); one-line reason |
| mcnemar1947note | 1947 | 03:78 | McNemar test | **yes** | keep: pivotal (source of the test); or drop (standard test) — owner |
Totals: 22 entries, 22 cited; ≤40 satisfied; 3 pre-2015 (all methods sources, defensible under "Methods may cite a method's source"; need one-line reason recorded for owner). Cited-more-than-once keys: regan2026rerun (6 files, 8 cites), regan2026regimes (4 files: 01,03,04_02,04_03; 5 cites), regan2025obfuscation (3), regan2026jrfm (2), chen2024 (2), atil2025 (2), kwon2023 (2).
Note: regan2026rerun is `@unpublished` in references.bib:10; the other papers appear as inproceedings/article. Also Related Work cites the engine and the three models (02:22) — rule 4 puts model sources in Methods only where the method is defined, so moving them is consistent.

---------------------------------------------------------------------
## 4. Terms a reader outside finance/options would not know
| Term | First use (file:line) | Defined there? |
|---|---|---|
| gamma exposure (GEX), "net GEX", "daily SPY gamma exposure" | Main:114 (abstract) then 01:10 (GEX abbreviation) | not defined anywhere in Paper B in words; no explanation of what GEX is or the sign; only abbreviations list at Main:178 "Gamma Exposure". Needs one plain sentence in Intro 01:10 |
| SPY | Main:114 | not defined (an exchange-traded fund tracking the S&P 500) |
| "regime", "persistent regime" | Main:114 | defined operationally by the rule at 03:7 only; abstract says "persistent regime" undefined |
| options chain, option chains ("raw option chains") | Main:165 | no; only in data statement; delete or define |
| same-day expiries ("without same-day expiries", 0DTE; arm key ex0dte_spy) | 03:59 | no; need one sentence (options expiring the same day) |
| open interest | not used in article | – |
| dealer gamma ("reasons about dealer gamma") | 05:10 | no; delete or define |
| sign flips / sign changes | 01:? first in 03:7 ("the sign changes at most five times"); 04_04:5 "flip limit" | defined by example at 03:7; "flip limit" used 04_04 w/o definition (shorthand) |
| magnitude criterion, "mean absolute net GEX at least \$5 billion" | 03:7 | numeric only |
| contested windows | 03:78 | defined there (good) |
| stride one | 03:78 (and 04_01 caption 34) | explained as "neighbouring windows share 29 of 30 days" |
| obfuscated | 01:10 | partly (03:7 "no date or ticker is shown") |
| Cboe/vendors | not in article | – |
| ISO dates | 03:59 | ok |
| baseline arms (2024, 2020 samples) | 03:59 | "that earlier papers compared" — meaning (why 2024 vs 2020) not explained; reader needs the idea that 2024 is regime-heavy and 2020 is not |
| rung (reproduction ladder) | 01:26 caption | explained in caption |
| quarter-block bootstrap | 03:78 | named + cited; calendar-quarter blocks explained |
| MXFP4, bfloat16 | 03:19 | model-field terms; fine for ML reviewer |
| kappa, McNemar | 03:78 | cited |
| "detects"/"detection rate" (for the model's verdict "yes") | Main:114 | used without definition; = share of windows labelled persistent regime |
Domain-free reader mostly misses: GEX, SPY, regime, same-day expiries, options chain, dealer gamma.

---------------------------------------------------------------------
## 5. Structure check

### 5a. Abstract (Main:114)
Current order: (1) problem: hosted model retired, evaluation cannot be run again, successor alias may change; (2) one-sentence question "Can it be reproduced with open-weights models ..."; (3) task description (rule with three thresholds on obfuscated daily SPY GEX) and the caveat "Agreement with the rule is the object of study, not a claim about reasoning"; (4) results; (5) end: temperature 0 result. Missing: an explicit "why it matters" sentence and an explicit "what is missing" (gap) sentence; the "what the paper presents" is the question; "what they mean" is absent (the last sentence is a result, not meaning).
Contains model names: gpt-oss-20b (x2), Llama 3.1 8B (x2), Qwen3-8B (x2), o4-mini (stored verdict). Contains test statistics/counts: 47,176 requests, 111.8 summed GPU-hours, 99.6%, 1,412 windows, 99.7%, 4,689 windows, 98.7%, 88.5%, 8.8%, 14.5–35.1%, kappa 0.000, kappa 0.096. Undefined domain terms: SPY, gamma exposure (only after an abbreviation not given in the abstract), persistent regime. Violates rule 2 on: model names, undefined terms, statistics (kappa, counts).
Is naming the models unavoidable? Mostly avoidable: the comparison is of "an open-weights reasoning model of 20B parameters, one of 8B and a non-reasoning 8B model without a reasoning phase"; rule-compliant alternative: say "three open-weights models from three developers, two with a reasoning phase and one without" and give the results qualitatively ("one reproduces the stored verdicts in nearly all windows", "one agrees with the rule where it answers but leaves 9% of windows unanswered", "one without a reasoning phase answers yes to almost every window"), with the names moved to the Introduction/contributions. The numbers: the paper's result *is* quantitative; the owner may allow at most the headline agreement shares; rule 2 forbids seed counts and test statistics, so kappa, request counts and GPU hours should go. Owner decision needed on whether the model names stay (it is a model-comparison paper; I think they are still avoidable but a journal reader may expect them).

### 5b. Introduction (01:1-43)
Current: an unnumbered opening paragraph (01:4, problem: retirement, alias drift, non-determinism; ends with the question), then "Setting" (01:10, 01:12: two paragraphs: the earlier evaluation and Paper A; what agreement shows), then "Research Questions" (01:17 paragraph + four RQs as multi-clause enumerated items, 01:19-22, with a pointer paragraph 01:24), then Figure 1, then "Contributions" (01:38-43: five contributions (i)-(v), which are long and carry results). So: 3 subsections + opening paragraph = about 4 paragraphs of prose (01:4, 01:10, 01:12, 01:17) but not in the required roles: (1) problem ✓ (01:4); (2) "two or three recent approaches and their limits" ✗ (done in Related Work, only two citations in the Intro: chen2024, atil2025); (3) motivation ✗ (01:12 partly: why rule-following is a target); (4) approach, evaluation and overall result ✗ (the result is in contributions (ii), 01:40; the approach in 01:17). Research questions are four multi-clause items (RQ2, RQ3 and RQ4 contain two or three questions each), not one sentence each; there is a roadmap sentence at 01:24 (rule 6: announces) and a contributions list that restates results (repeat of Abstract/Results/Conclusion). Needs restructuring: four paragraphs, then four single-sentence RQs; remove the contributions subsection or fold the approach/result into paragraph 4.

### 5c. Related Work (02) has four subsections; several sentences state paper results ("We therefore store ...") and the models/engine are cited there; fits rule 4's "Related work" home for citations but 02:22 describes this paper's own choice (gpt-oss-20b ... vLLM), which is Methods material.

---------------------------------------------------------------------
## Other observations
- Structure of Results: 04_02, 04_03 and 04_04 each open with request counts and GPU hours (repeating the cost table) — suggests Cost table as the sole home.
- Tables: Table 1 (03:21-41), Table 04_01 (04_01:8-29), Table 04_06 (04_06:12-34), Table 04_07 (04_07:10-27), Table 04_08 (04_08:9-34): arms/windows appear in three; per-model requests/GPU hours in two; the "Table 1 variants below the line" duplicates Table 04_08.
- Unfinished/placeholders: Main:65-66 \tbd, \pending macros defined; not used in article text (not checked in supplement).
- Issue/PR numbers: none found in the article (only decision labels D-32/D-33/D-34 at 03:72, 04_04:5, 04_06:8 & caption 14, 04_07 caption 12, 07:14). No file names in the article body other than generation_config.json (03:23,53) and in the supplement (S3 module/env names). Data statement URL at Main:165 is allowed.
- Not verified: the page-length per section (builds not run); the \ident count in the supplement is by line, not occurrence; figure-internal text (PNG) not inspected, figure file names appear only as macros (Main:71-75, not in text).

---------------------------------------------------------------------
## Summary (10 lines)
1. Article has 41 lines with \ident, ~37 distinct code names (arm keys, model labels, schema fields, config file, decision labels D-32/D-33/D-34) but no issue/PR numbers; supplement has 48 more ident lines plus paths/CLI/env names in S3.
2. Proposed single plain names: arm keys -> "published-inputs set", "complete series", "complete series without same-day expiries", four baseline names; variant labels -> "reasoning-first variant", "temperature-0 control".
3. Schema field *order* (verdict vs reasoning field) is the object of study and stays, in words; field names only in the appendix (ordinary list or one listing).
4. Software talk to move to repository docs: chunk/worker/GPU-claiming, run metadata, parser fallbacks, "a script compares the numbers" (03:81), GPU collision (03:72), vLLM log (03:53), "totals of the abstract" (04_08:7).
5. Heavily repeated facts: Qwen 98.7%/88.5% (9 places), gpt-oss 99.6/99.7% (5-6), 8.8% unanswered (5), 47,176/111.8 GPU h (4+), per-model requests/hours (Table 1 + Table 04_08 + 3 Results paragraphs), Paper A's numbers (≥10 places).
6. References: 22 (limit 40 met), 3 pre-2015 (Cohen 1960, Künsch 1989, McNemar 1947, all method sources); regan2026rerun cited 8 times in 6 files and regan2026regimes 5 times in 4 files — cite once in the Intro, then refer by name; model/engine citations move to Methods; kapoor2023leakage and regan2026jrfm are the weakest.
7. Undefined for a non-finance reader: GEX, SPY, persistent regime, same-day expiries, option chains, dealer gamma, "detects", baseline 2024 vs 2020.
8. Abstract breaks rule 2: six model-name mentions, ≈13 numbers incl. kappa, counts and GPU hours, undefined SPY/GEX/regime; no "why it matters/what is missing/meaning" sentences. Model names look avoidable (qualitative description by reasoning phase and size); owner call.
9. Introduction: opening paragraph + Setting (2 paragraphs) + RQ block + contributions list; not the four-paragraph form (no recent approaches-and-limits paragraph); RQs are four multi-part items, not one sentence each.
10. Not checked: page counts per section (no builds), supplement tables in detail, figure text inside PNGs.
