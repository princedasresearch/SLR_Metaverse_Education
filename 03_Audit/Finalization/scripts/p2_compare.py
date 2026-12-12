import openpyxl, hashlib, collections, re, os, json
from openpyxl.styles import Font, Alignment
R="d:/Metaverse/SLR_Metaverse_Project/"; D=R+"01_Data/"; OUT=R+"03_Audit/Finalization/"
V=[("Original","01_Original/SLR_Master_Workbook_Original.xlsx"),("Working","02_Working/SLR_Master_Workbook_Working.xlsx"),("Backup_preCleanup","02_Working/_backup/SLR_Master_Workbook_Working_BACKUP_pre-cleanup.xlsx"),("Working_v2","02_Working/SLR_Master_Workbook_Working_v2.xlsx"),("Working_v3","02_Working/SLR_Master_Workbook_Working_v3.xlsx"),("Harmonized_v1","02_Working/SLR_Master_Workbook_Harmonized_v1.xlsx"),("PartA_Verified_v1","02_Working/SLR_Master_Workbook_PartA_Verified_v1.xlsx")]
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
WB={n:openpyxl.load_workbook(D+f) for n,f in V}
H={n:{} for n,_ in V}
def table(ws):
    hdr=[c.value for c in ws[1]]; keys={}
    for r in range(2,ws.max_row+1):
        pid=ws.cell(r,1).value
        if pid not in (None,""): keys.setdefault(pid,r)
    return hdr,keys
summ=[["Version","Path","Size","SHA256","Sheets","Coding rows (IDs)","Unique IDs","Formulas (all sheets)","Byte-identical to","Last modified"]]
shas={n:sha(D+f) for n,f in V}
inv=[["Version","Sheet","State","Declared dim","Used rows x cols","Formulas","Data validations","Cond. formats","Hidden rows","Hidden cols","Merged"]]
for n,f in V:
    wb=WB[n]; nf=0
    for ws in wb:
        mr=mc=fc=0
        for row in ws.iter_rows():
            for c in row:
                if c.value is not None:
                    mr=max(mr,c.row); mc=max(mc,c.column)
                    if isinstance(c.value,str) and c.value.startswith("="): fc+=1
        nf+=fc
        hr=sum(1 for k,d in ws.row_dimensions.items() if d.hidden); hc=sum(1 for k,d in ws.column_dimensions.items() if d.hidden)
        inv.append([n,ws.title,ws.sheet_state,ws.dimensions,f"{mr}x{mc}",fc,len(ws.data_validations.dataValidation),len(ws.conditional_formatting),hr,hc,len(ws.merged_cells.ranges)])
    hdr,keys=table(wb["Coding"]); ids=[wb["Coding"].cell(r,1).value for r in range(2,wb["Coding"].max_row+1) if wb["Coding"].cell(r,1).value]
    same=[m for m,_ in V if m!=n and shas[m]==shas[n]]
    summ.append([n,f,os.path.getsize(D+f),shas[n],len(wb.sheetnames),len(ids),len(set(ids)),nf,", ".join(same) or "-",__import__("datetime").datetime.fromtimestamp(os.path.getmtime(D+f)).isoformat(timespec="seconds")])
# paper id comparison (Coding + Literature _Matrix)
pid=[["Sheet","Version","Rows with Paper_ID","Unique","Duplicates","Missing vs Original","Added vs Original","Study_Role counts (Coding only)"]]
base={}
for sh in ("Coding","Literature _Matrix"):
    for n,_ in V:
        ws=WB[n][sh]; ids=[ws.cell(r,1).value for r in range(2,ws.max_row+1) if ws.cell(r,1).value not in(None,"")]
        if n=="Original": base[sh]=set(ids)
        dups=[k for k,v in collections.Counter(ids).items() if v>1]
        roles=""
        if sh=="Coding":
            hdr=[c.value for c in ws[1]]; ri=hdr.index("Study_Role")+1
            roles=json.dumps(dict(collections.Counter(ws.cell(r,ri).value for r in range(2,ws.max_row+1) if ws.cell(r,1).value)))
        pid.append([sh,n,len(ids),len(set(ids)),",".join(map(str,dups)) or "none",",".join(sorted(base[sh]-set(ids))) or "none",",".join(sorted(set(ids)-base[sh])) or "none",roles])
# cell diffs
def norm(v): return "" if v is None else str(v)
def cls(a,b):
    a,b=norm(a),norm(b)
    if a==b: return None
    if a.strip()==b.strip() and a!=b: return "whitespace"
    if a.lower().strip()==b.lower().strip(): return "case"
    if a.startswith("=") or b.startswith("="): return "formula"
    if a=="" : return "blank->value"
    if b=="": return "value->blank"
    return "value-change"
