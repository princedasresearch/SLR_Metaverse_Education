import os, hashlib, datetime, subprocess, sys, csv
R="d:/Metaverse/SLR_Metaverse_Project/"; F=R+"03_Audit/Finalization/"; T="2026-12-12"
def w(path,txt):
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,"w",encoding="utf-8").write(txt.strip()+"\n")
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
w(F+"RESEARCHER_FINALIZATION_HANDOVER.md",f"""
# Researcher Finalization Handover — {T}
## Verdicts (independent)
- **READY FOR RQ ANALYSIS: NO** — dataset not frozen; non-codebook values, blank Coder/Row_Confidence, pending RQ approvals.
- **READY FOR MANUSCRIPT WRITING: NO** — every manuscript file is empty; analysis and evidence verification not done.
- **READY FOR REVIEWER RELEASE: NO** — not a Git repository; empty placeholders; PRISMA gaps; Round 2 files deleted.
- **Overall: BLOCKED — RESEARCHER DECISIONS REQUIRED** (`DECISION_REGISTER.md`).

## 1. Workbook selected and why
`01_Data/02_Working/SLR_Master_Workbook_PartA_Verified_v1.xlsx`. By cell-level comparison it is the lineage tip: Working_v3 and Harmonized_v1 are strict ancestors and no later version holds approved changes absent from it. Original = Working = backup byte-for-byte. Selection is a recommendation based on content, not timestamps.
## 2. Frozen? NO
`01_Data/03_Final/` is still empty. Freeze blocked by D1/D2/D3/D8 (not by a version conflict).
## 3. Corpus counts (verified from the coding sheet)
175 unique Paper_IDs; Primary 96, Secondary 57, Conceptual 22; Literature _Matrix IDs match; 323 collected is a researcher-stated figure not traceable to records.
## 4. Codebook
`SLR_Codebook.xlsx` is an empty placeholder; `General_codebook` sheet (33 variables) is the working authority. `SLR_Codebook_FINAL.xlsx` and `Data_Dictionary_FINAL.md` not created; `Data_Dictionary_DRAFT.md` created (columns without definitions flagged).
## 5. PRISMA
Blocked; verified lines and open conflicts in `PRISMA_STATUS_FOR_FINALIZATION.md`. No final PRISMA file or diagram.
## 6. IRR
Finalized and preserved; hashes and inputs verified; nothing recalculated (`07_IRR/FINAL_IRR_ARCHIVE_INDEX.md`). Round 2 cancelled; consensus not undertaken. Deletion of Round 2 files by instruction is disclosed.
## 7. Analysis readiness
Folder prepared (`logs/` added), `Analysis_Manifest.md`, `ANALYSIS_EXECUTION_PLAN.md`. No analysis executed.
## 8. Manuscript readiness
Audit written; no text to audit.
## 9. Git release readiness
Not ready; checklist and `.gitignore.proposed` created; nothing initialised or pushed.
## 10. Unresolved issues
D1–D10 in `DECISION_REGISTER.md`; U2–U9 in `03_Audit/Unresolved_Issues.md`; PRISMA items; IRR limitations (75 vs 79/78, Coder 2 exposure, invalid labels, no consensus, Rule 9 deviation).
## 11. Files created
`03_Audit/Finalization/`: PROJECT_FILE_INVENTORY.csv, PROJECT_ORIENTATION_FINAL.md, WORKBOOK_VERSION_COMPARISON.xlsx, WORKBOOK_VERSION_AUDIT_REPORT.md, DECISION_REGISTER.md, Data_Dictionary_DRAFT.md, PRISMA_STATUS_FOR_FINALIZATION.md, GITHUB_RELEASE_CHECKLIST.md, RESEARCHER_FINALIZATION_HANDOVER.md, scripts/ (p1–p7 and intermediate json). `04_Analysis/`: logs/.gitkeep, Analysis_Manifest.md, ANALYSIS_EXECUTION_PLAN.md. `05_Manuscript/MANUSCRIPT_READINESS_AUDIT.md`. `06_Validation/FINAL_PROJECT_QA_REPORT.md`. `07_IRR/FINAL_IRR_ARCHIVE_INDEX.md`. `08_Research_Archive/`: SHA256_inventory_Final.txt, FINAL_PROJECT_VERSION_MANIFEST.md, SHA256_VERIFICATION_RESULT.txt. Root: README_REVIEWER_FINAL.md, .gitignore.proposed.
## 12. Files modified
None of the pre-existing project files was modified, moved or deleted by this task.
## 13. SHA256 verification
See `08_Research_Archive/SHA256_VERIFICATION_RESULT.txt` (recomputed after the manifest was written) and the IRR verification table in `FINAL_IRR_ARCHIVE_INDEX.md`.
## 14. Recommended next phase
Answer D1–D9 (a single sitting; D1/D2 first), then freeze the workbook, then Phase 8 RQ analyses. PRISMA answers (D4) can run in parallel.
""")
subprocess.run([sys.executable,F+"scripts/p1_inventory.py"],check=True,capture_output=True)
auth=[("01_Data/01_Original/SLR_Master_Workbook_Original.xlsx","original","Historical (immutable)","-","Original export"),
("01_Data/02_Working/SLR_Master_Workbook_PartA_Verified_v1.xlsx","PartA_Verified_v1","Authoritative candidate — NOT FROZEN","Working_v3 + harmonization + Part A","Lineage tip"),
("01_Data/02_Working/SLR_Master_Workbook_Harmonized_v1.xlsx","Harmonized_v1","Historical","Working_v3","Ancestor"),
("01_Data/02_Working/SLR_Master_Workbook_Working_v3.xlsx","Working_v3","Historical","Working_v2","Ancestor"),
("01_Data/02_Working/SLR_Master_Workbook_Working_v2.xlsx","Working_v2","Historical","Original","Ancestor"),
("01_Data/Codebook/SLR_Codebook.xlsx","-","UNRESOLVED (empty placeholder)","-","Codebook is the General_codebook sheet"),
("03_Audit/Correction_Log.xlsx","-","Authoritative (audit)","-",""),("03_Audit/Harmonization_Log.xlsx","-","Authoritative (audit)","-",""),("03_Audit/Value_Harmonization_Map.xlsx","-","Authoritative (audit)","-",""),
("03_Audit/Analysis19_Specification_v1.1.md","v1.1","Authoritative (analysis spec)","v1","Awaits RQ approvals"),("03_Audit/PRISMA_Reconciliation_Report.md","-","Authoritative (open items)","-","PRISMA unresolved"),
("03_Audit/Finalization/WORKBOOK_VERSION_COMPARISON.xlsx","-","Authoritative (this audit)","-",""),("03_Audit/Finalization/DECISION_REGISTER.md","-","Authoritative (this audit)","-",""),
("03_Audit/Finalization/Data_Dictionary_DRAFT.md","draft","Draft","PartA_Verified_v1",""),("04_Analysis/ANALYSIS_EXECUTION_PLAN.md","-","Plan (no results)","-",""),
("05_Manuscript/MANUSCRIPT_READINESS_AUDIT.md","-","Audit","-","Manuscript files empty"),("06_Validation/FINAL_PROJECT_QA_REPORT.md","-","Authoritative (QA)","-","Overall not pass"),
("07_IRR/FINAL_IRR_ARCHIVE_INDEX.md","-","Authoritative (IRR index)","-",""),("07_IRR/IRR_Project_Package.zip","original","Authoritative (IRR baseline archive, unmodified)","-",""),
("07_IRR/IRR_Project/Results/IRR_Results_Preconsensus.xlsx","baseline","Authoritative (IRR final)","-",""),("07_IRR/IRR_Project/Results/IRR_Verification.json","-","Authoritative (IRR)","-","51 rows, 0 mismatches"),
("07_IRR/IRR_Project/Reports/IRR_Report_Preconsensus.docx","baseline","Authoritative (IRR)","-",""),("07_IRR/IRR_Project/Reports/IRR_Final_Closure_Report.docx","final","Authoritative (IRR closure)","-",""),
("07_IRR/IRR_Project/Decision_Logs/IRR_Final_Closure_Decision_Log.xlsx","final","Authoritative (IRR closure)","-",""),("07_IRR/IRR_Project/Manifests/IRR_Manifest.txt","closure-updated","Authoritative (IRR)","earlier manifest archived",""),
("07_IRR/IRR_Project/Manifests/SHA256_inventory_Final_Closure.txt","-","Authoritative (IRR)","-",""),("07_IRR/IRR_Project/Analysis/IRR_Analysis.py","-","Authoritative (IRR)","-",""),
("07_IRR/IRR_Project/Analysis/IRR_Verify.py","-","Authoritative (IRR)","-",""),("07_IRR/IRR_Project/Analysis/IRR_Package_Builder.py","-","Authoritative (IRR)","-",""),
("03_Audit/Finalization/PROJECT_FILE_INVENTORY.csv","-","Authoritative (this audit)","-","covers all files except itself"),("README_REVIEWER_FINAL.md","-","Draft for release","-","")]
os.makedirs(R+"08_Research_Archive",exist_ok=True); lines=[]; rows=[]
for p,ver,st,src,note in auth:
    assert os.path.exists(R+p),p
    h=sha(R+p); lines.append(h+"  "+p); rows.append(f"| `{p}` | {ver} | {st} | `{h}` | {src} | {T} | {note} |")
