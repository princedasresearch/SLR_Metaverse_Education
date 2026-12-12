# Final Project QA Report — 2026-12-12
Read-only QA run by `03_Audit/Finalization/scripts/p6_report_qa.py` after the other finalization steps. **Overall: NOT PASS — 5 critical items are BLOCKED; the project is not ready for freeze or release.**

| Check | Status | Detail |
|---|---|---|
| Paper counts (PartA) | **PASS** | Coding 175 rows/175 unique; roles {'Primary': 96, 'Conceptual': 22, 'Secondary': 57}; Literature _Matrix 175 IDs; Pre-Screening Included 175 |
| Coding vs Literature Matrix ID sets | **PASS** | identical |
| Original workbook unchanged | **PASS WITH LIMITATIONS** | No write operation touched it in this task; SHA256 identical to Working and the backup (a055ea633e07...); modified 2026-12-12T00:53; no pre-task hash had been recorded |
| Final workbook equals selected source | **NOT APPLICABLE** | final workbook not created (freeze blocked) |
| CSV export consistent with workbook | **NOT APPLICABLE** | no CSV created |
| Codebook final | **BLOCKED** | SLR_Codebook.xlsx is an empty placeholder; General_codebook sheet is the only codebook |
| PRISMA final | **BLOCKED** | open reconciliation items; see PRISMA_STATUS_FOR_FINALIZATION.md |
| Derived fields / formulas | **PASS WITH LIMITATIONS** | re-implemented in Python, not Excel-computed |
| IRR hashes/verification | **PASS WITH LIMITATIONS** | Final_Closure inventory 33/33 match, inputs MD5 match, ZIP checksum matches, stored verification 51 rows/0 mismatches (not rerun); 3 intentional differences vs the original 24-file inventory |
| No IRR statistic recalculated; no Round 2/consensus execution | **PASS** | no IRR script was run in this task; no sampling or coding performed (verified by the scripts executed: p1-p6 only read workbooks) |
| Round 2 files preserved | **BLOCKED** | deleted earlier on researcher instruction; documented |
| Empty deliverable placeholders | **BLOCKED** | manuscript (10 files), references.bib, README.md, Analysis_Report.md, Evidence_Matrix.xlsx, SLR_Codebook.xlsx, 4 validation documents and Data_Audit.md are zero bytes |
| README_REVIEWER_FINAL.md relative paths | **PASS WITH LIMITATIONS** | missing (to be created later or not yet existing): 08_Research_Archive/ |
| Secrets / credentials scan | **PASS** | pattern search (API keys, private keys, tokens, key assignments) found no matches in text, scripts, json or csv |
| E-mail / name scan | **PASS** | no e-mail or name string in text files or in the XML of any .xlsx/.docx |
| Unapproved coding changes in this task | **PASS** | no workbook was saved; only new files were written |
| Git readiness | **BLOCKED** | not a Git repository; no push attempted |
| Manuscript claims vs data | **NOT VERIFIED** | no manuscript text exists |
| Unresolved issues documented | **PASS** | DECISION_REGISTER.md D1-D10; Unresolved_Issues.md; PRISMA checklist |

Status scale: PASS, PASS WITH LIMITATIONS, BLOCKED, NOT APPLICABLE, NOT VERIFIED. Hashes recorded after this report was written are in `08_Research_Archive/SHA256_inventory_Final.txt` (generated last, so it also covers this report).
