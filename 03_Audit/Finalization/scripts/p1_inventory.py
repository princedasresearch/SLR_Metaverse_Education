import os, hashlib, csv, re, datetime, collections
R="d:/Metaverse/SLR_Metaverse_Project/"; OUT=R+"03_Audit/Finalization/"
def sha(p):
    h=hashlib.sha256()
    with open(p,"rb") as f:
        for b in iter(lambda:f.read(1<<20),b""): h.update(b)
    return h.hexdigest()
def cat(rel):
    t=rel.split("/")
    if rel.startswith("01_Data/01_Original"): return "Data-original"
    if rel.startswith("01_Data/02_Working/_backup"): return "Data-backup"
    if rel.startswith("01_Data/02_Working"): return "Data-working"
    if rel.startswith("01_Data/03_Final"): return "Data-final"
    if rel.startswith("01_Data/Codebook"): return "Codebook"
    if rel.startswith("02_Papers"): return "Papers"
    if rel.startswith("03_Audit/Finalization"): return "Finalization (this task)"
    if rel.startswith("03_Audit"): return "Audit"
    if rel.startswith("04_Analysis"): return "Analysis"
    if rel.startswith("05_Manuscript"): return "Manuscript"
    if rel.startswith("06_Validation"): return "Validation"
    if rel.startswith("07_IRR/IRR_Project/"): return "IRR-project"
    if rel.startswith("07_IRR"): return "IRR-legacy-or-archive"
    if rel.startswith("IEEE_access_Template"): return "Template"
    if rel.startswith("08_Research_Archive"): return "Archive-final"
    return "Project-root/docs"
rows=[]
for root,dirs,fs in os.walk(R):
    dirs[:]=[d for d in dirs if d!="__pycache__"]
    for f in fs:
        p=os.path.join(root,f); rel=os.path.relpath(p,R).replace("\\","/")
        if rel.startswith("03_Audit/Finalization/PROJECT_FILE_INVENTORY"): continue
        st=os.stat(p); rows.append(dict(rel=rel,name=f,ext=os.path.splitext(f)[1].lower(),size=st.st_size,mtime=datetime.datetime.fromtimestamp(st.st_mtime).isoformat(timespec="seconds"),sha=sha(p),cat=cat(rel)))
bysha=collections.defaultdict(list)
for r in rows: bysha[r["sha"]].append(r["rel"])
byname=collections.defaultdict(list)
for r in rows: byname[r["name"]].append(r["rel"])
def status(r):
    rel=r["rel"]; n=r["name"]
    if rel.startswith("01_Data/01_Original"): return "Historical","Original export; immutable"
    if rel.startswith("01_Data/02_Working/_backup"): return "Historical","Backup copy"
    if n.startswith("SLR_Master_Workbook_PartA_Verified_v1"): return "Unresolved","Lineage tip and freeze candidate; FREEZE BLOCKED pending researcher decisions (see DECISION_REGISTER.md)"
    if rel.startswith("01_Data/02_Working"): return "Working","Intermediate working version"
    if rel.startswith("07_IRR/Input") or rel.startswith("07_IRR/Output"): return "Historical","Legacy early-phase copy; IRR_Project/ holds working copies"
    if rel.startswith("07_IRR/IRR_Project/Original_Inputs"): return "Authoritative","IRR original input copy"
    if rel in("07_IRR/IRR_Project/Reports/IRR_Final_Closure_Report.docx","07_IRR/IRR_Project/Decision_Logs/IRR_Final_Closure_Decision_Log.xlsx","07_IRR/IRR_Project/Manifests/IRR_Manifest.txt","07_IRR/IRR_Project/Manifests/SHA256_inventory_Final_Closure.txt","07_IRR/IRR_Project/Results/IRR_Results_Preconsensus.xlsx","07_IRR/IRR_Project/Reports/IRR_Report_Preconsensus.docx","07_IRR/IRR_Project/Results/IRR_Verification.json","07_IRR/IRR_Project_Package.zip","07_IRR/IRR_Project/Analysis/IRR_Analysis.py","07_IRR/IRR_Project/Analysis/IRR_Verify.py","07_IRR/IRR_Project/Analysis/IRR_Package_Builder.py"): return "Authoritative","IRR closure/baseline artifact"
    if rel.startswith("07_IRR/IRR_Project/Decision_Logs/Archive") or "Archive" in rel: return "Historical","Archived version"
    if rel.startswith("07_IRR"): return "Historical" if "Addendum" in n else "Working","IRR supporting artifact"
    if rel.startswith("03_Audit") and re.search(r"_v1\.1|Proposal|Checklist",n): return "Working","Audit document (see Unresolved_Issues)"
    if rel.startswith("03_Audit"): return "Historical","Audit record"
    if rel.startswith("04_Analysis") or rel.startswith("05_Manuscript") or rel.startswith("06_Validation"): return "Unresolved","Not yet assessed"
    if n=="README.md" and r["size"]==0: return "Unresolved","EMPTY file"
    return "Unresolved","Not yet assessed"
with open(OUT+"PROJECT_FILE_INVENTORY.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["Relative path","Filename","Extension","Size_bytes","Last_modified","SHA256","Category","Status","Notes"])
    for r in sorted(rows,key=lambda x:x["rel"]):
        s,n=status(r); extra=[]
        if len(bysha[r["sha"]])>1 and r["size"]>0: extra.append("DUPLICATE CONTENT of: "+"; ".join(x for x in bysha[r["sha"]] if x!=r["rel"]))
        if len(byname[r["name"]])>1: extra.append("same filename elsewhere")
        if r["size"]==0: extra.append("zero bytes")
        w.writerow([r["rel"],r["name"],r["ext"],r["size"],r["mtime"],r["sha"],r["cat"],s,"; ".join([n]+extra)])
# folders
empty=[]; 
for root,dirs,fs in os.walk(R):
    if not dirs and not fs: empty.append(os.path.relpath(root,R).replace("\\","/"))
dups=[v for v in bysha.values() if len(v)>1 and os.path.getsize(R+v[0])>0]
multi=[(k,v) for k,v in byname.items() if len(v)>1]
print(len(rows),"files; empty folders:",empty); print("dup content groups:",len(dups))
for g in dups: print("  ",g)
print("same-name:",[(k,len(v)) for k,v in multi][:30])
tot=sum(r["size"] for r in rows); print("total MB",tot/1e6, "largest",sorted(((r["size"],r["rel"]) for r in rows),reverse=True)[:5])
import json; json.dump(dict(empty=empty,dups=dups,multi=multi),open(OUT+"scripts/_p1.json","w"))
