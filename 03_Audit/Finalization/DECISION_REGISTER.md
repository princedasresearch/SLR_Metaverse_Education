# Decision Register — researcher decisions required (2026-12-12)
Nothing below was decided by me. Each item blocks the freeze or a later phase.

| # | Decision | Evidence | Blocks |
|---|---|---|---|
| D1 | **Freeze `PartA_Verified_v1` as `SLR_Master_Workbook_FINAL_v1.0.xlsx` despite open coding issues, or resolve them first?** CLAUDE.md section 8 says not to mark final while material issues remain. | No version conflict exists, but 101 non-codebook token occurrences remain in controlled-vocabulary columns (table below; some may be acceptable free-text variants, which itself needs a ruling), plus the PENDING Part A items (S8 system fields N/A though Primary; S95 Capability_Evidence; C53/C14 Closed_Loop/Future_Cat; C11) in `PartA_Correction_Report.md`. | Freeze, final CSVs |
| D2 | Rule on non-codebook values: recode to codebook, extend the codebook, or keep and disclose (`Demonstrated` x6, `Technical`/`Methodological`/`Ethical` Limitation_Cat and Future_Cat, `None` Closed_Loop x2, Eval_Type `Quantitative` etc. x7, `LLM` in GenAI_Type x4, `Single-agent` x1). | `Noncodebook_Values` sheet | Freeze, RQ analysis |
| D3 | Who coded each paper and the Row_Confidence rule (`Coder` and `Row_Confidence` blank in all 175). | Unresolved_Issues U5 | Sensitivity analysis #15 |
| D4 | PRISMA: the open items in `PRISMA_Source_Recovery_Checklist.md` (meaning of 323; empty IE 39 row; 23 duplicate-labelled rows; 95 ID-only rows; 13 Cant Download placement; screening stages; per-database counts). | `PRISMA_STATUS_FOR_FINALIZATION.md` | PRISMA_FINAL, flow diagram |
| D5 | Final project title (brief vs CLAUDE.md). | section 7 of orientation | Manuscript, README |
| D6 | RQ wording approvals (U7) and the Analysis19 spec v1.1 sign-off. | `Unresolved_Issues.md` | RQ analysis |
| D7 | PDF evidence verification of the 30-paper Part B sample was removed from scope; decide whether any PDF verification is still required before RQ analysis. | `Documentation_Change_Log_PartB_Removal.md` | Evidence matrix |
| D8 | Codebook finalization: `SLR_Codebook.xlsx` is empty; confirm that `General_codebook` is the authority and approve exporting it. | | `SLR_Codebook_FINAL.xlsx` |
| D9 | Whether to create the Git repository and where PDFs are stored. | not a Git repo | Release |
| D10 | Round 2 preservation conflict: files were deleted at your instruction; confirm no restoration is wanted. | section 5 of orientation | none (documentation only) |

## Non-codebook token occurrences in controlled columns (PartA_Verified_v1)
| Variable | Occurrences |
|---|---|
| Limitation_Cat | 17 |
| Future_Cat | 16 |
| Domain | 8 |
| Theory_Grounding | 8 |
| Eval_Design | 8 |
| GenAI_Type | 7 |
| Capability_Evidence | 7 |
| Arch_Pattern | 7 |
| Deployment | 7 |
| Eval_Type | 7 |
| Instructional_Role | 3 |
| Closed_Loop | 2 |
| Comparison_Type | 2 |
| Agentic_Level | 1 |
| Edu_Level | 1 |
(Full list with Paper_IDs: `WORKBOOK_VERSION_COMPARISON.xlsx`, sheet `Noncodebook_Values`. Free-text columns such as Platform, Arch_Specify, Role_Specify and Limitation_Theme are not counted.)
