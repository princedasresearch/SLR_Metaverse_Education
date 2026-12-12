# Workbook Cleanup Report
**Phase:** 5 (correct the working workbook and validate). **Date:** 2026-12-12.
**Input:** `01_Data/02_Working/SLR_Master_Workbook_Working.xlsx`. **Output:** `01_Data/02_Working/SLR_Master_Workbook_Working_v2.xlsx` (working copy, not final).
**Backup:** `01_Data/02_Working/_backup/SLR_Master_Workbook_Working_BACKUP_pre-cleanup.xlsx`.
**Not changed:** `01_Data/01_Original/SLR_Master_Workbook_Original.xlsx` (byte-identical to the backup); the Working file; the 175 Paper_IDs; all other paper-level coding.
**Script:** `03_Audit/Audit_Reports/cleanup_workbook_v2.py`.

## 1. Changes
| Task | Result |
|---|---|
| `Agentic_Features` EMPTY | 46 found, 46 verified and replaced with `None`, 0 flagged (details in the Missing-Value report) |
| Missing-value policy | Documented; no blank was auto-filled; unresolved blanks listed in `Unresolved_Issues.md` |
| Ghost formulas | `AX177:AX199` (23 cells, `Capability_Profile`) and `BC177:BC186` (10 cells, `Logic_Check`) cleared. Before clearing, each was confirmed to be a formula with a blank Paper_ID in column A, outside the data (ends row 176). 33 cells in total. Rows 177 to 199 hold nothing else. |
| Cell notes/comments | **260 removed**: Coding 253, Literature _Matrix 6, Pre-Screening 1. The full text of every note is archived in `Correction_Log.xlsx` (category "Comment"), because they record an earlier audit (28 Nov 2026) and are not recoverable otherwise. |
| Research_Questions | Four wordings revised, alignment columns F to K added (see alignment report) |
| Analysis_Map | Notes added to #2, #3, #8, #11, #12; new analysis #19; table range extended to A1:G20 |
| Recalculation | `fullCalcOnLoad` set. Excel 16.0 was available: the workbook was opened, fully recalculated (`CalculateFull`) and saved. Excel rewrote `TEXTJOIN` as `_xludf.TEXTJOIN` on save; I reverted that rename in the file so formula text stays identical to the original (175 cells). |
| Correction log | `03_Audit/Correction_Log.xlsx`: 450 entries (46 replacements, 33 cleared formulas, 260 removed notes, 4 RQ rewordings, 95 RQ-alignment additions, 5 Analysis_Map note edits, 7 Analysis_Map additions), with sheet, cell, column, Paper_ID, original value, revised value, reason and action. |

## 2. Validation
| Check | Result |
|---|---|
| 175 Paper_IDs intact and unique | Pass: 175 unique in Literature _Matrix and in Coding, same order as before |
| Matrix and Coding IDs match | Pass: identical sets |
| No records deleted | Pass: data rows 2 to 176 present in all sheets |
| No silent coding change | Pass: cell-by-cell comparison with the backup. Coding differences are exactly `Agentic_Features` (46, logged), `AX` (23, ghost) and `BC` (10, ghost). Literature _Matrix, Pre-Screening, Search_Query, Statistics, Unaccessed_papers and General_codebook: 0 differences. |
| Missing-value replacements follow policy | Pass: all 46 are Primary, Level `Conversational-only`/`None`, evidence present |
| Ghost formulas cleared only in the given ranges | Pass: Coding formulas 714 to 681 (33 fewer); no other cell changed |
| Comments removed | Pass: 0 remain in any sheet |
| Formulas in the data range | `Capability_Profile`, `Include_in_RQ1_4`, `Quality_Score`: recalculated by Excel, 175 of 175 values equal the earlier cached values. `Logic_Check`: **#NAME? (pre-existing, U1)**. |
| Formatting and structure | Sheets, tables (5), data validation (1), freeze panes, column widths and sample cell styles unchanged. |
| RQs vs Analysis_Map vs fields | Every sub-question maps to named Coding columns and an analysis (alignment report); three marked Partial, one derived (RQ5 gaps). |

## 3. PDF availability (S64)
`S64.pdf` is available in the supplied paper folder `C:\Users\HP\Downloads\Final-Selected-Papers\Supporting\` (also identical copies in `All-Papers\Supporting`, `V4\V4.2` and Downloads root; same size and hash). With it, the Core and Supporting folders hold 175 PDFs matching the 175 Paper_IDs exactly (0 missing, 0 extra, all with a valid `%PDF-` header). Page-level content was not checked. `02_Papers` in the project is still empty.

## 4. Files created or modified
Created: `01_Data/02_Working/SLR_Master_Workbook_Working_v2.xlsx`, `01_Data/02_Working/_backup/…BACKUP_pre-cleanup.xlsx`, `03_Audit/Correction_Log.xlsx` (replaced the blank placeholder), `03_Audit/Missing_Value_Decision_Report.md`, `03_Audit/RQ_Analysis_Alignment_Report.md`, `03_Audit/Unresolved_Issues.md` (was empty), `03_Audit/Workbook_Cleanup_Report.md`, `03_Audit/Audit_Reports/cleanup_workbook_v2.py`.

## 5. Decisions needed
See `Unresolved_Issues.md` U1 to U8, especially the `TEXTJOIN` repair (U1) and RQ approval (U7).

## 6. Limitations
Excel recalculation and the text/value comparisons were done by script; no PDF content was read for this task. Inter-coder reliability was not started.
