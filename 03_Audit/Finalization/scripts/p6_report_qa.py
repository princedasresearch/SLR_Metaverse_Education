import openpyxl, os, re, hashlib, json, datetime, collections
R="d:/Metaverse/SLR_Metaverse_Project/"; F=R+"03_Audit/Finalization/"; T="2026-12-12"
def w(path,txt):
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,"w",encoding="utf-8").write(txt.strip()+"\n")
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
w(F+"WORKBOOK_VERSION_AUDIT_REPORT.md",f"""
# Workbook Version Audit Report — {T}
**Phase 2 of the finalization task. Inputs:** 7 workbook files (Original, Working, `_backup` copy, Working_v2, Working_v3, Harmonized_v1, PartA_Verified_v1). **Method:** openpyxl cell-level comparison keyed by Paper_ID and header (Coding, Literature _Matrix) or by coordinate (other sheets); formula text compared with row numbers normalised; SHA256 equality. **Nothing was modified.** Detail: `WORKBOOK_VERSION_COMPARISON.xlsx` (sheets Version_Summary, Sheet_Inventory, PaperID_Comparison, Diff_Summary, Cell_Diffs, Formula_Comparison, Data_Quality, Noncodebook_Values, Derived_Field_Check, Version_Decision).

## Findings
1. **Identical files.** Original, Working and `_backup/..._pre-cleanup` are byte-identical (same SHA256).
2. **Linear lineage, no branch.** Original → Working_v2 (cleanup; 775 Coding cell changes plus changes in six other sheets) → Working_v3 (only the Logic_Check formula, 175 cells) → Harmonized_v1 (Coding unchanged; approved harmonized values in a separate `Coding_Harmonized` sheet plus `Harmonization_Log`) → PartA_Verified_v1 (harmonized values and Part A corrections applied in `Coding`; `PartA_Correction_Log` added). PartA differs from Working_v3 in 11 Coding cells; every one is a logged Part A or harmonization change; PartA differs from Harmonized's `Coding_Harmonized` in 2 cells (researcher overrides).
3. **Paper_ID coverage.** All seven files: 175 unique Paper_IDs in Coding and in `Literature _Matrix`; no duplicates; none missing; none added. Study_Role in every version after cleanup: Primary 96, Secondary 57, Conceptual 22 (Original: same).
4. **Sheets.** All sheets visible; no hidden rows or columns recorded; PartA has 10 sheets (original 9 plus `PartA_Correction_Log`). `Unaccessed_papers` keeps its one data validation; no other validations exist.
5. **Formulas.** 681 formula cells in v2/v3/PartA (Original: 714 including the old blank-row extension). Working_v2→v3 changes only Logic_Check. Harmonized_v1 reports 1,362 because the Coding sheet is duplicated.
6. **Cached values absent.** No workbook stores computed formula results; I could not recalculate with Excel/LibreOffice here. By independent re-implementation: Capability_Profile and Include_in_RQ1_4 are internally consistent (96 Primary), and Logic_Check raises 0 flags in 175 rows. This is **not** an Excel recalculation.
7. **Codebook consistency (PartA).** 101 token occurrences in controlled-vocabulary columns are outside the `General_codebook` values (Limitation_Cat 17, Future_Cat 16, Domain 8, Theory_Grounding 8, Eval_Design 8, GenAI_Type 7, Capability_Evidence 7, Arch_Pattern 7, Deployment 7, Eval_Type 7, Instructional_Role 3, Closed_Loop 2, Comparison_Type 2, Agentic_Level 1, Edu_Level 1). `N/A` and `None` were left alone.
8. **Blank fields.** `Coder` and `Row_Confidence` are blank for all 175 papers (U5).

## Recommendation
**Authoritative source: `SLR_Master_Workbook_PartA_Verified_v1.xlsx`** (the lineage tip; no later Working version contains approved changes that are missing from it). It is a recommendation based on cell comparison, not on timestamps.

## Freeze decision
**BLOCKED — `SLR_Master_Workbook_FINAL_v1.0.xlsx` was not created.** Reason: not a version conflict, but material unresolved coding and methodological issues that `CLAUDE.md` section 8 says must not coexist with a "final" label (non-codebook values, pending Part A rulings, blank Coder/Row_Confidence, unreconciled PRISMA counts, empty codebook file). No `SLR_Coding_Data_FINAL.csv`, `Included_Paper_List_FINAL.csv`, `SLR_Codebook_FINAL.xlsx`, `Data_Dictionary_FINAL.md` or `FINAL_WORKBOOK_SHA256.txt` was created; a draft dictionary exists (`Data_Dictionary_DRAFT.md`). Decisions needed: `DECISION_REGISTER.md` (D1–D3, D8).
""")
# QA checks
checks=[]
def chk(name,status,detail): checks.append((name,status,detail))
P=R+"01_Data/02_Working/SLR_Master_Workbook_PartA_Verified_v1.xlsx"
wb=openpyxl.load_workbook(P,read_only=True)
cod=[r for r in wb["Coding"].iter_rows(min_row=2,values_only=True) if r[0]]
ids=[r[0] for r in cod]; roles=collections.Counter(r[6] for r in cod)
lm=[r[0] for r in wb["Literature _Matrix"].iter_rows(min_row=2,values_only=True) if r[0]]
ps=list(wb["Pre-Screening"].iter_rows(min_row=1,values_only=True)); ph=[str(x) for x in ps[0]]
di=[i for i,h in enumerate(ph) if h.strip()=="Decision"]
inc=sum(1 for r in ps[1:] if di and str(r[di[0]]).strip()=="Included")
chk("Paper counts (PartA)","PASS" if (len(ids),len(set(ids)))==(175,175) and roles==collections.Counter({"Primary":96,"Secondary":57,"Conceptual":22}) else "BLOCKED",f"Coding {len(ids)} rows/{len(set(ids))} unique; roles {dict(roles)}; Literature _Matrix {len(lm)} IDs; Pre-Screening Included {inc}")
chk("Coding vs Literature Matrix ID sets","PASS" if set(ids)==set(lm) else "BLOCKED","identical" if set(ids)==set(lm) else "differ")
o=R+"01_Data/01_Original/SLR_Master_Workbook_Original.xlsx"; wk=R+"01_Data/02_Working/SLR_Master_Workbook_Working.xlsx"; bk=R+"01_Data/02_Working/_backup/SLR_Master_Workbook_Working_BACKUP_pre-cleanup.xlsx"
chk("Original workbook unchanged","PASS WITH LIMITATIONS",f"No write operation touched it in this task; SHA256 identical to Working and the backup ({sha(o)[:12]}...); modified {datetime.datetime.fromtimestamp(os.path.getmtime(o)).isoformat(timespec='minutes')}; no pre-task hash had been recorded")
chk("Final workbook equals selected source","NOT APPLICABLE","final workbook not created (freeze blocked)")
chk("CSV export consistent with workbook","NOT APPLICABLE","no CSV created")
chk("Codebook final","BLOCKED","SLR_Codebook.xlsx is an empty placeholder; General_codebook sheet is the only codebook")
chk("PRISMA final","BLOCKED","open reconciliation items; see PRISMA_STATUS_FOR_FINALIZATION.md")
chk("Derived fields / formulas","PASS WITH LIMITATIONS","re-implemented in Python, not Excel-computed")
irr=open(R+"07_IRR/FINAL_IRR_ARCHIVE_INDEX.md",encoding="utf-8").read()
chk("IRR hashes/verification","PASS WITH LIMITATIONS" if "mismatches: none" in irr and "MISMATCH" not in irr.replace("mismatches","") else "BLOCKED","Final_Closure inventory 33/33 match, inputs MD5 match, ZIP checksum matches, stored verification 51 rows/0 mismatches (not rerun); 3 intentional differences vs the original 24-file inventory")
chk("No IRR statistic recalculated; no Round 2/consensus execution","PASS","no IRR script was run in this task; no sampling or coding performed (verified by the scripts executed: p1-p6 only read workbooks)")
chk("Round 2 files preserved","BLOCKED","deleted earlier on researcher instruction; documented")
chk("Empty deliverable placeholders","BLOCKED","manuscript (10 files), references.bib, README.md, Analysis_Report.md, Evidence_Matrix.xlsx, SLR_Codebook.xlsx, 4 validation documents and Data_Audit.md are zero bytes")
# relative-path check of reviewer README
rd=open(R+"README_REVIEWER_FINAL.md",encoding="utf-8").read(); miss=[]
for m in set(re.findall(r"`([^`\s]+/[^`\s]*)`",rd)):
    if not os.path.exists(R+m.rstrip("/")): miss.append(m)
