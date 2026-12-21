# Follow-up of issue #318 (owner's answers of 2026-12-21): Paper B

Kept under rule 8.

- "Explains" removed: the field order is said to have ended the constant yes of Llama 3.1 8B in these runs, and not to account for the failure of the task (Sections 4.6, 5.4 and 6).
- Repeats slimmed: the agreement of Qwen3-8B with the unanswered windows counted as errors (88.5%) is stated in Section 4.4 and no longer in the text and two captions of Section 4.1; the supplement no longer repeats the quotation of a Llama answer of Section 4.3; Related Work no longer repeats the same-job caveat of Methods and the Limitations; Appendix A keeps the field listing and leaves the decoding order to Methods.
- Paper B stays readable on its own: the Introduction and Methods define the task; Paper A is cited for its results and the provenance of the inputs.

## `latex/04_06_Order.tex` before the edit (both papers' copies were saved before this follow-up)

```latex
\subsection{Does the Order of the Schema Explain the Llama Failure?}
\label{sec:results:order}

% src: exploratory_llama_reorder_20261108/output.jsonl (local, git-ignored, kept with the deposit: 40 answers, regime_detected true in 32, equal to clf_should_detect in 26; confusion table with clf_should_detect: 7 and 13 for the 20 rejected windows, 1 and 19 for the 20 detected ones); condensed/detections.csv.gz arm=pilot_llama_bridge_jan (40 answers on the same 40 windows: regime_detected true in 40, equal to clf_should_detect in 20), arm=pilot_llamarf_bridge_jan (27 detected, 27 equal to clf_should_detect); condensed/windows.csv.gz series_key=jan2026_phase4a clf_should_detect (20 of the 40 windows); planning/02_decisions_log.md D-30 (exploratory run, pilot), D-33
Two runs bear on this question. On 2026-11-08, after the 40-window pilot, we sent the same 40 requests to Llama~3.1~8B with the schema reordered so that the reasoning and the counts come before the verdict (Appendix~\ref{app:schema}). That run is outside the stored conditions: it was a single exploratory pass, and its answers are kept with the deposit and not in the result tables. The 40 windows are balanced on the rule (20 detected, 20 not). With the verdict first the model detected all 40 and agreed with the rule in 20; with the reasoning first it detected 32 and agreed in 26. The order changed the verdicts and moved them towards the rule, but not far: 13 of the 20 windows that the rule rejects were still detected, and 1 of the 20 that it detects was missed.

% src: detection_by_year.csv label_source=llm scope=all arm=llamarf_* (n_windows, n_parsed, n_detect, rate_pct, agree_pct, kappa); scope=year arm=llamarf_full_spy years 2024 and 2025 (n_detect summed 279, n_parsed 502), llama_full_spy (502 of 502), oss_full_spy (62 of 502); classifier new_full 2024-2025 (60 of 502); reported_vs_computed.csv basis=arm scope=all arm=llamarf_* (ratio_within_5pct_pct 14.798206 to 38.685637, llama_* 14.349776 to 64.125561); detection_by_year.csv metrics_agree_pct llamarf_* (0.000 to 0.448); bridge_agreement.csv comparison=bridge ref_arm=r1_o4mini other_arm=llamarf_bridge_jan (n_pairs 1412, agree_pct 67.209632, kappa 0.361487), comparison=model_pair ref_arm=bridge_jan other_arm=llamarf_bridge_jan (kappa 0.358572); condensed/detections.csv.gz llamarf_* against llama_* on the same windows (972 of 1,476; 2,211 of 4,691; 2,245 of 4,691 equal verdicts); llm_parse_stats.csv llamarf_* (n_parsed = n_rows, one answer with n_rerun_at_retry_cap on llamarf_full_spy); runs.csv.gz model=llama-3.1-8b-instruct-rf (12,379 requests, 2.35 GPU-hours); planning/02_decisions_log.md D-33
The full run repeats the seven conditions with the reasoning field first, and the model no longer says yes to every window. Every window is answered (one answer needed the retry at 8{,}000 tokens), and it detects 47.1\% of the windows of the complete series (2{,}210 of 4{,}691; the rule 13.0\%) and 65.9\% of the published inputs (972 of 1{,}476; the rule 45.2\%); in 2024 and 2025 it detects 279 of the 502 windows, against 60 for the rule. It still does not follow the rule. Its agreement is 56.7\% on the complete series (kappa 0.096), 67.0\% on the published inputs (kappa 0.360) and 35.4\% to 54.7\% on the four baseline conditions (kappa 0.048 to 0.092); against the stored o4-mini verdicts it agrees in 67.2\% of 1{,}412 windows (kappa 0.361). Table~\ref{tab:order} lists every condition. The numbers that it reports are wrong: its reported mean $|\mathrm{GEX}|$ lies within 5\% of the computed value in 14.8\% to 38.7\% of the answers per condition, and its reported metrics as a whole equal the computed ones in less than 0.5\% of them.

The two runs say the same. The verdict-first order explains why the verdict-first conditions of Llama~3.1~8B answer yes to almost every window: with the reasoning first the verdict is no longer constant. It does not explain the failure of the task: the reasoning-first verdicts are close to chance (kappa about 0.1 on the complete series) and its working is wrong, so schema order is not the whole explanation, and this run does not say what else is (Section~\ref{sec:discussion:order}).

\begin{table}[!t]
\centering
\caption{Llama~3.1~8B with the verdict first (stored conditions) and with the reasoning first (full run): windows detected, agreement with the rule in percent (kappa) and share of answers whose reported mean $|\mathrm{GEX}|$ is within 5\% of the computed value.}
% src: verdict first: detection_by_year.csv label_source=llm scope=all arm=llama_* (n_detect, agree_pct, kappa), reported_vs_computed.csv basis=arm scope=all (ratio_within_5pct_pct); reasoning first: the same columns for arm=llamarf_* (n_detect 972, 2,210, 2,244, 112, 110, 167, 147; agree_pct 67.0, 56.7, 55.7, 54.7, 52.0, 35.4, 41.7; kappa 0.360, 0.096, 0.083, 0.092, 0.048, 0.062, 0.061; ratio_within_5pct_pct 38.7, 17.4, 17.3, 37.2, 35.9, 14.8, 23.3)
\label{tab:order}
\scriptsize
\setlength{\tabcolsep}{3pt}
\begin{tabular}{@{}lrrrrrrr@{}}
\toprule
& & \multicolumn{3}{c}{Verdict first} & \multicolumn{3}{c}{Reasoning first} \\
\cmidrule(lr){3-5}\cmidrule(lr){6-8}
Condition & Windows & Detected & Agree (kappa) & Within 5\% & Detected & Agree (kappa) & Within 5\% \\
\midrule
Bridge & 1{,}476 & 1{,}476 & 45.2 (0.000) & 41.6 & 972 & 67.0 (0.360) & 38.7 \\
Complete & 4{,}691 & 4{,}690 & 13.0 (0.000) & 19.1 & 2{,}210 & 56.7 (0.096) & 17.4 \\
No same-day & 4{,}691 & 4{,}690 & 10.5 (0.000) & 16.1 & 2{,}244 & 55.7 (0.083) & 17.3 \\
2024, relative & 223 & 223 & 81.2 (0.000) & 64.1 & 112 & 54.7 (0.092) & 37.2 \\
2024, dated & 223 & 223 & 81.2 (0.000) & 62.3 & 110 & 52.0 (0.048) & 35.9 \\
2020, relative & 223 & 223 & 12.1 (0.000) & 14.3 & 167 & 35.4 (0.062) & 14.8 \\
2020, dated & 223 & 223 & 12.1 (0.000) & 23.8 & 147 & 41.7 (0.061) & 23.3 \\
\bottomrule
\end{tabular}
\end{table}

\begin{figure}[!t]
\centering
\resultfigure{\figOrder}
\caption{Llama~3.1~8B with the verdict first (open squares) and with the reasoning first (filled diamonds) on the complete SPY series: detection rate by year (a), with the rule and gpt-oss-20b for reference, and share of reported mean $|\mathrm{GEX}|$ within 5\% of the computed value by condition (b; open bars verdict first, filled bars reasoning first). \textbf{Read this figure as:} the reasoning-first markers leave 100\% but do not follow the rule line.}
% src: figures/output/bf05_llama_schema_order.json (arms llama_full_spy, llamarf_full_spy, oss_full_spy of detection_by_year.csv scope=year; reported_vs_computed.csv basis=arm scope=all)
\label{fig:order}
\end{figure}
```

