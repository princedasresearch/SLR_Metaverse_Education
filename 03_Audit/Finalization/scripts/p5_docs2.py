import openpyxl, json, os, re, collections, hashlib, datetime, csv
R="d:/Metaverse/SLR_Metaverse_Project/"; F=R+"03_Audit/Finalization/"; T="2026-12-12"
def w(path,txt):
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,"w",encoding="utf-8").write(txt.strip()+"\n")
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
wb=openpyxl.load_workbook(R+"01_Data/02_Working/SLR_Master_Workbook_PartA_Verified_v1.xlsx"); ws=wb["Coding"]; hdr=[c.value for c in ws[1] if c.value]
cb=wb["General_codebook"]; cbr=[r for r in cb.iter_rows(min_row=2,values_only=True) if r[0] and r[1]]
by=collections.defaultdict(list)
for r in cbr: by[r[1]].append(r)
rq=collections.defaultdict(set)
for r in wb["Research_Questions"].iter_rows(min_row=2,values_only=True):
    cells=[str(c) for c in r if c]; 
    if not cells: continue
    ident=cells[0].strip()
    if not ident.startswith("RQ"): continue
    for h in hdr:
        if re.search(r"(?<![A-Za-z_])"+re.escape(h)+r"(?![A-Za-z_])"," ".join(cells[1:])): rq[h].add(ident.split(".")[0])
nc=json.load(open(F+"scripts/_noncb.json")); ncn={v:sum(c.values()) for v,c,p in nc if v not in("<x>",)}
derived={"Capability_Profile":"Derived (formula, col AX)","Include_in_RQ1_4":"Derived (formula, col AY)","Quality_Score":"Derived (formula, col AZ): sum of Q1-Q5 when all five numeric","Logic_Check":"Derived (formula, col BC): data-quality flags"}
lines=["# Data Dictionary — DRAFT (not final) — "+T,"Source: `General_codebook` sheet and the `Coding` sheet of `SLR_Master_Workbook_PartA_Verified_v1.xlsx` (lineage tip, **not frozen**). Definitions are copied from the codebook, not written by me. Columns without a codebook entry are marked **NO CODEBOOK DEFINITION (UNRESOLVED)**; I did not invent definitions.","","Missing-value semantics (CLAUDE.md section 7): `None` = assessed, absent; `N/A` = not applicable; `Not-reported` = paper silent; `Unclear` = insufficient information; blank = not yet coded. N/A is not an allowed codebook value for the Primary-only variables; the workbook uses it for Secondary/Conceptual papers.","","| Column | Definition (codebook) | Allowed values | Type | Coding rule / evidence | Derived? | RQ | Limitations (non-codebook occurrences) |","|---|---|---|---|---|---|---|---|"]
for h in hdr:
    if h in by:
        rs=by[h]; vals="; ".join(str(r[2]) for r in rs); multi="multi-label (';')" if str(rs[0][9]).strip()=="Yes" else "single value"
        d=" / ".join(f"{r[2]}: {str(r[3])[:90]}" for r in rs[:4])+(" ..." if len(rs)>4 else "")
        rule="Applies to: "+str(rs[0][10])+". Evidence: "+str(rs[0][6])[:80]
        typ="categorical, "+multi
    else:
        d="**NO CODEBOOK DEFINITION (UNRESOLVED)**"; vals="-"; rule="-"
        typ="identifier/metadata" if h in("Paper_ID","Paper_Title","DOI","Publication_Year","Venue_Name") else ("free-text evidence" if h.endswith("_Evid") or h.endswith("_Evidence") else ("derived" if h in derived else "unspecified"))
    lines.append(f"| {h} | {d} | {vals} | {typ} | {rule} | {derived.get(h,'No')} | {', '.join(sorted(rq[h])) or 'see Analysis_Map'} | {ncn.get(h,0) or ''} |")
