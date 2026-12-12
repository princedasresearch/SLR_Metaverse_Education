# Logic_Check Verification Report
**Phase:** 5 validation (no workbook modified). **Date:** 2026-12-12.
**Examined:** `01_Data/02_Working/SLR_Master_Workbook_Working_v2.xlsx`, sheet `Coding`, column BC (`Logic_Check`).
**Test copy (outside the project):** `C:\Users\HP\AppData\Local\Temp\claude\s\407066884288\scratchpad\test\v2_xlfn_test.xlsx`.
**Workbook state:** MD5 of `Working.xlsx` (5a58e077…) and `Working_v2.xlsx` (ecbaf762…) is identical before and after the test. The Original and the backup have the same hash as `Working.xlsx`.

## 1. The formula (row 2; rows 3 to 176 are the same with the row number changed)
```
=IF($A2="","",TEXTJOIN("; ",TRUE,
IF(AND($G2<>"Primary",$G2<>"Secondary",$G2<>"Conceptual"),"Invalid Study_Role",""),
IF(AND($G2<>"Primary",OR($H2<>"N/A",$J2<>"N/A",$L2<>"N/A",$O2<>"N/A",$Q2<>"N/A",$S2<>"N/A",$U2<>"N/A",$V2<>"N/A",$W2<>"N/A")),"NonPrimary system fields: review",""),
IF(AND($G2<>"Primary",OR($Y2<>"N/A",$Z2<>"N/A",$AA2<>"N/A",$AB2<>"N/A",$AC2<>"N/A",$AG2<>"N/A",$AI2<>"N/A",$AS2<>"N/A",$AT2<>"N/A",$AU2<>"N/A",$AV2<>"N/A",$AW2<>"N/A")),"NonPrimary primary-only fields: review",""),
IF(AND($G2="Primary",OR($H2="",$J2="",$L2="",$O2="",$Q2="",$S2="",$U2="",$V2="",$W2="")),"Primary system fields blank",""),
IF(AND($G2="Primary",COUNT($AS2:$AW2)<>5),"Q1-Q5 incomplete",""),
IF(AND($G2="Primary",$AV2=1,$AE2="No-comparison"),"Q4 conflicts with Comparison_Type",""),
IF(AND($G2="Primary",$AV2=0,$AE2<>"No-comparison",$AE2<>"N/A"),"Q4 conflicts with Comparison_Type",""),
IF(AND($G2="Primary",$AT2=1,NOT(ISNUMBER($AD2))),"Q2=1 but Sample_Size not numeric",""),
IF(AND($G2="Primary",$AI2="E4",$AE2="No-comparison"),"E4 but no comparison",""),
IF(AND($G2="Primary",OR($AI2="E3",$AI2="E4"),ISERROR(SEARCH("Learning-outcome",$AB2))),"E3/E4 without Learning-outcome",""),
IF(AND($L2="Agentic",OR($M2="",$M2="EMPTY",$M2="N/A")),"Agentic feature missing",""),
IF(AND($S2="Full",$L2<>"Agentic"),"Full closed-loop but Agentic_Level not Agentic",""),
IF(AND($G2="Primary",$AG2="No-claim",$AF2<>"No-claim",$AF2<>"N/A"),"Claimed_Benefit conflicts with No-claim",""),
IF(AND($F2<>"",ISNA(MATCH($F2,{"Journal","Conference","Book-chapter","Other"},0))),"Invalid Venue_Type","")
))
```
Length 1,577 characters (Excel limit 8,192). Column map, checked against the header row: F Venue_Type, G Study_Role, H GenAI_Type, J Multimodal, L Agentic_Level, M Agentic_Features, O Capability_Evidence, Q Arch_Pattern, S Closed_Loop, U Platform, V Deployment, W Instructional_Role, Y Domain, Z Edu_Level, AA Theory_Grounding, AB Eval_Type, AC Eval_Design, AD Sample_Size, AE Comparison_Type, AF Claimed_Benefit, AG Claim_Supported, AI Evidence_Grade, AS to AW Q1 to Q5. Every reference points to the intended variable.

