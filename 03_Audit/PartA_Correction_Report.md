# Part A Correction Report
**Phase:** 5 (correct working workbook). **Date:** 2026-12-12.
**Input:** `SLR_Master_Workbook_Working_v3.xlsx`. **Output:** `01_Data/02_Working/SLR_Master_Workbook_PartA_Verified_v1.xlsx` (changes made in the `Coding` sheet itself; changed cells highlighted yellow; every item logged in sheet `PartA_Correction_Log`).
**Evidence basis:** the researcher's Part A verification results, as listed in the task. I did not receive the underlying quotes or page numbers, so PDF_Page is "Not recorded" and no quotation is invented. Nothing in this task was re-verified against PDFs by me.

## Key finding
Most requested values were **already in the workbook** (v3 already held them) or **do not exist in the codebook**. Only 11 cells actually changed, and only to codebook values.

## 1. Part A corrections applied (3 cells)
| Paper | Column | Old | New |
|---|---|---|---|
| C14 | Agentic_Level | Multi-agent | Agentic |
| C53 | Closed_Loop | None | No |
| S99 | Agentic_Level | Multi-agent | Agentic |

Multi-agent evidence stays in Agentic_Features/Arch_Pattern (unchanged). Note: for S99 this reverses my earlier reading (NOT_APPLIED in `Harmonized_v1`); I followed your verification.

## 2. Approved harmonization applied (8 cells)
Edu_Level `Higher-Education` -> `Higher-ed`: C14, C25, C53, S8. Future_Cat token `Ethical` -> `Ethics`: C14, C28, S64, S96. The four Edu_Level cells also have a Part A requirement for the same value; each was applied once and both rationales are logged.

## 3. Requested values already set (no change; 12 log rows)
C11 Study_Role Conceptual and Q1-Q5 N/A (codebook defines N/A only for Q1-Q5/no-system role; all already N/A, nothing blanket-filled); C14 Capability_Evidence, Limitation_Cat; C25 Agentic_Level, Capability_Evidence; C53 Capability_Evidence; S8 Study_Role Primary; S49 Capability_Evidence; S99 Capability_Evidence; S103 Agentic_Level Agentic and Closed_Loop Full.

## 4. Withheld, PENDING_RESEARCHER_REVIEW (original preserved)
| Item | Why |
|---|---|
| C25 Closed_Loop | Current `None` is not a codebook value (Full/Partial/No/Unclear). Partial vs No vs Unclear for a camera-aware prototype is not settled by the codebook. |
| C28 Future_Cat (Technical/AI; Pedagogical/Accessibility; Ethical/Governance) | Only Ethical/Governance maps (Ethics, applied). Technical/AI has no codebook category; Pedagogical/Accessibility is not a clean fit for Pedagogy-integration. |
| S64 Future_Cat (Methodological/Evaluation only) | No matching codebook category; also would drop the `Technical` and `Ethics` tokens, which conflicts with the approved harmonization. |
| S96 Future_Cat (four directions) | Interoperability and Performance/Standardization have no codebook category; Security/Privacy-to-Ethics not unambiguous. Only Ethical->Ethics applied. |
| S95 Capability_Evidence | `None` is not a codebook value; "Not-demonstrated" does not exist; candidates are `Mentioned` or `N/A`, not decidable from the codebook (S95 is coded Primary). |
| S95 Edu_Level | `Mixed` is not a codebook value. Cell stays `Secondary; Higher-Education`. |
| S95 Closed_Loop | `None` is not a codebook value; `No` requires no perception/adaptation; `Unclear` may fit. Not auto-changed, as instructed. |

## 5. Other unresolved decisions
1. `Demonstrated` (C14, C25, C53, S49, S99, S103) is not a codebook Capability_Evidence value. Kept as is; recode or amend the codebook?
2. `Single-agent` (C25) is not a codebook Agentic_Level value.
3. `Technical`/`Methodological` are used in Limitation_Cat/Future_Cat but are not codebook values (affects Analysis #11/#12/#19 mapping).
4. S8 is Primary but Capability_Evidence, Agentic_Level, Closed_Loop and Arch_Pattern are N/A; coding them was not instructed and not done.
5. Superseded: the `Harmonized_v1` workbook applied S95 Secondary->K-12 and rejected S99 Agentic; those conditional decisions are not part of this workbook (it was built from v3). Which workbook is the line going forward is your call.

## 6. Validation
- Original, Working, v2, v3 MD5 unchanged (5a58e077…, 5a58e077…, ecbaf762…, 11c8753b…).
- 175 Paper_IDs, unique; all present in `Literature _Matrix`; Matrix sheet identical to v3.
- Cell-by-cell vs v3: 0 differences in every sheet except `Coding` (exactly the 11 cells above); new sheet `PartA_Correction_Log` only addition.
- All new values are codebook values (Agentic, No, Higher-ed, Ethics); token-level edits kept other Future_Cat tokens.
- After Excel full recalculation: 0 error cells, 175 `_xlfn.TEXTJOIN`, 0 `_xludf`; Logic_Check, Include_in_RQ1_4 and Quality_Score values identical to v3 for all 175 rows.
- Capability_Profile (col AX) is a stored value and was not changed (C14/S99 not recomputed).
- Tables Table_1-5 and the Unaccessed_papers data validation preserved.

## Next researcher decision
Rulings on sections 4 and 5, in particular whether `Demonstrated`, `Single-agent` and the `Technical`/`Methodological` labels should be mapped to codebook values or added to the codebook, and which workbook (PartA_Verified_v1 or Harmonized_v1) continues.