lines+=["","## Unresolved definition items","- Columns without codebook definitions are listed above; the researcher must either supply definitions or accept them as metadata.","- Non-codebook values in controlled columns: see `DECISION_REGISTER.md` D2.","- `Coder` and `Row_Confidence` are blank for all 175 papers (D3)."]
w(F+"Data_Dictionary_DRAFT.md","\n".join(lines))
# PRISMA status
w(F+"PRISMA_STATUS_FOR_FINALIZATION.md",f"""
# PRISMA Status for Finalization — {T}
**Result: BLOCKED. `PRISMA_FINAL.md` and a flow diagram were NOT created**, because the project's own reconciliation (`03_Audit/PRISMA_Reconciliation_Report.md`, `PRISMA_Source_Recovery_Checklist.md`) records genuine inconsistencies that need researcher input. I did not reopen PRISMA, change a count, or re-derive records. This task re-confirmed only the verifiable included-study counts.

## Verified now (re-checked in this task)
| Item | Count | Check |
|---|---|---|
| Studies included | 175 | Coding sheet: 175 unique Paper_IDs, no duplicates |
| Study_Role | Primary 96, Secondary 57, Conceptual 22 | Counted from `Coding.Study_Role` in PartA_Verified_v1 |

## Stated but not traceable to records
| Item | Count | Status |
|---|---|---|
| Records collected | 323 | Researcher statement and `Statistics`; no record list; meaning ("identified" vs "downloaded") unconfirmed |
| Duplicates removed | 68 | Stated only; no list |
| Records screened | 255 (323 − 68) | Pre-Screening has 254 populated rows plus one empty row at IE 39 |
| Excluded at screening | 80 expected | Pre-Screening shows 79 (56 on criteria flags + 23 labelled "DUPLICATE OF n") |

## Not recorded anywhere
Per-database record counts; reports sought; reports assessed at full text; full-text exclusions with reasons; the screening stage of each exclusion; placement of the 13 "Cant Download" reports. These must be reported as **not recorded** in the manuscript, not estimated.

## Open conflicts (from the earlier report)
The 23 duplicate-labelled rows sit inside the 255 although 68 duplicates were removed before screening; `Statistics` "Unique Papers" is 175 where 255 is arithmetically expected; 95 ID-only rows (IE 256–350); a title error at IE 3/IE 4.

**Next step:** the researcher answers the seven questions in section 5 of `PRISMA_Reconciliation_Report.md`. Until then the manuscript PRISMA section can state only the verified and "stated" lines above with their status.
""")
# IRR index with real verification
P=R+"07_IRR/IRR_Project/"; res=[]
inv=[l.rstrip("\n").split("  ",1) for l in open(P+"Manifests/SHA256_inventory_Final_Closure.txt") if "  " in l]
bad=[f for h,f in inv if not os.path.exists(P+f) or sha(P+f)!=h]; res.append(("Final_Closure inventory",f"{len(inv)} files listed; {len(inv)-len(bad)} match; mismatches: {bad or 'none'}"))
md5={"07_IRR/Input/IRR_Plan_36.xlsx":"89931a4ccd53b37cc8e638f8cb96b451","07_IRR/Input/IRR_Coder1_Sheet_36.xlsx":"51cb9022f17b2ccb50d0812228e8e798","07_IRR/Input/IRR_Coder2_Blind_Sheet_36.xlsx":"90274c08a4143658440767ee5d3e0fea","07_IRR/IRR_Project/Normalized_Working/IRR_Coder2_Blind_Sheet_36_Normalized.xlsx":"808d718dc1510cfd63ef6008709f1486"}
for k,v in md5.items(): res.append((k,"MD5 matches recorded value" if hashlib.md5(open(R+k,"rb").read()).hexdigest()==v else "MD5 MISMATCH"))
for k in ["07_IRR/IRR_Project/Original_Inputs/IRR_Plan_36.xlsx","07_IRR/IRR_Project/Original_Inputs/IRR_Coder1_Sheet_36.xlsx","07_IRR/IRR_Project/Original_Inputs/IRR_Coder2_Blind_Sheet_36.xlsx"]:
    res.append((k,"MD5 matches"  if hashlib.md5(open(R+k,"rb").read()).hexdigest() in md5.values() else "MD5 MISMATCH"))
