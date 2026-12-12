# Documentation Change Log: Removal of PDF Verification Part B
**Date:** 2026-12-12. **Authority:** researcher decision. **Workbook:** not modified. No `Reported_Gaps` value, coding cell, threshold, RQ, methodology or analysis rule was changed. Originals are preserved; updates are new `_v1.1` copies.

## Files inspected for Part B references
| File | Part B reference? | Action |
|---|---|---|
| `PDF_Verification_Checklist.md` | Yes (Part B table of 30 papers, Part C rule, seed, strata) | New `PDF_Verification_Checklist_v1.1.md` |
| `Analysis19_Specification.md` | Yes (header, section 1, step 8, section 7, section 8) | New `Analysis19_Specification_v1.1.md` + `.sha256.txt` |
| `RQ5_Gap_Synthesis_Proposal.md` | Yes (step 8, "verify a sample") | New `RQ5_Gap_Synthesis_Proposal_v1.1.md` |
| `Unresolved_Issues.md`, `Harmonization_Application_Report.md` | Mention Part A / checklist name only | No change (Part A retained) |
| `.xlsx` files in 03_Audit and 06_Validation | No Part B text | No change |

## Changes
| # | File | Change |
|---|---|---|
| 1 | Checklist v1.1 | Version note added; Part B (30-paper sample, strata, seed, per-paper table) and Part C removed and replaced by a "REMOVED" notice stating `Reported_Gaps` are workbook-extracted, not PDF-verified. |
| 2 | Checklist v1.1 | Part A untouched (12 papers, conditional and HOLD values). |
| 3 | Spec v1.1 | Version 1.1; header "Not run until" now requires Part A only. |
| 4 | Spec v1.1 | Section 1: `Reported_Gaps` used as recorded; stated not independently verified; removed "counts only after verified". |
| 5 | Spec v1.1 | Step 8: no verification; no rewriting/inferring of gaps; no derivation from `Review_Relevant_Gap`; counts toward G5 as workbook-extracted. |
| 6 | Spec v1.1 | Step 10 register: "verification status" replaced by "evidence basis" labelled workbook-extracted. |
| 7 | Spec v1.1 | Section 7: limit added that `Reported_Gaps` was not PDF-verified; manuscript wording must say so. |
| 8 | Spec v1.1 | Section 8 rewritten (Part A only; labelling rules; `Review_Relevant_Gap` never counted as author evidence). |
| 9 | Spec v1.1 | Amendment 1 recorded (dated, before counting). New SHA-256 file; v1.0 hash file left as is. |
| 10 | Proposal v1.1 | Step 8 updated; header note points to Spec v1.1. |

## Not changed
Thresholds G1-G5, crosswalk, groups, denominators, RQs, methodology, codebook, all workbook content, Part A items, v1.0 files.

## Wording rule for outputs and manuscript
Say "author-reported gaps as extracted into the review workbook (not independently verified against the full-text PDFs)". Never "verified" or "confirmed by the authors' papers" for `Reported_Gaps`.
