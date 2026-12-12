# PRISMA Source-Recovery Checklist
**Date:** 2026-12-12. **Status:** checklist for the researcher. **Nothing in the workbook or the Statistics sheet has been changed.** No missing record or count has been inferred.
**Rule until the items below are closed:** the figure **80 exclusions is not verified.** The sheet supports 79 `Excluded` rows plus one completely empty row (the IE 39 position), and 23 of the 79 are labelled as duplicates. The included count (175) is verified and is not affected.
Evidence base: `01_Data/01_Original/SLR_Master_Workbook_Original.xlsx` and `PRISMA_Reconciliation_Report.md`.

## How to use
For each item, find the source, paste the evidence reference (file, sheet, date), and mark the status. A statement from memory is recorded as "researcher statement" and flagged as untraceable until a file supports it.

## 1. Meaning and provenance of 323
| Question | Evidence in workbook | Where to look | Record |
|---|---|---|---|
| Does 323 count records identified in the databases, records exported, or reports downloaded? | `Statistics`: "Total Downloaded Papers 323"; researcher: "initially collected 323 records" | Database export files, reference-manager library (for example Zotero or EndNote), download folders, the Aug 2026 search logs | Meaning: ____ Source file and date: ____ |
| Per-database counts that add up to 323 (or to the real identification count) | None. `Search_Query` has no counts. Appendix A leaves "Records retrieved" as "[to be filled]" | Export file names per source, screenshots of result counts, the 22 queries' result numbers | Counts per source: ____ |
| Were Google Scholar and Semantic Scholar results counted, and how many per query screened? | `Search_Query` lists them as supplementary; Appendix A "[to be filled]" | Search log | ____ |
| Does the 323 include records outside the 2020 to 2026 range? | Search_Query paragraph states the range | Export filters | ____ |
Closing evidence: an identification table by source with a file reference.

## 2. Missing IE 39
| Question | Evidence | Where to look | Record |
|---|---|---|---|
| What record was IE 39? | Pre-Screening sheet row 40 is empty; `IE_Paper ID` goes 38, (blank), 40. Block 1 to 255 has 254 populated rows | Earlier versions of the workbook (the pre-00:53 file of 2026-12-12, Google Sheets version history), the Downloads copy, the reference library, the screening notes | Title/DOI: ____ Decision: ____ Reason: ____ |
| Was the row deleted, cleared, or never filled? | Sheet is an Excel table A1:O351 | Google Sheets version history | ____ |
| Is it the 80th exclusion? | The arithmetic 255 − 175 = 80 would fit, but the sheet has no data for it | Only the recovered record can answer | ____ |
Do not classify the row until the record is recovered.

## 3. 23 duplicate-labelled rows: additional to the 68 or overlapping
| Question | Evidence | Where to look | Record |
|---|---|---|---|
| Were the 68 duplicates removed before the Pre-Screening table was built? | The table has IDs 1 to 255 = 323 − 68, and 23 rows still say "DUPLICATE OF n" | Deduplication log (tool, rules), the list of 68, the reference-library duplicate report | ____ |
| Are the 23 among the 68, or additional? | 22 point to a target ID (21 Included, 1 Excluded: IE 200 to 195), 1 (IE 252) has no target. IDs: 5, 111, 118, 139, 140, 142, 172, 173, 189, 194, 197, 199, 200, 201, 202, 203, 220, 222, 230, 231, 233, 236, 252 | Compare titles and DOIs of the 23 against the list of 68 | Overlap: ____ of 23 |
| Which PRISMA line should show them: "duplicates removed before screening" or "records excluded as duplicates"? | | PRISMA 2020 flow guidance, researcher decision | ____ |
| If additional, is the unique count 255 − 23 = 232? | Arithmetic only; not verified | | ____ |

