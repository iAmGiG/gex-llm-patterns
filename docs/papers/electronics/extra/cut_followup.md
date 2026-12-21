# Follow-up of issue #318 (owner's answers of 2026-12-21): Paper A

Kept under rule 8.

- Repeats slimmed: the Introduction's fourth paragraph states the overall result in one sentence (the values are in Section 4); the Conclusions no longer repeat the 12.0% rate, the shift and the recall caveat (Sections 4.2 and 5.2 hold them); the Discussion no longer repeats the deposit description, and Appendix A points to Section 3.7 for it.
- Figure captions: the sentence "Read this figure as" now says what to look for; the values it repeated are in the text. Five values that were stated only in captions stay there ($6.05 to $7.13 billion; $6.13 billion; $23.56, $6.66 and $3.87 billion).

## Caption endings before the edit

```
04_01_Inputs.tex:
until 2022 the published inputs and the complete series are close; from 2023 the published inputs rise to \$20.19~billion in 2024 while the complete series stays between \$6.05~billion and \$7.13~billion in 2023 to 2025. Their daily sign agreement falls from 98.8\% in 2022 to 81.5\%, 62.2\% and 54.0\%. The call-only series matches the published inputs in 2024 and 2025 only. The mean in (a) is taken for each series over the days it shares with one other series of the comparison table, so the day sets differ slightly between series (Table~S5 of the Supplementary Materials); (b) compares each pair on the days that both series hold.

04_02_Replay.tex:
the published labels and the rule on the published inputs agree window by window. In 2024 and 2025 the bars of the published inputs, the call-only series and the Black--Scholes-gamma series stand at 100\%, and the two bars of the complete series stand at 13.1\% and 10.3\% in 2024 and 16.4\% and 13.6\% in 2025. In 2020 the bars of the Black--Scholes-gamma series and of the complete series count the 223 windows that end from 2020-02-13, the span of the published inputs; on all 252 windows the complete series gives 22.2\% (Table~S6). The Wilson intervals are optimistic because the overlapping windows of a year are treated as independent.

04_03_Bridge.tex:
nearly all windows lie on the diagonal (646 and 761), and the five off-diagonal windows are all detections by gpt-6-luna alone. Yearly agreement is 98.8\% or higher and the yearly kappa is far above the gate of 0.6, at 0.851 in its lowest year. The test-retest agreement of gpt-6-luna with itself (99.3\%) is a lower reference than the agreement with o4-mini. The whiskers of the yearly points are Wilson intervals that treat the overlapping windows as independent and are optimistic; the interval of the overall value is a quarter-block bootstrap interval.

04_04_Complete.tex:
on the published inputs (a) and on the Black--Scholes-gamma series (d) the rate jumps to 100\% in 2024 and 2025. On the two complete series (b, c) it stays between 3.6\% and 41.8\% (complete) and between 0.0\% and 37.1\% (without same-day expiries) from 2020 to 2026, with the highest value in 2022. In every panel the dots lie close to the dashes of the classifier. The whiskers are Wilson intervals that treat the overlapping windows as independent and are optimistic.

04_06_Fidelity.tex:
the yearly accuracy stays between 98.4\% and 100\% for every condition and year (lowest value: SPY without same-day expiries in 2023). In panels (c) to (e) the o4-mini answers (grey) lie on the zero line, whereas the gpt-6-luna answers (black) scatter around it; the errors that matter lie inside the shaded regions, and the largest scatter is in the sign-flip count.

S2_Cross_Asset.tex:
for QQQ and IWM the detection lines lie at zero in every year while the dotted lines show that many windows pass the persistence and flip tests; the bottom row shows why, since the largest yearly window mean stays below the \$5 billion line for QQQ (at most \$4.92~billion) and for IWM (at most \$4.98~billion). For SPY the largest window mean reaches \$16.00~billion.

S3_Intraday.tex:
the snapshot and the end-of-day value of day T+0 are close on most days and differ in sign on 5 of 51 days. The two window means in (b) are almost the same line, and in (c) every window is rejected under both labels, with no day on which the composite label differs.

S7_Detail.tex:
the same 30 trading days receive different verdicts. The published inputs and the call-only series have 30 of 30 positive days, a mean $|\mathrm{GEX}|$ of \$23.56~billion, 0 sign flips, and are detected. The complete series has 23 positive days, 13 flips and a mean of \$6.66~billion, and the series without same-day expiries 26 positive days, 7 flips and \$3.87~billion; both are rejected as low conviction. On the last day the net GEX is $+$\$14.61~billion on the published inputs, $-$\$15.35~billion on the complete series and $-$\$4.51~billion without same-day expiries.

S7_Detail.tex:
the 30-day mean $|\mathrm{GEX}|$ of the complete series (a) stays above \$5 billion in every window (lowest value \$6.13~billion), whereas that of the series without same-day expiries is below it in 85 of 194 windows. The rule labels 22 windows of the complete series and 41 windows of the series without same-day expiries as persistent (red in b), and gpt-6-luna differs from the rule in 0 of the 194 windows of the complete series and in 0 of the 194 windows of the series without same-day expiries.

S7_Detail.tex:
the curve of the published inputs is flat at 100.0\% in all nine panels, and the curve of the complete series stays low and moves with the flip limit: it is highest, up to 29.3\%, with a limit of seven flips and lowest, 4.0\%, with three. At the published thresholds the complete series gives 12.0\%.

S7_Detail.tex:
all three series stay at zero until 2013, when no 30-day mean reaches the \$5 billion criterion, and diverge as the same-day share in panel (c) rises, with the largest gap of 12.7 percentage points in 2017. The markers of gpt-6-luna lie close to the lines of the rule in every year. The whiskers are on the first series only; they are Wilson intervals that treat the overlapping windows as independent and are optimistic.
```

