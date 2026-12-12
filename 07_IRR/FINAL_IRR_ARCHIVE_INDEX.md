# Final IRR Archive Index — 2026-12-12
**Pre-consensus IRR: FINALIZED AND PRESERVED. Round 2: CANCELLED BY RESEARCHER — NOT EXECUTED. Consensus coding: NOT UNDERTAKEN (CONSENSUS NOT UNDERTAKEN — outside the approved IRR scope).**
**No new IRR statistics were calculated during this finalization.** No coder files were merged and no consensus dataset exists.

## Authoritative files (`07_IRR/IRR_Project/` unless stated)
| Role | Path |
|---|---|
| Final statistics | `Results/IRR_Results_Preconsensus.xlsx`, `Results/IRR_Results_Addendum.xlsx`, `Results/results.json` |
| Independent verification | `Results/IRR_Verification.json` (51 rows, 0 mismatches) |
| Baseline report | `Reports/IRR_Report_Preconsensus.docx` |
| Closure | `Reports/IRR_Final_Closure_Report.docx`, `Decision_Logs/IRR_Final_Closure_Decision_Log.xlsx` |
| Scripts | `Analysis/IRR_Analysis.py`, `IRR_Verify.py`, `IRR_Package_Builder.py` (plus closure scripts `IRR_Closure.py`, `IRR_Final_Close.py`) |
| Manifests | `Manifests/IRR_Manifest.txt`, `Manifests/SHA256_inventory.txt` (original), `Manifests/SHA256_inventory_Final_Closure.txt` |
| Inputs | `Original_Inputs/` (3 files); normalized Coder 2 copy and log in `Normalized_Working/` |
| Disagreements | `Disagreement_Resolution/IRR_Disagreement_Resolution.xlsx` (consensus columns blank); `IRR_Consensus_Workbook.xlsx` is an inactive, empty-of-outcomes prepared file marked NOT STARTED |
| Original archive | `07_IRR/IRR_Project_Package.zip` (+ `.sha256.txt`), unmodified |

Legacy duplicates in `07_IRR/Input/` and `07_IRR/Output/` are preserved.

## Verification run in this task (read-only; nothing recalculated)
| Object | Result |
|---|---|
| `Final_Closure inventory` | 33 files listed; 33 match; mismatches: none |
| `07_IRR/Input/IRR_Plan_36.xlsx` | MD5 matches recorded value |
| `07_IRR/Input/IRR_Coder1_Sheet_36.xlsx` | MD5 matches recorded value |
| `07_IRR/Input/IRR_Coder2_Blind_Sheet_36.xlsx` | MD5 matches recorded value |
| `07_IRR/IRR_Project/Normalized_Working/IRR_Coder2_Blind_Sheet_36_Normalized.xlsx` | MD5 matches recorded value |
| `07_IRR/IRR_Project/Original_Inputs/IRR_Plan_36.xlsx` | MD5 matches |
| `07_IRR/IRR_Project/Original_Inputs/IRR_Coder1_Sheet_36.xlsx` | MD5 matches |
| `07_IRR/IRR_Project/Original_Inputs/IRR_Coder2_Blind_Sheet_36.xlsx` | MD5 matches |
| `IRR_Project_Package.zip` | SHA256 2b835c80b20e... matches its checksum file |
| `IRR_Verification.json` | rows_checked 51, mismatches 0 (read from the stored file; verification was not rerun) |
| `Original SHA256_inventory.txt (24 files)` | 21 match; differ/missing: ['Decision_Logs/IRR_Decision_Log.xlsx', 'Manifests/IRR_Manifest.txt', 'Remediation/IRR_Rule9_Remediation_Plan.docx'] |

The files that differ from the original 24-file inventory were changed in earlier, documented steps (decision log updated, manifest updated at closure, Rule 9 plan deleted by instruction); earlier versions of the logs and manifest are in `Decision_Logs/Archive/` and `Manifests/Archive/`.

## Preserved results (from the stored baseline; not recomputed)
35 primary Kappa estimates: 33 at or above 0.61, two below (Eval_Type Usability-perception 0.6087 and Qualitative 0.6087, both disclosed as below target). Nine estimates have a CI lower bound below 0.61. Bootstrap 2,000 replicates per applicable row; undefined replicates 251/78,000 (0.32%), highest share in one row 5.1%. S49 Demonstrated sensitivity calculated and documented; S49's original value unchanged.

## Researcher-approved deviation and limitations
- Plan Rule 9 remediation was not implemented (researcher decision). Full compliance is not claimed.
- Sampling frame: Plan says 75; reproducible workbook alternatives are 79/78. Unresolved.
- Coder 2 exposure to the earlier 18-paper sample: researcher stated none; not verified at paper level. Complete blinding is not claimed.
- Invalid and non-codebook labels were preserved, not corrected. Small samples, wide intervals.

## Preservation gap (disclosed)
Round 2 working files and the Rule 9 plan were deleted on the researcher's instruction after cancellation. The brief for this finalization asks that they be preserved; they cannot be. Evidence of the cancelled work remains in the decision logs and closure report.
