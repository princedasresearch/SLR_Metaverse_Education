# PROJECT ORIENTATION REPORT

**Phase:** 1 of 12 (Understand project and protocol). Read-only inspection.
**Date:** 2026-12-12
**Project:** SLR Metaverse Project (target: IEEE Access)
**Inputs read:** `CLAUDE.md`; `01_Data/01_Original/SLR_Master_Workbook_Original.xlsx` (all 9 sheets); `01_Data/02_Working/SLR_Master_Workbook_Working.xlsx`; the selected-paper PDF folders at `C:\Users\HP\Downloads\Final-Selected-Papers\{Core,Supporting}` (read-only, file names and PDF headers only; the PDF contents were not read).
**Not changed:** no workbook, PDF or project file was modified. This report is the only file created. No external papers were searched, no coding was corrected, no statistics were finalised and no manuscript text was written.
**Method note:** counts below come from reading the workbook cells directly with Python. Formula cells were inspected as formulas and as cached values. Nothing was recalculated.

---

## 1. Project folder state

| Item | State |
|---|---|
| `CLAUDE.md` | Present (415 lines), read in full. |
| `01_Data/01_Original` and `02_Working` | Both hold a 9-sheet workbook. The two files are **byte-identical** (`cmp`), so no corrections have been made yet. |
| `01_Data/03_Final`, `Codebook/SLR_Codebook.xlsx`, `03_Audit/Correction_Log.xlsx`, `06_Validation/Evidence_Matrix.xlsx` | Blank placeholder workbooks (one empty sheet). |
| `02_Papers/{Primary,Secondary,Conceptual}` | **Empty.** The PDFs are not inside the project. |
| `README.md`, `03_Audit/*.md`, `04_Analysis/*`, `05_Manuscript/**`, `06_Validation/*.md` | Empty placeholders. |
| `Research_Overview_recovered.md` | Recovered working title, CAPE framework and Study_Role note. It sits outside the planned structure. |
| `IEEE_access_Template/` | IEEE Access LaTeX template (version stamped 20260513) and a PDF. Not yet checked against current journal requirements. |
| Protocol documents | **None found** beyond the workbook sheets `Search_Query`, `Pre-Screening`, `Statistics`, `Unaccessed_papers`. There is no `PRISMA_Protocol.md` or `Research_Questions.md`. |
| Codebook | The authority is the `General_codebook` sheet (159 data rows, 33 variables). `Codebook/SLR_Codebook.xlsx` is blank. |
| Coder-2 sheet | Not in the project. Files named `IRR_Coder2_Blind_Sheet_36.xlsx` and `IRR_Plan_36.xlsx` exist in Downloads. They were not opened (Phase 6). |

Workbook sheets (used range, non-empty rows): Search_Query (11), Unaccessed_papers (98), Statistics (10), Pre-Screening (350), `Literature _Matrix` (176, note the space in the sheet name), Research_Questions (19), General_codebook (160), Coding (199), Analysis_Map (19). Hidden sheets: none.

---

## 2. Verification results

### 2.1 Unique included Paper_IDs
**175.** The `Literature _Matrix` has 175 data rows with 175 unique Paper_IDs and no blanks or duplicates. Every ID matches the pattern `C#` or `S#` (79 `C`, 96 `S`). `IE_Paper_ID` is also unique, 175 of 175. This agrees with `Statistics` (Unique Papers 175, Included 175, Final Selected Papers 175) and with `CLAUDE.md`.

### 2.2 Literature Matrix vs Coding sheet
**Match.** The set of Paper_IDs is identical: 0 IDs only in the matrix, 0 only in Coding, 175 unique IDs in Coding with no duplicates. Title and publication year agree for all 175. DOI differs in **2** papers (C10, C85), most likely formatting, which is unverified (ISS-12).
The Coding sheet has 198 non-empty rows: 175 papers plus **23 pre-filled formula-only rows (rows 177 to 199) with no Paper_ID**. These must be excluded from any count.
Pre-Screening cross-check: the 175 `Included` rows map one-to-one to the 175 `IE_Paper_ID` values in the matrix.

