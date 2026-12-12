# RQ and Analysis Map Alignment Report
**Date:** 2026-12-12 | **Updated sheets:** `Research_Questions`, `Analysis_Map` in `SLR_Master_Workbook_Working_v2.xlsx` | **Paper-level coding:** unchanged by this task (only the 46 Agentic_Features `EMPTY` replacements, see the Missing-Value report).

## 1. Wording changes (original text kept in `Correction_Log.xlsx`)
| Item | Original | Revised | Basis |
|---|---|---|---|
| RQ1.4 | "Is each capability proposed, prototyped, technically validated, or user-tested?" | "Is each capability only mentioned or proposed, implemented as a working prototype without reported testing, technically validated, or user-tested?" | Codebook `Capability_Evidence`: Mentioned = only proposed, claimed or planned; Implemented = working prototype, no test; Technically-validated; User-tested. "Proposed" maps to Mentioned and "prototyped" to Implemented, so the four-level distinction is kept. Taxonomy untouched. |
| RQ3 main | "...educational functions, domains, and **learner groups**..." | "...educational functions, domains, and **education levels**..." | No `Learner_Group` field. `Edu_Level` (K-12, Higher-ed, Professional, Vocational, Not-reported) is the only coded learner-population variable. Free-text `Participants_or_Sample` in the Literature Matrix is not a coded field and was not used. |
| RQ4.3 | "...sample sizes, comparison conditions, and **follow-up periods** are used?" | "...designs, sample sizes, and comparison conditions are used, and is any follow-up or delayed measurement reported?" | Follow-up *duration* is not coded. `Eval_Design = Longitudinal` ("follow-up or delayed measurement after the intervention") records presence only: 3 papers (C42, S27, S55) are coded so. The evidence text of C23 and C57 also mentions follow-up terms, so the 3 need PDF verification. |
| RQ5 main | Limitations question, with "gaps" only in the sheet's type label | Adds: "...and what cross-study research gaps can be synthesized from the reported limitations, proposed future directions, and evidence patterns?" | No gap field in Coding. Gaps are defined as a derived synthesis (Analysis #19). **No RQ5.4 added.** |

## 2. New analysis: #19 Research-gap synthesis (Analysis_Map row 20; table range extended to A1:G20)
Procedure: (1) count papers per `Limitation_Theme` (#11) and `Future_Theme` (#12); (2) per-paper limitation-to-future pairs; (3) use #9, #10 and #13 to list capability or architecture groups with weak `Evidence_Grade` or unsupported claims; (4) a candidate gap is a theme that is frequently reported as a limitation, or not matched by proposed future work, or sits in a sparse or weak-evidence group; (5) the researcher sets thresholds before counting; (6) the free-text Literature Matrix fields `Reported_Gaps` and `Review_Relevant_Gap` (both filled for all 175) are used only to corroborate, coded thematically with Paper_ID traceability. Gap statements are review-author synthesis, not coded data.
Notes added to #2, #3, #8 (clarifications) and #11, #12 (cross-reference to #19).

## 3. Alignment table (also in `Research_Questions` columns F to K)
| RQ | Coding columns | Analysis | Output | Answerable? |
|---|---|---|---|---|
| RQ1.1 | GenAI_Type, GenAI_Evid | #3 | Table, multi-label bar | Fully |
| RQ1.2 | Multimodal, Multimodal_Evid, Capability_Profile | #3 | Counts, bar | Fully |
| RQ1.3 | Agentic_Level, Agentic_Features, Agentic_Evid | #3 | Bars | Fully (Single-agent/Multi-agent are non-codebook levels) |
| RQ1.4 | Capability_Evidence, CapEvidence_Evid, Study_Role, Capability_Profile | #3, #9 | Table, cross-tab | Fully for Primary system papers; `Demonstrated` (6) and `None` (1) pending a decision |
| RQ2.1 | Arch_Pattern, Arch_Specify, ClosedLoop_Evid | #4 | Bar, table, descriptive | **Partial**: components and data flows only as free text |
| RQ2.2 | Closed_Loop, ClosedLoop_Evid, Arch_Pattern | #4 | Heat map | Fully |
| RQ2.3 | Platform, Deployment | #5 | Bar (multi-label), table | Fully |
| RQ3.1 | Instructional_Role, Role_Specify | #6 | Bar | Fully |
| RQ3.2 | Domain, Edu_Level, Study_Role | #2 | Bars, table | Fully (education level as proxy) |
| RQ3.3 | Theory_Grounding | #7 | Bar | Fully |
| RQ3.4 | Capability_Profile, Arch_Pattern, Instructional_Role | #6 | Matrix | **Partial**: sparse cells, descriptive only |
| RQ4.1 | Eval_Type | #8 | Bar | Fully |
| RQ4.2 | Eval_Type, Study_Role | #8 | Derived counts | Fully |
| RQ4.3 | Eval_Design, Sample_Size, Comparison_Type, Eval_Evid | #8 | Tables | Fully, except follow-up length (not coded; presence only) |
| RQ4.4 | Claimed_Benefit, Claim_Supported, Claim_Evid, Evidence_Grade | #10 | Stacked bar, table | Fully (Claimed_Benefit is free text) |
| RQ5.1 | Limitation_Cat, Limitation_Theme, Limitation_Evidence, Limitation_Other_Specify | #11 | Bars, table | Fully |
| RQ5.2 | Limitation_Theme, Arch_Pattern, Capability_Profile, Evidence_Grade | #13 | Heat map | **Partial**: sparse groups, no inference |
| RQ5.3 | Future_Cat, Future_Theme, Future_Evidence, Future_Other_Specify | #12 | Bar, alignment | Fully |
| RQ5 main (gaps) | as #11, #12, #9, #10, #13, plus Matrix gap fields | #19 | Gap register | Derived synthesis only; needs researcher approval of thresholds and of the Matrix gap fields |

Questions that cannot be answered reliably as originally worded: learner groups beyond education level (RQ3), follow-up periods (RQ4.3), a coded research-gap variable (RQ5). Each was reworded as above. All other objectives are unchanged.

## 4. Not changed
`Analysis_Map` section numbers (4.2 to 4.8, 3.5, 3.9) still follow the older layout; analysis #18 (reliability) was left as is.