## `latex/01_Introduction.tex` before the edit

```latex
\section{Introduction}
\label{sec:introduction}

% Issue #318 (writing rules of 2026-12-18): four paragraphs (the problem; recent approaches and their limits; the motivation;
% the approach, its evaluation and the overall result), then one sentence per research question.  The text cut from the
% earlier version (contributions list, list of new elements, organization paragraph) is kept in ../extra/cut_introduction.md.
Language models are now set to work on financial data, and the first thing to ask of such a model is whether it reasons or remembers. A model that labels a market period may be recalling what it read about that period, or it may be applying the criteria it is given to the numbers it is given. Temporal obfuscation separates the two by removing dates and tickers, so that the model sees only values and stated criteria. The test has a weak point that is easy to overlook: it is only as sound as the numerical series it shows. A study that hides the calendar but feeds the model a defective series measures the defect, not the model. The series studied here is daily dealer gamma exposure (GEX). For each trading day it is the dollar amount by which option dealers' hedges change when the price of the S\&P~500 exchange-traded fund SPY moves by one percent, summed over every open call and put contract on the fund. A 30-day window is a persistent regime when GEX keeps one sign on most days, is large on average and seldom changes sign; three thresholds, stated in the prompt, make this precise.

Three lines of recent work ask whether a model reasons or recalls, and each leaves a gap. Masking studies in finance anonymize company names in news: anonymized headlines can predict returns better in sample, which points to distraction rather than look-ahead bias \cite{glasserman2024lookahead}, but masking also removes information that predicts outcomes \cite{wu2025anonymization}, and models can reconstruct masked entities and dates from little context, while their economic forecasts can reflect memorized history \cite{lopezlira2025memorization}. Temporal obfuscation of numerical series removes the text altogether. Our earlier studies applied it to single days, at IEEE BigData~2025 \cite{regan2025obfuscation}, and to 30-day windows, at AIAI~2026 \cite{regan2026regimes}; a journal article in the Journal of Risk and Financial Management (JRFM) combined the two \cite{regan2026jrfm}, and this article is the extended version of the AIAI paper. Obfuscation tests the model, not the input: it does not check that the numbers shown mean what the prompt says they mean. A third line studies the models themselves. Hosted models change their behavior between versions \cite{chen2024chatgpt}, and settings meant to be deterministic still vary between runs \cite{atil2025nondeterminism}; a retired model cannot be run at all.

% src: docs/papers/CORRECTIONS.md (AIAI Table 3 and JRFM Table 5; pooled 646/1,412 = 45.8% and the window means 20.3 and 19.0 of JRFM Table 5 (item A, item D); the AIAI growth statement of about \$5 to \$23 billion matches no stored series (item D); synthetic figures); detection_by_year.csv series_key=new_full year 2024, 2025 (10.3, 13.6) and arm=r1_o4mini year 2022 (79 of 244, 32.4); results/published_input_gaps.csv (39 days, first 2021-09-17) and published_input_gaps_by_year.csv (332 of 911 windows, 46 verdicts changed, 2022: 81 of 251 = 32.3 to 102 of 251 = 40.6); Section 4.7 (dates visible in the baseline prompts); planning/02_decisions_log.md D-01 (404 model_not_found); forensics memo (raw table reloaded 2026-02-03, daily table rebuilt 2026-10-08)
\phantomsection\label{sec:introduction:supersedes}%
The case in point is our own. The AIAI paper and the JRFM article report that o4-mini detects a persistent regime in every 30-day window of 2024 and 2025, a sharp rise after 2023. That result does not survive the complete data. The inputs of the published run held only the calls' part of GEX, the call leg, from 2023-09-29 on, and 39 earlier days, the first on 2021-09-17, were call-only as well. This article therefore supersedes the detection rates of 100\% for 2024 and 2025 (AIAI Table~3, JRFM Table~5), the pooled rate of 45.8\% (646 of 1{,}412), the rise after 2023 and the 2024 and 2025 window means that JRFM prints (\$20.3 and \$19.0 billion); the AIAI growth statement from about \$5 to \$23 billion matches no stored series. The complete-series rates of this article replace them (10.3\% and 13.6\%; Section~\ref{sec:results:replay}). The 39 earlier days lie in 332 of the 911 published windows that end before 2023-09-29, and replacing them changes 46 verdicts of the rule, so the published 2021 to 2023 rates are affected too: the rule's 2022 rate on the published inputs moves from 32.3\% to 40.6\% (the earlier tables print 32.4\%, on the windows the model answered; Section~\ref{sec:results:inputs}). The earlier 2024-versus-2020 baseline contrast was run with calendar dates visible (Section~\ref{sec:results:dated}). The corrections page of the project repository (Data Availability Statement) lists every item, including illustrative figures. No correction has yet been filed with the publishers; we will file one, and until then this article and that page are the record. Two further facts make the published result hard to check: the provider no longer serves o4-mini, and the daily GEX table was rebuilt after the run (Section~\ref{sec:methods:lineage}). A result that rests on a model and on an input definition that can both disappear cannot be re-run, only re-interpreted.

% src: report.yaml headline (pooled 2024-2025 SPY rule rates: jan2026_phase4a 501 of 501, new_full 60 of 502); stored_e4_shift_margin.csv (window_set=all baseline=2020-2023 threshold_bn=5.0 block_len=60: upper limit 8.5 above the 5-point margin); stats.yaml (new_ex0dte vs new_full 2024-2025); dated vs obfuscated 180 vs 181 of 223 (Section 4.7)
This article re-runs the published 30-day test on complete inputs, daily series that hold both the call and the put leg, and asks two questions: does the published result hold, and does a current hosted model, gpt-6-luna, reproduce the retired one? We recover the exact published inputs from the stored batch file and rebuild the series from the option chains, the lists of all contracts open on each day, under six definitions, one of them call-only. We bridge gpt-6-luna to o4-mini on identical inputs, extend the years to 2008--2019 and 2026, and, in the Supplementary Materials, extend the funds to QQQ (Nasdaq-100) and IWM (Russell~2000), with a disclosed per-fund scaling, and add a late-session intraday check. We use statistics that respect the overlap of windows that advance one day at a time, and we rerun the earlier 2024 and 2020 baselines with relative day labels in place of calendar dates. Every input, prompt and response is stored. The rule is in the prompt and is the reference label of every window, so the model runs test whether a model applies stated criteria; they cannot separate recall from reasoning, and we draw no conclusion on that distinction. The result is plain. On the published inputs the rule marks every window of 2024 and 2025; on the complete series it marks 12.0\%. The two models give nearly the same verdict on the published windows, and on the complete series gpt-6-luna follows the rule almost everywhere. The complete data give no evidence of a rise after 2023, though a rise of 5 percentage points is not ruled out. Removing same-day expiries does not restore the published rates, and calendar dates in the prompt make no detectable difference, in a comparison without a positive control. A companion paper repeats seven of these model runs with open-weights models at fixed revisions on local hardware \cite{regan2026openweights}; nothing reported here as new is reported there as new.

We address six questions.
\begin{enumerate}[label=RQ\arabic*.,leftmargin=*]
\item Which daily series were the published inputs, and how do the rule's labels change on the complete series?
\item Does gpt-6-luna reproduce the o4-mini labels on the exact published inputs?
\item Does the model's call follow the input series and the criteria that the prompt states?
\item How much of the persistence signal comes from options that expire on the day they are counted (zero-days-to-expiration, 0DTE)?
\item Do the answers hold for 2008--2019 and for 2026, after publication?
\item Does the 2024-versus-2020 contrast of the earlier baselines persist when the calendar dates in the prompt are replaced by relative day labels?
\end{enumerate}
```

