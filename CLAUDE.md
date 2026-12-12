# CLAUDE.md — SLR Metaverse Project

## 1. Project Identity

**Working Title:**

From AI Capabilities to Educational Evidence: A Systematic Review of Generative, Multimodal, and Agentic AI in Metaverse and Immersive Learning Environments.

**Target Journal:** IEEE Access

**Article Type:** Topical Review (systematic and critical review). Confirm the final article type against the journal's current submission requirements.

**Primary Objective:**

Conduct a rigorous, reproducible, evidence-based systematic literature review examining how Generative AI, Multimodal AI, and Agentic AI are applied in educational contexts involving metaverse and immersive learning environments.

The review must critically examine the relationship between AI capabilities, technical architecture, pedagogical applications, and empirical evidence.

## 2. Non-Negotiable Research Corpus Restriction

The approved Literature Matrix and Codebook/Coding workbook define the selected review corpus.

The current project corpus contains 175 selected papers, subject to final workbook reconciliation.

### STRICT RULES

1. Use only the selected papers recorded in the approved Literature Matrix as included studies in this SLR.
2. Do not introduce, add, substitute, or independently select external research papers as included studies.
3. Do not expand the review corpus through web searches, Google Scholar, Semantic Scholar, Crossref, or other literature databases.
4. Do not add newly discovered papers to the Literature Matrix or Coding sheet.
5. Do not silently replace an unavailable or weak source with an external paper.
6. Every paper-specific finding must be traceable to an approved Paper_ID.
7. Verify the selected-paper count and Paper_ID list before conducting analysis.
8. If the workbook and PDF folders disagree, report the discrepancy. Do not decide inclusion independently.
9. Do not use Core/Supporting categories for analysis. Use Study_Role only.

### External references

External research papers must not be introduced into the SLR evidence corpus or used to increase its selected-paper count.

Methodological and reporting standards (e.g., PRISMA, reliability statistics, and journal instructions) may be referenced in the methodology where necessary. Keep these methodological references separate from the 175 included studies and obtain researcher approval before adding them to the manuscript reference list.

## 3. Study Classification

Use the following Study_Role categories:

- Primary
- Secondary
- Conceptual

Use these categories consistently.

Primary studies provide direct empirical or technical evidence.

Secondary studies synthesize or review previously published research.

Conceptual studies propose frameworks, models, architectures, or theoretical approaches without necessarily providing empirical validation.

Never present a conceptual proposal as experimentally validated.

Never treat a secondary review's reported findings as direct experimental evidence from its underlying studies unless those original studies are separately included and verified.

## 4. Research Synthesis Framework: CAPE

The review uses the CAPE framework:

### C — Capabilities
What AI capabilities are reported or implemented?

Examine:
- Generative AI
- Multimodal AI
- Agentic AI
- Capability evidence and validation level

### A — Architecture
How are AI capabilities technically implemented and integrated?

Examine:
- Architecture patterns
- AI–metaverse integration
- Perception, reasoning, planning, action, and adaptation
- Closed-loop mechanisms
- Human-in-the-loop and autonomous operation

### P — Pedagogy
What educational functions and pedagogical purposes do these systems support?

Examine:
- Instructional roles
- Educational domains
- Education levels
- Pedagogical and theoretical grounding

### E — Evidence
How strong is the evidence supporting reported capabilities and educational benefits?

Examine:
- Evaluation types and designs
- Sample sizes
- Comparison methods
- Evidence grades
- Claims versus supporting evidence

Limitations, research gaps, and future directions are cross-cutting dimensions.

Central analytical principle:

"The presence of AI capabilities does not, by itself, establish educational effectiveness."

Treat this as a proposition to examine against the evidence, not as a predetermined result.

## 5. Research Questions

Use the approved Research_Questions document and workbook as the authoritative versions.

The analysis must cover:

- RQ1: AI capabilities and the level of evidence verifying their presence and implementation.
- RQ2: Technical architectures, immersive integration, and closed-loop agentic mechanisms.
- RQ3: Educational functions, domains, education levels, and pedagogical grounding.
- RQ4: Evaluation approaches, evidence strength, and the relationship between claimed benefits and actual evidence.
- RQ5: Reported limitations, future directions, and cross-study research gaps.

Do not independently rewrite or expand the research questions.

Any proposed change must be presented to the researcher for approval before implementation.

