> **v1.1 note (2026-12-12):** step 8 updated for the removal of Part B; superseded for implementation by `Analysis19_Specification_v1.1.md`.

# RQ5 Research-Gap Synthesis: Proposal for Approval (Analysis #19)
**Date:** 2026-12-12. **Status:** PROPOSAL. Thresholds and procedure are not final until you approve them. The workbook is not changed by this document.
**Constraint kept:** thresholds are set before any gap counting. I have **not** counted limitation, future-direction or gap themes for this proposal, so the thresholds cannot be tuned to results.

## 1. Directions kept (approved)
- RQ1.4 wording follows the existing evidence levels (Mentioned, Implemented, Technically-validated, User-tested).
- RQ3 uses education levels, not learner groups.
- RQ4.3 examines reported follow-up or delayed measurement (presence only).
- RQ5 keeps the research-gap component and Analysis #19. No RQ5.4.

## 2. Two kinds of gap (must stay separate in the manuscript)
| | Author-reported gaps | Review-synthesised gaps |
|---|---|---|
| Source | What an included paper's authors say is missing or needed | Patterns across papers found by this review |
| Workbook fields | Literature Matrix `Reported_Gaps` (all 175 filled; example: "Need for multiplayer collaborative features..."), `Reported_Limitations`, `Future_Work`; Coding `Limitation_*` and `Future_*` | Derived by rules G1 to G4 below from `Limitation_Theme`, `Future_Theme`, `Evidence_Grade`, `Claim_Supported`, `Capability_Profile`, `Arch_Pattern` |
| Attribution wording | "Authors of N studies report..." with Paper_IDs | "This review identifies..." with the rule that produced it |
| Status | Extracted evidence (the Matrix text is the extractor's summary of the paper, so it must be verified against `Evidence_Location`) | Review-author interpretation, not coded data |

`Review_Relevant_Gap` (all 175 filled) is the extractor's judgement of what the paper leaves open **relative to this review** (example: "Validates agentic RL guidance..., but lacks long-term learning gain measurements"). It is not an author statement. It is used only to **corroborate or suggest** review-synthesised gaps, never as author-reported evidence and never as a count.

## 3. Proposed thresholds (choose one option per row)
Denominators are fixed before counting: `N_total` = 175; `N_lim` = papers whose `Limitation_Theme` is not `Not-reported`; `N_fut` = papers whose `Future_Theme` is not `Not-reported`; Primary system papers for capability or architecture groups. All counts are papers, not items, and are reported overall and by Study_Role.

| Rule | Definition | Option A (proposed) | Option B | Option C |
|---|---|---|---|---|
| G1 Frequent limitation | A limitation theme reported by at least X of `N_lim` | 20% ("common"); 10% to under 20% ("emerging") | 15% and 7.5% | at least 15 and 8 papers (fixed counts) |
| G2 Unmatched limitation | Among papers reporting a limitation theme, the share with **no** mapped future theme in the same paper is at least X | 50% | 40% | 60% |
| G3 Weak-evidence group | A capability or architecture group with at least 5 Primary system papers in which at least X of the papers have `Evidence_Grade` of E2 or lower (E0 none, E1 technical only, E2 perception only), or `Claim_Supported` of Partially or Not-supported | 50% | 60% | 40% |
| G4 Sparse coverage | A group with fewer than 5 Primary papers is reported as "insufficient coverage to judge", not as a gap | 5 | 8 | 3 |
| G5 Minimum support | A gap is reported only with at least N supporting Paper_IDs | 3 | 5 | 2 |
Why these values (reasoning, not data): 20% and 50% are conventional "common" and "majority-leaning" cut-offs for descriptive thematic counts, and 5 is a common minimum cell size for descriptive cross-tabs. They are starting points for you to accept or replace.

**Limitation-to-future crosswalk used by G2 (also needs approval):**
| Limitation_Theme | Matching Future_Theme |
|---|---|
| Evaluation-design | Evaluation-expansion |
| Sample-generalizability | Scope-extension or Evaluation-expansion |
| Review-method | Review-and-theory-development |
| Technical-performance-capability | Technical-enhancement |
| Human-factors-usability | **Decision needed**: Technical-enhancement or Pedagogical-design |
| Pedagogical-design-content | Pedagogical-design |
| Ethics-governance-access | Ethics-governance-inclusion |
| Deployment-cost-infrastructure | Deployment-integration-standards |
| Not-reported / non-codebook themes | Excluded from G2 (reported separately) |

## 4. Complete Analysis #19 procedure
1. **Freeze.** Use the approved Final workbook only. Record the file name and hash. Fix thresholds and crosswalk (this document, as approved) and date them before any counting.
2. **Denominators.** Compute `N_lim`, `N_fut`, group sizes. State them with every number.
3. **Limitation profile (links to #11).** For each `Limitation_Theme` count papers; report overall and by Study_Role. Mark themes meeting G1.
4. **Future profile (links to #12).** Same for `Future_Theme`.
5. **Per-paper pairing.** For every paper with a limitation theme, check whether any mapped future theme (crosswalk) appears in the same paper. Compute the unmatched share per theme and mark G2.
6. **Evidence side (links to #9, #10, #13).** For capability groups (`Capability_Profile`) and architecture groups (`Arch_Pattern`, collapsed in advance if under G4), compute the share of papers at E2 or lower and the share of claims Partially or Not-supported. Mark G3 and G4.
7. **Candidate gaps.** A candidate review-synthesised gap is any item meeting at least one of G1 (common), G2, or G3, with at least G5 supporting Paper_IDs. G4 groups are listed as "insufficient coverage".
8. **Author-reported layer.** Read `Reported_Gaps` for the Paper_IDs behind each candidate. Code each statement to the candidate gap, to an existing theme, or to "new" using a written coding sheet with Paper_ID and quoted words. Do not add papers or fields. Use `Reported_Gaps` as recorded; no PDF sample verification is planned (researcher decision, 2026-12-12). Label these gaps workbook-extracted, not independently PDF-verified.
9. **Corroboration.** Check `Review_Relevant_Gap` for the same Paper_IDs. Record agreement or disagreement as a note on the candidate. A gap supported only by `Review_Relevant_Gap` is not reported as a finding.
10. **Gap register.** Output one table: Gap statement, type (author-reported, review-synthesised, or both), rule triggered, numerator and denominator, supporting Paper_IDs, Study_Role split, and verification status.
11. **Reporting language.** Describe patterns only, with no causal claims. State that review-synthesised gaps are the review authors' interpretation of the coded evidence, and list the thresholds used.
12. **Sensitivity.** Repeat steps 3 to 7 with Option B and Option C thresholds, and report which gaps change status.
13. **Outputs.** Script in `04_Analysis/scripts/`, outputs in `04_Analysis/outputs/`, the register in `04_Analysis/tables/`, interpretation in `Analysis_Report.md`.

## 5. Risks and limits
- `Reported_Gaps` is an extractor's paraphrase, so quotes must come from the PDF, not the Matrix text.
- Limitation and future themes are non-exclusive and multi-label, so shares do not sum to 100%.
- Some theme values are non-codebook (single-paper labels such as `Small-agent-count`). They are reported separately, not mapped, until the mapping proposal is decided.
- Primary studies dominate system-related groups, so Secondary and Conceptual papers must be shown separately.

## 6. Decisions requested
1. Choose Option A, B or C (or your own values) for G1 to G5.
2. Approve the crosswalk, including the `Human-factors-usability` row.
3. Approve the use of `Reported_Gaps` (author-reported layer) and the limited corroborating role of `Review_Relevant_Gap`.
4. Approve the PDF verification sample size for step 8.
