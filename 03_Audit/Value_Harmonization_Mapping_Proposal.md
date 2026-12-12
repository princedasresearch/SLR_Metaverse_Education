# Value Harmonization Mapping Proposal (PROPOSAL ONLY)
**Date:** 2026-12-12. **Status:** nothing applied. No Coding value in any workbook was changed. Any approved mapping will be applied to a new working copy through the correction protocol (`CLAUDE.md` section 7), with old and new values in `Correction_Log.xlsx`.
**Source:** `SLR_Master_Workbook_Working_v2.xlsx` (Coding rows 2 to 176) compared with the `General_codebook` sheet. Evidence quoted is from the workbook's own evidence columns, not from the PDFs.

## 1. Principles
1. A value is mapped only when it names the same concept as one codebook code (label variant) or when the codebook definition clearly covers it.
2. Where one non-codebook value could correspond to several codes, or the codebook code would lose information, the value stays **unmapped (HOLD)**.
3. Confidence: **High** = label or spelling variant. **Medium** = semantic equivalence supported by the codebook definition and the row's evidence, to be confirmed against the PDF. **HOLD** = equivalence uncertain, no mapping proposed.
4. The taxonomy is not changed: nothing here adds a code to the codebook.

**Withdrawn (2026-12-12):** an earlier version inferred a separate coding pass from the clustering of non-codebook values in 12 papers. There is no provenance for that, so the inference is withdrawn. The decisions of 2026-12-12 are recorded in `Value_Harmonization_Map.xlsx`.

## 2. Proposed mappings
| # | Variable | Current value (papers) | Proposed | Confidence | Semantic rationale |
|---|---|---|---|---|---|
| M1 | Edu_Level | `Higher-Education` (C14, C25, C53, S8) | `Higher-ed` | **High** | Same concept, different label. The codebook defines Higher-ed as "University or college learners". Evidence: Role_Specify and Domain fields describe university settings (C25 "4th-year architecture students", S8 "senior undergraduates"). |
| M2 | Edu_Level | `Secondary; Higher-Education` (S95) | `K-12; Higher-ed` | **Medium** | `Higher-Education` follows M1. `Secondary` is not a code. The codebook K-12 covers "primary or secondary school learners", so `Secondary` fits K-12. Confirm in the PDF that the learners are school students, because S95's data are historical datasets from several platforms. |
| M3 | Agentic_Level | `Multi-agent` (C14, S99) | `Agentic` | **Medium** | The codebook defines Agentic as at least one agentic feature explicitly described, and lists multi-agent coordination among them (feature code `Multi-agent`). C14 evidence: 8 generative agents with memory-retrieval operating autonomously (memory is a listed feature). S99: auction-based coordination of vehicles and roadside units (coordination). `Multi-agent` is a feature, not a level, so mapping the level keeps the information only if the feature is recorded in `Agentic_Features` (currently non-codebook text). |
| M4 | Agentic_Level | `Single-agent` (C25) | **HOLD** | n/a | Evidence: "LLM-powered NPCs enabling autonomous interaction", feature `Autonomous-NPC-interaction`, `Closed_Loop` = `None`. Autonomous conversation could be `Conversational-only` (no feature shown) or `Agentic` (environment interaction). The codebook excludes "agent" wording alone. Needs the PDF. |
| M5 | Capability_Evidence | `Demonstrated` (C14, C25, C53, S49, S99, S103) | **HOLD** (row-level candidates below) | n/a | `Demonstrated` has no codebook counterpart. The six rows span different codebook levels, so no single mapping is valid. Mapping all to one level would create false precision. |
| M6 | Capability_Evidence | `None` (S95) | **HOLD** | n/a | Codebook has no `None`. S95's evidence says a "conceptual 4-layer model tested via ML/SEM on 3 historical public datasets", which is testing on data without a built system, so Technically-validated or Mentioned are both arguable. |
| M7 | Limitation_Cat | `Methodological` (8 papers), `Technical` (7), `Ethical` (2) | **HOLD** | n/a | These are family-level labels (theme level), while the codebook codes are specific (Small-sample, Short-duration, Latency, Privacy, and so on). One label spans several codes (for example S8 `Methodological; Technical; Ethical` has themes Short-duration, Novelty-effect, Hardware-and-access-barriers, Privacy-and-security). Re-coding needs row-level evidence. Analysis #11 uses `Limitation_Theme`, which these rows have, so the labels do not block it. |
| M8 | Future_Cat | `Ethical` (C14, C28, S64, S96) | `Ethics` | **High** | Same concept. Codebook `Ethics` is "privacy, fairness, safety, or responsible use", and the rows' themes (`Governance-and-privacy`, `Privacy-and-governance`, `Ethical-awareness-pillar`, `Ethical-and-responsible-AI`) fit it. |
| M9 | Future_Cat | `Methodological` (8 papers) | **HOLD** | n/a | Spans `Larger-study`, `Longitudinal`, `Other` (for example C11 quasi-experimental comparison, S8 longer-term and control groups). Not one code. |
| M10 | Future_Cat | `Technical` (8 papers) | **HOLD** | n/a | Spans `Multi-modal-extension` and `Other`. Not one code. |
| M11 | Eval_Type | `Quantitative-tracking` (C25) | **HOLD** | n/a | Evidence: "egress navigation tracking" in a simulation. Could be `Technical` (system or behaviour measurement) but it is not a benchmark or accuracy test, and could also be behavioural data. Needs the PDF. |
| M12 | Closed_Loop | `None` (C53, S95) | `No` | **Medium** | The codebook has `No` for "one-way interaction with no perception of state and no adaptation". C53 and S95 both have `Agentic_Level` = `None` (scripted or fixed), so no loop is expected. Confirm in the evidence column. |
| M13 | Closed_Loop | `None` (C25) | **HOLD** | n/a | C25's level is non-codebook (M4) and its NPCs may perceive the environment. |