## `latex/06_Conclusion.tex` before the edit

```latex
\section{Conclusion}
\label{sec:conclusion}

% Issue #318 (part B3): the values are in the Results; the section before the edit is in ../extra/cut_discussion.md.
A retired hosted model leaves its answers but not its evaluation. We asked whether the evaluation can be run again with open-weights models at pinned revisions on the stored requests. For a rule stated in the prompt it can, for two of three models: gpt-oss-20b gives back the stored verdicts of the retired model and follows the rule, and Qwen3-8B follows the rule where it answers. The price of reproduction is not money but unfinished answers and GPU time. Qwen3-8B leaves a sizeable share of the windows unanswered, mostly windows that the rule rejects, so its recent rate is known only within wide bounds, and the three models took over a hundred GPU hours of engine time on shared hardware. Llama~3.1~8B, which writes its verdict before any reasoning, detects almost every window; with the reasoning first it no longer says yes to every window but still does not follow the rule, so the schema order explains its constant answer and not its failure. Temperature 0 changes neither the gpt-oss-20b nor the Llama result on the published inputs. Agreement with the rule is evidence that a model applies stated criteria; it says nothing about reasoning without them. The lesson for studies built on hosted models is simple: store every request, pin a local model and its engine, record the sampling defaults, and report the windows that a model does not answer, because a reproduction that hides its non-answers flatters itself.
```