## `latex/05_Discussion.tex` before the edit (both papers' copies were saved before this follow-up)

```latex
\section{Discussion}
\label{sec:discussion}

\subsection{What Reproduces, and What the Agreement Means}
\label{sec:discussion:what}

% src: unanswered_bounds_with_recoverable.csv arm=qwen_full_spy period=2024-2025 (lower_pct 14.541833, upper_pct 35.059761, lower_rec_pct 14.541833, upper_rec_pct 32.868526); unanswered_answering_logit.csv model=qwen3-8b scope=full_spy term=rule_detects (odds_ratio 15.844448); Section 4.1 (Table 2), Section 4.2 (oss 99.6 percent against o4-mini on 1,412 windows; 99.7 percent with the rule on the complete series), Section 4.4 (qwen_full_spy agree_pct 98.7 on 4,206 answered windows; unanswered_agreement_variants.csv arm=qwen_full_spy period=all agree_pct_unans_error 88.488595)
The evaluation can be reproduced after its hosted model is gone, with a limit. On the stored requests, gpt-oss-20b at a pinned revision gives back the stored verdicts of the retired model and follows the rule on the complete series almost without exception; Qwen3-8B follows it as closely where it answers, and visibly less closely once its unanswered windows count as errors (Sections~\ref{sec:results:oss} and~\ref{sec:results:qwen}). The route does not depend on the hosted successor, which is the point of the local route, rung~3 in Figure~\ref{fig:ladder}: the hosted alias also reproduces these verdicts (Paper A), but it has no dated snapshot and cannot be run again if it is retired. The limit is that a model has to be able to do the task. Llama~3.1~8B with the verdict first cannot, and its constant answer agrees with the rule only where the rule's own verdict is nearly constant.

Because the prompt states the rule, what the agreement measures is rule-following on stated criteria, which is the object of this paper and nothing more. It shows that the model's verdict equals the rule's on a window; it does not show that the model reasons about dealer gamma without the criteria, and these data cannot separate applying the three thresholds to 30 rounded values from recall of the series, which obfuscation of dates and tickers only makes less likely. This is why the task is a useful reproducibility target: it separates a replacement that works from one that does not window by window, and it exposes one that gives plausible text for a wrong answer, as the Llama~3.1~8B answers do.

\subsection{Where the Models Depart, and Why That Matters}
\label{sec:discussion:depart}

The departures from the rule are not noise: they are one-sided, towards detection, and they sit most often at the flip limit, the count of sign changes in 30 values, which these models report least reliably. A reader who replaces the hosted model by an open-weights model of this size should expect, on these conditions, agreement of about 95\% to 100\% where it answers, and the remaining windows to fail the flip limit by one or two sign changes.

\subsection{Non-Answers as a Cost of Reproduction}
\label{sec:discussion:nonanswer}

A model that reasons at length can run out of tokens before it writes its verdict. Qwen3-8B did so on a sizeable share of the windows (Section~\ref{sec:results:qwen}), mostly windows that the rule rejects, so a rate over the answered windows likely overstates the detection rate, and a reproduction that reports only agreement on answered windows looks better than it is (the two figures for Qwen3-8B are in Section~\ref{sec:results:qwen}). We report the unanswered windows and bound the rate. The bounds for 2024 and 2025 stay wide even with the verdicts that cut answers already hold (Section~\ref{sec:results:qwen}), and we claim no point estimate. Which windows go unanswered is associated with the window, most strongly with whether the rule detects it, so the non-answers are not a random loss.

\subsection{Answer Order and Sampling: What Is Known}
\label{sec:discussion:order}

% src: Section 4.6 (exploratory 40-window run: 32 of 40 detected, 26 in agreement against 40 and 20 with the verdict first; llamarf_full_spy agree_pct 56.746962, kappa 0.096287, 2,210 of 4,691 detected); Section 4.7 (osst0_bridge_jan agree_pct 99.728814, llamat0_bridge_jan n_detect 1,476)
The runs of Sections~\ref{sec:results:order} and~\ref{sec:results:repeat} bear on two explanations and leave a third open. With the reasoning first, Llama~3.1~8B no longer says yes to every window, so the verdict-first order explains its near-constant answer. It still does not follow the rule, and its reported counts are almost never right, so schema order does not explain the failure of the task; what does is left open (Section~\ref{sec:results:llama}). The decoding control argues against sampling noise at the repository defaults as the explanation of the two results on the published inputs: at temperature 0, gpt-oss-20b still follows the rule and Llama~3.1~8B still detects every window (Section~\ref{sec:results:repeat}). That holds for this condition and these two models only.

\subsection{Limitations}
\label{sec:discussion:limits}

% src: runs.csv.gz (condensed/) run_metadata (no sampling parameters stored; local.engine_args, local.model_revision, local.vllm_version, local.gpu stored); planning/02_decisions_log.md D-29 to D-32; Table 1 (generation_config.json defaults); bridge_agreement.csv comparison=test_retest (same-job repeats)
The comparison is limited by its design. (i)~Three models of 8 to 20 billion parameters, one engine version, one GPU type and one prompt are a small sample. (ii)~The hosted alias has no dated snapshot and cannot be run again, so every hosted number here is cited from Paper A. (iii)~The sampling defaults differ by model (Table~\ref{tab:models}) and are not stored in the run metadata of these runs; they come from the repository files and the engine logs, and the decoding control covers two models on one condition; the variants record the sampling they send, the three models do not. (iv)~The repeats ran in the same job and cover 5\% of the windows, so they measure variation within a job, not drift across jobs, GPUs or engine versions. (v)~Windows have stride one, so agreement and kappa carry no interval, and contrasts rest on a quarter-block bootstrap or an anti-conservative McNemar test. (vi)~All Qwen3-8B results are conditional on answering, and its protocol was amended after the failed pilot gate (Section~\ref{sec:results:qwen}). (vii)~GPU hours are the engine time of the runs, summed; the elapsed time is shorter because runs overlapped on several shared GPUs (31.7 hours for Qwen3-8B against 98.5 summed), and both depend on the load of other users. (viii)~The task is one rule on one asset; agreement with it says nothing about other tasks.
```