## 2. Why `#NAME?` appears
1. `TEXTJOIN` was added in Excel 2019. In an `.xlsx` file, such functions must be stored with the prefix `_xlfn.` (`_xlfn.TEXTJOIN`).
2. The workbook came from a Google Sheets export, which writes plain `TEXTJOIN(`. Excel does not recognise the unprefixed name and returns `#NAME?`.
3. When Excel saves such a file it relabels the name `_xludf.TEXTJOIN` ("user-defined function"), which keeps the error. I reverted that relabel in v2 to keep the original text.
4. The error was already present when the pre-cleanup workbook was opened in Excel. The cleanup did not cause it. Because the formula is wrapped in an `IF`, the error appears only in the 175 data rows (rows 177 onward are now empty).

## 3. Test on a separate copy
| Step | Result |
|---|---|
| Copy of v2 made in the scratchpad (project files untouched) | Done |
| `TEXTJOIN(` replaced by `_xlfn.TEXTJOIN(` in the copy's sheet XML | 175 replacements, nothing else changed |
| Opened in Excel 16.0 and fully recalculated (`CalculateFull`) | **0 error cells in rows 2 to 176** |
| Excel results vs an independent re-implementation of the 15 checks in Python (reading the same cell values) | **175 of 175 rows identical, 0 mismatches** |
| Output | All 175 rows return an empty string, meaning no check fired |

## 4. Review of the formula logic
| # | Check | Assessment |
|---|---|---|
| 1 | Study_Role must be Primary, Secondary or Conceptual | Correct |
| 2 | Non-Primary papers must have `N/A` in system fields (H, J, L, O, Q, S, U, V, W) | Correct, matches `Applies_To` |
| 3 | Non-Primary papers must have `N/A` in primary-only fields (Y, Z, AA, AB, AC, AG, AI, AS to AW) | Correct |
| 4 | Primary papers must not have blank system fields | Correct (blank test only, `N/A` is allowed) |
| 5 | Q1 to Q5 must all be numeric for Primary papers | Correct |
| 6 and 7 | Q4 versus Comparison_Type | Correct. Both give the same message. |
| 8 | Q2 = 1 needs a numeric Sample_Size | Correct |
| 9 | E4 needs a comparison | Correct (E4 is defined as outcome measured with a comparison condition) |
| 10 | E3/E4 need Learning-outcome in Eval_Type | Correct (`SEARCH` is case-insensitive, which suits multi-label text) |
| 11 | Level Agentic needs features (not blank, `EMPTY`, `N/A`) | Correct for the current data. After `EMPTY` became `None`, the test for `"EMPTY"` is obsolete, and a paper coded Agentic with Features `None` would not be flagged. No such row exists now (0 of 28). A suggested optional addition is `$M2="None"`. |
| 12 | Closed_Loop `Full` needs Level Agentic | Correct for the codebook value `Full`. (`Single-agent`/`Multi-agent`, if mapped, would also need to be accepted: see the mapping proposal.) |
| 13 | Claim_Supported `No-claim` vs Claimed_Benefit | Correct |
| 14 | Venue_Type in {Journal, Conference, Book-chapter, Other} | Correct. It reads the controlled list inline, so it must be edited if the codebook list changes. |
The formula flags inconsistencies only; it does not check values against the codebook (see the mapping proposal for non-codebook values).

## 5. Recommendation (needs your approval; nothing applied)
Create `SLR_Master_Workbook_Working_v3.xlsx` from v2 with the single token change `TEXTJOIN(` to `_xlfn.TEXTJOIN(` in column BC (175 cells), recalculate in Excel, and log it in the correction log. Alternative: re-enter the formula in Excel. Optional: add `$M2="None"` to check 11 (a logic change, so separate approval).

## 6. Update 2026-12-12: approved and applied (researcher decision C)
`SLR_Master_Workbook_Working_v3.xlsx` was created from v2 (v2 and Original unchanged). Two changes to the 175 `Logic_Check` formulas, logged separately in `Correction_Log.xlsx` (175 rows each): (1) `TEXTJOIN(` to `_xlfn.TEXTJOIN(`; (2) Check 11 now also tests `$M="None"`. Results after a full Excel recalculation and save: 0 error cells; all 175 rows return an empty string; Python re-implementation (with the updated check 11) matches Excel in 175 of 175 rows; every BC formula differs from v2 only by the two approved edits (0 exceptions); no other cell differs from v2 in any sheet; tables, data validation and ghost-range clearing intact. In-memory test (not saved): Agentic_Level = Agentic with Agentic_Features of `None`, `EMPTY` or `N/A` each returns "Agentic feature missing", and restoring the original value returns an empty string.
