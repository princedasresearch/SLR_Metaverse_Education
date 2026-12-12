# Missing-Value Decision Report
**Date:** 2026-12-12 | **Workbook:** `SLR_Master_Workbook_Working_v2.xlsx` (not final) | **Log:** `Correction_Log.xlsx` (category "Missing-value")

## 1. Policy applied
| Label | Meaning | Applied only when |
|---|---|---|
| `None` | Assessed, feature absent | The paper's other coded fields or evidence show the feature was assessed and is absent |
| `N/A` | Variable not applicable to the study | The codebook `Applies_To` excludes the paper (for example a review has no system) |
| `Not-reported` | The paper does not report it | The paper was read and the information is absent |
| `Unclear` | Information exists but is insufficient | Evidence is present but cannot settle the value |
| Blank | Coding incomplete or unresolved | Nothing justifies another label |

Rules followed: no blank was bulk-replaced with `N/A`; missing-value labels were never put into identifiers, formulas, free-text evidence fields, or administrative fields; no new controlled vocabulary was created; no taxonomy was changed to fit the codebook.

## 2. `Agentic_Features` = `EMPTY`
- **Counted in the current workbook:** 46 (not 50). All are in the Coding sheet, column M. `EMPTY` appears nowhere else in the workbook.
- **Verification of meaning:** all 46 are Primary studies. Their `Agentic_Level` is `Conversational-only` (38) or `None` (8). The codebook defines `Conversational-only` as "no agentic feature is shown" and `None` as "scripted, rule-based, or fixed", so both mean assessed-and-absent. All 46 have a filled `Agentic_Evid`. No `EMPTY` row has Level `Agentic`, `Single-agent`, `Multi-agent`, `Unclear` or `N/A`. The two rows where Level is `None` and Features was already coded (C53, S95) use `None`, which is the same convention.
- **Result:** 46 replaced with `None`; 0 flagged for review. After the change `Agentic_Features` holds `None` in 48 rows. Every replacement is in the log (original `EMPTY`, revised `None`, reason).
- **Caveat:** the codebook lists no `None` code for `Agentic_Features`. The replacement follows the missing-value policy and the existing C53 and S95 coding. Counts that use this column should treat `None` as "no feature present".

## 3. Blank cells
Scope: Coding rows 2 to 176 (all 55 columns), Literature Matrix rows 2 to 176 (37 columns), Pre-Screening, Unaccessed_papers.

| Location | Blanks | Decision |
|---|---|---|
| Coding `Coder` | 175 | Left blank. Administrative field, to be filled when coders are assigned (reliability phase). |
| Coding `Row_Confidence` | 175 | Left blank. Administrative judgement field. |
| Coding `Limitation_Other_Specify` | 2 (C49, C62) | **Unresolved.** `Limitation_Cat` contains `Other`, so `None` would contradict the coding, and the text needs the PDF. Retained blank. |
| Coding `Future_Other_Specify` | 1 (C56) | **Unresolved.** `Future_Cat` contains `Other`. Retained blank. |
| Literature Matrix `Agentic_Capabilities` | 1 (C85) | **Unresolved.** The Coding sheet has `N/A` (Conceptual) but the Matrix `Multimodal_AI_Use` text mentions reviewed AI agents. Cannot classify without the PDF. Retained blank. |
| Pre-Screening | 95 blank `Decision`/`Tier`; 118 rows with blank criteria columns; 96 blank titles | Left unchanged. These are screening records outside the 175 coded studies, and the correct values are unknown. Raised in the PRISMA issues (orientation report ISS-03 and ISS-04). |
| Unaccessed_papers | 1 blank status (row 98) | Left unchanged. |

Blank cells filled in this task: **0** (other than the 46 `EMPTY` values, which were not blank). Blank cells classified: 0. Blank cells left unresolved and documented: the rows above (353 blank Coding cells, 1 Matrix cell, plus the screening-sheet gaps). Of these, 350 are the two administrative columns; **3 Coding cells and 1 Matrix cell need a decision or a PDF check**.

## 4. Other missing-value observations (not changed)
- `N/A` is the dominant label (for example 96 in `GenAI_Type`), consistent with `Applies_To`. It was not altered.
- Values such as `Not-reported` in `Sample_Size` (22) and `Edu_Level` (18) already follow the policy.
- `Capability_Evidence` has `None` (1) and `Demonstrated` (6), which are not codebook labels. Not changed (see Unresolved_Issues U4).
