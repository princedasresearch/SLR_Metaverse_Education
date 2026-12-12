import openpyxl, shutil, os, hashlib, datetime, json
from openpyxl.styles import Font, Alignment
from docx import Document
R="d:/Metaverse/SLR_Metaverse_Project/07_IRR/"; P=R+"IRR_Project/"; NOW=datetime.date.today().isoformat()
def sha(f): return hashlib.sha256(open(f,"rb").read()).hexdigest()
CAN="CANCELLED BY RESEARCHER - NOT EXECUTED"
LONG="STATUS: "+CAN+" (final researcher decision %s). No Round 2 coding, sampling, recoding or statistics were performed. Superseded content is retained only as a historical record and is not an active protocol."%NOW
A=P+"Round_2/Archive_Pre_FinalClosure/"; os.makedirs(A,exist_ok=True)
def keep(fp):
    d=A+os.path.basename(fp)
    if not os.path.exists(d): shutil.copy(fp,d)
for f in os.listdir(P+"Round_2"):
    if not f.endswith(".xlsx"): continue
    fp=P+"Round_2/"+f; keep(fp); wb=openpyxl.load_workbook(fp)
    if "STATUS" not in wb.sheetnames: wb.create_sheet("STATUS",0)
    ws=wb["STATUS"]; ws["A1"]=LONG; ws["A1"].font=Font(bold=True,color="C00000"); ws["A2"]="Earlier 'reinstated' status is superseded by this final decision."; ws.column_dimensions["A"].width=130; wb.save(fp)
fp=P+"Disagreement_Resolution/IRR_Consensus_Workbook.xlsx"; keep(fp); wb=openpyxl.load_workbook(fp)
ws=wb["STATUS"]; ws["A1"]="CONSENSUS CODING - NOT UNDERTAKEN - OUTSIDE THE APPROVED IRR SCOPE. No discussion held; no consensus value entered; this prepared workbook is inactive (final researcher decision %s)."%NOW; wb.save(fp)
for fp,first in [(P+"Remediation/IRR_Rule9_Remediation_Plan.docx",True),(P+"Reports/IRR_Round2_Reinstatement_Addendum.docx",True)]:
    keep(fp); d=Document(fp); p0=d.paragraphs[0]
    if not p0.text.startswith("CANCELLED BY RESEARCHER"):
        p=p0.insert_paragraph_before(CAN+". "+LONG); p.runs[0].bold=True; d.save(fp)
