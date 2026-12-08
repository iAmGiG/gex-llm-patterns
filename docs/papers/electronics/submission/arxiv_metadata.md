# arXiv submission: Paper A

Text for the arXiv form (decision D-39, issue #316). The source package is `docs/papers/electronics/arxiv/Regan_Xie_Electronics_arxiv.zip`, written by `python docs/papers/arxiv_package.py electronics` after `docs/papers/build_all.sh --overleaf`.

## Metadata

- Title: Persistent Dealer-Gamma Regimes Under Temporal Obfuscation: A Re-Run on Inputs with Both Option Legs and a Rule-Following Test of a Current LLM
- Authors: Christopher Regan, Ying Xie
- Primary category: q-fin.CP (Computational Finance); cross-list: cs.LG
- Comments: 33 pages, 6 figures, 8 tables, and 34 pages of supplementary material appended. Extended version of a paper at AIAI 2026 (IFIP AICT); supersedes its 2024-2025 detection rates. Companion paper: "Reproducing an LLM Evaluation After Its Hosted Model Is Retired: Open-Weights Models on Stored Requests". Code and result files: https://github.com/iAmGiG/gex-llm-patterns
- Journal reference: leave empty (not published)

## Abstract (plain text, 1202 characters; the limit is 1,920)

Temporal obfuscation removes dates and tickers so that a large language model (LLM) sees only numbers and stated criteria. Earlier work reported that an LLM detects persistent dealer-gamma regimes in 30-day windows of obfuscated SPY gamma exposure (GEX), with a sharp rise after 2023. We re-run the test on complete inputs with both option legs; the published 2024-2025 inputs had the call leg only, so this article supersedes those rates (no correction has yet been filed). We bridge o4-mini to gpt-6-luna and rerun two baselines with relative labels. On the published inputs the rule detects all 501 windows of 2024-2025; on the complete series, 60 of 502 (12.0%), and gpt-6-luna 63 (12.5%). The models agree on 99.6% of published windows (kappa 0.993); gpt-6-luna follows the rule in 99.7% of 4,691 windows. The prompt states the criteria, so the arms test rule-following, not recall against reasoning. After 2023 the shift is -10.2 points (moving-block interval -20.9 to 8.5; 29 to 42 effective windows): no evidence of a rise at the nominal rule, and a rise of 5 points is not ruled out. Dated and relative labels show no detectable difference (180 against 181 of 223), without a positive control.

## Upload

- Licence: CC BY 4.0 (proposed in issue #316; it is compatible with the CC BY licence of the later journal version, and the licence of a posted version cannot be changed).
- Files: upload `Regan_Xie_Electronics_arxiv.zip` as it is. Mark both `Regan_Xie_Electronics.tex` and `Regan_Xie_Electronics_Supplement.tex` as top-level files; arXiv joins the two PDFs, article first. The `.bbl` file is in the package, so arXiv does not need the `.bib` file.
- Check the PDF that arXiv builds: 33 pages of article, then the 34 pages of the supplement.
- After both papers are announced: replace each with a second version whose reference to the companion paper carries its arXiv identifier (`references.bib`, entry `regan2026openweights`), and add both identifiers to `docs/papers/CORRECTIONS.md` and the paper READMEs.
