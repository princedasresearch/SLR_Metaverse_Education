# PRISMA Flow Reconciliation Report
**Date:** 2026-12-12. **Status:** reconstruction for researcher review. **No workbook was modified.** No count has been invented or inferred: each line below is marked Verified, Stated, Conflict, or Not recorded.
**Sheets read (read-only):** `Search_Query`, `Pre-Screening`, `Unaccessed_papers`, `Statistics` (also `Literature _Matrix` and `Coding` to confirm inclusion). Script: `03_Audit/Audit_Reports/prisma_reconcile.py`.
**Researcher's stated flow (message of 2026-12-12):** 323 records collected, 68 duplicates removed, 255 unique records, 175 included, so 80 expected exclusions at screening. The included count stays at 175.
**Provenance note:** the workbooks in `01_Original`, `02_Working` and the backup were replaced by a newer export (1,081,835 bytes; modified 2026-12-12 00:53) before the cleanup started. My Phase 1 orientation report was made on the earlier file (1,067,946 bytes). This report uses the current file. The Phase 1 findings on the 175 papers still hold, but cell-level facts in the Pre-Screening sheet should be taken from this report.

## 1. What each sheet holds
| Sheet | Content | PRISMA use |
|---|---|---|
| Search_Query | 8 sources (IEEE Xplore, ACM DL, SpringerLink, ScienceDirect, ERIC, MDPI, Google Scholar, Semantic Scholar), dates 22 to 24 Aug 2026, query strings, a methods paragraph. **No record counts.** | Identification: sources and dates only |
| Pre-Screening | 349 rows with an `IE_Paper ID`, title, year, 7 Yes/No criterion flags, `Tier`, `Decision` | Screening decisions (stage not labelled) |
| Unaccessed_papers | 95 rows with data (plus 1 empty row): title, DOI, status `Downloaded` (82) or `Cant Download` (13) | Retrieval status (relation to Pre-Screening not recorded) |
| Statistics | Total Downloaded 323; Unique 175; Duplicates 68; Included 175; Excluded 80; Final 175; Primary 96, Secondary 57, Conceptual 22 | Summary figures |
Also checked: the file `Appendix A Search Strategy (Queries as Run, by Database).docx` in Downloads lists 22 queries and leaves the "Records retrieved" column as "[to be filled]". So per-database counts are not recorded there either.

## 2. Stage-by-stage flow table
| PRISMA stage | Count | Source | Status |
|---|---|---|---|
| Records identified from databases and registers (8 sources) | Not recorded | `Search_Query` has no counts; Appendix A "[to be filled]" | **Not recorded.** Per-source counts cannot be reconstructed |
| "Initially collected" / "Total Downloaded Papers" | 323 | Researcher statement; `Statistics` | **Stated, not traceable.** No sheet lists 323 records. The label "Downloaded" may mean reports retrieved rather than records identified: confirm which |
| Duplicate records removed before screening | 68 | Researcher statement; `Statistics` "Duplicate Papers Found" | **Stated, not traceable.** No list of the 68 exists in the workbook |
| Records after duplicates removed (screened) | 255 | Researcher: 323 minus 68. Pre-Screening has `IE_Paper ID` 1 to 255 in sheet rows 2 to 256 | **Arithmetic verified (323 − 68 = 255); record-level evidence 254 of 255** (see 3.2) |
| Records excluded at screening | 80 expected | Researcher: 255 minus 175. `Statistics` "Excluded" 80 | **Conflict by 1:** Pre-Screening shows **79** `Excluded` (see 3.1, 3.2) |
| of which excluded on criteria flags | 56 | Pre-Screening, `Decision` = Excluded, title not "DUPLICATE" | Verified count. All 56 have at least one `No` in a criterion column (matching is case-insensitive). The stage (title/abstract or full text) is **not recorded**, and reasons are the flag columns, not a stated reason |
| of which labelled "DUPLICATE OF n" | 23 | Pre-Screening titles | Verified count (see 3.3). **These are inside the 255**, which conflicts with a 68-duplicate removal done before screening |
| Reports sought for retrieval | Not recorded | | **Not recorded** |
| Reports not retrieved | 13 `Cant Download` | `Unaccessed_papers` | **Count verified; placement in the flow not verified.** None of the 13 matches a Pre-Screening title or a Literature Matrix title or DOI, so they cannot be placed among the 255 or among the 175 |
| Reports assessed for eligibility (full text) | Not recorded | | **Not recorded.** The sheets do not separate title/abstract from full-text assessment |
| Reports excluded at full text, with reasons | Not recorded | | **Not recorded** |
| Studies included in review | **175** | Pre-Screening `Included` 175; Literature Matrix 175; Coding 175; `Statistics` 175 | **Verified.** The Pre-Screening `IE_Paper ID` set of the Included rows equals the Matrix `IE_Paper_ID` set (175 of 175) |
| Included by Study_Role | Primary 96, Secondary 57, Conceptual 22 | Coding; `Statistics` | Verified |