## 6. Research Protocol and Data Integrity

The review follows PRISMA-oriented systematic review reporting.

Use the actual screening, selection, and extraction records.

Never invent:
- Database search counts
- Screening counts
- Exclusion counts
- Full-text retrieval counts
- Publication years
- Sample sizes
- Study characteristics
- Evaluation results
- PRISMA flow values

Distinguish:
- Records identified
- Duplicate records removed
- Records screened
- Records excluded
- Reports sought for retrieval
- Reports not retrieved
- Full-text reports assessed
- Full-text reports excluded with reasons
- Included studies

Do not infer unavailable screening information.

## 7. Coding and Codebook Rules

The approved Codebook is the authority for coding decisions.

Before changing any coding value:

1. Identify the Paper_ID and field.
2. Read the relevant codebook definition.
3. Inspect the actual source PDF when evidence is required.
4. Record the evidence location (page, section, table, or figure).
5. Explain the proposed correction.
6. Record old and new values in Correction_Log.xlsx.

Never silently modify a coding decision.

### Missing-value semantics

Keep these values distinct:

- None: The variable was assessed and the feature is absent.
- N/A: The variable is not applicable to the study.
- Not-reported: The paper does not report the information.
- Unclear: Information exists but is insufficient for a confident decision.
- Blank: Coding has not yet been completed.

Do not replace every blank with N/A automatically.

Do not treat missing values as evidence that a feature is absent.

Do not create new controlled vocabulary without researcher approval.

## 8. Workbook Modification Rules

The original workbook must remain unchanged.

Use:
- 01_Data/01_Original/ for the original export.
- 01_Data/02_Working/ for corrections.
- 01_Data/03_Final/ for the approved final workbook.

Before editing:
- Inspect every worksheet.
- Inspect formulas and formula ranges.
- Inspect headers and column order.
- Check Paper_ID uniqueness and cross-sheet consistency.
- Check the Codebook against actual coded values.

After editing:
- Preserve existing Paper_ID values.
- Preserve the workbook's relevant formatting and worksheet structure.
- Validate formulas and formula ranges.
- Check all corrected values.
- Produce a detailed correction log.
- Report unresolved issues.

Do not mark a workbook final while material evidence or methodological issues remain unresolved.

## 9. Inter-Coder Reliability

The researcher will provide an independent Coder-2 Excel sheet containing coding for 36 papers.

The 36-paper reliability sample must be aligned with Coder-1 using Paper_ID.

### Mandatory procedure

1. Preserve the original Coder-1 and Coder-2 files.
2. Verify that both coders independently coded the same 36 papers.
3. Match rows by Paper_ID, never by spreadsheet row position.
4. Verify variable names, coding definitions, and category mappings.
5. Identify missing values and coding disagreements.
6. Do not modify either coder's original coding.
7. Calculate reliability before consensus discussion or adjudication.

### Statistical requirements

- Use Cohen's kappa for appropriate nominal variables.
- Use weighted Cohen's kappa for appropriate ordinal variables.
- Use per-label binary agreement and kappa for multi-label variables, where applicable.
- Report raw agreement and the number of paired observations.
- Report confidence intervals where feasible.
- Report prevalence and category imbalance where relevant.
- Do not use ordinary Cohen's kappa indiscriminately for multi-label or continuous variables.
- Do not calculate reliability from consensus-corrected values.
- If a statistic is undefined or unreliable due to category distribution, report the limitation rather than forcing a result.

Produce:
- Coder alignment report
- Disagreement table
- Variable-wise reliability results
- Confidence intervals where appropriate
- Reliability interpretation
- Adjudication log

The researcher must approve any adjudicated coding changes.

## 10. Quantitative and Qualitative Analysis

All numerical analysis must be reproducible using Python scripts.

Use the approved final workbook as the data source.

For each analysis:
- Identify the RQ.
- Identify the included Study_Role categories.
- State the denominator.
- Report numerator and percentage.
- Handle multi-label categories correctly.
- Distinguish missing values from valid negative values.
- Preserve traceability to Paper_ID.
- Do not infer causality from descriptive statistics.

Save:
- Scripts in 04_Analysis/scripts/
- Raw outputs in 04_Analysis/outputs/
- Tables in 04_Analysis/tables/
- Figures in 04_Analysis/figures/
- Interpretation in Analysis_Report.md

