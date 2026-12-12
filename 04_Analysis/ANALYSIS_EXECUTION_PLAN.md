# Analysis Execution Plan — 2026-12-12 (plan only; nothing executed)
**Inputs reviewed:** `Analysis_Map` and `Research_Questions` sheets (PartA_Verified_v1), `03_Audit/Analysis19_Specification_v1.1.md`, `RQ_Analysis_Alignment_Report.md`, `RQ5_Gap_Synthesis_Proposal_v1.1.md`. `06_Validation/Evidence_Matrix.xlsx` and `SLR_Codebook.xlsx` are empty. **Precondition:** the dataset freeze (decision D1/D2) and approval of RQ wording (D6).

## RQ mapping (Analysis_Map item numbers)
| RQ | Analysis | Items | Denominator |
|---|---|---|---|
| RQ1 | Capability verification matrix: GenAI_Type, Multimodal, Agentic_Level, Agentic_Features, Capability_Evidence, Capability_Profile | #3, #9 | Primary with system coded (GenAI_Type not N/A: 79; frame wording must match the IRR limitation note) |
| RQ2 | Architecture taxonomy (Arch_Pattern with collapsed groups), Closed_Loop, Platform, Deployment | #4, #5 | Primary system papers |
| RQ3 | Instructional_Role, Domain, Edu_Level, Theory_Grounding; capability x function cross-tabs | #2, #6, #7 | Primary; N/A reported separately |
| RQ4 | Eval_Type, Eval_Design, Sample_Size, Comparison_Type; Evidence_Grade; claim vs evidence; quality items | #8, #9, #10, #14 | Primary |
| RQ5 | Limitation and future themes, clustering, gap synthesis (Option A thresholds, Analysis19 v1.1) | #11, #12, #13, #19 | All 175, by Study_Role |
| Descriptive | Bibliometric profile, optional temporal view | #1, #17 | 175 |
| Cross | CAPE synthesis, sensitivity | #15, #16 | per spec |

## Rules for every script
- Read the frozen workbook only; log its SHA256; report numerator, denominator, percentage; multi-label columns split on ';'; distinguish `N/A`, `None`, `Not-reported`, `Unclear`, blank; no causal language; Paper_ID traceability in every output; fixed seeds where randomness is used.
- Study_Role is the only analytic category.
- Do not recompute IRR; cite the closed baseline.

## Known analytic limits to carry into the plan
- Eval_Type Usability-perception and Qualitative reliability are below target (0.6087): RQ4.1/4.2 counts for these labels need the caveat.
- Non-codebook values (101 occurrences) must be ruled on before counting categories (D2).
- Sensitivity analysis #15 needs `Coder`/`Row_Confidence` (blank) or must be dropped (D3).
- Capability_Evidence is nearly constant (mostly User-tested); `Demonstrated` x6 is not a codebook value.
- Quality/risk-of-bias: Q1-Q5 and Quality_Score only; no separate tool recorded. Missing data: reported, never imputed.
- Temporal evolution: only if cells are not sparse (Analysis_Map #17).
- PDF verification of findings (Phase 9) precedes any manuscript claim.
