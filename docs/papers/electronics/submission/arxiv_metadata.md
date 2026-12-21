# arXiv submission: Paper A

Text for the arXiv form (decision D-39, issue #316). The source package is `docs/papers/electronics/arxiv/Regan_Xie_Electronics_arxiv.zip`, written by `python docs/papers/arxiv_package.py electronics` after `docs/papers/build_all.sh --overleaf`.

## Metadata

- Title: Persistent Dealer-Gamma Regimes Under Temporal Obfuscation: A Re-Run on Inputs with Both Option Legs and a Rule-Following Test of a Current LLM
- Authors: Christopher Regan, Ying Xie
- Primary category: q-fin.CP (Computational Finance); cross-list: cs.LG
- Comments: 30 pages, 6 figures, 8 tables, and 27 pages of supplementary material appended. Extended version of a paper at AIAI 2026 (IFIP AICT); supersedes its 2024-2025 detection rates. Companion paper: "Reproducing an LLM Evaluation After Its Hosted Model Is Retired: Open-Weights Models on Stored Requests". Code and result files: https://github.com/iAmGiG/gex-llm-patterns
- Journal reference: leave empty (not published)

## Abstract (plain text, 1,167 characters; the limit is 1,920)

Tests of language models on market data hide dates and names, so a model cannot recall the outcome. Such a test is only as sound as its inputs, and a model can be withdrawn; both are easily overlooked. We re-run one such test, in which a model labels 30-day windows of dealer gamma exposure (GEX), the dollar change in option dealers' hedges for a one-percent move of an S&P 500 index fund, as persistent regimes under three stated thresholds. We recover the published inputs, rebuild them from calls and puts, and bridge the retired model to its successor on identical inputs. The published inputs held only the calls from September 2023 on: the rule marks all their 2024-2025 windows, but 12.0% on complete inputs. This article supersedes the published rates; no correction has yet been filed. The models agree on 99.6% of published windows; the successor follows the stated rule in 99.7%. With calls and puts weighted equally, the complete data show no evidence of a rise after 2023, though a 5-point rise is not ruled out; with puts weighted 0.8, the shift turns positive. The inputs, not the model, made the published rate; inputs need the same record as models.

## Upload

- Licence: CC BY 4.0 (proposed in issue #316; it is compatible with the CC BY licence of the later journal version, and the licence of a posted version cannot be changed).
- Files: upload `Regan_Xie_Electronics_arxiv.zip` as it is. Mark both `Regan_Xie_Electronics.tex` and `Regan_Xie_Electronics_Supplement.tex` as top-level files; arXiv joins the two PDFs, article first. The `.bbl` file is in the package, so arXiv does not need the `.bib` file.
- Check the PDF that arXiv builds: 30 pages of article, then the 27 pages of the supplement.
- After both papers are announced: replace each with a second version whose reference to the companion paper carries its arXiv identifier (`references.bib`, entry `regan2026openweights`), and add both identifiers to `docs/papers/CORRECTIONS.md` and the paper READMEs.