Never manually invent or alter statistical results in the manuscript.

## 11. Evidence Verification

Every major finding must be supported by the actual selected PDFs.

Create an Evidence Matrix containing:

- Finding_ID
- Research question
- Finding statement
- Supporting Paper_IDs
- PDF page or section
- Evidence type
- Interpretation
- Confidence or verification status

Distinguish:
- Directly reported evidence
- Technically demonstrated evidence
- User-tested evidence
- Review-author interpretation

Do not fabricate page numbers, quotations, results, or citations.

If evidence cannot be verified, mark the claim as unresolved or unsupported.

## 12. Manuscript Writing — IEEE Access

Prepare a technically rigorous systematic and critical review suitable for IEEE Access.

Use the current official IEEE Access author template and submission requirements.

The manuscript must demonstrate:
- A clear need and novelty compared with relevant existing reviews.
- Specific research questions and a defined scope.
- A reproducible search, screening, and extraction methodology.
- Structured technical comparisons.
- Critical synthesis rather than paper-by-paper descriptions.
- Evidence-based research gaps and future directions.
- Conclusions that follow from the included evidence.

### Recommended manuscript structure

1. Title and author information
2. Abstract
3. Index Terms
4. I. INTRODUCTION
5. II. BACKGROUND AND RELATED WORK
6. III. RESEARCH METHODOLOGY
7. IV. RESULTS
8. V. DISCUSSION
9. VI. RESEARCH AGENDA AND FUTURE DIRECTIONS
10. VII. LIMITATIONS OF THE REVIEW
11. VIII. CONCLUSION
12. REFERENCES
13. Author biographies, as required by the journal template

Adapt section numbering and subsection structure to the official template.

### Writing rules

- Use formal academic English.
- Use IEEE numbered citations consistently.
- Cite only verified sources.
- Every included-study citation must map to the approved 175-paper corpus.
- Do not invent DOI, author names, titles, publication years, or bibliographic details.
- Do not use external research papers as new included studies.
- Avoid unsupported generalizations.
- Distinguish proposed, implemented, technically validated, and user-tested systems.
- Distinguish technical capability from educational effectiveness.
- Keep all statistics consistent with the final analysis outputs.
- Maintain terminology consistently throughout the manuscript.
- Do not write the whole manuscript before the dataset and analysis are approved.

### Reference management

Use verified metadata from the selected papers.

Maintain references.bib or an equivalent structured reference file.

Check:
- Every in-text citation has a matching reference.
- Every reference is cited in the manuscript.
- DOI and bibliographic metadata are accurate.
- Citation numbering follows first appearance.
- No unapproved external research paper has entered the SLR corpus.

## 13. AI Assistance and Publication Ethics

Do not fabricate authorship, contributions, results, or research activities.

Maintain a record of AI-assisted contributions.

The researcher must review and approve all manuscript content.

Follow IEEE's current disclosure requirements for AI-generated content, including disclosure in the appropriate manuscript section when required.

Do not claim that Claude performed an experiment, PDF verification, or analysis unless it actually did so.

## 14. Mandatory Workflow Gates

Follow this sequence:

PHASE 1 — Understand project and protocol.
PHASE 2 — Audit original workbook.
PHASE 3 — Report unresolved issues.
PHASE 4 — Obtain approval for corrections.
PHASE 5 — Correct working workbook and validate.
PHASE 6 — Align Coder-2 data and calculate reliability.
PHASE 7 — Finalize and freeze the dataset.
PHASE 8 — Perform RQ1–RQ5 analyses.
PHASE 9 — Verify findings against selected PDFs.
PHASE 10 — Draft manuscript section by section.
PHASE 11 — Perform independent manuscript QA.
PHASE 12 — Prepare IEEE Access submission files.

Never skip a phase.

Do not proceed to a dependent phase until the researcher approves the previous phase.

## 15. Communication and Reporting

At the beginning of each task:
- State which phase is being performed.
- Identify the input files.
- Explain what will be changed.
- Explain what will not be changed.

At the end:
- Summarize completed work.
- List modified files.
- List unresolved issues.
- Report validation results.
- Identify the next required researcher decision.

When uncertain, ask the researcher rather than guessing.

The researcher has final authority over all methodological decisions, coding adjudication, inclusion decisions, interpretation, and manuscript approval.