## `latex/06_Conclusion.tex` before the edit (both papers' copies were saved before this follow-up)

```latex
\section{Conclusion}
\label{sec:conclusion}

% Issue #318 (part B3): the values are in the Results; the section before the edit is in ../extra/cut_discussion.md.
A retired hosted model leaves its answers but not its evaluation. We asked whether the evaluation can be run again with open-weights models at pinned revisions on the stored requests. For a rule stated in the prompt it can, for two of three models: gpt-oss-20b gives back the stored verdicts of the retired model and follows the rule, and Qwen3-8B follows the rule where it answers. The price of reproduction is not money but unfinished answers and GPU time. Qwen3-8B leaves a sizeable share of the windows unanswered, mostly windows that the rule rejects, so its recent rate is known only within wide bounds, and the three models took over a hundred GPU hours of engine time on shared hardware. Llama~3.1~8B, which writes its verdict before any reasoning, detects almost every window; with the reasoning first it no longer says yes to every window but still does not follow the rule, so the schema order explains its constant answer and not its failure. Temperature 0 changes neither the gpt-oss-20b nor the Llama result on the published inputs. Agreement with the rule is evidence that a model applies stated criteria; it says nothing about reasoning without them. The lesson for studies built on hosted models is simple: store every request, pin a local model and its engine, record the sampling defaults, and report the windows that a model does not answer, because a reproduction that hides its non-answers flatters itself.
```

## `latex/04_01_Overview.tex` before the edit (both papers' copies were saved before this follow-up)

```latex
\subsection{The Three Models Against the Rule}
\label{sec:results:overview}

% src: detection_by_year.csv label_source=llm scope=all arm_role=primary (n_windows, n_parsed, agree_pct, kappa of the oss_, llama_ and qwen_ arms); Table 3
Table~\ref{tab:results} gives the verdicts of the three models against the rule on the seven conditions, and Figure~\ref{fig:agree} shows them with the hosted reference. gpt-oss-20b agrees with the rule in 98.2\% to 100.0\% of the windows of a condition (kappa 0.939 to 1.000), Qwen3-8B in 95.4\% to 100.0\% of the windows that it answers (kappa 0.668 to 1.000; on the complete series 98.7\% of the answered windows but 88.5\% of all windows when the unanswered ones count as errors), and Llama~3.1~8B with the verdict first in a share that equals the detection rate of the rule, with kappa 0.000 in every condition.

% src: detection_by_year.csv label_source=classifier scope=all (rate_pct of jan2026_phase4a, new_full, new_ex0dte, p3_2024, p3_2024_dated, p4_2020, p4_2020_dated, symbol SPY) and label_source=llm scope=all arm=bridge_jan, full_spy, ex0dte_spy, p34_* (rate_pct), from Paper A; agree_pct and kappa of the oss_, llama_ and qwen_ arms; n_parsed / n_windows of the qwen_ arms; unanswered_agreement_variants.csv arm=qwen_full_spy period=all (agree_pct_answered 98.692344, agree_pct_unans_error 88.488595)
\begin{table}[!t]
\centering
\caption{The open-weights models against the rule, by condition. Windows of the condition; detection rate in percent of the rule and of gpt-6-luna over all windows (both columns are results of Paper A, shown for reference); agreement with the rule in percent (Cohen's kappa in brackets) of each open-weights model on the windows that it answered; and the share of windows that Qwen3-8B answered within 8{,}000 completion tokens. The agreement of Qwen3-8B is over the windows it answered; counting its unanswered windows as errors, it is 88.5\% on the complete series (Section~\ref{sec:results:qwen}). gpt-oss-20b answered every window except two of the complete series, and Llama~3.1~8B every window. The bridge row compares with the rule over all 1{,}476 windows, not with o4-mini over the 1{,}412 stored verdicts.}
\label{tab:results}
\footnotesize
\setlength{\tabcolsep}{3pt}
\begin{tabular}{@{}lrrrrrrr@{}}
\toprule
& & \multicolumn{2}{c}{Rate (Paper A)} & \multicolumn{3}{c}{Agreement with the rule} & Qwen3-8B \\
\cmidrule(lr){3-4}\cmidrule(lr){5-7}
Condition & Windows & Rule & gpt-6-luna & gpt-oss-20b & Llama~3.1~8B & Qwen3-8B & answered \\
\midrule
Bridge & 1{,}476 & 45.2 & 45.5 & 99.6 (0.992) & 45.2 (0.000) & 98.9 (0.978) & 91.1 \\
Complete & 4{,}691 & 13.0 & 13.2 & 99.7 (0.988) & 13.0 (0.000) & 98.7 (0.948) & 89.7 \\
No same-day & 4{,}691 & 10.5 & 10.6 & 99.9 (0.992) & 10.5 (0.000) & 99.4 (0.973) & 92.0 \\
2024, relative & 223 & 81.2 & 80.7 & 98.2 (0.939) & 81.2 (0.000) & 98.1 (0.924) & 95.1 \\
2024, dated & 223 & 81.2 & 81.2 & 99.1 (0.970) & 81.2 (0.000) & 95.4 (0.668) & 88.3 \\
2020, relative & 223 & 12.1 & 12.1 & 100.0 (1.000) & 12.1 (0.000) & 100.0 (1.000) & 100.0 \\
2020, dated & 223 & 12.1 & 12.1 & 100.0 (1.000) & 12.1 (0.000) & 99.5 (0.979) & 97.8 \\
\bottomrule
\end{tabular}
\end{table}

\begin{figure}[!t]
\centering
\resultfigure{\figAgree}
\caption{Agreement with the rule (a) and Cohen's kappa (b) by condition, for each model; the hollow grey diamond is gpt-6-luna on the same condition, a result of Paper A. Agreement is over the windows that the model answered; for Qwen3-8B on the complete series it is 88.5\% when the unanswered windows count as errors. Windows have stride one and no interval is drawn. \textbf{Read this figure as:} the three reasoning-capable conditions sit near the top right, and the Llama~3.1~8B markers sit at the detection rate of the rule on the left and at kappa zero.}
% src: figures/output/bf02_agreement_by_arm.json (values: agree_pct and kappa per arm of detection_by_year.csv scope=all)
\label{fig:agree}
\end{figure}
```

## `latex/S1_Detail.tex` before the edit (both papers' copies were saved before this follow-up)