### Row-level candidates for held values (for the researcher, not proposals to apply)
| Paper | Variable | Current | Evidence in workbook | Candidate to examine in the PDF |
|---|---|---|---|---|
| C14 | Capability_Evidence | Demonstrated | 93 agent-agent conversations and real user-agent dialogue analysed (qualitative) | Technically-validated or User-tested |
| C25 | Capability_Evidence | Demonstrated | Studio evaluation N=15 plus egress simulation | User-tested |
| C53 | Capability_Evidence | Demonstrated | Used in a course, N=73, pre-post engagement scale and journals | User-tested |
| S49 | Capability_Evidence | Demonstrated | Benchmarks on 30 tasks, HotpotQA n=500, scalability tests | Technically-validated |
| S99 | Capability_Evidence | Demonstrated | Accuracy tests, auction-surplus comparison, small NYC study (N not reported) | Technically-validated (user component unclear) |
| S103 | Capability_Evidence | Demonstrated | On-chain/off-chain simulation of gas use and rewards | Technically-validated |
| S8, S49, S95, S99, S103 | Eval_Type | `Quantitative` | S8: 30-item pre-post survey, Wilcoxon (E2); S49, S103, S95, S99: benchmark or simulation metrics | `Quantitative` is a method label, not a measured-construct code. S49, S103, S95, S99 look like `Technical`; S8 looks like `Usability-perception` or `Learning-outcome` (the survey content decides). |
| C53 | Eval_Type | `Mixed-methods` | UWES-S-9 engagement scale pre-post plus reflective journals | `Usability-perception; Qualitative`, if the scale is engagement and the journals are open feedback |
| C25 | Eval_Type | `Qualitative; Quantitative-tracking` | Studio evaluation, platform feature audit, egress tracking | `Qualitative` plus M11 |

## 3. Summary
| Result | Values | Papers |
|---|---|---|
| Proposed, High confidence | M1, M8 | 8 paper-cells (4 + 4) |
| Proposed, Medium confidence (PDF confirmation advised) | M2, M3, M12 | 5 paper-cells (1 + 2 + 2) |
| Kept unmapped (HOLD) | M4 to M7, M9 to M11, M13, `Quantitative`, `Mixed-methods` | remainder |

## 4. Other non-codebook values noticed (no proposal now)
Free-text or open-coded values appear in `GenAI_Type` (`LLM`, `Image-gen`, `Diffusion-model`, `3D-Gaussian-Splatting`), `Agentic_Features` (for example `Autonomous-interaction`, `Memory-retrieval`, `Role-playing`, `Auction-based-resource-allocation`), `Arch_Pattern`, `Platform` (`Other: ...` is valid, others are not), `Deployment`, `Domain` (`Urban-Planning`, `AECO`, `Computer-Design`), `Theory_Grounding`, `Eval_Design` (`Comparative-simulation`, `Case-study-simulation`, and others), `Comparison_Type` and the `*_Theme` fields. I made no proposal because the codebook may intend these to be open. Please say which variables are open-coded.

## 5. Decisions requested
1. Approve or amend M1, M2, M3, M8, M12.
2. For each HOLD: leave as is (and report separately), or authorise a PDF check and row-level recode through the correction protocol.
3. Confirm which of the section 4 variables are open-coded by design.
4. (Withdrawn: see section 1.)