open(R+"08_Research_Archive/SHA256_inventory_Final.txt","w").write("\n".join(lines)+"\n")
w(R+"08_Research_Archive/FINAL_PROJECT_VERSION_MANIFEST.md",f"""
# Final Project Version Manifest — {T}
**Project state: NOT FROZEN.** Hashes below were computed from the files at the time of writing. The master workbook is listed as an *authoritative candidate*, not a final dataset. The complete per-file list (every file in the repository) is `03_Audit/Finalization/PROJECT_FILE_INVENTORY.csv`. Historical archives (earlier workbook versions, IRR `Archive/` folders, `_backup`) are retained in place.

| Relative path | Version | Status | SHA256 | Source version | Date finalized | Notes |
|---|---|---|---|---|---|---|
{chr(10).join(rows)}

Not listed because they do not exist: final master workbook, final codebook, final data dictionary, PRISMA final, analysis outputs, manuscript source.
""")
bad=[l for l in lines if sha(R+l.split("  ",1)[1])!=l.split("  ",1)[0]]
w(R+"08_Research_Archive/SHA256_VERIFICATION_RESULT.txt",f"Recomputed {len(lines)} SHA256 values from SHA256_inventory_Final.txt on {T}: {len(lines)-len(bad)} match, {len(bad)} mismatch.")
inv=list(csv.DictReader(open(F+"PROJECT_FILE_INVENTORY.csv",encoding="utf-8")))
print("inventory rows",len(inv),"manifest",len(lines),"mismatch",len(bad))
