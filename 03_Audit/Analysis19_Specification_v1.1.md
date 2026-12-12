# Analysis #19 Specification: Research-Gap Synthesis (RQ5 main question)
**Version:** 1.1 (supersedes 1.0, which is preserved unchanged; see Amendment 1 in section 9). **Date:** 2026-12-12. **Status:** FROZEN as documented. Thresholds below are the researcher's Option A decisions of 2026-12-12. Any later change must be a dated amendment at the end of this file, approved by the researcher, made **before** counting.
**Counting status:** no theme, gap or group has been counted. The hash of this file is in `Analysis19_Specification.sha256.txt`.
**Not run until:** the dataset is finalised and frozen (Phase 7), the researcher has decided the open value-harmonization items, and the Part A PDF verification of conditional/HOLD values (section 8) is done.

## 1. Purpose and boundary
Answer the research-gap component of RQ5 from the coded evidence, without adding a coding field or an RQ5.4. Two outputs are kept apart everywhere (tables, text, figures):
- **Author-reported gaps:** what the authors of included papers say is missing or needed. Evidence comes from the Literature Matrix `Reported_Gaps`, used **as recorded in the workbook**. These are workbook-extracted author-reported gaps; they have **not** been independently verified against full-text PDFs and must never be described as verified.
- **Review-synthesised gaps:** patterns across papers that meet the rules in section 5. They are the review authors' interpretation of coded evidence.
`Review_Relevant_Gap` is **corroboration only**: it is never author evidence, never counted, and never the sole support for a reported gap.

## 2. Data source and units
- Data: the approved final workbook, `Coding` sheet (175 papers) and `Literature _Matrix`. Scripts in `04_Analysis/scripts/`.
- Unit: papers (distinct Paper_IDs), never items. Themes are multi-label, so shares do not sum to 100%.
- All statements carry numerator, denominator and Paper_IDs.

## 3. Denominators and missing-value safeguards
| Symbol | Definition |
|---|---|
| `N_lim` | Papers whose `Limitation_Theme` is present and is not `Not-reported`. Blank cells are excluded and reported as "coding incomplete". |
| `N_fut` | Papers whose `Future_Theme` is present and is not `Not-reported`. Same blank rule. |
| `N_grp(g)` | Primary papers in capability or architecture group `g` for which the needed field has a valid value |
Rules:
1. `Not-reported` is a valid value meaning the paper has no limitation or future-work statement. It is never counted as a theme and never as "absence of a limitation". It is excluded from `N_lim` / `N_fut` and the number is reported.
2. `N/A` and blank are never converted to another value. For Evidence_Grade and Claim_Supported, `N/A` (non-Primary papers) is excluded from `N_grp` and reported.
3. `Claim_Supported` = `No-claim` is excluded from the claim-support denominator (there is no claim to be supported) and reported.
4. **Non-codebook theme labels** (single-paper labels in `Limitation_Theme` and `Future_Theme`) stay in the denominators `N_lim` / `N_fut`, are **not** assigned to a codebook theme and **not** counted toward G1 to G3. They are listed in a separate "unmapped labels" table with Paper_IDs and their text. A paper with both codebook and unmapped themes counts toward its codebook themes only. No mapping is made unless the researcher approves one.
5. Proportions are compared with the thresholds **unrounded** (for example 19.9% is below 20%).
6. Study_Role (Primary, Secondary, Conceptual) is always reported alongside; thresholds apply to the overall figure, and per-role figures are descriptive.

## 4. Approved thresholds (Option A)
| Rule | Definition | Value |
|---|---|---|
| G1 common | Share of `N_lim` reporting a theme | >= 20% |
| G1 emerging | Share of `N_lim` reporting a theme | >= 10% and < 20% |
| G2 unmatched | Among papers reporting a limitation theme, share with no mapped future theme in the same paper | >= 50% |
| G3 weak-evidence group | See G3a and G3b below | >= 50% |
| G4 insufficient coverage | Group with fewer than 5 Primary papers | < 5 |
| G5 minimum support | Distinct supporting Paper_IDs for any reported gap | >= 3 |
**G3a (evidence-grade weakness):** share of Primary papers in the group, with a valid `Evidence_Grade`, whose grade is E0, E1 or E2.
**G3b (claim-support weakness):** share of Primary papers in the group, with a claim (`Claim_Supported` is not `No-claim` and not `N/A`), whose value is `Partially` or `Not-supported`.
G3a and G3b are **calculated and reported separately** for every group. A group is described as weak on evidence grade (G3a), weak on claim support (G3b), or both. They are never merged into one score. Groups under G4 get no G3 verdict.

