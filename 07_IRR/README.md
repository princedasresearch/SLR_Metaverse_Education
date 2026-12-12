# 07_IRR — Inter-Rater Reliability archive (pre-consensus, finalized)

**Status:** pre-consensus IRR statistical analysis FINALIZED AND PRESERVED. Round 2 (Plan Rule 9 remediation) CANCELLED BY RESEARCHER — NOT EXECUTED. Consensus coding NOT UNDERTAKEN. No Kappa was recalculated during repository finalization. A complete index with verification results is in `FINAL_IRR_ARCHIVE_INDEX.md`.

## How the 36-paper sample was used
A random sample of 36 of the 175 included papers (19 Primary, 12 Secondary, 5 Conceptual; seed 2026) was coded independently by two coders from the PDFs and the codebook, in a shuffled order. Tier A (all 36): `Study_Role` and each limitation/future theme as a yes/no label. Tier B (the 19 Primary papers coded as Primary by both coders): ordinal variables with linear-weighted kappa (Evidence_Grade, Capability_Evidence, Closed_Loop, Agentic_Level); nominal variables with Cohen's kappa (for example Multimodal, Theory_Grounding, Domain, Arch_Pattern in 7 groups, Instructional_Role in 4 groups); multi-label variables (GenAI_Type, Eval_Type) as per-label kappas; Q1–Q5 as percent agreement only. Calibration papers C19, C42 and S96 were outside the sample and not counted.

## Files compared
`Original_Inputs/IRR_Coder1_Sheet_36.xlsx` (Coder 1) and `Original_Inputs/IRR_Coder2_Blind_Sheet_36.xlsx` (Coder 2), matched by Paper_ID, never by row position. The analysis used the original Coder 1 sheet and the normalized Coder 2 copy `Normalized_Working/IRR_Coder2_Blind_Sheet_36_Normalized.xlsx`. The plan is `Original_Inputs/IRR_Plan_36.xlsx`.

## Why Coder 2 was normalized
Thirty cells in 20 papers carried a leading blank-line artifact (`\n\n`) that would have made identical labels compare as different. Only those artifacts were trimmed, in a separate copy; every change is in `Normalized_Working/IRR_Coder2_Normalization_Log.xlsx`; all other cells are identical to the original. No coder label was altered and invalid labels were kept (not mapped).

## Statistics
Cohen's kappa; linear-weighted kappa on the Plan's fixed ordinal scales; per-label kappa for multi-label variables; percent agreement and the number of paired observations for every row. Labels with fewer than 3 positive papers (three sparse theme labels) and Q1–Q5 get percent agreement only. Literal N/A is a distinct category in the nominal primary results (companion variants without N/A pairs are reported); for ordinal variables N/A-versus-substantive pairs are excluded and counted separately. Papers with excluded or invalid pairs (for example S49 in eight Tier B analyses) are listed in the `Exclusion_Register` sheet; the S49 `Demonstrated` value has a sensitivity analysis (`S49_Sensitivity`).

## Bootstrap and confidence intervals
Paired percentile bootstrap, 2,000 replicates per applicable row, seed derived from 2026 and the statistic key; the 95% CI is taken from the valid replicates. Undefined replicates: 251 of 78,000 (0.32%); highest share in one row 5.1%; 17 statistics have degenerate intervals.

## Results below the 0.61 threshold
Of 35 primary-variant kappa estimates, 33 are at or above 0.61. **Eval_Type Usability-perception = 0.6087 and Eval_Type Qualitative = 0.6087 are below the Plan's target.** Nine estimates have a CI lower bound below 0.61. Plan Rule 9 required remediation; the researcher decided not to implement it, which is a documented, researcher-approved deviation. Full compliance with Rule 9 is not claimed.

## Limitations
- **Small samples / sparse categories:** 16–19 valid pairs per Tier B variable after exclusions; wide and sometimes degenerate intervals; sparse labels reported as percent agreement only.
- **Sampling frame (unresolved):** the Plan states a 75-paper Primary frame whose Paper_IDs are not recorded; workbook-reproducible alternatives give 79 or 78. The 36-paper sample was not changed.
- **Coder 2 exposure:** the researcher stated Coder 2 did not see the earlier 18-paper sample; this was not verified paper by paper. Complete blinding is not claimed.
- **Invalid and non-codebook labels** were preserved, not corrected (for example `Nio`, `Non-agentic`, `Non-generative-AI`, `Single-group`).
- **Round 2:** cancelled and never executed; its working files were later deleted at the researcher's instruction and are not in this archive (the decision logs record what was planned).
- **Consensus:** not undertaken. `Disagreement_Resolution/IRR_Disagreement_Resolution.xlsx` lists disagreements with blank consensus columns; `IRR_Consensus_Workbook.xlsx` is an inactive prepared file with no outcomes.

## Where to find things
| Need | Location (under `IRR_Project/` unless stated) |
|---|---|
| Original independent coding inputs | `Original_Inputs/` |
| Normalized analysis input and log | `Normalized_Working/` |
| Statistical outputs (all kappa results, bootstrap CIs, agreement, exclusions, sensitivity, reproducibility sheet) | `Results/IRR_Results_Preconsensus.xlsx`, `Results/IRR_Results_Addendum.xlsx`, `Results/results.json` |
| Analysis scripts | `Analysis/IRR_Analysis.py`, `IRR_Verify.py`, `IRR_Package_Builder.py` (closure scripts `IRR_Closure.py`, `IRR_Final_Close.py`) |
| Verification evidence | `Results/IRR_Verification.json` (51 rows re-computed independently, 0 mismatches); `Reports/IRR_Report_Preconsensus.docx` |
| Closure decisions | `Reports/IRR_Final_Closure_Report.docx`, `Decision_Logs/IRR_Final_Closure_Decision_Log.xlsx`, `Decision_Logs/IRR_Decision_Log.xlsx` and `Archive/` |
| Reports | `Reports/` |
| Manifests and checksums | `Manifests/IRR_Manifest.txt`, `Manifests/SHA256_inventory.txt` (original), `Manifests/SHA256_inventory_Final_Closure.txt` (final); `07_IRR/IRR_Project_Package.zip` with `.sha256.txt` |
| Index and verification run | `07_IRR/FINAL_IRR_ARCHIVE_INDEX.md` |
| Legacy early-phase copies | `07_IRR/Input/`, `07_IRR/Output/` |

## Reproducibility
`python -I IRR_Analysis.py --root <path to 07_IRR/IRR_Project>` (requires `numpy`, `openpyxl`, `scikit-learn` for the verifier). The scripts write to the results folder, so run them only on a copy of this archive. The stored results are final; rerunning is not required.

## Data sharing
The coder sheets hold Paper_IDs, coder labels and short evidence quotations from the included papers, with no personal data (scanned). They are included in this repository. If the researcher prefers to withhold them, remove `IRR_Project/Original_Inputs/` and `Normalized_Working/` and state "available on request"; nothing here was withheld.
