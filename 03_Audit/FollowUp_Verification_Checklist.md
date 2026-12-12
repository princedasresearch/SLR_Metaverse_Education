# Follow-up / Delayed-Measurement PDF Verification Checklist
**Date:** 2026-12-12. **Papers:** C42, S27, S55, C23, C57. **Status:** checklist only. **No coding was changed**, and no PDF was opened for this checklist. The notes below come from the workbook's own evidence columns.
**PDF location:** `C:\Users\HP\Downloads\Final-Selected-Papers\Core\<ID>.pdf` (C-papers) or `...\Supporting\<ID>.pdf` (S-papers).
**Codebook rule:** `Eval_Design` = `Longitudinal` means "follow-up or delayed measurement after the intervention". `Pre-post` and `Control-comparison` and `Randomized` do not mean follow-up unless a delayed measurement is reported.

## 1. Questions to answer for every paper
| # | Question | Record |
|---|---|---|
| Q1 | Is there a measurement taken **after** the main intervention or evaluation ended (a delayed or follow-up measurement), separate from the immediate post-test? | Yes / No / Unclear |
| Q2 | If yes, what was measured and how long after? (give number and unit) | text, with page and section |
| Q3 | Is the longitudinal element about **learners** (follow-up on learning or experience), **users** (continued usage), **iterative design** (repeated rounds), or **system performance** (a technical benchmark over time)? | category |
| Q4 | Does the paper itself use words such as follow-up, delayed, retention, longitudinal? Quote them. | quote, page |
| Q5 | Does the measured construct match the coded `Eval_Type`? | Yes / No |
| Q6 | Page, section, table or figure for each answer | location |
| Q7 | Reviewer verdict on `Eval_Design` (keep, or propose change with the codebook definition cited) | verdict |

## 2. Per-paper checklist
### C42: Human-AI interaction in a socio-educational metaverse (2026)
- **Current coding:** `Eval_Design` = Longitudinal; `Eval_Type` = Usability-perception; Qualitative; `Sample_Size` 7; `Evidence_Grade` E2.
- **Workbook evidence:** "longitudinal qualitative data collected across multiple design iterations with 7 key stakeholders" [Sec. 3.1-3.2]; Matrix: iterative deployment over 5 phases, developmental evaluation.
- **Open point:** is "longitudinal" repeated design iterations (Q3 = iterative design) or follow-up on the same users after the intervention? If it is iterative design, the codebook definition of follow-up or delayed measurement may not be met.
- **Check:** Sec. 3.1-3.2, pp. 3-4; Methodology and Findings; the five phases and their dates; whether the same 7 stakeholders were re-interviewed after use.

### S27: Multimodal Metaverse Healthcare: collaborative representation and adaptive fusion (2025)
- **Current coding:** `Eval_Design` = Longitudinal; `Eval_Type` = Technical; `Sample_Size` Not-reported; `Evidence_Grade` E1.
- **Workbook evidence:** "12-month prospective evaluation protocol" [Sec. Longitudinal evaluation]; Matrix: baselines on CMU-MOSI and MIMIC-III-MV, plus a "reported 12-month longitudinal assessment".
- **Open point:** this is a system-performance evaluation (Q3 = system performance), with no learner follow-up. Check whether the 12-month evaluation is real prospective data collection or a description of dataset time spans, and whether "delayed measurement after the intervention" applies.
- **Check:** Results, Longitudinal evaluation section; Tables 2-4; Methods for the 12-month protocol; whether anything was measured on participants.

### S55: Large-scale longitudinal field study of AI-agent-user interactions in a commercial metaverse (2026)
- **Current coding:** `Eval_Design` = Longitudinal; `Eval_Type` = Usability-perception; `Sample_Size` 5,020; `Comparison_Type` Vs-non-AI-immersive; `Evidence_Grade` E2.
- **Workbook evidence:** 31-day field study; retention rates for contact and non-contact cohorts [Sec. V-A]; Kaplan-Meier survival analysis.
- **Open point:** continuous usage tracking over 31 days (Q3 = users) is not obviously "delayed measurement after an intervention". The retention outcome is user return rate (behaviour), not a learning measure. Check whether `Usability-perception` fits the constructs.
- **Check:** Abstract; Field Study Design; Retention Results; whether any measure was taken after exposure ended.

### C23: Agentic AI-enhanced VR for adaptive immersive learning environments (2025)
- **Current coding:** `Eval_Design` = Control-comparison; `Eval_Type` = Technical; Usability-perception; Learning-outcome; `Sample_Size` 10; `Evidence_Grade` E4.
- **Workbook evidence:** between-subjects pilot, N=10, "retention test, NASA-TLX cognitive load, engagement surveys" [p.407, Sec. 4; p.410, Table 3]. Retention score 82.4% vs 63.8%.
- **Open point:** a "retention test" may be immediate or delayed. If it was given after a delay, the design would also meet the follow-up definition, and the single `Eval_Design` slot may not capture it. If immediate, no follow-up. Also note Matrix mentions three conditions (Static VR, Traditional Instruction, Agentic-VR) while the evidence names two.
- **Check:** Sec. 4 (p.407), Table 3 (p.410): when the retention test took place relative to the learning task; number of conditions.

### C57: Effects of collaborative generative learning on learners with different motivation levels (2026)
- **Current coding:** `Eval_Design` = Randomized; `Eval_Type` = Learning-outcome; Usability-perception; `Sample_Size` 64; `Comparison_Type` Multiple; `Evidence_Grade` E4.
- **Workbook evidence:** "retention tests" [p.358, Sec. Results]; 108 ninth-grade students randomly assigned [p.353].
- **Open points:** (a) was the retention test delayed (if so, how long)? (b) **Sample-size inconsistency in the workbook:** the evidence quote says 108 students but `Sample_Size` is 64 (Matrix: "64 valid students from two intact classes"). Also "randomly assigned" versus "two intact classes" needs checking, since it affects `Randomized`.
- **Check:** Sec. Participants (p.353), Methods, Results (p.358); the timing of the retention test; valid vs enrolled N; assignment method.

## 3. Decision rule after checking (for the researcher to approve)
| Finding in the PDF | Proposed handling |
|---|---|
| A measurement is taken after a stated delay following the intervention | Count as follow-up present for RQ4.3, regardless of the `Eval_Design` label |
| Only repeated design iterations, continuous tracking, or a system benchmark over time | Not follow-up in the codebook sense. Report as longitudinal-in-design or longitudinal-system and let the researcher decide whether `Eval_Design` needs a correction |
| Unclear after reading | `Unclear`, no change |
Any change goes through the correction protocol (Paper_ID, field, codebook definition, PDF page, old and new value in `Correction_Log.xlsx`).

## 4. Sign-off sheet
| Paper | Q1 | Q2 | Q3 | Q4 quote and page | Q5 | Verdict | Checked by / date |
|---|---|---|---|---|---|---|---|
| C42 | | | | | | | |
| S27 | | | | | | | |
| S55 | | | | | | | |
| C23 | | | | | | | |
| C57 | | | | | | | |
