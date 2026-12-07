# arXiv submission: Paper B

Text for the arXiv form (decision D-39, issue #316). The source package is `docs/papers/openweights/arxiv/Regan_Xie_OpenWeights_arxiv.zip`, written by `python docs/papers/arxiv_package.py openweights` after `docs/papers/build_all.sh --overleaf`.

## Metadata

- Title: Reproducing an LLM Evaluation After Its Hosted Model Is Retired: Open-Weights Models on Stored Requests
- Authors: Christopher Regan, Ying Xie
- Primary category: cs.LG (Machine Learning); cross-list: cs.CL
- Comments: 17 pages, 5 figures, 5 tables, and 10 pages of supplementary material appended. Companion paper: "Persistent Dealer-Gamma Regimes Under Temporal Obfuscation: A Re-Run on Inputs with Both Option Legs and a Rule-Following Test of a Current LLM". Code and result files: https://github.com/iAmGiG/gex-llm-patterns
- Journal reference: leave empty (not published)

## Abstract (plain text, 1149 characters; the limit is 1,920)

When a hosted model is retired, an evaluation built on it cannot be run again, and its successor alias may change in turn. Can it be reproduced with open-weights models, run locally at pinned revisions on the stored requests? The task is a rule stated in the prompt: three thresholds decide whether a 30-day window of obfuscated daily SPY gamma exposure is a persistent regime. Agreement with the rule is the object of study, not a claim about reasoning. gpt-oss-20b, Llama 3.1 8B and Qwen3-8B answered seven arms (47,176 requests, 111.8 summed GPU-hours). gpt-oss-20b gives the stored o4-mini verdict in 99.6% of 1,412 windows and agrees with the rule in 99.7% of the 4,689 windows of the complete series that it answers. Qwen3-8B agrees in 98.7% of the windows it answers (88.5% if unanswered windows count as errors), but 8.8% of all windows stay unanswered, so its 2024-2025 rate is bounded at 14.5-35.1%. Llama 3.1 8B writing its verdict first detects almost every window (kappa 0.000); with the reasoning first it does not, but still does not follow the rule (kappa 0.096). Temperature 0 changes neither model's result on the published inputs.

## Upload

- Licence: CC BY 4.0 (proposed in issue #316; it is compatible with the CC BY licence of the later journal version, and the licence of a posted version cannot be changed).
- Files: upload `Regan_Xie_OpenWeights_arxiv.zip` as it is. Mark both `Regan_Xie_OpenWeights.tex` and `Regan_Xie_OpenWeights_Supplement.tex` as top-level files; arXiv joins the two PDFs, article first. The `.bbl` file is in the package, so arXiv does not need the `.bib` file.
- Check the PDF that arXiv builds: 17 pages of article, then the 10 pages of the supplement.
- After both papers are announced: replace each with a second version whose reference to the companion paper carries its arXiv identifier (`references.bib`, entry `regan2026rerun`), and add both identifiers to `docs/papers/CORRECTIONS.md` and the paper READMEs.