```latex
\section{The Three Models in Detail}
\label{sec:s:open}

Table~2 of the article compares the three open-weights models in one table. This section gives the detail per model: the rates of gpt-oss-20b next to the rule and gpt-6-luna (Table~\ref{tab:s:oss}), the verdicts and the reported metrics of Llama~3.1~8B (Table~\ref{tab:s:llama}), and the answered windows of Qwen3-8B by the verdict of the rule, with the bounds of its detection rate (Table~\ref{tab:s:qwen}). The rule and gpt-6-luna columns are results of the companion paper (Paper A) and are shown for reference. The unanswered windows of Qwen3-8B are examined in Tables~\ref{tab:s:unans}--\ref{tab:s:contested}. The runs are listed in the run ledger kept with the condensed tables. Rates and agreements are over the first pass of each condition; the repeats enter only the test-retest counts.

\subsection{gpt-oss-20b}
\label{sec:s:open:oss}

% src: llm_parse_stats.csv model=gpt-oss-20b (n_rows, n_parsed, n_fallback, n_failed, n_missing, n_rerun_at_retry_cap, mean_completion_tokens); llm_parse_stats.csv gpt-6-luna arms bridge_jan, full_spy, ex0dte_spy (mean_completion_tokens 736 to 788); bridge_agreement.csv comparison=bridge ref_arm=r1_o4mini other_arm=oss_bridge_jan scope=all (646, 0, 6, 760; p_mcnemar_exact 0.03125); stats.yaml period_shift oss_bridge_jan (diff_pp 82.359, bootstrap p 0.0005), oss_full_spy (diff_pp -10.137, p_boot 0.103) and classifier new_full (-10.2, 0.108); stats.yaml rates llm oss_ex0dte_spy 2024-2025 (75 of 502), classifier new_ex0dte (74 of 502), llm ex0dte_spy (77 of 502)
Fourteen first-pass answers of gpt-oss-20b ended at the limit of 4{,}000 completion tokens; each was requested again at 8{,}000 tokens, and every retry parsed. The two windows without a parsed answer are windows of the complete series whose answer closes the reasoning field with a typographic quotation mark followed by control tokens of the model, so that no parser recovers the JSON object; one answer of the bridge condition with the same defect was recovered by the fallback parser. The answers are longer than those of gpt-6-luna: between 1{,}126 and 1{,}995 completion tokens per condition on average, against 736 to 788 on the bridge and the complete series (gpt-6-luna, Paper A). On the published inputs gpt-oss-20b detects every window that o4-mini detects and adds 6 detections where gpt-6-luna adds 5 (exact McNemar test at stride one $p=0.031$); its rise from 2020--2023 to 2024--2025 is 82.4 percentage points (quarter-block bootstrap $p=0.0005$); Paper A documents what the published inputs contain. On the complete series its change between the same periods is $-$10.1 percentage points (bootstrap $p=0.103$), against $-$10.2 for the rule ($p=0.108$; Paper A). Without same-day expiries it detects 75 of the 502 windows of 2024 and 2025 (14.9\%), against 14.7\% for the rule and 15.3\% for gpt-6-luna (both Paper A), so the removal of same-day expiries changes its rate little.

% src: bridge_agreement.csv comparison=model_pair scope=all (n_pairs, confusion counts, agree_pct, kappa, n_disagree_with_clf, n_disagree_ref_matches_clf, n_disagree_other_matches_clf, p_mcnemar_exact; full_spy 602/14/15/4058, ex0dte_spy 485/10/11/4185, bridge_jan 666/5/7/798)
gpt-oss-20b and gpt-6-luna give the same verdict in 99.4\% of the windows of the complete series (4{,}660 of 4{,}689; kappa 0.973) and in 99.6\% without same-day expiries (4{,}670 of 4{,}691; kappa 0.976). Where they differ, the rule sides with gpt-oss-20b in 16 and with gpt-6-luna in 13 of the 29 windows of the complete series, and in 14 and 7 of the 21 windows of the series without same-day expiries. On the windows that both answered, the two models detect almost the same number (gpt-6-luna 616 and gpt-oss-20b 617 on the complete series, 495 and 496 on the series without same-day expiries; exact McNemar test $p=1.000$ in both). On the published inputs they agree in 99.2\% of the 1{,}476 windows (kappa 0.984), with 6 of the 12 differences resolved in favour of each.

% src: stats.yaml contrasts series_contrast family=label arm=oss_p34_obf_2024 vs oss_p34_dated_2024 (rate_a 82.959641, rate_b 82.06278, windows_only_a 4, windows_only_b 2, naive_stride1 p_mcnemar_exact 0.6875, bootstrap [0.0, 2.371542] p 0.632812, nonoverlap n 8 p 1.0) and arm=oss_p34_obf_2020 (12.107623 both); phase_contrast oss_p34_obf_2024 vs oss_p34_obf_2020 (diff_pp 70.852018, phi 0.709384, p_fisher_exact 0.040559) and oss_p34_dated (69.955, 0.700743); bridge_agreement.csv comparison=bridge ref_arm=r1_p3_o4mini other_arm=oss_p34_dated_2024 (181, 0, 2, 40); detection_by_year.csv arm=oss_p34_obf_2024 scope=all (agree_pct 98.206278, kappa 0.939104)
With relative labels gpt-oss-20b detects 185 of the 223 windows of the 2024 baseline (83.0\%) and with the dates 183 (82.1\%); the two labelings differ in 6 windows, 4 detected with relative labels only and 2 with dates only (paired quarter-block bootstrap interval [0.0, 2.4] percentage points, $p=0.633$; exact McNemar test $p=0.688$ at stride one and $p=1.000$ on the non-overlapping subsample of 8 windows), and in 2020 both labelings detect 27 of 223. With the dates it differs from the published o4-mini answers in 2 windows of 2024, both detected by gpt-oss-20b only, and in none of 2020. The 2024-versus-2020 contrast is 70.9 percentage points with relative labels ($\varphi=0.709$) and 70.0 with dates ($\varphi=0.701$), with the Fisher test on the non-overlapping subsample at $p=0.041$ in both cases. The 2024 baseline with relative labels is the condition where gpt-oss-20b departs most from the rule (185 detections against 181; agreement 98.2\%, kappa 0.939).

% src: bridge_agreement.csv comparison=test_retest ref_arm=oss_* scope=all (n_pairs, agree_pct); detection_by_year.csv label_source=llm scope=all (sign_flips_exact_pct oss_full_spy 93.410109, full_spy 93.370284); reported_vs_computed.csv basis=arm scope=all (ratio_within_5pct_pct oss_full_spy 99.50949, full_spy 98.720955)
Repeated requests give the first verdict again in 74 of 74 bridge windows, 234 of 235 windows of the complete series, 241 of 241 windows without same-day expiries and 11 of 11 in each baseline condition. The reported metrics match the computed ones about as well as those of gpt-6-luna: on the complete series the reported mean $|\mathrm{GEX}|$ lies within 5\% of the computed value in 99.5\% of the answers (gpt-6-luna 98.7\%), and the sign-flip count is exact in 93.4\% (gpt-6-luna 93.4\%).

\begin{table}[H]
\centering
\caption{gpt-oss-20b: detection rate in percent (detected windows in brackets) of the deterministic rule, of gpt-6-luna and of gpt-oss-20b on the same windows, and the agreement of gpt-oss-20b with gpt-6-luna and with the rule in percent (Cohen's kappa in brackets). Windows are those with a parsed answer of gpt-oss-20b; the rule and gpt-6-luna rates (Paper A) are over all windows of the condition.}
% src: detection_by_year.csv scope=all (label_source=classifier rate_pct of jan2026_phase4a, new_full, new_ex0dte, p3_2024, p3_2024_dated, p4_2020, p4_2020_dated; label_source=llm rate_pct and n_compared of the gpt-6-luna twins and of the oss arms; agree_pct and kappa of the oss arms against the rule); bridge_agreement.csv comparison=model_pair scope=all (agree_pct, kappa)
\label{tab:s:oss}
\small
\setlength{\tabcolsep}{3pt}
\begin{tabular}{@{}lrrrrrr@{}}
\toprule
Condition & Windows & Rule & gpt-6-luna & gpt-oss-20b & vs gpt-6-luna & vs rule \\
\midrule
Bridge & 1{,}476 & 45.2 (667) & 45.5 (671) & 45.6 (673) & 99.2 (0.984) & 99.6 (0.992) \\
Complete & 4{,}689 & 13.0 (609) & 13.2 (617) & 13.2 (617) & 99.4 (0.973) & 99.7 (0.988) \\
No same-day & 4{,}691 & 10.5 (491) & 10.6 (495) & 10.6 (496) & 99.6 (0.976) & 99.9 (0.992) \\
2024, relative & 223 & 81.2 (181) & 80.7 (180) & 83.0 (185) & 97.8 (0.925) & 98.2 (0.939) \\
2024, dated & 223 & 81.2 (181) & 81.2 (181) & 82.1 (183) & 99.1 (0.970) & 99.1 (0.970) \\
2020, relative & 223 & 12.1 (27) & 12.1 (27) & 12.1 (27) & 100.0 (1.000) & 100.0 (1.000) \\
2020, dated & 223 & 12.1 (27) & 12.1 (27) & 12.1 (27) & 100.0 (1.000) & 100.0 (1.000) \\
\bottomrule
\end{tabular}
\end{table}

\subsection{Llama~3.1~8B}
\label{sec:s:open:llama}

% src: llm_parse_stats.csv model=llama-3.1-8b-instruct (n_rows, n_parsed = n_ok, n_finish_length 0, mean_completion_tokens 167 to 171); detections parquet llama_full_spy and llama_ex0dte_spy (the one regime_detected = false answer of each: window_end 2010-01-28); bridge_agreement.csv comparison=test_retest ref_arm=llama_* (74 + 235 + 235 + 4 x 11 = 588 pairs, agree_pct 100.0); detection_by_year.csv label_source=llm scope=all arm=llama_* (agree_pct, kappa, sign_flips_exact_pct 2.690583 to 13.901345); reported_vs_computed.csv basis=arm scope=all (ratio_within_5pct_pct llama_* 14.349776 to 64.125561); detections parquet llama_full_spy_..._20261108T175252Z_c0 custom_id llama_full_spy|SPY|2008-02-27 (reported 10 positive and 20 negative days, 66.67% persistence, 2.45 bn, 4 flips; reasoning quoted)
Every answer of Llama~3.1~8B parses at the first attempt and none comes near the token limit (about 170 completion tokens on average). The one window that it does not detect in each complete series is the same window, ending 2010-01-28. Because it detects nearly every window, its agreement with the rule equals the detection rate of the rule (45.2\% on the bridge, 13.0\% and 10.5\% on the complete series, 81.2\% and 12.1\% on the baselines), with kappa 0.000 in every condition, and repeated requests return the first verdict in all 588 repeated windows. Its reported mean $|\mathrm{GEX}|$ lies within 5\% of the computed value in 14.3\% to 64.1\% of the answers per condition and its sign-flip count is exact in 2.7\% to 13.9\% (Table~\ref{tab:s:llama}). For the window of the complete series ending 2008-02-27 it reports 10 positive and 20 negative days and writes that ``the persistence percentage of 66.67\% meets the 70\% threshold'' and that ``the average magnitude of \$2.45B is greater than the \$5B threshold''.

% src: detection_by_year.csv label_source=llm scope=all arm=llama_* (n_windows, n_detect, agree_pct, kappa, sign_flips_exact_pct); reported_vs_computed.csv basis=arm scope=all (ratio_within_5pct_pct); bridge_agreement.csv comparison=test_retest ref_arm=llama_* (n_pairs, agree_pct)
\begin{table}[H]
\centering
\caption{Llama~3.1~8B: windows, windows detected, agreement with the rule in percent (Cohen's kappa in brackets), the share of answers whose reported mean $|\mathrm{GEX}|$ lies within 5\% of the computed value, the share whose sign-flip count is exact, and the repeated requests that returned the first verdict. Every answer parsed.}
\label{tab:s:llama}
\scriptsize
\setlength{\tabcolsep}{3pt}
\begin{tabular}{@{}lrrrrrr@{}}
\toprule
Condition & Windows & Detected & vs rule & Mean $|\mathrm{GEX}|$ within 5\% & Flips exact & Repeats equal \\
\midrule
Bridge & 1{,}476 & 1{,}476 & 45.2 (0.000) & 41.6 & 12.1 & 74 of 74 \\
Complete & 4{,}691 & 4{,}690 & 13.0 (0.000) & 19.1 & 11.0 & 235 of 235 \\
No same-day & 4{,}691 & 4{,}690 & 10.5 (0.000) & 16.1 & 13.1 & 235 of 235 \\
2024, relative & 223 & 223 & 81.2 (0.000) & 64.1 & 6.3 & 11 of 11 \\
2024, dated & 223 & 223 & 81.2 (0.000) & 62.3 & 5.8 & 11 of 11 \\
2020, relative & 223 & 223 & 12.1 (0.000) & 14.3 & 13.9 & 11 of 11 \\
2020, dated & 223 & 223 & 12.1 (0.000) & 23.8 & 2.7 & 11 of 11 \\
\bottomrule
\end{tabular}
\end{table}

\subsection{Qwen3-8B}
\label{sec:s:open:qwen}

% src: missing_answer_bounds.csv period=all (n_unparsed_clf_no_detect: qwen_p34_obf_2024 9, qwen_p34_dated_2024 23 of the 42 rule-rejected windows); llm_parse_stats.csv model=qwen3-8b (n_rows, n_parsed; qwen_p34_obf_2020 223, qwen_p34_dated_2020 218); bridge_agreement.csv comparison=bridge ref_arm=r1_o4mini other_arm=qwen_bridge_jan (1,287 pairs: 643, 2, 12, 630; n_disagree_ref_matches_clf 14; p_mcnemar_exact 0.0129), ref_arm=r1_p3_o4mini other_arm=qwen_p34_dated_2024 (197 pairs: 178, 0, 9, 10; p 0.0039), ref_arm=r1_p4_o4mini other_arm=qwen_p34_dated_2020 (218 pairs: 26, 0, 1, 191)
Table~\ref{tab:s:qwen} gives the share of windows that Qwen3-8B answered in each condition, split by the verdict of the rule, its agreement on the answered windows and the bounds of its detection rate. On the 2020 baselines it answers 223 and 218 of the 223 windows; on the 2024 baseline it answers 33 of the 42 windows that the rule rejects with relative labels and 19 of them with dates. On the published inputs it answers 1{,}287 of the 1{,}412 published windows and differs from o4-mini in 14 (12 detected by Qwen3-8B only), and in all 14 the rule sides with o4-mini (exact McNemar test at stride one $p=0.013$). With the dates it differs from the published o4-mini answers in 9 of the 197 windows of 2024 that it answered, all detected by Qwen3-8B only ($p=0.004$), and in 1 of the 218 of 2020.

% src: disagreements.csv arm=qwen_* arm_role=primary (108 rows; 99 with llm_detected true and clf_detected false: clf_sign_flips > 5 with persistence and magnitude met in 83, 52 of them with 6 flips, llm_sign_flips 3 to 5; clf_avg_magnitude_bn < 5 with the other criteria met in 14, of which 9 between 4.968 and 4.99993 with llm_avg_magnitude_bn 4.97 to 5.00; persistence 66.7 in 1; magnitude 0.81 and 7 flips in 1 (qwen_ex0dte_spy 2008-12-17); 9 with llm_detected false and clf_detected true: llm_avg_magnitude_bn below 5 where clf_avg_magnitude_bn is above in 7, llm_persistence_pct 56.67 against 73.33 in 1, llm_sign_flips 6 against 4 in 1); reported_vs_computed.csv basis=arm scope=all qwen_* (ratio_within_5pct_pct 96.860987 to 99.528302); detection_by_year.csv label_source=llm scope=all qwen_* (sign_flips_exact_pct 86.294416 to 100.0; qwen_full_spy 87.303852, full_spy 93.370284); bridge_agreement.csv comparison=test_retest ref_arm=qwen_* (57/57, 193/195, 196/197, 7/7, 5/5, 11/11, 11/11 pairs answered in both passes)
Of the 99 windows that Qwen3-8B detects and the rule rejects, 83 fail only the limit of five sign flips: they have six to ten flips (52 have six), and Qwen3-8B reports three to five. Of the others, 14 fail only the magnitude criterion (9 of them with a computed mean $|\mathrm{GEX}|$ between \$4.97 and \$5.00 billion, which Qwen3-8B reports as \$4.97 to \$5.00 billion and accepts), 1 fails only the persistence criterion and 1 fails both the magnitude criterion and the flip limit. In the 9 windows that the rule detects and Qwen3-8B does not, it reports a mean $|\mathrm{GEX}|$ below \$5 billion where the computed mean is above it in 7, a lower persistence in 1 and more sign flips in 1. Its reported mean $|\mathrm{GEX}|$ lies within 5\% of the computed value in 96.9\% to 99.5\% of the answered windows per condition, and its sign-flip count is exact in 86.3\% to 100.0\% (87.3\% on the complete series, against 93.4\% for gpt-6-luna). Repeated requests give the first verdict again in 57 of 57 bridge windows, 193 of 195 windows of the complete series, 196 of 197 without same-day expiries and 34 of 34 in the baselines, counting the windows answered in both passes.

% src: llm_parse_stats.csv model=qwen3-8b arm_role=primary (n_rows, n_parsed); missing_answer_bounds.csv period=all (parsed_pct_clf_detect, parsed_pct_clf_no_detect, lower_pct, upper_pct, clf_rate_pct; qwen_p34_obf_2020 has no unparsed answer: rate 12.1 exact); detection_by_year.csv label_source=llm scope=all qwen_* (agree_pct, kappa); bridge_agreement.csv comparison=model_pair scope=all other_arm=qwen_* (agree_pct, kappa)
\begin{table}[H]
\centering
\caption{Qwen3-8B: windows of each condition, the share answered within 8{,}000 completion tokens (all windows, and the windows that the rule detects and rejects), the agreement with the rule and with gpt-6-luna on the answered windows (Cohen's kappa in brackets), and the bounds of the detection rate over all windows (lower: every unanswered window counted as not detected; upper: as detected), next to the rate of the rule. All values in percent. The agreement is over the answered windows; with the unanswered windows counted as errors it is lower (88.5 on the complete series, Table~\ref{tab:s:agree}).}
\label{tab:s:qwen}
\scriptsize
\setlength{\tabcolsep}{2pt}
\begin{tabular}{@{}lrrrrrrrr@{}}
\toprule
& & \multicolumn{3}{c}{Answered} & \multicolumn{2}{c}{Agreement} & \multicolumn{2}{c}{Detection rate} \\
\cmidrule(lr){3-5}\cmidrule(lr){6-7}\cmidrule(lr){8-9}
Condition & Windows & All & Rule detects & Rule rejects & Rule & gpt-6-luna & Bounds & Rule \\
\midrule
Bridge & 1{,}476 & 91.1 & 99.9 & 83.9 & 98.9 (0.978) & 98.6 (0.972) & 45.9--54.7 & 45.2 \\
Complete & 4{,}691 & 89.7 & 98.9 & 88.3 & 98.7 (0.948) & 98.5 (0.941) & 13.8--24.2 & 13.0 \\
No same-day & 4{,}691 & 92.0 & 98.6 & 91.3 & 99.4 (0.973) & 99.3 (0.966) & 10.7--18.7 & 10.5 \\
2024, relative & 223 & 95.1 & 98.9 & 78.6 & 98.1 (0.924) & 97.6 (0.907) & 82.1--87.0 & 81.2 \\
2024, dated & 223 & 88.3 & 98.3 & 45.2 & 95.4 (0.668) & 95.4 (0.668) & 83.9--95.5 & 81.2 \\
2020, relative & 223 & 100.0 & 100.0 & 100.0 & 100.0 (1.000) & 100.0 (1.000) & 12.1 & 12.1 \\
2020, dated & 223 & 97.8 & 96.3 & 98.0 & 99.5 (0.979) & 99.5 (0.979) & 12.1--14.3 & 12.1 \\
\bottomrule
\end{tabular}
\end{table}

\subsection{Unanswered Windows of Qwen3-8B}
\label{sec:s:open:unans}

Qwen3-8B left 1{,}032 of the 11{,}750 windows of its seven conditions without a parsed answer after the retry at 8{,}000 tokens. This section gives what those answers hold (Table~\ref{tab:s:unans}), the agreement with the rule and the bounds with the unanswered windows counted in each way (Table~\ref{tab:s:agree}), which windows go unanswered (Table~\ref{tab:s:bands}) and the agreement on contested windows for four margin sets (Table~\ref{tab:s:contested}). The scanner that reads a verdict from the text of a cut answer gives the same verdict as the parser on every answered row that has text (88{,}562 of 89{,}856 answered rows of all models; the other 1{,}294 are stored o4-mini rows without text).

% src: unanswered_recoverable_verdicts.csv population=final_unanswered_primary model=qwen3-8b (arm; n_rows, n_with_text, n_cut_after_verdict, n_cut_before_verdict, n_complete, n_verdict, n_verdict_agrees_rule); qwen_p34_obf_2020 has no unanswered window; unanswered_analyses.yaml scanner_on_answered_rows (n_answered_rows 89656, n_same_verdict 88362, n_scanner_no_verdict 1294)
\begin{table}[H]
\centering
\caption{What the unanswered answers of Qwen3-8B hold, by condition (the 2020 relative-label condition has none). No JSON text: the answer holds no JSON. Cut after the verdict: the text ends after the verdict field was written; cut before: it ends earlier; complete: a whole object that reached the limit. A verdict can be read where the field is written. The last column counts the readable verdicts that equal the verdict of the rule.}
\label{tab:s:unans}
\scriptsize
\setlength{\tabcolsep}{2pt}
\begin{tabular}{@{}lrrrrrrrr@{}}
\toprule
Condition & \shortstack[r]{Not\\answered} & \shortstack[r]{No JSON\\text} & \shortstack[r]{Cut after\\verdict} & \shortstack[r]{Cut\\before} & Complete & \shortstack[r]{Verdict\\readable} & \shortstack[r]{Equal\\to rule} \\
\midrule
Bridge & 131 & 114 & 17 & 0 & 0 & 17 & 15 \\
Complete & 485 & 421 & 62 & 2 & 0 & 62 & 62 \\
No same-day & 374 & 315 & 57 & 1 & 1 & 58 & 58 \\
2024, relative & 11 & 8 & 3 & 0 & 0 & 3 & 3 \\
2024, dated & 26 & 21 & 5 & 0 & 0 & 5 & 5 \\
2020, dated & 5 & 5 & 0 & 0 & 0 & 0 & 0 \\
\midrule
All conditions & 1{,}032 & 884 & 144 & 3 & 1 & 145 & 143 \\
\bottomrule
\end{tabular}
\end{table}

% src: unanswered_agreement_variants.csv model=qwen3-8b arm, period (n_windows, n_unanswered, n_recoverable, agree_pct_answered, agree_pct_unans_no, agree_pct_unans_error, agree_pct_rec, agree_pct_rec_error); unanswered_bounds_with_recoverable.csv model=qwen3-8b (lower_pct, upper_pct, lower_rec_pct, upper_rec_pct)
\begin{table}[H]
\centering
\caption{Qwen3-8B: agreement with the rule in percent when the unanswered windows are dropped (answered), counted as not detected, or counted as errors; when the readable verdicts of Table~\ref{tab:s:unans} are used and the other unanswered windows are dropped (readable) or counted as errors (readable, errors); and the bounds of the detection rate in percent without and with the readable verdicts. Kappa is not defined when unanswered windows count as errors.}
\label{tab:s:agree}
\scriptsize
\setlength{\tabcolsep}{2pt}
\begin{tabular}{@{}llrrrrrrrrr@{}}
\toprule
& & & & \multicolumn{5}{c}{Agreement with the rule} & \multicolumn{2}{c}{Bounds of the rate} \\
\cmidrule(lr){5-9}\cmidrule(lr){10-11}
Condition & Period & Windows & Unans. & Answ. & \shortstack[r]{Not\\det.} & Errors & Read. & \shortstack[r]{Read.,\\errors} & \shortstack[r]{As\\reported} & \shortstack[r]{With\\readable} \\
\midrule
Complete & all & 4{,}691 & 485 & 98.7 & 98.7 & 88.5 & 98.7 & 89.8 & 13.8--24.2 & 13.8--22.9 \\
Complete & 2024--2025 & 502 & 103 & 96.0 & 96.2 & 76.3 & 96.1 & 78.5 & 14.5--35.1 & 14.5--32.9 \\
No same-day & all & 4{,}691 & 374 & 99.4 & 99.3 & 91.5 & 99.5 & 92.8 & 10.7--18.7 & 10.7--17.5 \\
No same-day & 2024--2025 & 502 & 37 & 98.7 & 98.8 & 91.4 & 98.7 & 93.0 & 15.9--23.3 & 15.9--21.7 \\
Bridge & all & 1{,}476 & 131 & 98.9 & 98.9 & 90.1 & 98.8 & 91.1 & 45.9--54.7 & 45.9--53.7 \\
\bottomrule
\end{tabular}
\end{table}

% src: unanswered_answering_bands.csv model=qwen3-8b scope=full_spy (variable, band, n_windows, n_answered, answered_pct); unanswered_answering_logit.csv model=qwen3-8b scope=full_spy (term, odds_ratio, auc 0.744327, n 4691, n_answered 4206)
\begin{table}[H]
\centering
\caption{Which windows of the complete series (4{,}691 windows) Qwen3-8B answers: windows and share answered by the verdict of the rule, the persistence of the majority sign, the number of sign flips and the dominant sign; and the odds ratios of a logistic model of answering on the persistence in steps of 10 percentage points, the base-10 logarithm of the mean $|\mathrm{GEX}|$ in billions, the number of sign flips, a positive dominant sign and the rule detecting (area under the curve 0.744; 4{,}206 of 4{,}691 windows answered).}
\label{tab:s:bands}
\scriptsize
\setlength{\tabcolsep}{3pt}
\begin{tabular}{@{}llrrr@{\hspace{2em}}lr@{}}
\toprule
Variable & Band & Windows & Answered & Share (\%) & Odds ratio of & Value \\
\midrule
Rule & detects & 609 & 602 & 98.9 & Persistence per 10 points & 0.64 \\
 & rejects & 4{,}082 & 3{,}604 & 88.3 & Mean $|\mathrm{GEX}|$ (log10) & 0.65 \\
Persistence (\%) & $<$60 & 872 & 822 & 94.3 & Sign flips (each) & 0.86 \\
 & 60--70 & 951 & 880 & 92.5 & Positive dominant sign & 0.29 \\
 & 70--80 & 954 & 761 & 79.8 & Rule detects & 15.84 \\
 & 80--90 & 842 & 693 & 82.3 & & \\
 & 90--100 & 1{,}072 & 1{,}050 & 97.9 & & \\
Sign flips & 0--1 & 332 & 332 & 100.0 & & \\
 & 2--3 & 593 & 573 & 96.6 & & \\
 & 4--5 & 919 & 849 & 92.4 & & \\
 & 6--7 & 994 & 883 & 88.8 & & \\
 & 8--10 & 1{,}182 & 995 & 84.2 & & \\
 & $\geq$11 & 671 & 574 & 85.5 & & \\
Dominant sign & negative & 2{,}513 & 2{,}374 & 94.5 & & \\
 & positive & 2{,}178 & 1{,}832 & 84.1 & & \\
\bottomrule
\end{tabular}
\end{table}

% src: unanswered_contested_sensitivity.csv arm=qwen_full_spy, oss_full_spy, full_spy (gpt-6-luna, Paper A) stratum=contested (margin_set, margin_days, margin_billions, margin_flips_above, margin_flips_below, n_windows, answered_pct, agree_pct_answered); unanswered_analyses.yaml parameters contested_sets
\begin{table}[H]
\centering
\caption{Agreement with the rule on contested windows of the complete series for four margin sets. A window is contested when a criterion lies within its margin of its threshold and the other two pass (a window near on two criteria counts once): the days of persistence within $d$ of 21, the mean $|\mathrm{GEX}|$ within $b$ billion of \$5~billion, and the sign flips between $5-f_{-}$ and $5+f_{+}$. The set used in the article is \emph{pivotal}. Agreement is over the windows that the model answered; gpt-6-luna is a reference from Paper A.}
\label{tab:s:contested}
\scriptsize
\setlength{\tabcolsep}{3pt}
\begin{tabular}{@{}lrrrrrrrrr@{}}
\toprule
& \multicolumn{4}{c}{Margins} & & \multicolumn{2}{c}{Qwen3-8B} & gpt-oss-20b & gpt-6-luna \\
\cmidrule(lr){2-5}\cmidrule(lr){7-8}
Set & $d$ & $b$ & $f_{-}$ & $f_{+}$ & Windows & Answered (\%) & Agree (\%) & Agree (\%) & Agree (\%) \\
\midrule
narrow & 0 & 0.5 & 0 & 0 & 346 & 94.2 & 97.5 & 100.0 & 99.1 \\
pivotal & 1 & 0.5 & 0 & 1 & 521 & 87.1 & 92.3 & 98.3 & 97.5 \\
margin1 & 1 & 1.0 & 1 & 1 & 764 & 90.6 & 94.8 & 98.7 & 98.2 \\
wide & 3 & 2.0 & 2 & 2 & 1{,}204 & 90.0 & 95.6 & 99.1 & 98.8 \\
\bottomrule
\end{tabular}
\end{table}
```