## 5. Crosswalk from limitation theme to expected future theme (approved)
| Limitation_Theme | Mapped Future_Theme |
|---|---|
| Evaluation-design | Evaluation-expansion |
| Sample-generalizability | Scope-extension or Evaluation-expansion |
| Review-method | Review-and-theory-development |
| Technical-performance-capability | Technical-enhancement |
| Human-factors-usability | **Conditional rule below** |
| Pedagogical-design-content | Pedagogical-design |
| Ethics-governance-access | Ethics-governance-inclusion |
| Deployment-cost-infrastructure | Deployment-integration-standards |
**Human-factors-usability (approved conditional rule):**
- Technical usability, interface, or accessibility problems map to **Technical-enhancement**.
- Pedagogical or instructional interaction problems map to **Pedagogical-design**.
- Both mappings apply when both kinds of problem are separately supported in the paper.
- Operation: for each paper with this theme, read `Limitation_Evidence` (and the PDF where needed) and record a label T (technical), P (pedagogical), T+P, or Unclear, with the quote and page, in a coding sheet keyed by Paper_ID. A paper is "matched" if any applicable mapped future theme is present. `Unclear` papers are excluded from the G2 numerator and denominator for this theme and reported separately. A paper is not assigned both labels without separate support for each.
For a theme with more than one mapped future theme, a paper is matched if any of them is present.

## 6. Procedure
1. **Freeze inputs.** Record workbook name and hash, the date, this specification's hash, and the harmonization decisions in force.
2. **Denominators.** Compute `N_lim`, `N_fut`, the excluded counts (Not-reported, blank, unmapped labels).
3. **Limitation profile (links to #11).** Papers per codebook `Limitation_Theme`; mark G1 common and emerging.
4. **Future profile (links to #12).** Papers per codebook `Future_Theme`.
5. **Pairing.** For each paper and each limitation theme, test the crosswalk (section 5). Compute the unmatched share per theme; mark G2.
6. **Evidence side (links to #9, #10, #13).** Groups come from `Capability_Profile` and `Arch_Pattern`. Fix the collapsing of sparse groups **before** looking at G3 results and record it. Apply G4. For retained groups compute G3a and G3b separately.
7. **Candidate review-synthesised gaps.** An item qualifies if it meets G1 common, or G2, or G3a, or G3b, **and** has at least G5 supporting Paper_IDs. Emerging themes (G1 emerging) are listed as "emerging, not a finding". G4 groups are listed as "insufficient coverage".
8. **Author-reported layer.** For each candidate and each supporting Paper_ID, take `Reported_Gaps` as recorded in the workbook and code the statement to the candidate, to an existing theme, or to "new". Do not rewrite, infer or add author-reported gaps, and do not derive them from `Review_Relevant_Gap`. Statements count toward G5 for an author-reported gap as workbook-extracted (not PDF-verified) evidence.
9. **Corroboration.** Record whether `Review_Relevant_Gap` for the same Paper_IDs agrees. This is a note; it changes no count and no status.
10. **Gap register.** One table: gap statement, type (author-reported, review-synthesised, or both), rule(s) triggered, numerator and denominator, Study_Role split, supporting Paper_IDs, evidence basis ("workbook-extracted, not independently PDF-verified" for every author-reported entry), corroboration note.
11. **Reporting language.** Patterns only; no causal claims. Name the thresholds. State that review-synthesised gaps are the review's interpretation.
12. **Outputs.** Script in `04_Analysis/scripts/`, raw outputs in `04_Analysis/outputs/`, the register and unmapped-label table in `04_Analysis/tables/`, interpretation in `Analysis_Report.md`.
No sensitivity analysis with other thresholds is part of this approved specification. Adding one needs a dated amendment.

## 7. Limits stated in advance
- `Reported_Gaps` is an extractor's paraphrase and may differ from the authors' words. It was **not** independently verified against full-text PDFs (the planned sample verification was cancelled by the researcher on 2026-12-12); author-reported gap counts therefore rest on workbook extraction. Manuscript wording must say so.
- Many theme labels are single-paper, non-codebook labels (see the mapping workbook). They reduce the codebook-theme counts, and the unmapped table makes that visible.
- Secondary and Conceptual papers are not Primary systems, so G3 applies only to Primary system papers.

## 8. PDF verification
- **Part A (unchanged):** the 12 papers with conditional and HOLD values are verified per `PDF_Verification_Checklist_v1.1.md`, Part A.
- **`Reported_Gaps`:** no PDF verification is planned (former Part B sample removed; see Amendment 1). Analysis outputs and manuscript text must label author-reported gaps as "workbook-extracted" and must not claim independent PDF verification. `Review_Relevant_Gap` is reviewer-derived corroboration only and is never counted as author-reported evidence.

## 9. Amendments
**Amendment 1 (2026-12-12, researcher decision; made before any counting):** removed the 30-paper sample verification of `Reported_Gaps` and the requirement to verify every supporting Paper_ID before counting. Author-reported gaps use workbook `Reported_Gaps` as recorded and are labelled workbook-extracted. Changed: header (version, not-run-until), section 1, step 8, gap-register column, section 7 limit, section 8. Unchanged: thresholds G1-G5, crosswalk, groups, denominators, RQs, all coding values.