## 3. Findings
### 3.1 Why the sheet shows 79 Excluded
- Pre-Screening rows with an ID: 349 = 175 Included + 79 Excluded + 95 with no decision.
- The 255-row block (sheet rows 2 to 256, `IE_Paper ID` 1 to 255) has **254 populated rows and one completely empty row: sheet row 40**, where `IE_Paper ID` 39 should be (the ID sequence jumps from 38 to 40). 254 = 175 + 79.
- **The 80 expected exclusions would be met if that empty row stands for one excluded record, but the sheet contains no data for it.** I have not classified it. Please confirm what record IE 39 was and its decision.
- `Statistics` "Excluded 80" agrees with your figure, so the `Statistics` sheet and the Pre-Screening sheet differ by this one row.

### 3.2 What the 95 blank-decision rows are
| Evidence | Finding |
|---|---|
| IDs | 256 to 350, consecutive (95 rows, sheet rows 257 to 351) |
| Content | **Only the number.** Title, year, all 7 criterion flags, `Tier` and `Decision` are blank in all 95 (0 rows have any other value) |
| Position | After the 255-row block, with no gap; they sit inside the Excel table range A1:O351 |
| Link to other sheets | None found: they do not match `Unaccessed_papers` (its own IDs run 1 to 95), the Matrix IDs (1 to 255), or any title |
| Count coincidence | 95 equals the number of data rows in `Unaccessed_papers` (95) and 350 − 255. I treat this as a coincidence unless you confirm a link |
**Conclusion:** they carry no record-level information, so they cannot be counted as included, excluded or screened records. They are consistent with pre-numbered unused rows, but their origin is not recorded. I did not classify them. They are **not part of the 255**, because the 255-row block is complete without them. Please confirm their origin and whether they can be deleted from the screening table.

### 3.3 The 23 "DUPLICATE OF n" rows inside the 255
- 23 of the 79 Excluded rows have a title such as "DUPLICATE OF 4" and blank criterion flags.
- Their targets: 21 point to an `Included` record, 1 to an `Excluded` record (IE 200 points to IE 195), and 1 (IE 252) says only "DUPLICATE" with no target.
- This means duplicates were still being identified **during screening**, after the 68 had been removed. Two readings are possible and I cannot decide between them: (a) the 23 are further duplicates beyond the 68, so true unique records would be 255 − 23 = 232 and total duplicates 91; or (b) the 68 includes them and the 255 is not a clean "after duplicates" count. The PRISMA 2020 flow must show duplicates removed before screening separately from records excluded for other reasons, so this needs your decision.