## `latex/02_Related_Work.tex` before the edit (both papers' copies were saved before this follow-up)

```latex
\section{Related Work}
\label{sec:background}

\subsection{Hosted-Model Drift and Retirement}
\label{sec:background:drift}

Hosted models drift between versions and are withdrawn (Section~\ref{sec:introduction}). Work on reproducible evaluation of language models lists the sensitivity of results to the evaluation setup and the lack of reproducibility and transparency among its main difficulties \cite{biderman2024lessons}, and in machine-learning-based science, leakage between inputs and labels is a common cause of results that do not hold up \cite{kapoor2023leakage}. Our setting differs from drift studies in one respect: the retired model is not compared with its later version on new prompts, but its stored answers to a fixed set of requests are compared with those of replacement models.

\subsection{Non-Determinism Under Settings Meant to Be Deterministic}
\label{sec:background:nondeterminism}

Repeated requests to a hosted model need not return the same answer, even at temperature zero \cite{ouyang2025nondeterminism}, and greedy decoding and sampling can differ in measured performance \cite{song2025greedy}. Locally, part of the variation comes from the numerics of inference: the batch size, the number of GPUs and the GPU version can change the generated responses, most strongly for reasoning models, where small rounding differences in early tokens can grow into different chains of thought \cite{yuan2025nondeterminism}. We therefore store the engine version, the seed and the sampling defaults of each run, repeat a sample of windows, and report the repeats with the caveat that they ran in the same job.

\subsection{Structured Output and the Order of the Answer}
\label{sec:background:structured}

Constraining the output to a schema makes answers machine-readable, but it can change what the model does: restricting a model to structured formats lowered its reasoning performance across several tasks, and stricter formats lowered it more \cite{tam2024format}. For our task the order of the schema fields matters for another reason. A model decodes the fields in order, so a schema that puts the verdict before the reasoning makes the model commit before it has written the working, whereas chain-of-thought prompting puts the working first \cite{wei2022chain}; and written reasoning can rationalize an answer that the model reached for another reason \cite{turpin2023unfaithful}. We use this literature to frame the question, not to explain our result.

\subsection{Open Weights as a Route to Reproducibility}
\label{sec:background:open}

Open-weights models can be pinned to a repository revision, run offline on local hardware and run again later with an engine whose version and seed are recorded. We use gpt-oss-20b \cite{openai2025gptoss}, Llama~3.1~8B \cite{grattafiori2024llama3} and Qwen3-8B \cite{yang2025qwen3}, run with the engine described in Section~\ref{sec:methods}. Benchmark contamination threatens evaluations of any model \cite{dong2024generalization}; we keep it out of the design as far as possible, since the task is a stated rule on rounded numbers without dates or tickers; what the agreement can and cannot show is stated in Section~\ref{sec:discussion:what}.
```

