# Changes to Paper A's Results (issue #318, part A4)

Kept under rule 8. Source: `latex/04_01_Inputs.tex` to `latex/04_07_Dated.tex` as of the branch of part A3. The Results keep every
number; the edit replaces identifiers with the plain names of Methods (map in `cut_methods.md`), and:

- "The 39 affected days are listed with the three values in \path{results/published_input_gaps.csv}" now reads "The result files list the 39 affected days with the three values" (rule 1: no file names).
- "placeholder rows of the source database" now reads "placeholder rows of the source table".
- "the pre-rebuild archive" now reads "the archived earlier table"; "Phase 4A" is "the published run"; "Phase 3 and 4" are "the 2024 and 2020 baselines"; "arm" is "condition".
- Table "dated" (Section 4.7): the column "Series", which held the keys `p3_2024` and `p4_2020`, is dropped; the baseline year names the row.
- Methods, Section 3.5: the bridge gate no longer restates the confusion counts and the kappa values (0.99, 0.98), which Section 4.3 gives exactly (0.993 and 0.985); the sentence removed was "The observed kappa is 0.99 (99.6\% agreement: 646 windows detected by both models, 5 by gpt-6-luna only, 0 by o4-mini only, 761 by neither), so the gate is passed. A full repeat of the bridge condition gives a kappa of 0.98 against the first pass (1{,}476 pairs), which sets the scale of the run-to-run noise."