# verification facts
V=json.load(open(P+"Results/IRR_Verification.json")); assert V["rows_checked"]==51 and V["mismatches"]==0
MD5={"Input/IRR_Plan_36.xlsx":"89931a4ccd53b37cc8e638f8cb96b451","Input/IRR_Coder1_Sheet_36.xlsx":"51cb9022f17b2ccb50d0812228e8e798","Input/IRR_Coder2_Blind_Sheet_36.xlsx":"90274c08a4143658440767ee5d3e0fea"}
md5ok=all(hashlib.md5(open(R+k,"rb").read()).hexdigest()==v for k,v in MD5.items())
norm_md5=hashlib.md5(open(P+"Normalized_Working/IRR_Coder2_Blind_Sheet_36_Normalized.xlsx","rb").read()).hexdigest()
old=[l.rstrip("\n").split("  ",1) for l in open(P+"Manifests/SHA256_inventory.txt") if "  " in l]
chg_pre=[f.strip() for h,f in old if sha(P+f.strip())!=h]
zok=sha(R+"IRR_Project_Package.zip")==open(R+"IRR_Project_Package.zip.sha256.txt").read().split()[0]
BASE=["Results/IRR_Results_Preconsensus.xlsx","Reports/IRR_Report_Preconsensus.docx","Analysis/IRR_Analysis.py","Analysis/IRR_Verify.py","Analysis/IRR_Package_Builder.py","Disagreement_Resolution/IRR_Disagreement_Resolution.xlsx","Decision_Logs/Codebook_Clarification_Log.xlsx"]
inv={f.strip():h for h,f in old}
base_ok=all(sha(P+b)==inv[b] for b in BASE); print("baseline",base_ok,"changed vs original inventory:",chg_pre,"zip",zok,"md5",md5ok,norm_md5)
# closure decision log
wb=openpyxl.Workbook(); ws=wb.active; ws.title="Final_Decisions"
ws.append(["ID","Decision","Status","Basis"])
for r in [("C-01","Pre-consensus IRR analysis is the final IRR analysis","FINALIZED AND PRESERVED","Final researcher decision"),
("C-02","Original Coder 1 and Coder 2 coding sheets are final and unchanged","FINAL","MD5 verified"),
("C-03","Approved normalized Coder 2 workbook is the analytical copy","APPROVED","Earlier researcher approval; 30 leading-newline cells in 20 papers trimmed, logged"),
("C-04","Round 2 (frame amendment, eligibility, exposure declaration, codebook v2, Coder 1 recode, Coder 2 blind coding, 40-paper sample, Round 2 kappa/report)",CAN,"Final researcher decision"),
("C-05","Plan Rule 9 remediation not implemented","RESEARCHER-APPROVED DEVIATION","Preservation of the independent coding dataset prioritised; no second coding round"),
("C-06","Eval_Type Usability-perception kappa 0.6087 and Qualitative kappa 0.6087","UNCHANGED, BELOW 0.61 TARGET","Baseline results"),
("C-07","Consensus coding","NOT UNDERTAKEN - OUTSIDE THE APPROVED IRR SCOPE","Final researcher decision"),
("C-08","Sampling frame 75 (Plan) vs 79/78 (workbook alternatives)","UNRESOLVED HISTORICAL LIMITATION","No Round 2 amendment implemented; 36-paper sample unchanged"),
("C-09","Coder 2 exposure to the earlier 18-paper sample","UNRESOLVED LIMITATION","Researcher stated no exposure in an earlier message; not verified at paper level; complete blinding not claimed")]: ws.append(list(r))
ws=wb.create_sheet("Supersession_Chain"); ws.append(["Step","Instruction","Effect","Current standing"])
for r in [(1,"Closure instructions: Rule 9 proposal only","Rule 9 plan v1 written","Cancelled"),(2,"Approve Rule 9 in principle; consensus open except held cases","Round 2 design v2, audit, codebook draft, consensus workbook prepared","Cancelled"),(3,"Existing coding final; no Round 2","FIN-01..06 logged; Round 2 files marked cancelled","Superseded by 4, then restated by 5"),(4,"Round 2 decisions: amended frame, strata, holds","Reinstatement logged (R2A-01..08), pool figure corrected to 58 after my script defect","Superseded by 5"),(5,"Final: cancel Round 2 and close IRR","All Round 2 artifacts marked CANCELLED BY RESEARCHER - NOT EXECUTED; closure report issued","CURRENT")]: ws.append(list(r))
ws=wb.create_sheet("Verification"); ws.append(["Check","Result"])
for r in [("Independent verification (51 rows)","PASS: 0 mismatches"),("Original input MD5s (Plan, Coder 1, Coder 2)","PASS" if md5ok else "FAIL"),("Normalized Coder 2 MD5",norm_md5),("Baseline files identical to original inventory",("PASS" if base_ok else "FAIL")+": "+", ".join(BASE)),("Files in original inventory that differ",", ".join(chg_pre)+" (intentional status updates; earlier versions archived; IRR_Manifest.txt additionally updated in this closure with the earlier version archived)"),("Original ZIP unchanged and checksum matches","PASS" if zok else "FAIL"),("Kappa/CI recalculated in this closure","No")]: ws.append(list(r))
ws=wb.create_sheet("Notes"); ws.append(["Note"])
for t in ["IRR_Decision_Log.xlsx is not modified by this closure. It contains FIN- and R2A- entries from earlier steps; where they conflict with this file, this file is current.","An earlier provisional Round 2 pool of 74 was wrong (my script defect; corrected to 58 before cancellation). It has no bearing on the final analysis."]: ws.append([t])
for w in wb:
    for c in w[1]: c.font=Font(bold=True)
    for col in w.columns: w.column_dimensions[col[0].column_letter].width=min(80,max(12,max(len(str(c.value)) if c.value else 0 for c in col)+2))
    for row in w.iter_rows():
        for c in row: c.alignment=Alignment(wrap_text=True,vertical="top")
wb.save(P+"Decision_Logs/IRR_Final_Closure_Decision_Log.xlsx")
# report
d=Document(); d.add_heading("IRR Final Closure Report",0)
d.add_paragraph("PRE-CONSENSUS IRR ANALYSIS - FINALIZED AND PRESERVED.\nROUND 2 - CANCELLED BY RESEARCHER.\nCONSENSUS CODING - NOT UNDERTAKEN.").runs[0].bold=True
d.add_paragraph("Date: "+NOW+". Phase: IRR closure. No statistics were recalculated for this report.")
def H(t): d.add_heading(t,1)
def B(t): d.add_paragraph(t,style="List Bullet")
H("1. Final status")
B("The pre-consensus IRR statistics (IRR_Results_Preconsensus.xlsx and IRR_Report_Preconsensus.docx) are final. 47 result rows, 35 primary-variant kappas; 33 of 35 point estimates are at or above 0.61.")
B("Independent verification passed: 51 rows re-computed with scikit-learn kappa, independent pair selection and a plain-loop bootstrap; 0 mismatches.")
B("Original Coder 1 and Coder 2 coding sheets and the Plan are unchanged (MD5 verified: %s)."%("pass" if md5ok else "FAIL"))
B("The normalized Coder 2 workbook is the approved analytical copy (only 30 cells in 20 papers had a leading blank-line artifact trimmed; every change is logged).")
H("2. Round 2 cancelled")
B("By final researcher decision, Round 2 is cancelled and was never executed: no sampling-frame amendment, eligibility reconciliation, exposure declaration, Eval_Type Codebook v2, Coder 1 recoding, Coder 2 second coding, 40-paper sample, Round 2 kappa or report. No sampling or recoding took place.")
B("Round 2 documents and templates are marked CANCELLED BY RESEARCHER - NOT EXECUTED and retained as historical records.")
H("3. Researcher-approved deviation from Plan Rule 9")
t=d.add_table(rows=1,cols=3); t.style="Table Grid"
for i,x in enumerate(["Eval_Type label","Kappa (preserved)","95% bootstrap CI"]): t.rows[0].cells[i].text=x
for r in [("Usability-perception","0.6087","0.0 - 1.0"),("Qualitative","0.6087","0.087 - 1.0")]:
    c=t.add_row().cells
    for i,x in enumerate(r): c[i].text=x
