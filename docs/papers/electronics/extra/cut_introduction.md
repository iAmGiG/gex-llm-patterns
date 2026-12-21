# Text cut from Paper A's abstract and Introduction (issue #318, PR A1)

Kept under rule 8 of issue #318: nothing is deleted from the repository. Source: `latex/Regan_Xie_Electronics.tex` (abstract) and
`latex/01_Introduction.tex` as of `origin/main` at `d3c602d` (2026-12-07). The new Introduction has four paragraphs and the
research questions; everything below either moved into those paragraphs in shorter form or was cut as repetition or navigation.
Every number below still stands in the paper (the PR lists where).

## The abstract before the rewrite (198 words)

```latex
\abstract{Temporal obfuscation removes dates and tickers so that a large language model (LLM) sees only numbers and stated criteria. Earlier work reported that an LLM detects persistent dealer-gamma regimes in 30-day windows of obfuscated SPY gamma exposure (GEX), with a sharp rise after 2023. We re-run the test on complete inputs with both option legs; the published 2024--2025 inputs had the call leg only, so this article supersedes those rates (no correction has yet been filed). We bridge o4-mini to gpt-6-luna and rerun two baselines with relative labels. On the published inputs the rule detects all 501 windows of 2024--2025; on the complete series, 60 of 502 (12.0\%), and gpt-6-luna 63 (12.5\%). The models agree on 99.6\% of published windows (kappa 0.993); gpt-6-luna follows the rule in 99.7\% of 4,691 windows. The prompt states the criteria, so the arms test rule-following, not recall against reasoning. After 2023 the shift is $-$10.2 points (moving-block interval $-$20.9 to 8.5; 29 to 42 effective windows): no evidence of a rise at the nominal rule, and a rise of 5 points is not ruled out. Dated and relative labels show no detectable difference (180 against 181 of 223), without a positive control.}
```

## "Relation to Prior Work" (subsection 1.3): the list of new elements

Merged into the fourth paragraph of the Introduction (the approach).

```latex
This article is the extended version of the AIAI~2026 conference paper \cite{regan2026regimes}, which introduced 30-day regime detection under temporal obfuscation and built on the single-day study presented at IEEE BigData~2025 \cite{regan2025obfuscation}. Both lines of work are combined in a separate journal article \cite{regan2026jrfm} (Journal of Risk and Financial Management, JRFM).

Relative to all three publications, the new elements are:
\begin{enumerate}[label=(\roman*),leftmargin=*,itemsep=0pt]
\item the provenance and definition of the daily input series;
\item a second model, gpt-6-luna, bridged to o4-mini on identical inputs;
\item the years 2008--2019 and 2026, and, in the Supplementary Materials, the exchange-traded funds (ETFs) QQQ (Nasdaq-100) and IWM (Russell 2000) next to SPY (S\&P 500) and an intraday check;
\item overlap-aware inference;
\item an obfuscated-versus-dated rerun of the Phase~3 and~4 baselines; and
\item a disclosed per-symbol scaling for QQQ and IWM (Supplementary Materials).
\end{enumerate}
The recap of the earlier design is limited to Section~\ref{sec:methods}. Nothing that is reported as new here is reported as new in the companion paper.
```

## The mapping of research questions to sections (end of subsection 1.4)

Cut as navigation (rule 6).

```latex
RQ1 is answered in Sections~\ref{sec:results:inputs}--\ref{sec:results:replay}, RQ2 in Section~\ref{sec:results:bridge}, RQ3 in Sections~\ref{sec:results:complete} and~\ref{sec:results:fidelity}, RQ4 in Section~\ref{sec:results:ablation}, RQ5 in Sections~\ref{sec:results:deep} and~\ref{sec:results:post} and RQ6 in Section~\ref{sec:results:dated}. The cross-asset replication for QQQ and IWM and the late-session intraday check are in the Supplementary Materials (Sections~S3 and~S4).
```