z=sha(R+"07_IRR/IRR_Project_Package.zip"); res.append(("IRR_Project_Package.zip","SHA256 "+z[:12]+"... "+("matches" if z==open(R+"07_IRR/IRR_Project_Package.zip.sha256.txt").read().split()[0] else "MISMATCH")+" its checksum file"))
V=json.load(open(P+"Results/IRR_Verification.json")); res.append(("IRR_Verification.json",f"rows_checked {V['rows_checked']}, mismatches {V['mismatches']} (read from the stored file; verification was not rerun)"))
old=[l.rstrip("\n").split("  ",1) for l in open(P+"Manifests/SHA256_inventory.txt") if "  " in l]
chg=[f.strip() for h,f in old if not os.path.exists(P+f.strip()) or sha(P+f.strip())!=h]
res.append(("Original SHA256_inventory.txt (24 files)",f"{len(old)-len(chg)} match; differ/missing: {chg}"))
rt="\n".join(f"| `{a}` | {b} |" for a,b in res)
w(R+"07_IRR/FINAL_IRR_ARCHIVE_INDEX.md",f"""
# Final IRR Archive Index — {T}
**Pre-consensus IRR: FINALIZED AND PRESERVED. Round 2: CANCELLED BY RESEARCHER — NOT EXECUTED. Consensus coding: NOT UNDERTAKEN (CONSENSUS NOT UNDERTAKEN — outside the approved IRR scope).**
**No new IRR statistics were calculated during this finalization.** No coder files were merged and no consensus dataset exists.

## Authoritative files (`07_IRR/IRR_Project/` unless stated)
| Role | Path |
|---|---|
| Final statistics | `Results/IRR_Results_Preconsensus.xlsx`, `Results/IRR_Results_Addendum.xlsx`, `Results/results.json` |
| Independent verification | `Results/IRR_Verification.json` (51 rows, 0 mismatches) |
| Baseline report | `Reports/IRR_Report_Preconsensus.docx` |
| Closure | `Reports/IRR_Final_Closure_Report.docx`, `Decision_Logs/IRR_Final_Closure_Decision_Log.xlsx` |
| Scripts | `Analysis/IRR_Analysis.py`, `IRR_Verify.py`, `IRR_Package_Builder.py` (plus closure scripts `IRR_Closure.py`, `IRR_Final_Close.py`) |
| Manifests | `Manifests/IRR_Manifest.txt`, `Manifests/SHA256_inventory.txt` (original), `Manifests/SHA256_inventory_Final_Closure.txt` |
| Inputs | `Original_Inputs/` (3 files); normalized Coder 2 copy and log in `Normalized_Working/` |
| Disagreements | `Disagreement_Resolution/IRR_Disagreement_Resolution.xlsx` (consensus columns blank); `IRR_Consensus_Workbook.xlsx` is an inactive, empty-of-outcomes prepared file marked NOT STARTED |
| Original archive | `07_IRR/IRR_Project_Package.zip` (+ `.sha256.txt`), unmodified |

Legacy duplicates in `07_IRR/Input/` and `07_IRR/Output/` are preserved.

## Verification run in this task (read-only; nothing recalculated)
| Object | Result |
|---|---|
{rt}

The files that differ from the original 24-file inventory were changed in earlier, documented steps (decision log updated, manifest updated at closure, Rule 9 plan deleted by instruction); earlier versions of the logs and manifest are in `Decision_Logs/Archive/` and `Manifests/Archive/`.

## Preserved results (from the stored baseline; not recomputed)
35 primary Kappa estimates: 33 at or above 0.61, two below (Eval_Type Usability-perception 0.6087 and Qualitative 0.6087, both disclosed as below target). Nine estimates have a CI lower bound below 0.61. Bootstrap 2,000 replicates per applicable row; undefined replicates 251/78,000 (0.32%), highest share in one row 5.1%. S49 Demonstrated sensitivity calculated and documented; S49's original value unchanged.

## Researcher-approved deviation and limitations
- Plan Rule 9 remediation was not implemented (researcher decision). Full compliance is not claimed.
- Sampling frame: Plan says 75; reproducible workbook alternatives are 79/78. Unresolved.
- Coder 2 exposure to the earlier 18-paper sample: researcher stated none; not verified at paper level. Complete blinding is not claimed.
- Invalid and non-codebook labels were preserved, not corrected. Small samples, wide intervals.

## Preservation gap (disclosed)
Round 2 working files and the Rule 9 plan were deleted on the researcher's instruction after cancellation. The brief for this finalization asks that they be preserved; they cannot be. Evidence of the cancelled work remains in the decision logs and closure report.
""")
# analysis prep
for d in ("logs",): os.makedirs(R+"04_Analysis/"+d,exist_ok=True)
open(R+"04_Analysis/logs/.gitkeep","w").close()
w(R+"04_Analysis/Analysis_Manifest.md",f"""
# Analysis Manifest — {T}
Status: **PREPARED, NOT EXECUTED.** No RQ analysis, table, figure or statistic has been produced. `Analysis_Report.md` is an empty placeholder and was left untouched.

| Folder | Purpose | Contents now |
|---|---|---|
| `scripts/` | reproducible Python for each Analysis_Map item | empty |
| `outputs/` | raw script outputs | empty |
| `tables/` | publication tables | empty |
| `figures/` | publication figures | empty |
| `logs/` | run logs (script, input SHA256, date, denominators) | empty (`.gitkeep`) |

Data source rule: scripts must read only the frozen final workbook. That workbook does not exist yet (freeze blocked; see `03_Audit/Finalization/DECISION_REGISTER.md`).
""")
w(R+"04_Analysis/ANALYSIS_EXECUTION_PLAN.md",f"""
# Analysis Execution Plan — {T} (plan only; nothing executed)
**Inputs reviewed:** `Analysis_Map` and `Research_Questions` sheets (PartA_Verified_v1), `03_Audit/Analysis19_Specification_v1.1.md`, `RQ_Analysis_Alignment_Report.md`, `RQ5_Gap_Synthesis_Proposal_v1.1.md`. `06_Validation/Evidence_Matrix.xlsx` and `SLR_Codebook.xlsx` are empty. **Precondition:** the dataset freeze (decision D1/D2) and approval of RQ wording (D6).

## RQ mapping (Analysis_Map item numbers)
| RQ | Analysis | Items | Denominator |
|---|---|---|---|
| RQ1 | Capability verification matrix: GenAI_Type, Multimodal, Agentic_Level, Agentic_Features, Capability_Evidence, Capability_Profile | #3, #9 | Primary with system coded (GenAI_Type not N/A: 79; frame wording must match the IRR limitation note) |
| RQ2 | Architecture taxonomy (Arch_Pattern with collapsed groups), Closed_Loop, Platform, Deployment | #4, #5 | Primary system papers |
| RQ3 | Instructional_Role, Domain, Edu_Level, Theory_Grounding; capability x function cross-tabs | #2, #6, #7 | Primary; N/A reported separately |
| RQ4 | Eval_Type, Eval_Design, Sample_Size, Comparison_Type; Evidence_Grade; claim vs evidence; quality items | #8, #9, #10, #14 | Primary |
| RQ5 | Limitation and future themes, clustering, gap synthesis (Option A thresholds, Analysis19 v1.1) | #11, #12, #13, #19 | All 175, by Study_Role |
| Descriptive | Bibliometric profile, optional temporal view | #1, #17 | 175 |
| Cross | CAPE synthesis, sensitivity | #15, #16 | per spec |

## Rules for every script
- Read the frozen workbook only; log its SHA256; report numerator, denominator, percentage; multi-label columns split on ';'; distinguish `N/A`, `None`, `Not-reported`, `Unclear`, blank; no causal language; Paper_ID traceability in every output; fixed seeds where randomness is used.
- Study_Role is the only analytic category.
- Do not recompute IRR; cite the closed baseline.

## Known analytic limits to carry into the plan
- Eval_Type Usability-perception and Qualitative reliability are below target (0.6087): RQ4.1/4.2 counts for these labels need the caveat.
- Non-codebook values (101 occurrences) must be ruled on before counting categories (D2).
- Sensitivity analysis #15 needs `Coder`/`Row_Confidence` (blank) or must be dropped (D3).
- Capability_Evidence is nearly constant (mostly User-tested); `Demonstrated` x6 is not a codebook value.
- Quality/risk-of-bias: Q1-Q5 and Quality_Score only; no separate tool recorded. Missing data: reported, never imputed.
- Temporal evolution: only if cells are not sparse (Analysis_Map #17).
- PDF verification of findings (Phase 9) precedes any manuscript claim.
""")
# manuscript audit
ms=[(r,os.path.getsize(R+r)) for r in ["05_Manuscript/main.md","05_Manuscript/references.bib"]+[f"05_Manuscript/sections/{n}" for n in sorted(os.listdir(R+"05_Manuscript/sections"))]]
tex=[f for f in os.listdir(R+"IEEE_access_Template/ACCESS_latex_template_20260513-1-1/ACCESS_latex_template_20260513") ][:12]
w(R+"05_Manuscript/MANUSCRIPT_READINESS_AUDIT.md",f"""
# Manuscript Readiness Audit — {T}
**Verdict: no manuscript text exists. READY FOR MANUSCRIPT WRITING: NO (blocked by analysis and dataset freeze).**

## Files inspected
| File | Bytes |
|---|---|
{chr(10).join(f'| `{a}` | {b} |' for a,b in ms)}
All 10 manuscript files, the Evidence_Matrix and the four 06_Validation documents are zero bytes. IEEE template folder contents: {', '.join(tex)} (plus `cdxrhtbjgszv.pdf`).

## Findings
- **Ready sections:** none.
- **Sections requiring analysis results:** Results, Discussion, Research Agenda, Conclusion; Abstract.
- **Unsupported claims / preliminary findings presented as final:** none, because no text exists. The check for incorrect claims of Round 2 or consensus is therefore vacuous; **NOT VERIFIED** against actual text.
- **Missing citations:** `references.bib` is empty; no included-study reference exists; the 175 papers' metadata sits in the `Literature _Matrix` sheet and must be the source (CLAUDE.md section 12).
- **Methodological inconsistencies to avoid when writing:** the 75 vs 79/78 frame; PRISMA counts that do not reconcile (323/68/255/175/80 vs 79 excluded + 1 empty row); Rule 9 deviation; Coder 2 exposure; no consensus dataset; title mismatch between this brief and CLAUDE.md.
- **IRR wording requirements:** report pre-consensus kappas as final; disclose two below-target Eval_Type estimates; state Round 2 cancelled and no consensus performed.
- **Writing blockers:** dataset freeze (D1/D2), PRISMA items (D4), title (D5), RQ approvals (D6), RQ analyses and evidence verification (Phases 8–9), IEEE Access article type and template version confirmation.
""")
# reviewer README + release checklist + gitignore proposal
w(R+"README_REVIEWER_FINAL.md",f"""
# SLR-Metaverse — Reviewer README ({T}) — repository state: NOT YET RELEASE-READY
This file describes what the repository contains today. The existing root `README.md` is an empty file and was not modified.

1. **Scope.** Systematic review of generative, multimodal and agentic AI in metaverse and immersive learning environments (working title in `CLAUDE.md`; final title unresolved, see `03_Audit/Finalization/DECISION_REGISTER.md` D5). Synthesis framework: CAPE (Capabilities, Architecture, Pedagogy, Evidence).
2. **Research questions.** RQ1–RQ5 are in the `Research_Questions` sheet of the master workbook (wording awaiting final approval).
3. **Corpus.** 323 records collected (stated), 175 included: Primary 96, Secondary 57, Conceptual 22 (verified from the coding sheet). PRISMA counts between these figures do not fully reconcile; see `03_Audit/Finalization/PRISMA_STATUS_FOR_FINALIZATION.md`.
4. **Dataset.** Authoritative candidate: `01_Data/02_Working/SLR_Master_Workbook_PartA_Verified_v1.xlsx` (not yet frozen; `01_Data/03_Final/` is empty). Original export: `01_Data/01_Original/`. Version audit: `03_Audit/Finalization/WORKBOOK_VERSION_COMPARISON.xlsx`.
5. **Codebook and coding.** Codebook = `General_codebook` sheet in the workbook. Changes are logged in `03_Audit/Correction_Log.xlsx`, `Harmonization_Log.xlsx`, `Value_Harmonization_Map.xlsx`. 101 values in controlled columns lie outside the codebook and are disclosed, not corrected.
6. **IRR.** 36-paper two-coder sample (19 Primary, 12 Secondary, 5 Conceptual); pre-consensus kappa results are final: 33 of 35 primary estimates at or above 0.61; Eval_Type Usability-perception and Qualitative are 0.6087. Archive index: `07_IRR/FINAL_IRR_ARCHIVE_INDEX.md`.
7. **Round 2 and consensus.** Rule 9 remediation (Round 2) was cancelled by the researcher and never executed; consensus coding was not undertaken. Plan Rule 9 is therefore a disclosed deviation.
8. **Analysis and reproducibility.** `04_Analysis/` is prepared but empty; no RQ result exists. IRR scripts are in `07_IRR/IRR_Project/Analysis/` with stored hashes.
9. **Limitations.** Sampling frame 75 vs 79/78; Coder 2 exposure not verified at paper level; non-codebook labels; small samples; no consensus; PRISMA gaps; empty manuscript, codebook file and evidence matrix.
10. **Provenance.** Every file is listed with SHA256 in `03_Audit/Finalization/PROJECT_FILE_INVENTORY.csv`; final manifest in `08_Research_Archive/`. Full-text PDFs are **not** in the repository.
""")
w(F+"GITHUB_RELEASE_CHECKLIST.md",f"""
# GitHub Release Checklist — {T}
Nothing was pushed or published. The directory is **not a Git repository** (`git rev-parse` fails). **Release readiness: NOT READY.**

| Check | Status |
|---|---|
| Git repository initialised | NOT DONE (needs researcher approval and a location) |
| `.gitignore` | none existed; proposal in `.gitignore.proposed` at the repository root (not applied) |
| Full-text PDFs in repo | none found (PDFs live in `C:\\Users\\HP\\Downloads\\...`); `cdxrhtbjgszv.pdf` in the template folder is not a corpus paper — **confirm its provenance and licence** |
| Largest files | master workbooks about 1.1–1.4 MB each; total repository about 13 MB (before this task's additions) |
| Secrets scan | see `QA` report; pattern search for API keys, private keys and credentials; matches reviewed there |
| Personal information | IRR files and logs contain coder labels, not names; researcher e-mail not found in repository text (checked in QA) |
| Duplicate archives / files | 9 duplicate content groups recorded in the inventory; none deleted |
| Empty placeholders | 16 zero-byte files would be published as empty; decide whether to hide or populate them |
| Reviewer README | `README_REVIEWER_FINAL.md` created; root `README.md` still empty |
| Licence file | not present; needs researcher decision |
| Data licensing | workbook holds quotations from copyrighted papers (short evidence quotes); confirm acceptable under fair use before public release |
| Release tag | not created |
""")
w(R+".gitignore.proposed",""".claude/
__pycache__/
*.pyc
~$*
*.tmp
*.pdf
!IEEE_access_Template/**/*.pdf
scratch/
""")
print("ok")
