import openpyxl, json, os, re, collections, hashlib, datetime, csv, zipfile
from openpyxl.styles import Font
R="d:/Metaverse/SLR_Metaverse_Project/"; F=R+"03_Audit/Finalization/"; T="2026-12-12"
nc=json.load(open(F+"scripts/_noncb.json"))
CONTROLLED=["GenAI_Type","Agentic_Level","Capability_Evidence","Arch_Pattern","Closed_Loop","Instructional_Role","Domain","Edu_Level","Theory_Grounding","Eval_Type","Eval_Design","Comparison_Type","Limitation_Cat","Future_Cat","Deployment"]
rows=[["Variable","Non-codebook token","Papers (count)","Paper_IDs","Controlled-vocabulary column?"]]
tot=collections.Counter()
for v,c,p in nc:
    if v in("Agentic_Features","Arch_Specify","Role_Specify","Claimed_Benefit","Sample_Size","Platform","Limitation_Theme","Future_Theme"): continue
    for t,n in c.items():
        if t=="<blank>": continue
        rows.append([v,t,n,", ".join(p.get(t,[])),"yes"]); tot[v]+=n
# workbook additions
wb=openpyxl.load_workbook(F+"WORKBOOK_VERSION_COMPARISON.xlsx")
def add(name,data):
    if name in wb.sheetnames: del wb[name]
    ws=wb.create_sheet(name)
    for r in data: ws.append(r)
    for c in ws[1]: c.font=Font(bold=True)
    for col in ws.columns: ws.column_dimensions[col[0].column_letter].width=min(70,max(10,max(len(str(c.value)) if c.value else 0 for c in col[:60])+2))
add("Noncodebook_Values",rows)
add("Derived_Field_Check",[["Check","Result"],["Cached formula values in any workbook","ABSENT (saved without computed values); no LibreOffice/Excel available in this audit"],["Capability_Profile re-implemented independently in Python (PartA Coding)","GenAI+Multimodal 13; GenAI+Multimodal+Agentic 15; GenAI+Agentic 7; GenAI-only 29; No-GenAI 15; N/A 17; blank (non-Primary) 79; REVIEW 0"],["Include_in_RQ1_4 re-implemented","Yes 96; No 79"],["Logic_Check re-implemented from the formula text (all clauses)","0 flags in 175 rows. Not Excel-computed; earlier Excel recalculation is recorded in Logic_Check_Verification_Report.md"],["Quality_Score","Not recomputed: depends on Q1-Q5 only; Coder and Row_Confidence blank for all 175"]])
add("Version_Decision",[["Item","Finding"],
["Lineage (by cell comparison)","Original = Working = Backup_preCleanup (byte-identical, SHA256 equal). Original -> Working_v2: cleanup (775 Coding cells, plus changes in Research_Questions, Analysis_Map, Literature Matrix, Pre-Screening, Statistics, Unaccessed_papers, General_codebook). Working_v2 -> Working_v3: only the Logic_Check formula (175 cells). Working_v3 -> Harmonized_v1: Coding unchanged; harmonized values placed in a separate Coding_Harmonized sheet (11 cells differ from Coding) plus Harmonization_Log. Harmonized_v1 Coding_Harmonized -> PartA_Verified_v1 Coding: 2 cells differ (researcher Part A overrides); Working_v3 -> PartA Coding: 11 cells (all logged in PartA_Correction_Log)."],
["Later Working version with substantive approved changes not in PartA?","NONE FOUND. No version later than PartA_Verified_v1 exists; Working_v2/v3 content is a subset of PartA lineage; Harmonized_v1 Coding values are carried into PartA."],
["Sheets only in other versions","Harmonized_v1 has Coding_Harmonized and Harmonization_Log (also kept in 03_Audit/Harmonization_Log.xlsx). PartA has PartA_Correction_Log."],
["Recommended authoritative source","SLR_Master_Workbook_PartA_Verified_v1.xlsx (lineage tip, 175 unique Paper_IDs, Primary 96 / Secondary 57 / Conceptual 22)"],
["Freeze status","BLOCKED. Not a version conflict: the content still contains material unresolved coding issues (see Noncodebook_Values and DECISION_REGISTER.md). CLAUDE.md section 8 forbids marking the workbook final while they remain."]])
wb.save(F+"WORKBOOK_VERSION_COMPARISON.xlsx")
# ------- md writers
def w(path,txt): open(path,"w",encoding="utf-8").write(txt.strip()+"\n")
inv=list(csv.DictReader(open(F+"PROJECT_FILE_INVENTORY.csv",encoding="utf-8")))
empty0=[r["Relative path"] for r in inv if r["Size_bytes"]=="0"]
dupg=json.load(open(F+"scripts/_p1.json"))
# broken refs
names={r["Filename"] for r in inv}; broken=collections.Counter()
for r in inv:
    if r["Extension"]==".md" and r["Size_bytes"]!="0":
        txt=open(R+r["Relative path"],encoding="utf-8",errors="ignore").read()
        for m in set(re.findall(r"`([\w ./\-]+\.(?:xlsx|md|py|csv|docx|txt|json|zip|bib))`",txt)):
            b=os.path.basename(m)
            if b not in names: broken[(r["Relative path"],m)]+=1