### 2.3 PDF availability
The PDFs are outside the project: `Final-Selected-Papers\Core` (79 files) and `\Supporting` (95 files), 174 files in all, named by Paper_ID.
- **174 of 175 are present. Missing: S64** (matrix IE_Paper_ID 99, "LLM Integration in Extended Reality: A Comprehensive Review...", Study_Role Secondary, DOI 10.1145/3706598.3714224).
- No extra PDFs outside the matrix, no duplicate stems, and the Core/Supporting folder agrees with the C/S ID prefix for every file.
- All 174 files start with a `%PDF-` header and none is under 20 KB. Readability and completeness were not tested.
- The `Final-Selected-Papers` folder also holds V1 to V4 subfolders and `Meta_Edu_AI.xlsx`. Their purpose is unknown and they were not used.
- The `Unaccessed_papers` sheet lists 13 papers marked "Cant Download" (IE IDs 5, 20, 28, 35, 36, 42, 61, 64, 66, 69, 70, 71, 72). The relationship of that list to the 175 included papers is not documented.

### 2.4 Codebook vs workbook columns
- **Structure matches.** All 33 codebook variables exist as Coding columns. The Coding sheet has 55 columns, of which 22 have no codebook variable: identifiers (Paper_ID, Paper_Title, DOI, Publication_Year, Venue_Name), 7 `*_Evid` or `*_Evidence` evidence columns, 2 `*_Other_Specify` columns, 4 computed or admin columns (Capability_Profile, Include_in_RQ1_4, Quality_Score, Logic_Check), and Coder and Row_Confidence.
- **Values do not match.** A quick comparison of actual values with codebook `Code_Value` entries found many that are not listed, for example:
  - `Edu_Level`: the codebook has `Higher-ed`, the data has `Higher-Education` and `Secondary; Higher-Education`.
  - `Capability_Evidence`: the codebook has Mentioned / Implemented / Technically-validated / User-tested, the data also has `Demonstrated` and `None`.
  - `Agentic_Level`: the codebook has Agentic / Conversational-only / None / Unclear, the data also has `Multi-agent` and `Single-agent`.
  - `GenAI_Type`: `LLM`, `Image-gen`, `Diffusion-model`, `3D-Gaussian-Splatting`.
  - `Limitation_Cat` and `Future_Cat`: the data has `Methodological`, `Technical`, `Ethical`, which are not codebook values.
  - `Eval_Type`: `Quantitative`, `Mixed-methods`, `Quantitative-tracking`.
  - `Closed_Loop`: `None` where the codebook has Full / Partial / No / Unclear.
  - Several fields hold free text (Claimed_Benefit, Arch_Specify, Role_Specify, Theory_Grounding, Limitation_Theme, Future_Theme).
  The codebook may deliberately allow open coding for some of these variables. That cannot be confirmed from the sheet alone.
- **Missing-value semantics:** the data uses `N/A`, `None`, `Not-reported` and `EMPTY` (46 times in Agentic_Features). `EMPTY` is not one of the five states in `CLAUDE.md` section 7.
- **Computed columns:** `Capability_Profile`, `Include_in_RQ1_4`, `Quality_Score` and `Logic_Check` are formulas (about 714 formula cells), and their ranges extend to row 199 (see 2.2).
- **Blank admin fields:** `Coder` and `Row_Confidence` are blank for all 175 papers.