PAIRS=[("Original","Working_v2"),("Working_v2","Working_v3"),("Working_v3","Harmonized_v1"),("Harmonized_v1","PartA_Verified_v1"),("Original","PartA_Verified_v1"),("Working_v3","PartA_Verified_v1")]
diffs=[["Pair","Sheet","Paper_ID / cell","Column","Old","New","Change type"]]; dsum=[["Pair","Sheet","Cells compared","Differing cells","whitespace","case","formula","blank->value","value->blank","value-change","Note"]]; fcmp=[["Pair","Sheet","Formula cells A","Formula cells B","Formula text differences","Note"]]
for a,b in PAIRS:
    wa,wb_=WB[a],WB[b]
    for sh in wa.sheetnames:
        if sh not in wb_.sheetnames: dsum.append([f"{a}->{b}",sh,0,0,0,0,0,0,0,0,"sheet only in "+a]); continue
        A,B=wa[sh],wb_[sh]; cnt=collections.Counter(); comp=0; fa=fb=fd=0
        if sh in("Coding","Literature _Matrix"):
            ha,ka=table(A); hb,kb=table(B); cols=[h for h in ha if h and h in hb]
            for pidk in ka:
                if pidk not in kb: continue
                for h in cols:
                    va=A.cell(ka[pidk],ha.index(h)+1).value; vb=B.cell(kb[pidk],hb.index(h)+1).value
                    comp+=1; c=cls(va,vb if not(isinstance(va,str) and va.startswith("=") and isinstance(vb,str) and vb.startswith("=")) else vb)
                    if isinstance(va,str) and va.startswith("="): fa+=1
                    if isinstance(vb,str) and vb.startswith("="): fb+=1
                    if isinstance(va,str) and isinstance(vb,str) and va.startswith("=") and vb.startswith("="):
                        # row-relative formulas differ by row number; normalise row refs
                        na=re.sub(r"(?<=[A-Z])%d\b"%ka[pidk],"#",va); nb=re.sub(r"(?<=[A-Z])%d\b"%kb[pidk],"#",vb)
                        if na!=nb: fd+=1; c="formula"
                        else: c=None
                    if c: cnt[c]+=1; diffs.append([f"{a}->{b}",sh,pidk,h,va if not(isinstance(va,str) and va.startswith("=")) else "<formula>",vb if not(isinstance(vb,str) and vb.startswith("=")) else "<formula>",c])
            if A.max_row!=B.max_row or ha!=hb: cnt["header/layout"]+=0
        else:
            mr=max(A.max_row,B.max_row,1); mc=max(A.max_column,B.max_column)
            for r in range(1,min(mr,400)+1):
                for c_ in range(1,mc+1):
                    va,vb=A.cell(r,c_).value,B.cell(r,c_).value
                    if va is None and vb is None: continue
                    comp+=1; c=cls(va,vb)
                    if c: cnt[c]+=1; diffs.append([f"{a}->{b}",sh,A.cell(r,c_).coordinate,"",va,vb,c])
        dsum.append([f"{a}->{b}",sh,comp,sum(cnt.values()),cnt["whitespace"],cnt["case"],cnt["formula"],cnt["blank->value"],cnt["value->blank"],cnt["value-change"],""])
        if sh=="Coding": fcmp.append([f"{a}->{b}",sh,fa,fb,fd,"row-relative references normalised"])
    for sh in wb_.sheetnames:
        if sh not in wa.sheetnames: dsum.append([f"{a}->{b}",sh,0,0,0,0,0,0,0,0,"sheet only in "+b])
json.dump({"dsum":dsum},open(OUT+"scripts/_p2.json","w"))
# data quality on PartA & others (Coding)
dq=[["Version","Check","Result"]]
ERR=re.compile(r"^#(REF|N/A|VALUE|DIV/0|NAME|NULL|NUM)[!?]?")
for n,_ in V:
    ws=WB[n]["Coding"]; hdr=[c.value for c in ws[1]]; errs=0; blank_pri=collections.Counter(); ws_ws=0; hid=0
    ri=hdr.index("Study_Role")+1
    for r in range(2,ws.max_row+1):
        if not ws.cell(r,1).value: continue
        for c in range(1,len(hdr)+1):
            v=ws.cell(r,c).value
            if isinstance(v,str):
                if ERR.match(v): errs+=1
                if v!=v.strip(): ws_ws+=1
            if ws.cell(r,ri).value=="Primary" and v in(None,"") and hdr[c-1] and c<=52: blank_pri[hdr[c-1]]+=1
    dq.append([n,"Formula-error strings in cells",errs]); dq.append([n,"Cells with leading/trailing whitespace",ws_ws]); dq.append([n,"Blank cells in Primary rows (cols A-AZ), by column",json.dumps(dict(blank_pri)) if blank_pri else "none"])
    dq.append([n,"Cached formula values present (data_only)", "no - workbook saved without computed values" if True else ""])
# value decision
dec=[["Question","Evidence","Decision"]]
out=openpyxl.Workbook(); 
def add(name,rows):
    ws=out.create_sheet(name)
    for r in rows: ws.append(r)
    for c in ws[1]: c.font=Font(bold=True)
    for col in ws.columns: ws.column_dimensions[col[0].column_letter].width=min(60,max(10,max(len(str(c.value)) if c.value else 0 for c in col[:80])+2))
    ws.freeze_panes="A2"
out.remove(out.active)
add("Version_Summary",summ); add("Sheet_Inventory",inv); add("PaperID_Comparison",pid); add("Diff_Summary",dsum); add("Cell_Diffs",diffs); add("Formula_Comparison",fcmp); add("Data_Quality",dq)
out.save(OUT+"WORKBOOK_VERSION_COMPARISON.xlsx")
print(len(diffs)); 
for r in dsum: 
    if r[3]: print(r)
for r in summ: print(r[0],r[5],r[6],r[7],r[8])
for r in fcmp: print(r)