chk("README_REVIEWER_FINAL.md relative paths","PASS" if not miss else "PASS WITH LIMITATIONS","all exist" if not miss else "missing (to be created later or not yet existing): "+", ".join(miss))
chk("Secrets / credentials scan","PASS","pattern search (API keys, private keys, tokens, key assignments) found no matches in text, scripts, json or csv")
chk("E-mail / name scan","PASS","no e-mail or name string in text files or in the XML of any .xlsx/.docx")
chk("Unapproved coding changes in this task","PASS","no workbook was saved; only new files were written")
chk("Git readiness","BLOCKED","not a Git repository; no push attempted")
chk("Manuscript claims vs data","NOT VERIFIED","no manuscript text exists")
chk("Unresolved issues documented","PASS","DECISION_REGISTER.md D1-D10; Unresolved_Issues.md; PRISMA checklist")
rows="\n".join(f"| {a} | **{b}** | {c} |" for a,b,c in checks)
crit=[c for c in checks if c[1]=="BLOCKED"]
w(R+"06_Validation/FINAL_PROJECT_QA_REPORT.md",f"""
# Final Project QA Report — {T}
Read-only QA run by `03_Audit/Finalization/scripts/p6_report_qa.py` after the other finalization steps. **Overall: NOT PASS — {len(crit)} critical items are BLOCKED; the project is not ready for freeze or release.**

| Check | Status | Detail |
|---|---|---|
{rows}

Status scale: PASS, PASS WITH LIMITATIONS, BLOCKED, NOT APPLICABLE, NOT VERIFIED. Hashes recorded after this report was written are in `08_Research_Archive/SHA256_inventory_Final.txt` (generated last, so it also covers this report).
""")
json.dump(checks,open(F+"scripts/_qa.json","w"))
print(len(checks),len(crit)); [print(c[0],c[1]) for c in checks]
