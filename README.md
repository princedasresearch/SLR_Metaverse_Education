# SLR-Metaverse

**Working title:** From AI Capabilities to Educational Evidence: A Systematic Review of Generative, Multimodal, and Agentic AI in Metaverse and Immersive Learning Environments (target: IEEE Access). The title wording differs slightly in some project documents; see `03_Audit/Finalization/PROJECT_ORIENTATION_FINAL.md`.

**Scope.** How generative, multimodal and agentic AI are used in education within metaverse and immersive learning environments, organised by the CAPE framework (Capabilities, Architecture, Pedagogy, Evidence) and five research questions (RQ1–RQ5; see the `Research_Questions` sheet of the master workbook).

## Corpus (verified in the final workbook)
175 included papers: Primary 96, Secondary 57, Conceptual 22 (`Study_Role` is the only analytic category). The PRISMA counts of 323 records collected, 68 duplicates and 80 exclusions are researcher-stated and **not independently traceable**; see the PRISMA reports.

## Repository structure
| Folder | Content |
|---|---|
| `01_Data/01_Original` | original workbook export (unchanged) |
| `01_Data/02_Working` | earlier workbook versions (history) |
| `01_Data/03_Final` | **final master workbook v1.0, CSV export, dataset status** |
| `03_Audit` | corrections, harmonization, PRISMA, verification and unresolved-issue reports; `Finalization/` holds the version audit, file inventory and decision register |
| `04_Analysis` | prepared folders and `ANALYSIS_EXECUTION_PLAN.md` (no results yet) |
| `05_Manuscript`, `06_Validation` | manuscript placeholders (empty), QA and release reports |
| `07_IRR` | inter-rater reliability archive (see below) |
| `08_Research_Archive` | checksums and version manifest |

## Final dataset and codebook
- Master workbook: `01_Data/03_Final/SLR_Master_Workbook_FINAL_v1.0.xlsx` (byte-identical copy of `PartA_Verified_v1`); coding export `SLR_Coding_Data_FINAL.csv`; status and limits in `FINAL_DATASET_STATUS.md`.
- Codebook: the `General_codebook` sheet of the workbook (the file `01_Data/Codebook/SLR_Codebook.xlsx` is an empty placeholder). Draft dictionary: `03_Audit/Finalization/Data_Dictionary_DRAFT.md`.
- Audit reports: `03_Audit/` and `03_Audit/Finalization/`.

## Inter-rater reliability
Two coders independently coded 36 papers (19 Primary, 12 Secondary, 5 Conceptual). Cohen's kappa, weighted kappa and paired bootstrap 95% CIs (2,000 replicates, fixed seed) were computed **before** any consensus; an independent re-computation of 51 result rows found 0 mismatches. Of 35 primary kappa estimates, 33 are at or above 0.61; Eval_Type Usability-perception and Qualitative are 0.6087 (below the 0.61 target). The planned remediation (Round 2) was cancelled by the researcher and not executed, so Plan Rule 9 is a documented deviation; consensus coding was not undertaken. Archive index: `07_IRR/FINAL_IRR_ARCHIVE_INDEX.md`.

## Analysis status
The RQ1–RQ5 analyses have **not** been run; no result is reported here. The manuscript files are empty placeholders.

## Known limitations
101 values in controlled columns lie outside the current codebook; `Coder` and `Row_Confidence` are blank; PRISMA gaps (see above); IRR sampling frame of 75 (Plan) versus 79/78 (workbook-reproducible) unresolved; Coder 2's exposure to an earlier 18-paper sample not verified at paper level; small IRR samples with wide intervals; some Round 2 working files were deleted by the researcher after cancellation.

## Reproducibility
- Python 3 with `openpyxl`, `numpy`, `scikit-learn` (verification) and `python-docx`.
- IRR: scripts in `07_IRR/IRR_Project/Analysis/` (`IRR_Analysis.py`, `IRR_Verify.py`) take `--root <path to 07_IRR/IRR_Project>`, e.g. `python -I IRR_Analysis.py --root <root>`. They write into the results folder, so rerun them only on a **copy** of the archive to avoid overwriting the stored baseline. Rerunning is not needed to use the stored results.
- Integrity: `08_Research_Archive/SHA256_inventory_Final.txt`, `07_IRR/IRR_Project/Manifests/`, and per-file hashes in `03_Audit/Finalization/PROJECT_FILE_INVENTORY.csv`.
- Full-text PDFs of included papers are not stored in this repository.