### 2.5 RQ documents vs workbook and Analysis Map
- RQ1 to RQ5 and their sub-questions (RQ1.1 to RQ5.3) are in the `Research_Questions` sheet. There is **no separate Research_Questions document** to compare against. `CLAUDE.md` section 5 gives one-line summaries of RQ1 to RQ5 that agree with the sheet's main questions.
- The Analysis_Map has 18 analyses. Together they cover every sub-question RQ1.1 to RQ5.3 (some under combined labels such as "RQ1.1 to RQ1.4"). Every column the map names exists in the Coding sheet. The one apparent exception is a combined cell in analysis 18 ("Evidence_Grade; Coder"), which is a formatting issue, not a missing column.
- Analysis 1 to 17 name section numbers (4.2 to 4.8) and analysis 18 names 3.5 and 3.9. These follow an older numbering and do not match the structure in `CLAUDE.md` section 12 or the IEEE template.
- Analysis 18 says a second coder re-codes "15 to 20 percent" of papers. 36 of 175 is 20.6 percent.
- Analysis 14 says Quality_Score is "a formula; fill it down", which implies a manual step.
- RQ sheet question IDs have inconsistent whitespace (e.g. `RQ1 `, ` RQ1.4 `), and several cells have text-encoding damage (`perceive�reason/plan�act�adapt`). The same encoding damage appears in `Unaccessed_papers` titles.

### 2.6 Study_Role
Coding: Primary 96, Secondary 57, Conceptual 22 (total 175). This agrees with `Statistics`.
**The `C`/`S` Paper_ID prefix is not Study_Role.** It records the old Core/Supporting tier: 79 `C` and 96 `S`. The cross-tabulation is C-Primary 57, C-Secondary 12, C-Conceptual 10, S-Secondary 45, S-Primary 39, S-Conceptual 12. `Pre-Screening` also has a `Tier` column (Core/Supporting). `CLAUDE.md` section 2 rule 9 prohibits using Core/Supporting for analysis. The prefixes and the PDF folders (`Core`, `Supporting`) still carry that tier.

---

## 3. Missing research-protocol information

| Needed for PRISMA / IEEE Access | Present? |
|---|---|
| Review protocol document (aims, eligibility criteria, stated before screening) and any registration | **No** |
| Databases, search dates, search strings | Partly. `Search_Query` has 8 sources, and dates 22 to 24 Aug 2026 in inconsistent formats. |
| Records identified per database | **No** |
| Records after deduplication | Partly. `Statistics` shows Total Downloaded Papers 323, Unique 175, Duplicate 68. These do not reconcile (323 minus 68 = 255, not 175). |
| Title/abstract screening counts and exclusion reasons | **No.** `Pre-Screening` holds criterion flags, a `Tier` and a `Decision`, not stage-wise counts. |
| Full-text assessment counts and exclusion reasons | **No** |
| Reports sought / not retrieved | Unclear. 13 "Cant Download" rows are listed in `Unaccessed_papers`. |
| Explicit inclusion and exclusion criteria text | **No** (only the columns Peer Reviewed, Education, Metaverse, GenAI, Multimodal_AI, Agentic_AI, Framework) |
| Who screened, whether independently, how disagreements were resolved | **No** |
| Risk-of-bias or quality-appraisal method | Partly. Q1 to Q5 and Quality_Score exist for Primary studies only, with no written rationale. |
| Reliability plan | Partly. The coder sheet and plan files are in Downloads, not in the project. |
| IEEE Access requirements | Template present, but article type and AI-disclosure wording are unconfirmed (`CLAUDE.md` says to confirm). |

Counting inconsistencies in the screening records (see issue table): `Pre-Screening` has 349 records, of which 175 are `Included`, 79 are `Excluded` and **95 have a blank decision**, while `Statistics` says Excluded 80.

---

## 4. Issue table

Severity: **High** blocks a dependent phase or PRISMA reporting; **Medium** needs a decision before correction or analysis; **Low** housekeeping.