d.add_paragraph("Plan Rule 9 requires sharpening the rule, recoding the variable for all papers and second-coding a fresh sample when kappa is below 0.61. The researcher prioritized preservation of the existing independent coding dataset and closure of the pre-consensus assessment, and did not undertake a second coding round. Both estimates are below the original 0.61 target, are reported unchanged, and the study does not claim full compliance with Rule 9. Eval_Type findings must be read with this caveat; the intervals are wide because of the small Tier B sample.")
H("4. Consensus")
B("Consensus coding was NOT UNDERTAKEN - OUTSIDE THE APPROVED IRR SCOPE. IRR_Disagreement_Resolution.xlsx keeps the original independent values with blank consensus fields. A prepared consensus workbook is inactive and empty of outcomes.")
H("5. Remaining limitations")
for x in ["Sampling frame: the Plan states a 75-paper Primary frame whose IDs are not recorded; workbook-based alternatives give 79 and 78. This historical discrepancy is unresolved and the 36-paper sample was not changed.","Coder exposure: the researcher stated that Coder 2 did not see the earlier 18-paper sample, but this was not verified paper by paper; complete blinding is not claimed.","Invalid or non-codebook labels (for example Nio, Non-agentic, Non-generative-AI, Single-group, and Quantitative-type Eval_Type strings) were preserved, not corrected, and affect specific denominators as documented.","S92, C20 and S49 N/A disagreements were not established as structural non-applicability; S49 is excluded from eight Tier B analyses; the S49 Demonstrated value is handled by sensitivity analysis.","Small samples and wide confidence intervals: 9 estimates have a lower bound below 0.61; 17 intervals are degenerate; 251 of 78,000 bootstrap replicates (0.32%) were undefined.","The disagreement review relied on coder notes and limited PDF checks, not a full re-reading of every paper."]: B(x)
H("6. Preservation and integrity")
B("Baseline files unchanged against the original inventory: %s. The two files that differ from the original inventory are IRR_Decision_Log.xlsx and IRR_Rule9_Remediation_Plan.docx, both changed in earlier steps with the previous versions archived; IRR_Manifest.txt is updated in this closure with the earlier manifest archived."%("yes" if base_ok else "NO"))
B("The original IRR_Project_Package.zip was not modified (checksum %s). It therefore does not contain the closure documents."%("matches" if zok else "MISMATCH"))
B("Closure files: IRR_Final_Closure_Report.docx, IRR_Final_Closure_Decision_Log.xlsx, updated IRR_Manifest.txt, SHA256_inventory_Final_Closure.txt.")
d.save(P+"Reports/IRR_Final_Closure_Report.docx")
# manifest
mf=P+"Manifests/IRR_Manifest.txt"; os.makedirs(P+"Manifests/Archive",exist_ok=True)
am=P+"Manifests/Archive/IRR_Manifest_preFinalClosure.txt"
if not os.path.exists(am): shutil.copy(mf,am)
else: shutil.copy(am,mf)
open(mf,"a",encoding="utf-8").write("\n\nFINAL CLOSURE (%s)\nStatus: PRE-CONSENSUS IRR ANALYSIS - FINALIZED AND PRESERVED. ROUND 2 - CANCELLED BY RESEARCHER. CONSENSUS CODING - NOT UNDERTAKEN.\nNew: Reports/IRR_Final_Closure_Report.docx, Decision_Logs/IRR_Final_Closure_Decision_Log.xlsx, Manifests/SHA256_inventory_Final_Closure.txt, Analysis/IRR_Final_Close.py. Round_2/ files marked CANCELLED (originals in Round_2/Archive_*).\nNo kappa or CI recomputed. Baseline result files and original ZIP unchanged. Earlier manifest: Manifests/Archive/IRR_Manifest_preFinalClosure.txt\n"%NOW)
lines=[]
for root,_,fs in os.walk(P):
    for f in fs:
        fp=os.path.join(root,f); rel=os.path.relpath(fp,P).replace("\\","/")
        if rel=="Manifests/SHA256_inventory_Final_Closure.txt": continue
        lines.append(sha(fp)+"  "+rel)
open(P+"Manifests/SHA256_inventory_Final_Closure.txt","w").write("\n".join(sorted(lines,key=lambda s:s[66:]))+"\n"); print(len(lines))
