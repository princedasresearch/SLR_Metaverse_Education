# Unresolved Issues
**Date:** 2026-12-12 | **State:** after workbook cleanup v2 (not final). Carry-over items from `audit/PROJECT_ORIENTATION_REPORT.md` are listed at the end.

| ID | Issue | Evidence | Needed from researcher |
|---|---|---|---|
| U1 | `Logic_Check` (Coding column BC) shows `#NAME?` in Excel for all 175 rows | The formula uses `TEXTJOIN` stored without the `_xlfn.` prefix (a Google Sheets export artifact). The same error appears when the pre-cleanup workbook is opened in Excel and recalculated, so it is not caused by this cleanup. The check results are therefore unavailable. | Approve a one-token repair (`TEXTJOIN` to `_xlfn.TEXTJOIN`, or re-enter the formula in Excel). I did not change formula text. |
| U2 | `Limitation_Other_Specify` blank for C49, C62; `Future_Other_Specify` blank for C56 | The matching `*_Cat` value contains `Other`, so a blank means the "Other" item was not specified. | PDF check of the three papers, or approval to code as Unclear. |
| U3 | Literature Matrix `Agentic_Capabilities` blank for C85 | Coding says `N/A` (Conceptual) but the Matrix text describes reviewed AI agents. | PDF check of C85. |
| U4 | Coding values outside codebook labels (not changed, as instructed) | `Capability_Evidence`: `Demonstrated` 6, `None` 1. `Agentic_Level`: `Single-agent` 1, `Multi-agent` 2. `Edu_Level`: `Higher-Education` 5, `Secondary` 1 (codebook: Higher-ed). `Closed_Loop`: `None` 3. Limitation_Cat and Future_Cat use `Methodological`, `Technical`, `Ethical`. Many free-text values in Arch_Pattern, Platform, Deployment, Domain, Eval_Type, Eval_Design. | Decide which are open-coded by design, which need mapping, and approve any vocabulary additions. |
| U5 | `Coder` and `Row_Confidence` blank for all 175 papers | Analysis #15 and #18 depend on them. | Who coded each paper, and the confidence rule. |
| U6 | Follow-up evidence needs verification | `Eval_Design = Longitudinal` for C42, S27, S55. C23 and C57 mention follow-up terms in their evidence text but are not coded Longitudinal. | PDF check before RQ4.3 follow-up counts are reported. |
| U7 | RQ changes await approval | RQ1.4, RQ3 main, RQ4.3, RQ5 main reworded; analysis #19 added. | Approve or amend each wording; approve the gap-synthesis thresholds and the use of Matrix `Reported_Gaps` / `Review_Relevant_Gap`. |
| U8 | Pre-Screening and Unaccessed_papers gaps | 95 blank `Decision`/`Tier` rows; 118 rows with blank criteria; 1 blank status. Unchanged. | Explain what these rows are (see PRISMA items below). |
| U9 | Full Excel recalculation is done, but the saved formulas were not independently checked beyond text and value comparison | See Workbook_Cleanup_Report section 6. | None, unless you want a second reviewer. |

## Carry-over from the orientation report (still open)
- PRISMA flow numbers do not reconcile (`Statistics` 323 / 68 / 175 / 80 vs `Pre-Screening` 349 rows with 175 included, 79 excluded, 95 blank).
- No written protocol, eligibility criteria, per-database counts, stage-wise screening counts or exclusion reasons.
- Core/Supporting survives in the `C`/`S` ID prefix, the PDF folders and `Pre-Screening.Tier`; Study_Role is the only analytic category.
- The 13 "Cant Download" papers in `Unaccessed_papers` are not linked to the 175.
- PDFs are in `C:\Users\HP\Downloads\Final-Selected-Papers`, not in `02_Papers`. S64 is resolved: see the cleanup report.
- Coder-2 files not yet supplied or opened.
- IEEE Access article type and template version unconfirmed.

## Status update 2026-12-12 (after researcher decisions A to E)
- **U1 resolved in v3:** `Logic_Check` repaired and Check 11 updated; verified (see `Logic_Check_Verification_Report.md` section 6). v2 and the Working file keep the old formulas.
- **U4 in progress:** approved mappings (Higher-Education to Higher-ed; Future_Cat Ethical to Ethics) are stored in `Value_Harmonization_Map.xlsx` and **not applied**. Conditional and HOLD items need PDF verification (`PDF_Verification_Checklist.md`, Part A).
- **U7 partly resolved:** Option A thresholds and the crosswalk are approved and documented in `Analysis19_Specification.md`; no themes counted.
- **PRISMA items:** open, tracked in `PRISMA_Source_Recovery_Checklist.md`. The figure 80 is not treated as verified.
- **Not started, by instruction:** workbook freeze, inter-coder reliability.