| Issue_ID | Description | Evidence | Severity | Required Decision |
|---|---|---|---|---|
| ISS-01 | Paper S64 has no PDF in the selected-paper folders. | `Final-Selected-Papers\Supporting` holds 95 PDFs, the matrix needs 96 `S` papers, and S64 is absent (matrix IE ID 99, Secondary). | High | Supply the S64 PDF, or confirm that it is unobtainable. Inclusion stays the researcher's decision. |
| ISS-02 | Selected PDFs are outside the project, and `02_Papers` is empty. | `02_Papers\*` has no files. The PDFs are in `C:\Users\HP\Downloads\Final-Selected-Papers\Core` and `\Supporting`. | Medium | Approve copying 175 PDFs into `02_Papers` by Study_Role, or point the project at the Downloads folders. |
| ISS-03 | No PRISMA flow numbers can be reconstructed from `Statistics`. | Total Downloaded 323, Duplicates 68, Unique 175, Included 175, Excluded 80. 323 minus 68 = 255, and 175 + 80 = 255, but Unique = 175. | High | Researcher to supply the actual flow (records identified per database, duplicates removed, screened, excluded, full texts sought, not retrieved, assessed, excluded with reasons, included). |
| ISS-04 | The Pre-Screening sheet is inconsistent with `Statistics`. | 349 rows: Included 175, Excluded 79, blank Decision 95. `Statistics` says Excluded 80. 349 differs from the 255 implied by `Statistics`. | High | Explain what the 95 blank-decision rows are, and whether the 80 vs 79 difference matters. |
| ISS-05 | No written protocol, eligibility criteria, or screening-process description. | No protocol file. `Pre-Screening` has only criterion columns. `Search_Query` has no counts. | High | Provide the protocol, or approve writing it from the workbook records with unknowns marked "not reported". |
| ISS-06 | Search record has inconsistent dates and no result counts. | `Search_Query`: "22/ 8/ 2026" and "22/8/26". Eight sources are listed. Google Scholar and Semantic Scholar entries are numbered query lists. | Medium | Confirm the dates, and say whether per-database counts exist anywhere. |
| ISS-07 | Core/Supporting survives in the Paper_ID prefix, the PDF folders and `Pre-Screening.Tier`, while Study_Role is the only permitted category. | 79 `C` and 96 `S` IDs. The cross-tab shows the prefix is not Study_Role. | Medium | Confirm that Paper_IDs are kept as they are and that the prefix is never used for analysis. State how to describe `C`/`S` in the methods. |
| ISS-08 | 23 pre-filled formula rows (177 to 199) have no Paper_ID. | Coding rows 177 to 199 contain only formulas, and Logic_Check ranges extend to row 199. | Low | Approve whether these empty formula rows stay or are removed in the working copy (no change yet). |
| ISS-09 | Many Coding values are not listed in the codebook. | Examples in section 2.4 (`Higher-Education`, `Demonstrated`, `Multi-agent`, `Methodological`, `Technical`, `Ethical`, `Quantitative`, `None` in Closed_Loop). | High | Say which variables are deliberately open-coded and which must conform. Approve any vocabulary additions or mapping rules. Nothing will be changed before then. |
| ISS-10 | `EMPTY` is used as a value in `Agentic_Features` (46 rows), and `N/A` is used heavily. | 46 `EMPTY`, 96 `N/A` in many columns. `CLAUDE.md` section 7 defines five missing-value states and no `EMPTY`. | Medium | Decide how `EMPTY` maps to None, N/A, Not-reported, Unclear or Blank. |
| ISS-11 | `Coder` and `Row_Confidence` are blank for all 175 papers, and `Logic_Check` has no cached results. | All 175 blank. Logic_Check cached values are empty for all 198 rows, so it is unclear whether the check passes or has never been calculated. | Medium | Confirm who coded each paper (needed for the reliability design). Approve a formula recalculation in a working copy. |
| ISS-12 | Two DOI differences between the matrix and Coding. | C10 and C85 differ after normalisation. | Low | Approve a check against the PDFs in Phase 2. |
| ISS-13 | Evidence columns follow the codebook's `Evidence_Needed`, but no page references were verified against PDFs. | The `*_Evid` columns hold quotations. `Evidence_Location` exists in the matrix. No PDF page checking has been done. | Medium | Approve PDF-based verification scope for Phase 9 (all 175, or a sample). |
| ISS-14 | Quality appraisal is only for Primary studies and has no documented rationale. | Q1 to Q5 and Quality_Score are for Primary only. Quality_Score is blank for 79 papers. | Medium | Confirm the appraisal approach and its justification. Decide whether it will be reported. |
| ISS-15 | Reliability design is incomplete. | The Coder-2 sheet and plan are in Downloads. Analysis 18 says "15 to 20 percent", which is 36 of 175 = 20.6 percent. The sheet column `Coder` is blank. | Medium | Provide the Coder-2 files and the 36-paper sampling method. State which variables are double-coded. |
| ISS-16 | Analysis_Map section numbers (4.2 to 4.8, 3.5, 3.9) follow an older layout, and it contains one combined-cell entry. | Analysis_Map "Paper section" column. `CLAUDE.md` section 12 has a different structure. | Low | Confirm that section references will be remapped to the IEEE Access structure. |
| ISS-17 | Research_Questions has no standalone document, and the sheet has stray whitespace and encoding damage. | Cells such as `RQ1 `, ` RQ1.4 `, `perceive�reason`. No Research_Questions.md. | Low | Confirm the exact RQ wording to treat as authoritative, and approve a text-encoding repair in a working copy. |
| ISS-18 | `Unaccessed_papers` is not linked to the 175 corpus. | 96 listed rows (82 Downloaded, 13 Cant Download, 1 blank status). It uses its own IDs. | Medium | Explain the sheet's role, and whether any "Cant Download" paper is in the final 175. |
| ISS-19 | Codebook workbook is blank. The authoritative codebook exists only inside the master workbook. | `Codebook\SLR_Codebook.xlsx` has one empty sheet. | Low | Confirm that `General_codebook` is the controlling version, and approve copying it later. |
| ISS-20 | Article type is unconfirmed, and the IEEE Access template version is unchecked. | `CLAUDE.md` section 1 says "Confirm the final article type". The template is stamped 20260513. | Low | Confirm the article type and whether a newer template exists. |

