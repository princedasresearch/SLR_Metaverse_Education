# Project Orientation (Finalization audit) — 2026-12-12
**Phase:** finalization/preservation audit. **Inputs:** the full repository, read-only. **Changed:** only new files under `03_Audit/Finalization/`, `04_Analysis/`, `07_IRR/`, `08_Research_Archive/` and the repository root (listed in the handover).

## 1. Actual layout (156 files before this task; full list in `PROJECT_FILE_INVENTORY.csv`)
The filesystem matches the reported tree, with these differences: `01_Data/02_Working/_backup/` holds one file; `03_Audit/Finalization/` is new; `08_Research_Archive/` is new; `07_IRR/IRR_Project/` contains `Analysis, Decision_Logs, Disagreement_Resolution, Manifests, Normalized_Working, Original_Inputs, Reports, Results`. The `Remediation/` and `Round_2/` folders no longer exist (see section 5). `03_Audit/Audit_Reports/` holds 3 scripts, not reports. The repository is **not a Git repository**.

## 2. Empty files (zero bytes) — they are placeholders, not content
- `03_Audit/Data_Audit.md`
- `04_Analysis/Analysis_Report.md`
- `05_Manuscript/main.md`
- `05_Manuscript/references.bib`
- `05_Manuscript/sections/01_Introduction.md`
- `05_Manuscript/sections/02_Related_Work.md`
- `05_Manuscript/sections/03_Methodology.md`
- `05_Manuscript/sections/04_Results.md`
- `05_Manuscript/sections/05_Discussion.md`
- `05_Manuscript/sections/06_Research_Agenda.md`
- `05_Manuscript/sections/07_Limitations.md`
- `05_Manuscript/sections/08_Conclusion.md`
- `06_Validation/Evidence_Verification_Report.md`
- `06_Validation/Final_QA.md`
- `06_Validation/PRISMA_Checklist.md`
- `06_Validation/Submission_Checklist.md`
- `README.md`

## 3. Empty folders
- `01_Data/03_Final`
- `02_Papers/Conceptual`
- `02_Papers/Primary`
- `02_Papers/Secondary`
- `04_Analysis/figures`
- `04_Analysis/outputs`
- `04_Analysis/scripts`
- `04_Analysis/tables`
The PDFs are not in `02_Papers/`; they sit outside the repository (`C:\Users\HP\Downloads\...`).

## 4. Duplicates (recorded, nothing deleted)
- `Original`, `Working` and `_backup/..._pre-cleanup.xlsx` are byte-identical.
- `01_Data/Codebook/SLR_Codebook.xlsx` and `06_Validation/Evidence_Matrix.xlsx` are byte-identical **and empty** (one blank sheet, A1 only). The actual codebook lives in the `General_codebook` sheet of the master workbook.
- `07_IRR/Input` and `07_IRR/Output` duplicate files in `07_IRR/IRR_Project/` (7 pairs).

## 5. Known preservation gap
By researcher instruction (2026-12-12, "delete things related to Round 2"), the Round 2 working files were deleted: the `Round_2/` folder, `Remediation/`, four Round 2 scripts, one addendum and three intermediate inventories. This task's brief says Round 2 artifacts must be preserved; they cannot be, because they no longer exist. The audit trail survives in the IRR decision logs (FIN-/R2A- entries) and in the final closure report section 7. The original IRR ZIP still contains the earlier Rule 9 plan.

## 6. Broken or unmatched references (sample, from backtick file mentions in non-empty .md files)
- `03_Audit/Documentation_Change_Log_PartB_Removal.md` mentions `.sha256.txt`
- `03_Audit/Logic_Check_Verification_Report.md` mentions `Working.xlsx`
- `03_Audit/Logic_Check_Verification_Report.md` mentions `Working_v2.xlsx`
- `audit/PROJECT_ORIENTATION_REPORT.md` mentions `Meta_Edu_AI.xlsx`
- `audit/PROJECT_ORIENTATION_REPORT.md` mentions `PRISMA_Protocol.md`
- `audit/PROJECT_ORIENTATION_REPORT.md` mentions `Research_Questions.md`
(Some mentions point to files outside the repository, such as PDFs in Downloads, or to files created later by this task.)

## 7. Inconsistencies noted
- Project title: this task's brief says "A Systematic Review of Metaverse and Multimodal Agentic AI in Education: Applications, Challenges, and Future Directions"; `CLAUDE.md` and `Research_Overview_recovered.md` give "From AI Capabilities to Educational Evidence: ...". **UNRESOLVED**; I did not choose.
- `README.md` is empty.
- `audit/` (lowercase) and `03_Audit/` coexist.
- Manifests: the files created by this task are not in any earlier manifest; the earlier IRR inventories cover IRR files only.

## 8. Authoritative-source candidates
| Item | Candidate | Status |
|---|---|---|
| Master workbook | `01_Data/02_Working/SLR_Master_Workbook_PartA_Verified_v1.xlsx` | Recommended lineage tip; **not frozen** |
| Original export | `01_Data/01_Original/SLR_Master_Workbook_Original.xlsx` | Historical, immutable |
| Codebook | `General_codebook` sheet inside the workbook | `SLR_Codebook.xlsx` is empty |
| IRR | closure artifacts listed in `07_IRR/FINAL_IRR_ARCHIVE_INDEX.md` | Authoritative, finalized |
