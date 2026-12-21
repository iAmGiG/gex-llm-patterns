# arXiv submission: Paper B

Text for the arXiv form (decision D-39, issue #316). The source package is `docs/papers/openweights/arxiv/Regan_Xie_OpenWeights_arxiv.zip`, written by `python docs/papers/arxiv_package.py openweights` after `docs/papers/build_all.sh --overleaf`.

## Metadata

- Title: Reproducing an LLM Evaluation After Its Hosted Model Is Retired: Open-Weights Models on Stored Requests
- Authors: Christopher Regan, Ying Xie
- Primary category: cs.LG (Machine Learning); cross-list: cs.CL
- Comments: 17 pages, 5 figures, 5 tables, and 5 pages of supplementary material appended. Companion paper: "Persistent Dealer-Gamma Regimes Under Temporal Obfuscation: A Re-Run on Inputs with Both Option Legs and a Rule-Following Test of a Current LLM". Code and result files: https://github.com/iAmGiG/gex-llm-patterns
- Journal reference: leave empty (not published)

## Abstract (plain text, 1,190 characters; the limit is 1,920)

When a hosted language model is withdrawn, an evaluation built on it cannot be run again, and its replacement may answer differently. Few studies test whether a model anyone can still run gives the stored answers again. We take one such evaluation: a model applies three thresholds, stated in the prompt, to decide whether a 30-day window of an index fund's daily dealer gamma exposure is a persistent regime. Three open-weights models, pinned and run locally on the stored requests, answer seven conditions: two that reason before answering, of 20 and 8 billion parameters, and one of 8 billion that does not. The larger reasoning model gives the retired model's stored verdict in 99.6% of published windows and follows the rule in 99.7% of those it answers. The smaller one follows the rule where it answers but leaves 8.8% of the windows unanswered, so its rates are bounded. The model without a reasoning phase marks almost every window when it writes its verdict first, and still does not follow the rule when it reasons first. On this task open-weights models stood in for a retired one, though only those with a reasoning phase did; unanswered windows belong in the result as bounds.

## Upload

- Licence: CC BY 4.0 (proposed in issue #316; it is compatible with the CC BY licence of the later journal version, and the licence of a posted version cannot be changed).
- Files: upload `Regan_Xie_OpenWeights_arxiv.zip` as it is. Mark both `Regan_Xie_OpenWeights.tex` and `Regan_Xie_OpenWeights_Supplement.tex` as top-level files; arXiv joins the two PDFs, article first. The `.bbl` file is in the package, so arXiv does not need the `.bib` file.
- Check the PDF that arXiv builds: 17 pages of article, then the 5 pages of the supplement.
- After both papers are announced: replace each with a second version whose reference to the companion paper carries its arXiv identifier (`references.bib`, entry `regan2026rerun`), and add both identifiers to `docs/papers/CORRECTIONS.md` and the paper READMEs.