---

## 5. Methodological decisions requiring researcher approval

1. **Corpus integrity:** how to treat S64 (no PDF) and the 13 "Cant Download" papers, without any substitution (ISS-01, ISS-18).
2. **PRISMA flow:** the source of truth for identification, screening and full-text numbers, and how to report the missing ones (ISS-03, ISS-04, ISS-05, ISS-06).
3. **Protocol:** whether to write a retrospective protocol statement from the actual records, and how to describe the screening process honestly.
4. **Controlled vocabulary:** which variables are open-coded, which must follow the codebook, and what mappings to approve (ISS-09, ISS-10).
5. **Core/Supporting residue:** how the `C`/`S` prefix is explained and kept out of the analysis (ISS-07).
6. **PDF location:** copy into `02_Papers` or reference in place (ISS-02), and the verification sampling plan (ISS-13).
7. **Reliability:** the Coder-2 files, the 36-paper sample, which variables are double-coded and how Coder is recorded (ISS-11, ISS-15).
8. **Quality appraisal:** whether to report it and on what basis (ISS-14).
9. **Methodological references:** which standards (PRISMA 2020, kappa, IEEE Access instructions) may be cited, kept separate from the 175 (`CLAUDE.md` section 2).
10. **Working-copy edits:** formula-row cleanup, recalculation and text-encoding repair, each only after approval (ISS-08, ISS-11, ISS-17).
11. **Location of this report:** it was written to `audit/` as requested, but the project structure already has `03_Audit/`. Say whether it should be moved there.

---

## 6. Summary

- **Files created:** `audit/PROJECT_ORIENTATION_REPORT.md` (this report). **Files modified:** none.
- **Verified:** 175 unique included Paper_IDs; the Literature Matrix and Coding sheet match; 174 of 175 PDFs exist (S64 missing); all 33 codebook variables exist as columns.
- **Not verified:** PDF contents and page references, formula results (not recalculated), the Coder-2 files.
- **Next required decision:** the answers to section 5, in particular items 1 to 4. No further phase will start until they are given.

**Waiting for researcher approval before proceeding.**