## `latex/07_Appendix_A_Schema.tex` before the edit (both papers' copies were saved before this follow-up)

```latex
%  Appendix A: the order of the fields of the JSON schema.
%  The prompt text is printed in Section S5 of the companion paper's supplement (Paper A); the complete strict schema is stored with the
%  requests; this appendix lists only the property order, which is what the Llama runs vary.
%=================================================================
\section{Schema Field Order}
\label{app:schema}

The answer is constrained by a strict JSON schema with nine required fields: \ident{regime_detected} (boolean), \ident{regime_type} (one of four strings), \ident{positive_days}, \ident{negative_days}, \ident{sign_flips} and \ident{confidence} (integers), \ident{avg_magnitude_billions} and \ident{persistence_pct} (numbers) and \ident{reasoning} (string). The prompt is that of Paper A (Section~S5 of the Supplementary Materials of the companion paper), and the deposit holds every request with its schema. vLLM decodes the fields in the order of the schema. The runs of this paper use two orders.

% src: scripts/validation/electronics/common.py REGIME_JSON_SCHEMA (properties order and required order of the stored arms); exploratory_llama_reorder_20261108/input.jsonl response_format (the order of the exploratory run; local, git-ignored, kept with the deposit); planning/02_decisions_log.md D-30, D-33
% The full run of D-33 uses the exploratory order (common.REASONING_FIRST_ORDER; run_metadata.local.schema_property_order of the llamarf_ runs).
\begin{itemize}[leftmargin=*,labelsep=5.5mm]
\item \textbf{Verdict first} (all stored conditions): \ident{regime_detected}, \ident{regime_type}, \ident{positive_days}, \ident{negative_days}, \ident{avg_magnitude_billions}, \ident{sign_flips}, \ident{persistence_pct}, \ident{confidence}, \ident{reasoning}.
\item \textbf{Reasoning first} (the exploratory run of 40 windows and the full reasoning-first run): \ident{reasoning}, \ident{positive_days}, \ident{negative_days}, \ident{avg_magnitude_billions}, \ident{sign_flips}, \ident{persistence_pct}, \ident{regime_type}, \ident{regime_detected}, \ident{confidence}.
\end{itemize}

For gpt-oss-20b and Qwen3-8B the reasoning channel of the model ends before the JSON object starts (the reasoning parsers of vLLM separate it), so these models have reasoned before they write any field, whatever the order of the schema.
```
