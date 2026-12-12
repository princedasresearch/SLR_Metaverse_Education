# IRR Phase 1: Input and Protocol Audit
**Date:** 2026-12-12. **Phase:** 6 (reliability), audit only. No kappa or agreement statistic was calculated. No input file was changed.
**Inputs (07_IRR/Input):** `IRR_Plan_36.xlsx` (authoritative), `IRR_Coder1_Sheet_36.xlsx`, `IRR_Coder2_Blind_Sheet_36.xlsx`. Cross-checked read-only against `SLR_Master_Workbook_PartA_Verified_v1.xlsx` and `SLR_Master_Workbook_Original.xlsx`.
**Not changed:** all inputs, the 36-paper sample, all coder values.

## 1. Protocol summary (from the Plan)
- Sample: 36 of 175 papers = 19 Primary + 12 Secondary + 5 Conceptual (seed 2026). Blind shuffled order. Calibration papers outside the sample: C19, C42, S96.
- **Tier A (all 36):** Study_Role (Cohen's kappa); each Limitation_Theme (8 + Not-reported) and Future_Theme (7 + Not-reported) as yes/no (kappa + % agreement).
- **Tier B (19 Primary):** Evidence_Grade, Capability_Evidence, Closed_Loop, Agentic_Level (linear-weighted kappa + 95% CI); Multimodal, Theory_Grounding, Claim_Supported, Eval_Design, Comparison_Type, Domain, Edu_Level, Arch_Pattern (7 groups), Instructional_Role (4 groups) (kappa + CI + %); GenAI_Type and Eval_Type (per-label yes/no kappa); Q1-Q5 (% agreement only).
- Rules: Unclear = missing in weighted kappas; labels with < 3 positives get % agreement only; Tier B uses papers both coders call Primary; CI by bootstrap (2,000 resamples); kappa computed before discussing disagreements; target kappa >= 0.61.
- Not double-coded: Capability_Profile, Include_in_RQ1_4, Quality_Score, Sample_Size, Publication_Year, Platform, Deployment, Agentic_Features, free text.

## 2. Sample verification
| Check | Result |
|---|---|
| Paper_IDs in Plan Sample_36 / Coder 1 / Coder 2 | 36 / 36 / 36; identical sets |
| Order (blind order 1-36) | Identical in all three |
| Duplicates, missing records | None |
| Titles and DOIs Plan vs both coder sheets | Identical |
| Publication_Year | Same values; Coder 1 stores integers, Coder 2 text (format only; year is not an analysed variable) |
| Roles in Plan vs Coder 1 vs workbook (PartA and Original) | All 36 match: Primary 19, Secondary 12, Conceptual 5 |
| Coder 2 Study_Role vs Coder 1 | 36/36 identical |
| Excluded-for-unresolved-role papers (C58, S40, C11, C22, C56, S43, S95) in sample | None present |
| Calibration papers C19, C42, S96 in sample | None present |
| Stratum labels of the 19 Primary vs workbook Evidence_Grade/Agentic_Level | All 19 match (PartA and Original) |
| Stratum allocation (2,3,2,4,6,2 = 19) | Equals largest-remainder proportional allocation recomputed on the workbook frame |

**Population/percentage consistency:** workbook population is Primary 96, Secondary 57, Conceptual 22 (identical in PartA and Original), matching the Plan. Percentages: 36/175 = 20.6%; 12/57 = 21.05%; 5/22 = 22.7% correct; 19/96 = 19.79%, which the Plan writes as 19.7% (truncated, not rounded to 19.8%).
**Not reproducible:** the Plan's Primary frame of "75 Primary studies with a fully coded AI system (C58 left out)". From the workbook I count 79 Primary with all six system columns coded (78 without C58). None of the stricter definitions I tried gives 75 (63, 68, 71, 76). The 75 may rest on a rule not stated in the Plan.
**Stratum sizes depend on workbook version:** Agentic yes/no counts "Multi-agent" and "Single-agent" as not agentic (undefined in Plan). PartA changed C14 and S99 to Agentic, so frame strata differ between Original and PartA (E0-E1: Agentic 8 vs 10, Not agentic 11 vs 9). Sampled strata are unaffected.

## 3. Variable and statistical-method mapping
Plan Variables sheet, Report_Template rows (44) and the Plan text agree on the 23 variables, with these exceptions noted in section 7: CI is promised for some rows only in some places; the "< 3 positives" rule is worded two ways.
| Plan method | Variables | Data support |
|---|---|---|
| Cohen's kappa + % | Study_Role | Coders agree 36/36, so kappa = 1 with no variation to estimate a CI |
| Per-label yes/no kappa + % | 9 Limitation_Theme, 8 Future_Theme labels | See sparsity below |
| Linear-weighted kappa | Evidence_Grade (E0-E4), Capability_Evidence, Closed_Loop, Agentic_Level | Both coders use only 3 of 5 grades (E1, E2, E4; no E0/E3) |
| Nominal kappa | 9 variables incl. collapsed Arch_Pattern/Instructional_Role | n = 19, sparse categories |
| Per-label kappa | GenAI_Type (LLM-text, Speech-synthesis, None), Eval_Type (4) | Speech-synthesis 4/4 positives; adequate |
| % agreement only | Q1-Q5 | Plan says Q1, Q3 are 1 in 94-97% of Primary; workbook gives 94/96 = 97.9% and 93/96 = 96.9% |

**Label sparsity (positive papers, Coder 1 / Coder 2).** Limitation: Human-factors-usability 1/1, Pedagogical-design-content 1/2 (% only under either wording of the rule); others 6-14. Future: Review-and-theory-development 2/3 (outcome depends on "both" vs "either" wording); Not-reported 3/3; others >= 7. GenAI_Type None 6/5; Eval_Type 5-8 per label.

## 4. Collapse-map verification
- Arch_Pattern: all 10 codebook values mapped into exactly the 7 stated groups. Instructional_Role: all 8 codebook values mapped into 4 groups. Both maps cover the Codebook_extract fully.
- Applied to the data: every Coder 1 and Coder 2 value maps except Coder 1 S49 Arch_Pattern `Neuro-symbolic-multi-agent-blockchain` (non-codebook), and Coder 1 S49 / Coder 2 S92 `N/A` (not in the map).
- The map is labelled "Proposed groups". Pedagogical-framework (ARC-07, a process model) is merged with Service-platform-architecture (ARC-08, software architecture), which the codebook itself distinguishes; the Plan does not state researcher approval of the map.
- Group frequencies, Coder 1 / Coder 2 (Primary): Conversational avatar 5/5, Retrieval/memory 2/2, Adaptive tutoring 2/2, Generative or multimodal pipeline 4/3, Platform or framework 3/4, Other/not reported 2/1, Multi-agent 0/1 (S49 unmapped for Coder 1). Instructional_Role: Tutoring and mentoring 12/13, Partner 2/2, Content and assessment 2/1, Technical/other 2/3.

## 5. Missing-value and applicability audit
Coder 1 and Coder 2 both use N/A in all 20 Tier-B columns for all 12 Secondary and 5 Conceptual papers (consistent). No Unclear used by either coder. Differences among Primary papers:
| Paper | Column(s) | Coder 1 | Coder 2 | Issue |
|---|---|---|---|---|
| S92 | GenAI_Type, Multimodal, Agentic_Level, Capability_Evidence, Arch_Pattern, Closed_Loop | coded (LLM-text, No, Conversational-only, User-tested, Generative-content-pipeline, No) | N/A (no AI system) | Applicability disagreement. S92 is in the Plan frame as having a fully coded AI system. |
| C20 | Evidence_Grade | E2 | N/A | N/A on an applicable ordinal column |
| S49 | Instructional_Role, Edu_Level | N/A | Non-instructional-technical, Not-reported | N/A vs applicable code |
The Plan treats only Unclear as missing; it does not say how an N/A-vs-value pair is handled (excluded, counted as disagreement, or a separate applicability agreement). Not resolved here; N/A, None, Not-reported and Unclear are kept distinct throughout.

## 6. Coder-sheet consistency
- Column headers (29) identical; Codebook_extract identical in both (113 rows, all variables present); neither sheet has hidden sheets, comments or defined names.
- Coder 1 values equal the PartA workbook and also the Original workbook for all 36 papers x 23 coded columns (0 differences). The Coder 1 file therefore holds pre-harmonization values for the sample.
- **Coder 1, S49 (Primary), non-codebook values:** Capability_Evidence `Demonstrated`; GenAI_Type `LLM`; Arch_Pattern `Neuro-symbolic-multi-agent-blockchain`; Domain `Multi-domain (Legal; Economic; Spatial)`; Eval_Design `Comparative-benchmark`; Eval_Type `Quantitative`; Theory_Grounding `Dual-process-theory; Neuro-symbolic-AI`; 4 Limitation_Theme and 4 Future_Theme free labels.
- **Coder 1, S64 and C28 (Secondary):** 8 further non-codebook theme labels (e.g. Longitudinal-studies, Single-reviewer-screening, Privacy-and-governance). All three papers' labels are workbook raw labels with no approved mapping to the 8+Not-reported theme sets.
- **Coder 2 invalid labels:** S62 Agentic_Level `Non-agentic` and GenAI_Type `Non-generative-AI` (Coder 1: `None` for both); C81 Closed_Loop `Nio` (typo for `No`?); S49 Comparison_Type `Single-group` (an Eval_Design value in the wrong column?). I did not correct any.
- **Coder 2 whitespace:** 28 cells begin with `\n\n` (e.g. K3 `\n\nConversational-only`), which breaks exact matching. Trimming is a formatting normalization; it needs your approval to apply.
- Coder 1's Instructions sheet contains leftover Coder-2 text ("do not go back after talking to anyone") and two items numbered "1"; Coder 1's Evidence column concatenates workbook evidence fields, so it is not independently written evidence. Neither affects values.
- Blinding: Coder 2 sheet contains no reference to Coder 1, PartA, Core/Supporting; no role was pre-filled in comments. Provenance of Coder 2 (file last modified 2026-12-01 by a different user account) is consistent with a separate person but I cannot verify it.

## 7. Protocol inconsistencies and unresolved issues
1. **N/A vs value pairs** (S92, C20, S49): no rule in the Plan.
2. **"< 3 positives" rule:** Plan Rule 4 says "for both coders", Variables sheet says "< 3 positives"; affects Future_Theme Review-and-theory-development (2/3).
3. **CI coverage:** Plan header gives Tier A "kappa + % agreement" (no CI) and per-label rows no CI, but Variables sheet gives Study_Role a CI and Report_Template has a CI column for every row; bootstrap handling of resamples with undefined kappa is not specified.
4. **Non-codebook Coder 1 labels** (S49, S64, C28) and Coder 2's invalid labels: Plan has no mapping/exclusion rule. Coder 1 theme labels cannot be compared as yes/no until a mapping is approved (Coder 1 values themselves must not be edited).
5. **Capability_Evidence scale:** `Demonstrated` is off the Plan's ordinal scale; S49 is the only occurrence in the sample.
6. **Plan's 75-paper frame** cannot be reproduced (79 in workbook, 78 without C58); definition of "fully coded AI system" and of "agentic yes/no" (treatment of Single-agent/Multi-agent) is missing.
7. **S92** sampled as "fully coded AI system" but Coder 2 finds no AI system.
8. **Plan text oddities:** "S40 left out" is listed under Secondary but S40 is Primary in the workbook; S95 is listed under Conceptual exclusions but is Primary (the 18-paper Conceptual frame = 22 minus C11, C22, C56, S43 is consistent; S95 is not part of the 22). 19/96 is shown as 19.7%.
9. **Study_Role gate:** the sample excludes all role-unresolved papers, so the expected 100% role agreement (observed 36/36) will overstate reliability for the hard cases. This is a reporting limitation.
10. **Calibration and earlier 18-paper sample:** the Plan says C19, C42, S96 were coded and discussed and that an earlier 18-paper version (first 18 sample papers) existed. I have no evidence of when the calibration happened or whether Coder 2 saw any sample paper earlier. Please confirm.
11. **Collapse maps** are "proposed"; approval status unknown (also referenced as the same groups for RQ2/RQ3).
12. **Rule 9** (re-code and second-code a fresh sample if kappa < 0.61 for any variable) with n = 19 and wide CIs may trigger on sparse variables; report-only policy for sparse variables is not stated.

## 8. Corrections or clarifications needed before analysis
1. Rule for N/A vs coded value (exclude from kappa and report applicability agreement separately, or count as disagreement).
2. Wording of the sparsity rule ("both" or "either").
3. Treatment of S49 (and S64, C28) non-codebook Coder 1 labels: exclude those cells, approve a mapping, or report as unmappable.
4. Treatment of Coder 2 invalid labels (S62, C81, S49): ask Coder 2 to confirm, map, or exclude; and approval to trim leading `\n\n` whitespace in a working copy (originals preserved).
5. Definition of "agentic yes/no" for Single-agent/Multi-agent and of the 75-paper frame (or acceptance that the sample is retained as drawn, which this audit supports).
6. Decision on S92 applicability and on `Demonstrated` in the ordinal scale.
7. CI/bootstrap specification (percentile; handling of undefined resamples; which rows get CI).
8. Approval status of the collapse maps; confirmation of calibration timing and of the earlier 18-paper sample.

## Verdict: READY WITH CAVEATS
The sample, order, IDs, roles, strata and collapse-map coverage verify cleanly and Coder 1 equals the pre-harmonization workbook values. Statistics should not start until items 1-7 in section 8 are answered, because they change which cells enter each kappa. No change was made to any input.
