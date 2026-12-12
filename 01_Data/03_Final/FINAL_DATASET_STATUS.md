# Final Dataset Status — v1.0 (2026-12-12)

**The dataset is frozen as-is, with documented limitations. No coding value was changed.** This is a preservation-based finalization, not a claim that every coding issue is resolved.

| Item | Value |
|---|---|
| Final workbook | `SLR_Master_Workbook_FINAL_v1.0.xlsx` |
| Source | `01_Data/02_Working/SLR_Master_Workbook_PartA_Verified_v1.xlsx` (byte-for-byte copy; SHA256 identical) |
| SHA256 (workbook) | `30614465865e54101b737bc4dc59e8061ac3964155d8827d6cd15ba2a42f1bd5` |
| Coding export | `SLR_Coding_Data_FINAL.csv` (175 rows, 55 columns, UTF-8 with BOM) |
| SHA256 (CSV) | `b60c99034391a3f66f26ef67c442b7c65a64c4d9baffa118efede87c877bf030` |
| Included papers | 175 unique Paper_IDs: Primary 96, Secondary 57, Conceptual 22 (verified in the workbook audit) |

## CSV export behaviour
- Source sheet: `Coding`, header row plus all rows with a Paper_ID. All 8,925 non-formula cells were compared with the workbook: 0 differences.
- The workbook stores formulas without computed values. Four columns are formula-derived: `Capability_Profile`, `Include_in_RQ1_4`, `Quality_Score`, `Logic_Check`. In the CSV they hold values computed by an independent Python re-implementation of the workbook formulas (not Excel-calculated). `Logic_Check` is empty for all 175 rows, meaning no flag was raised by the re-implementation. The formulas themselves are preserved in the workbook.

## Limitations kept visible (nothing fixed)
- 101 token occurrences in controlled-vocabulary columns lie outside the current codebook (for example `Demonstrated` x6; `Technical`, `Methodological` and `Ethical` in Limitation_Cat/Future_Cat; `None` in Closed_Loop x2). List: `03_Audit/Finalization/WORKBOOK_VERSION_COMPARISON.xlsx`, sheet `Noncodebook_Values`.
- `Coder` and `Row_Confidence` are blank where they are blank (all 175 rows).
- PRISMA counts 323 (collected), 68 (duplicates) and 80 (exclusions) are researcher-stated and not independently traceable to records; they are not presented as verified. See `03_Audit/PRISMA_Reconciliation_Report.md` and `03_Audit/Finalization/PRISMA_STATUS_FOR_FINALIZATION.md`.
- The codebook authority is the `General_codebook` sheet; `01_Data/Codebook/SLR_Codebook.xlsx` is an empty placeholder.
- Project-title wording differs between `CLAUDE.md`/`Research_Overview_recovered.md` and the finalization brief; no historical file was changed.
- Open items remain in `03_Audit/Unresolved_Issues.md`, `03_Audit/PartA_Correction_Report.md` and `03_Audit/Finalization/DECISION_REGISTER.md`.

## IRR
Pre-consensus IRR finalized and preserved. Round 2 cancelled by researcher — not executed. Consensus coding not undertaken. No new Kappa calculations were performed during finalization.