## `latex/05_Discussion.tex` before the edit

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

## `latex/07_Appendix_A_Data.tex` before the edit

```latex
\section{Data Availability Details}
\label{app:data}

% Issue #318 (part A5): the file-by-file guide to the repository moved to docs/papers/electronics/README.md (section "Data provenance");
% the appendix before the edit is in ../extra/cut_discussion.md.  src: condensed/detections.csv.gz, windows.csv.gz, series_index.csv,
% runs.csv.gz (as of 2026-11-10; 36,706 + 500 rows; 38,592 windows; 46 + 2 runs); provenance/ (eleven CSV files and provenance.yaml)
The public repository holds condensed tables and the result files. The condensed tables give one row per model answer (36{,}706 for the conditions behind the results of this article and 500 for the two later-date repeats of 2026-11-24), with the verdict, the reported metrics and the parse status but without the reasoning text; one row per window (38{,}592), with the labels, the hash of the input as sent and the verdict of the rule but without the values; an index of the series; and the provenance of every batch job (46 behind the results and two for the later-date repeats), with the hashes of its input and output files, its token counts and its cost. The counts are those as of 2026-11-10, with the two later-date repeats added. Every detection rate and agreement figure can be recomputed from the answers and the windows, joined on series, symbol and window end; the other numbers of the article are in the result files. The same tables also hold the answers and runs of the companion paper, which this article does not use.

The full tables, with the values shown to the models and the raw answers, form the data deposit (Data Availability Statement), together with eleven provenance tables and a description file that records the query behind each, described in Section~S1 of the Supplementary Materials. The raw option chains are vendor data and are not part of the deposit, which holds the daily aggregates that were shown to the models. The authors keep the per-contract rows as a read-only extract that is not public.
```
