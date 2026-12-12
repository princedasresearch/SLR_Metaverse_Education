# PDF Verification Checklist (v1.1)
**Version note (2026-12-12):** v1.1 removes former Part B (30-paper `Reported_Gaps` sample) and Part C (its decision rule) by researcher decision. Part A is unchanged. The original `PDF_Verification_Checklist.md` is preserved. See `Documentation_Change_Log_PartB_Removal.md`.
**Date:** 2026-12-12. **Status:** checklist only. No PDF was opened for it and no Coding value was changed. Quotes in the workbook are not a substitute for reading the PDF.
**PDF folder:** `C:\Users\HP\Downloads\Final-Selected-Papers\` (Core for C-papers, Supporting for S-papers).
**Rule:** an answer counts only with a quote, page and section/table/figure. If the PDF does not settle it, record `Unclear` and make no change. Any approved change goes through the correction protocol in a new working copy.

## Part A. Held and conditional values, by paper
One pass per paper covers all its items. Source of the items: `Value_Harmonization_Map.xlsx` (sheets `Conditional_Pending` and `HOLD_Values`).

### C11  (Core)  `Core\C11.pdf`  Study_Role: Conceptual
| Map_ID | Cell | Column | Current value | Question to settle in the PDF | Answer / quote / page | Verdict |
|---|---|---|---|---|---|---|
| HH-009 (hold) | AK12 | Limitation_Cat | Methodological | Which codebook Limitation_Cat codes (Small-sample, Short-duration, Other, and so on) does the paper's limitation text support? Is Limitation_Other_Specify needed? | | |
| HH-026 (hold) | AO12 | Future_Cat | Methodological | Larger-study, Longitudinal or Other? | | |

### C14  (Core)  `Core\C14.pdf`  Study_Role: Primary
| Map_ID | Cell | Column | Current value | Question to settle in the PDF | Answer / quote / page | Verdict |
|---|---|---|---|---|---|---|
| HC-002 (conditional) | L15 | Agentic_Level | Multi-agent | Verify individually that C14 explicitly describes at least one agentic feature (codebook AGL-01 lists memory and multi-agent coordination). Workbook evidence: 8 generative agents with memory-retrieve structures operating autonomously. | | |
| HH-001 (hold) | O15 | Capability_Evidence | Demonstrated | Which codebook level (Implemented, Technically-validated, User-tested) does the paper itself support? Quote and page. | | |
| HH-010 (hold) | AK15 | Limitation_Cat | Technical; Methodological | Which codebook Limitation_Cat codes (Small-sample, Short-duration, Other, and so on) does the paper's limitation text support? Is Limitation_Other_Specify needed? | | |
| HH-017 (hold) | AK15 | Limitation_Cat | Technical; Methodological | As above: Latency, Hallucination, Memory, Grounding, Scalability, Cost or Other? | | |
| HH-027 (hold) | AO15 | Future_Cat | Technical; Methodological; Ethical | Larger-study, Longitudinal or Other? | | |
| HH-034 (hold) | AO15 | Future_Cat | Technical; Methodological; Ethical | Multi-modal-extension or Other? | | |

### C25  (Core)  `Core\C25.pdf`  Study_Role: Primary
| Map_ID | Cell | Column | Current value | Question to settle in the PDF | Answer / quote / page | Verdict |
|---|---|---|---|---|---|---|
| HH-002 (hold) | O24 | Capability_Evidence | Demonstrated | Which codebook level (Implemented, Technically-validated, User-tested) does the paper itself support? Quote and page. | | |
| HH-007 (hold) | L24 | Agentic_Level | Single-agent | Does the paper describe any listed agentic feature (planning, memory, tool use, environment interaction, adaptation, multi-agent coordination), or only conversation? | | |
| HH-018 (hold) | AK24 | Limitation_Cat | Technical; Ethical | As above: Latency, Hallucination, Memory, Grounding, Scalability, Cost or Other? | | |
| HH-024 (hold) | AK24 | Limitation_Cat | Technical; Ethical | Privacy, Bias, Accessibility or Other? (Limitation_Cat has no Ethics code.) | | |
| HH-028 (hold) | AO24 | Future_Cat | Technical; Methodological | Larger-study, Longitudinal or Other? | | |
| HH-035 (hold) | AO24 | Future_Cat | Technical; Methodological | Multi-modal-extension or Other? | | |
| HH-042 (hold) | AB24 | Eval_Type | Qualitative; Quantitative-tracking | What is measured: system behaviour (Technical), user perception, or learning? Quote the measure. | | |
| HH-049 (hold) | S24 | Closed_Loop | None | Depends on the Agentic_Level decision (Single-agent HOLD). Does the NPC perceive state and adapt? | | |

### C28  (Core)  `Core\C28.pdf`  Study_Role: Secondary
| Map_ID | Cell | Column | Current value | Question to settle in the PDF | Answer / quote / page | Verdict |
|---|---|---|---|---|---|---|
| HH-011 (hold) | AK27 | Limitation_Cat | Methodological | Which codebook Limitation_Cat codes (Small-sample, Short-duration, Other, and so on) does the paper's limitation text support? Is Limitation_Other_Specify needed? | | |
| HH-029 (hold) | AO27 | Future_Cat | Methodological; Technical; Ethical | Larger-study, Longitudinal or Other? | | |
| HH-036 (hold) | AO27 | Future_Cat | Methodological; Technical; Ethical | Multi-modal-extension or Other? | | |

### C53  (Core)  `Core\C53.pdf`  Study_Role: Primary
| Map_ID | Cell | Column | Current value | Question to settle in the PDF | Answer / quote / page | Verdict |
|---|---|---|---|---|---|---|
| HC-004 (conditional) | S52 | Closed_Loop | None | Verify against codebook 'No' = one-way interaction with no perception of state and no adaptation. Workbook: Agentic_Level = None for C53. | | |
| HH-003 (hold) | O52 | Capability_Evidence | Demonstrated | Which codebook level (Implemented, Technically-validated, User-tested) does the paper itself support? Quote and page. | | |
| HH-012 (hold) | AK52 | Limitation_Cat | Methodological; Technical | Which codebook Limitation_Cat codes (Small-sample, Short-duration, Other, and so on) does the paper's limitation text support? Is Limitation_Other_Specify needed? | | |
| HH-019 (hold) | AK52 | Limitation_Cat | Methodological; Technical | As above: Latency, Hallucination, Memory, Grounding, Scalability, Cost or Other? | | |
| HH-030 (hold) | AO52 | Future_Cat | Methodological; Technical | Larger-study, Longitudinal or Other? | | |
| HH-037 (hold) | AO52 | Future_Cat | Methodological; Technical | Multi-modal-extension or Other? | | |
| HH-048 (hold) | AB52 | Eval_Type | Mixed-methods | Which Eval_Type codes (for example Usability-perception and Qualitative) do the measures support? | | |

### S8  (Supporting)  `Supporting\S8.pdf`  Study_Role: Primary
| Map_ID | Cell | Column | Current value | Question to settle in the PDF | Answer / quote / page | Verdict |
|---|---|---|---|---|---|---|
| HH-013 (hold) | AK87 | Limitation_Cat | Methodological; Technical; Ethical | Which codebook Limitation_Cat codes (Small-sample, Short-duration, Other, and so on) does the paper's limitation text support? Is Limitation_Other_Specify needed? | | |
| HH-020 (hold) | AK87 | Limitation_Cat | Methodological; Technical; Ethical | As above: Latency, Hallucination, Memory, Grounding, Scalability, Cost or Other? | | |
| HH-025 (hold) | AK87 | Limitation_Cat | Methodological; Technical; Ethical | Privacy, Bias, Accessibility or Other? (Limitation_Cat has no Ethics code.) | | |
| HH-031 (hold) | AO87 | Future_Cat | Methodological | Larger-study, Longitudinal or Other? | | |
| HH-043 (hold) | AB87 | Eval_Type | Quantitative | Method label, not a measured construct: which Eval_Type codes does the measure support? | | |

### S49  (Supporting)  `Supporting\S49.pdf`  Study_Role: Primary
| Map_ID | Cell | Column | Current value | Question to settle in the PDF | Answer / quote / page | Verdict |
|---|---|---|---|---|---|---|
| HH-004 (hold) | O125 | Capability_Evidence | Demonstrated | Which codebook level (Implemented, Technically-validated, User-tested) does the paper itself support? Quote and page. | | |
| HH-014 (hold) | AK125 | Limitation_Cat | Technical; Methodological | Which codebook Limitation_Cat codes (Small-sample, Short-duration, Other, and so on) does the paper's limitation text support? Is Limitation_Other_Specify needed? | | |
| HH-021 (hold) | AK125 | Limitation_Cat | Technical; Methodological | As above: Latency, Hallucination, Memory, Grounding, Scalability, Cost or Other? | | |
| HH-038 (hold) | AO125 | Future_Cat | Technical | Multi-modal-extension or Other? | | |
| HH-044 (hold) | AB125 | Eval_Type | Quantitative | Method label, not a measured construct: which Eval_Type codes does the measure support? | | |

### S64  (Supporting)  `Supporting\S64.pdf`  Study_Role: Secondary
| Map_ID | Cell | Column | Current value | Question to settle in the PDF | Answer / quote / page | Verdict |
|---|---|---|---|---|---|---|
| HH-015 (hold) | AK138 | Limitation_Cat | Methodological | Which codebook Limitation_Cat codes (Small-sample, Short-duration, Other, and so on) does the paper's limitation text support? Is Limitation_Other_Specify needed? | | |
| HH-032 (hold) | AO138 | Future_Cat | Methodological; Technical; Ethical | Larger-study, Longitudinal or Other? | | |
| HH-039 (hold) | AO138 | Future_Cat | Methodological; Technical; Ethical | Multi-modal-extension or Other? | | |

### S95  (Supporting)  `Supporting\S95.pdf`  Study_Role: Primary
| Map_ID | Cell | Column | Current value | Question to settle in the PDF | Answer / quote / page | Verdict |
|---|---|---|---|---|---|---|
| HC-001 (conditional) | Z166 | Edu_Level | Secondary; Higher-Education | Verify in the S95 PDF that the learners called 'Secondary' are school students (codebook K-12 = primary or secondary school learners). The token Higher-Education in the same cell is covered by approved rule A1 and would become Higher-ed. | | |
| HC-005 (conditional) | S166 | Closed_Loop | None | Verify against codebook 'No' definition. Workbook: Agentic_Level = None for S95; the paper describes a conceptual 4-layer model tested with ML/SEM on public datasets. | | |
| HH-008 (hold) | O166 | Capability_Evidence | None | Capability_Evidence has no None code. Was a system built (Implemented), tested on data (Technically-validated), or only proposed (Mentioned)? | | |
| HH-016 (hold) | AK166 | Limitation_Cat | Methodological | Which codebook Limitation_Cat codes (Small-sample, Short-duration, Other, and so on) does the paper's limitation text support? Is Limitation_Other_Specify needed? | | |
| HH-033 (hold) | AO166 | Future_Cat | Methodological | Larger-study, Longitudinal or Other? | | |
| HH-045 (hold) | AB166 | Eval_Type | Quantitative | Method label, not a measured construct: which Eval_Type codes does the measure support? | | |

### S96  (Supporting)  `Supporting\S96.pdf`  Study_Role: Secondary
| Map_ID | Cell | Column | Current value | Question to settle in the PDF | Answer / quote / page | Verdict |
|---|---|---|---|---|---|---|
| HH-040 (hold) | AO167 | Future_Cat | Technical; Ethical | Multi-modal-extension or Other? | | |

### S99  (Supporting)  `Supporting\S99.pdf`  Study_Role: Primary
| Map_ID | Cell | Column | Current value | Question to settle in the PDF | Answer / quote / page | Verdict |
|---|---|---|---|---|---|---|
| HC-003 (conditional) | L170 | Agentic_Level | Multi-agent | Verify individually that S99 explicitly describes agent coordination (workbook evidence: auction-based mechanism coordinating AVs and RSUs) and that it counts as an agentic feature under AGL-01. | | |
| HH-005 (hold) | O170 | Capability_Evidence | Demonstrated | Which codebook level (Implemented, Technically-validated, User-tested) does the paper itself support? Quote and page. | | |
| HH-022 (hold) | AK170 | Limitation_Cat | Technical | As above: Latency, Hallucination, Memory, Grounding, Scalability, Cost or Other? | | |
| HH-041 (hold) | AO170 | Future_Cat | Technical | Multi-modal-extension or Other? | | |
| HH-046 (hold) | AB170 | Eval_Type | Quantitative | Method label, not a measured construct: which Eval_Type codes does the measure support? | | |

### S103  (Supporting)  `Supporting\S103.pdf`  Study_Role: Primary
| Map_ID | Cell | Column | Current value | Question to settle in the PDF | Answer / quote / page | Verdict |
|---|---|---|---|---|---|---|
| HH-006 (hold) | O174 | Capability_Evidence | Demonstrated | Which codebook level (Implemented, Technically-validated, User-tested) does the paper itself support? Quote and page. | | |
| HH-023 (hold) | AK174 | Limitation_Cat | Technical | As above: Latency, Hallucination, Memory, Grounding, Scalability, Cost or Other? | | |
| HH-047 (hold) | AB174 | Eval_Type | Quantitative | Method label, not a measured construct: which Eval_Type codes does the measure support? | | |

## Part B. REMOVED (researcher decision, 2026-12-12)
The 30-paper stratified sample verification of `Reported_Gaps` (Primary 16, Secondary 10, Conceptual 4) will **not** be conducted, and no sample was selected for use. Former Part C (its decision rule) is removed with it. Part A (the 12 papers with conditional and HOLD values) is **not** affected and remains required.

**Consequence for use of `Reported_Gaps`:** the workbook values are used as recorded. They are workbook-extracted author-reported gaps, not independently PDF-verified evidence, and must not be described as verified against full text. `Review_Relevant_Gap` stays reviewer-derived corroboration only and is never counted as author-reported evidence.