## 4. Origin of the 95 ID-only placeholders
| Question | Evidence | Where to look | Record |
|---|---|---|---|
| What are IE 256 to 350? | 95 consecutive IDs, no title, year, flags, tier or decision; inside the table range | Sheet version history (when were they added), the person who built the table, template or fill-down use | Origin: ____ |
| Any relation to the 95 rows in `Unaccessed_papers`? | Same count (95); different ID ranges (1 to 95); no title match | Researcher knowledge | ____ |
| Can they be deleted from the screening table? | They hold no data | Researcher decision | ____ |
Do not count them as records, as included, or as excluded.

## 5. Linkage of the 13 `Cant Download` records to the 255
| Question | Evidence | Where to look | Record |
|---|---|---|---|
| Which Pre-Screening IDs, if any, do the 13 correspond to? | `Unaccessed_papers` IDs 5, 20, 28, 35, 36, 42, 61, 64, 66, 69, 70, 71, 72. None matched a Pre-Screening title or a Matrix title or DOI | Match by DOI and fuzzy title by hand; check whether Pre-Screening titles differ in wording | PS IDs: ____ |
| Were they screened out before the 255, within it, or dropped as unretrievable? | Not recorded | Researcher | ____ |
| Does any have a decision? If they are among the 255 they have one. | | | ____ |
| Why do 82 rows say `Downloaded` in a sheet called Unaccessed_papers? | 63 match included papers; 15 match Pre-Screening Excluded rows (4 of them also match Matrix titles); 4 match nothing in Pre-Screening | Researcher | Meaning of the sheet: ____ |
Closing evidence: a mapping table from the 95 `Unaccessed_papers` rows to Pre-Screening IDs (or "not in screening").

## 6. One-stage or two-stage screening
| Question | Evidence | Where to look | Record |
|---|---|---|---|
| Was there a separate title/abstract stage and a full-text stage? | Pre-Screening has only criterion flags, `Tier` and `Decision`; no stage column | Screening notes, any earlier sheet | Stages: ____ |
| What did the 7 flags mean (Peer Reviewed, Education, Metaverse, GenAI, Multimodal_AI, Agentic_AI, Framework) and which were eligibility criteria? | Included rows also have `No` flags: Education 36, Metaverse 14, Peer Reviewed 1; the decision is not a simple conjunction | Protocol or written criteria | Criteria text: ____ |
| Reasons for each of the 56 criterion exclusions | Derivable only as "which flags were No" | Researcher | ____ |
| Who screened, and were there two screeners? | Not recorded | | ____ |
| Reports sought and assessed at full text: counts | Not recorded | | ____ |
Closing evidence: a stage definition, the criteria list, and counts per stage with reasons.

## 7. IE 3 / IE 4 titles and the Statistics "Unique Papers" label
| Question | Evidence | Where to look | Record |
|---|---|---|---|
| Which title belongs to IE 3 and which to IE 4? | Pre-Screening IE 3 shows "Sustainable adoption of artificial intelligence and the Metaverse in higher education..."; the Matrix gives that title to IE 4 and gives IE 3 "Working memory in technology-enhanced language learning". Pre-Screening IE 4 has no title. IE 5 reads "DUPLICATE OF 4" | Reference library, DOI lookup of both titles, earlier workbook version (the earlier file had "Working memory..." at IE 3) | Correct titles: IE 3 ____ IE 4 ____ |
| Is the duplicate flag on IE 5 correct for the right IE 4 title? | | | ____ |
| Does "Unique Papers 175" in `Statistics` mean unique among included, or unique after deduplication (255)? | 323 − 68 = 255; Included = 175 | Researcher | Intended meaning: ____ |
| Should "Excluded 80" in `Statistics` be replaced by a verified breakdown? | Sheet: 79 Excluded + 1 empty row | After items 2 and 3 | ____ |
No change to `Statistics` or Pre-Screening is made until the evidence is recorded and you approve.

## 8. Summary of what can be stated in the manuscript today
- Verified: 175 included studies, with 96 Primary, 57 Secondary and 22 Conceptual.
- Stated by the researcher, not yet traceable to files: 323 collected, 68 duplicates removed, 255 after deduplication.
- Not stated until closed: records identified per database, exclusions at each stage and their reasons, full-text counts, any use of "80 excluded".