brk=[f"- `{a}` mentions `{b}`" for (a,b) in sorted(broken)][:25]
w(F+"PROJECT_ORIENTATION_FINAL.md",f"""
# Project Orientation (Finalization audit) — {T}
**Phase:** finalization/preservation audit. **Inputs:** the full repository, read-only. **Changed:** only new files under `03_Audit/Finalization/`, `04_Analysis/`, `07_IRR/`, `08_Research_Archive/` and the repository root (listed in the handover).

## 1. Actual layout (156 files before this task; full list in `PROJECT_FILE_INVENTORY.csv`)
The filesystem matches the reported tree, with these differences: `01_Data/02_Working/_backup/` holds one file; `03_Audit/Finalization/` is new; `08_Research_Archive/` is new; `07_IRR/IRR_Project/` contains `Analysis, Decision_Logs, Disagreement_Resolution, Manifests, Normalized_Working, Original_Inputs, Reports, Results`. The `Remediation/` and `Round_2/` folders no longer exist (see section 5). `03_Audit/Audit_Reports/` holds 3 scripts, not reports. The repository is **not a Git repository**.

## 2. Empty files (zero bytes) — they are placeholders, not content
{chr(10).join('- `'+p+'`' for p in empty0)}

## 3. Empty folders
{chr(10).join('- `'+p+'`' for p in dupg['empty'])}
The PDFs are not in `02_Papers/`; they sit outside the repository (`C:\\Users\\HP\\Downloads\\...`).

## 4. Duplicates (recorded, nothing deleted)
- `Original`, `Working` and `_backup/..._pre-cleanup.xlsx` are byte-identical.
- `01_Data/Codebook/SLR_Codebook.xlsx` and `06_Validation/Evidence_Matrix.xlsx` are byte-identical **and empty** (one blank sheet, A1 only). The actual codebook lives in the `General_codebook` sheet of the master workbook.
- `07_IRR/Input` and `07_IRR/Output` duplicate files in `07_IRR/IRR_Project/` (7 pairs).

## 5. Known preservation gap
By researcher instruction (2026-12-12, "delete things related to Round 2"), the Round 2 working files were deleted: the `Round_2/` folder, `Remediation/`, four Round 2 scripts, one addendum and three intermediate inventories. This task's brief says Round 2 artifacts must be preserved; they cannot be, because they no longer exist. The audit trail survives in the IRR decision logs (FIN-/R2A- entries) and in the final closure report section 7. The original IRR ZIP still contains the earlier Rule 9 plan.

## 6. Broken or unmatched references (sample, from backtick file mentions in non-empty .md files)
{chr(10).join(brk) if brk else '- none found'}
(Some mentions point to files outside the repository, such as PDFs in Downloads, or to files created later by this task.)

## 7. Inconsistencies noted
- Project title: this task's brief says "A Systematic Review of Metaverse and Multimodal Agentic AI in Education: Applications, Challenges, and Future Directions"; `CLAUDE.md` and `Research_Overview_recovered.md` give "From AI Capabilities to Educational Evidence: ...". **UNRESOLVED**; I did not choose.
- `README.md` is empty.
- `audit/` (lowercase) and `03_Audit/` coexist.
- Manifests: the files created by this task are not in any earlier manifest; the earlier IRR inventories cover IRR files only.

## 8. Authoritative-source candidates
| Item | Candidate | Status |
|---|---|---|
| Master workbook | `01_Data/02_Working/SLR_Master_Workbook_PartA_Verified_v1.xlsx` | Recommended lineage tip; **not frozen** |
| Original export | `01_Data/01_Original/SLR_Master_Workbook_Original.xlsx` | Historical, immutable |
| Codebook | `General_codebook` sheet inside the workbook | `SLR_Codebook.xlsx` is empty |
| IRR | closure artifacts listed in `07_IRR/FINAL_IRR_ARCHIVE_INDEX.md` | Authoritative, finalized |
""")
# decision register
vc="\n".join(f"| {v} | {n} |" for v,n in tot.most_common())
w(F+"DECISION_REGISTER.md",f"""
# Decision Register — researcher decisions required ({T})
Nothing below was decided by me. Each item blocks the freeze or a later phase.

| # | Decision | Evidence | Blocks |
|---|---|---|---|
| D1 | **Freeze `PartA_Verified_v1` as `SLR_Master_Workbook_FINAL_v1.0.xlsx` despite open coding issues, or resolve them first?** CLAUDE.md section 8 says not to mark final while material issues remain. | No version conflict exists, but 66 non-codebook token occurrences remain in controlled columns (table below), plus the PENDING Part A items (S8 system fields N/A though Primary; S95 Capability_Evidence; C53/C14 Closed_Loop/Future_Cat; C11) in `PartA_Correction_Report.md`. | Freeze, final CSVs |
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
{vc}
(Full list with Paper_IDs: `WORKBOOK_VERSION_COMPARISON.xlsx`, sheet `Noncodebook_Values`. Free-text columns such as Platform, Arch_Specify, Role_Specify and Limitation_Theme are not counted.)
""")
print(tot, sum(tot.values()))
