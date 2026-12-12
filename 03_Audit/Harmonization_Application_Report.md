# Harmonization Application Report

**Phase:** 5 (correct working workbook and validate). **Date:** 2026-12-12.
**Input:** `SLR_Master_Workbook_Working_v3.xlsx`, `Value_Harmonization_Map.xlsx`, `PDF_Verification_Checklist.md`; PDFs in `Downloads\Final-Selected-Papers\{Core,Supporting}`.
**Output:** `01_Data/02_Working/SLR_Master_Workbook_Harmonized_v1.xlsx`, `03_Audit/Harmonization_Log.xlsx` (same log also in the workbook sheet `Harmonization_Log`).

## Design
- All original sheets (including `Coding` and `Literature _Matrix`) are carried over **unchanged**.
- Harmonized values exist only in the new sheet `Coding_Harmonized` (copy of `Coding`; changed cells highlighted yellow). Original value of every changed cell is in `Harmonization_Log` and still sits in `Coding`.
- Not changed: research questions, codebook, methodology, analysis map, formulas, any other coding value, any HOLD value.
- PDF page numbers are PDF page indices (page 1 = first page of the file), not journal page numbers.

## 1. Approved changes applied (8/8)
| Paper_ID | Column | Original | Harmonized |
|---|---|---|---|
| C14 | Edu_Level | Higher-Education | Higher-ed |
| C25 | Edu_Level | Higher-Education | Higher-ed |
| C53 | Edu_Level | Higher-Education | Higher-ed |
| S8 | Edu_Level | Higher-Education | Higher-ed |
| C14 | Future_Cat | Technical; Methodological; Ethical | Technical; Methodological; Ethics |
| C28 | Future_Cat | Methodological; Technical; Ethical | Methodological; Technical; Ethics |
| S64 | Future_Cat | Methodological; Technical; Ethical | Methodological; Technical; Ethics |
| S96 | Future_Cat | Technical; Ethical | Technical; Ethics |

## 2. Conditional changes applied (3/5), each PDF-verified
| Paper_ID | Column | Change | PDF pages | Key evidence |
|---|---|---|---|---|
| S95 | Edu_Level | `Secondary; Higher-Education` -> `K-12; Higher-Education` | p3, p4 | UCI dataset of "two Portuguese secondary schools"; learning settings include "secondary school (UCI)". |
| C14 | Agentic_Level | Multi-agent -> Agentic | p1, p3, p4, p5 | Agents "operate autonomously"; memory streams used "to guide their future actions"; per-agent "plan" (goals); environment-informed behaviour. |
| C53 | Closed_Loop | None -> No | p1-p4 | Manual, non-structured use of ChatGPT/MidJourney/Leonardo AI plus student-driven VR validation; no system-side perception/adaptation. |

## 3. Conditional changes NOT applied (2/5; evidence contradicts)
| Paper_ID | Column | Retained | Reason |
|---|---|---|---|
| S99 | Agentic_Level | Multi-agent | Entities (AVs, RSUs, simulators) cooperate through a centralised rule-based auction (pp8-10); no autonomous planning, tool/action execution or adaptive agentic behaviour shown; no "agent" usage in the body text. |
| S95 | Closed_Loop | None | p3 describes an Adaptive Content Subsystem and an Intelligent Tutoring Subsystem using reinforcement learning with real-time feedback "in accordance with student reactions" -> perception/adaptation exists, so codebook `No` does not fit. |

## 4. Conditional PENDING: 0
All five PDFs were located and read in full text.

## 5. Items needing researcher decision (nothing changed on these)
1. **S95 Edu_Level residual token:** after `Secondary`->`K-12` the cell reads `K-12; Higher-Education`. The `Higher-Education` token in S95 is not one of the 8 approved cells; if it should become `Higher-ed`, approve separately.
2. **C53 Closed_Loop** is a judgement call: absence is inferred from the described workflow and the explicit "manual, non-structured use of AI prompts" statement, not from an explicit "no closed loop" sentence. Reverse if you consider this insufficient.
3. **S99 / codebook tension:** the codebook lists "multi-agent coordination" among agentic features, whereas your instruction says multi-agent is not automatically agentic. I followed your instruction (not applied). Rule on the general principle if wanted.
4. **S95 Closed_Loop:** evidence suggests Partial/Unclear rather than None/No; no recode made.
5. Capability_Profile (column AX) is a stored value, not a formula, so it did not change; C14 already reads `GenAI+Agentic`.

## 6. Validation results
- Original, Working, Working_v2, Working_v3 MD5 unchanged (5a58e077…, 5a58e077…, ecbaf762…, 11c8753b…).
- 175 Paper_IDs in `Coding`, unique; all present in `Literature _Matrix` (Matrix IDs also 175 unique).
- Every pre-existing sheet cell-by-cell identical to v3 (0 differences in all 9 sheets, incl. `Coding`, `Literature _Matrix`).
- `Coding_Harmonized` differs from `Coding` in exactly 11 cells: the 8 approved + 3 applied conditional; no others.
- HOLD values untouched (no HOLD cell is among the 11).
- Formulas: 350 `_xlfn.TEXTJOIN` (175 per Coding sheet), 0 `_xludf`, 0 `#NAME?`, 0 error cells after Excel full recalculation. Logic_Check (BC) results identical between `Coding` and `Coding_Harmonized`.
- Excel tables Table_1-5 and the Unaccessed_papers data validation preserved. Limitation: the copied sheet `Coding_Harmonized` has no Excel table object and no conditional formatting beyond the highlight.
- Column letters used: Edu_Level=Z, Future_Cat=AO, Agentic_Level=L, Closed_Loop=S.

## 7. Errors / unresolved
No errors. Not done: Correction_Log.xlsx entries for these 11 changes (Harmonization_Log serves as the record unless you want them mirrored there); S99/S95/C53 findings rest on my reading of extracted PDF text and should be spot-checked by you.

## Next decision
Rulings on items 1-4 above; then whether `Coding_Harmonized` should become the analysis source (Phase 7 freeze still pending reliability and PRISMA items).