## "Contributions" (subsection 1.5)

Each contribution is now stated once in its section of Results; the overall result is in the fourth paragraph of the Introduction.

```latex
This article makes six contributions.
(i)~It reconstructs the published inputs and recomputes the deterministic labels on the complete series: on the published inputs the rule detects every window of 2024 and 2025, on the complete series 12.0\% (Sections~\ref{sec:results:inputs} and~\ref{sec:results:replay}).
(ii)~It analyses the sensitivity of the deterministic labels to the series definition across six daily series, one of them a call-only diagnostic, and 2008--2026. Removing same-day expiries does not restore the published rates (Sections~\ref{sec:results:ablation} and~\ref{sec:results:deep}).
(iii)~It bridges o4-mini and gpt-6-luna on identical inputs. The two models give nearly the same verdict on the published windows, and on the complete series gpt-6-luna follows the rule almost everywhere, which shows rule-following on stated criteria (Sections~\ref{sec:results:bridge}, \ref{sec:results:complete} and~\ref{sec:results:fidelity}).
(iv)~It applies overlap-aware statistics to stride-one windows: a 60-window moving-block bootstrap as the primary interval, with the quarter bootstrap and a non-overlapping subsample as secondary checks. The shift of the pooled rule rate after 2023 is $-$10.2 points (interval $-$20.9 to 8.5), so the data give no evidence of a rise at the nominal rule but do not rule out a rise of 5 points (Section~\ref{sec:methods:statistics} for the method, Section~\ref{sec:results:replay} for the values).
(v)~It stores every input, prompt and response of the hosted and backfilled arms in result tables (36{,}706 answers of the runs behind the results), from which each table and figure of this article is generated (Section~\ref{sec:methods:storage}).
(vi)~It reruns the Phase~3 and~4 baselines with relative day labels instead of calendar dates. For 2024, gpt-6-luna detects 180 of 223 windows (80.7\%) with relative labels and 181 of 223 (81.2\%) with dates, so we find no detectable difference; the comparison has no positive control and is not a test of equivalence (Section~\ref{sec:results:dated}).
```

## "Organization" (subsection 1.6)

Cut as navigation (rule 6).

```latex
Section~\ref{sec:background} reviews dealer gamma exposure, the validation of LLM reasoning by obfuscation and the construct validity of financial inputs. Section~\ref{sec:methods} defines the daily series, the windows and rule, the model protocol, the experimental arms and the statistics. Section~\ref{sec:results} reports the results, from the lineage of the published inputs to the rerun of the earlier baselines. Section~\ref{sec:discussion} discusses what survives, what the model tracks, the threats to validity and the implications. Section~\ref{sec:conclusion} concludes, and the appendix gives the data availability details (Appendix~\ref{app:data}). The series definitions in SQL, the run ledger, the cross-asset and intraday checks, the fidelity table by arm, the prompt, schema and API configuration and the per-year tables are in the Supplementary Materials.
```

## Sentences of the old subsections 1.1 and 1.2 that were not carried over

- "The repository's corrections page (\path{docs/papers/CORRECTIONS.md}) lists all items, including illustrative figures." Now: "The corrections page of the project repository (Data Availability Statement) lists every item, including illustrative figures." (rule 1: no paths)
- "The model no longer answers inference requests (the endpoint returns \ident{model_not_found})." Now: "the provider no longer serves o4-mini" (rule 1).
- "The raw options table was reloaded on 2026-02-03, and the daily GEX table was rebuilt on 2026-10-08 from stored per-contract gamma, with same-day expiries included (Section~\ref{sec:methods:lineage})." The dates stand in Methods, Section 3.3; the Introduction keeps "the daily GEX table was rebuilt after the run".
- "This article reports none of those results, and the data deposit that the two papers share holds those answers as well (Appendix~\ref{app:data})." The shared deposit is stated in Methods and Appendix A.