### 3.4 Other discrepancies
| # | Finding | Evidence |
|---|---|---|
| D1 | `Statistics` "Unique Papers" = 175, but 323 − 68 = 255 | `Statistics` rows 2 to 4. 175 is the included count, so the label looks wrong. Not verified, not changed |
| D2 | The included/excluded decision cannot be reproduced from the criterion flags | Among the 175 Included rows, `Education` = No in 36, `Metaverse` = No in 14, `Peer Reviewed` = No in 1. The flag columns also mix cases (`yes`, `YES`, `YEs`, `NO`) |
| D3 | Pre-Screening title error at IE 3 and IE 4 | Pre-Screening IE 3 holds the title that the Matrix gives to IE 4, and IE 4 has a blank title (the only decided row with no title). Matrix IE 3 is "Working memory in technology-enhanced language learning". IE 5 is "DUPLICATE OF 4" |
| D4 | 23 excluded duplicate rows have no year, flags or tier | Part of 3.3 |
| D5 | `Tier` records Core/Supporting for the Included rows (79 Core, 96 Supporting) and "Excluded" for the Excluded rows | Not a PRISMA field. Study_Role is the analytic category |
| D6 | 13 `Cant Download` reports are not in the screening table or the Matrix by title or DOI | Section 2 |
| D7 | `Unaccessed_papers` links: of 95 rows, 63 match Included records, 15 match Pre-Screening Excluded rows (4 of these 15 also match a Matrix title or DOI, so they appear to be duplicate copies of included papers), 4 are not in Pre-Screening (3 not in the Matrix, 1 in the Matrix) and 13 are `Cant Download` and unlinked | Script output. The sheet's purpose (title says "Unaccessed" but 82 are `Downloaded`) is not documented |
| D8 | Search period and eligibility rules are not written as criteria | `Search_Query` paragraph says only papers from 2020 to 2026 were collected. The 7 flags are the only criteria record |

## 4. Corrected, evidence-traceable flow (what can be stated now)
```
Identification
  Records identified from 8 sources (per-source counts): NOT RECORDED
  Records initially collected / downloaded: 323 (researcher statement; Statistics)   [confirm meaning]
  Duplicate records removed: 68 (researcher statement; Statistics)                   [no list]
Screening
  Records screened: 255 (323 - 68)    [Pre-Screening: 254 populated rows + 1 empty row (IE 39 slot)]
  Records excluded: 80 expected (255 - 175)
      Pre-Screening shows: 79 Excluded = 56 on criteria flags + 23 labelled "DUPLICATE OF n"
      Unaccounted: 1 (empty row at IE 39 slot) -- not classified
Retrieval
  Reports sought for retrieval: NOT RECORDED
  Reports not retrieved: 13 ("Cant Download", Unaccessed_papers)   [placement in flow unverified]
Eligibility
  Reports assessed for eligibility: NOT RECORDED
  Reports excluded with reasons: NOT RECORDED
Included
  Studies included in review: 175 (verified)   Primary 96 | Secondary 57 | Conceptual 22
Not part of the flow: 95 ID-only rows (IE 256 to 350), no data
```
Sentences that **cannot** be written until you decide: any number of records identified per database; the number of full-text reports assessed; full-text exclusions with reasons; whether the 23 duplicate-labelled rows are inside or outside the 68; the stage at which the 79 or 80 exclusions occurred.

## 5. Decisions requested
1. Confirm what "323" counts (records identified, or reports downloaded) and whether per-database counts exist anywhere.
2. Say what record IE 39 (empty row 40) was and how it was decided.
3. Say whether the 23 "DUPLICATE OF n" rows are among the 68 removed or additional, and whether the flow should show them as a separate "duplicates found during screening" line.
4. Say whether the 95 ID-only rows (IE 256 to 350) can be removed or must be explained.
5. Say where the 13 `Cant Download` reports belong in the flow and whether any of them was an included study (the 175 are all retrieved, as every ID has a PDF).
6. Say whether screening was a single stage on the criterion flags or had a separate full-text stage, and whether a reason for each of the 56 criterion exclusions can be derived from the flags.
7. Approve correcting `Statistics` "Unique Papers" (175 to 255) and the Pre-Screening title error at IE 3/IE 4 in a later working copy, once you have confirmed the facts.
The included count of 175 is unchanged. No eligibility or retrieval issue affects it, because every one of the 175 has a matching PDF and Matrix row.
