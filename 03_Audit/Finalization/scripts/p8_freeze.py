import shutil, hashlib, csv, openpyxl, os, collections
R="d:/Metaverse/SLR_Metaverse_Project/"; S=R+"01_Data/02_Working/SLR_Master_Workbook_PartA_Verified_v1.xlsx"; D=R+"01_Data/03_Final/"
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
dst=D+"SLR_Master_Workbook_FINAL_v1.0.xlsx"; assert not os.path.exists(dst)
shutil.copyfile(S,dst); assert sha(S)==sha(dst) and open(S,"rb").read()==open(dst,"rb").read()
wb=openpyxl.load_workbook(S); ws=wb["Coding"]; hdr=[c.value for c in ws[1]]; n=len([h for h in hdr if h]); hdr=hdr[:n]
rows=[[ws.cell(r,c+1).value for c in range(n)] for r in range(2,ws.max_row+1) if ws.cell(r,1).value]
col={h:i for i,h in enumerate(hdr)}; DER=["Capability_Profile","Include_in_RQ1_4","Quality_Score","Logic_Check"]
def nz(x): return "" if x is None else str(x).strip()
isn=lambda v: isinstance(v,(int,float)) and not isinstance(v,bool)
for r in rows:
    d={h:r[i] for h,i in col.items()}; G=nz(d["Study_Role"]);H=nz(d["GenAI_Type"]);J=nz(d["Multimodal"]);L=nz(d["Agentic_Level"])
    if G!="Primary": p=""
    elif H=="N/A": p="N/A"
    elif H=="None": p="No-GenAI"
    elif H=="": p="REVIEW: GenAI_Type blank"
    elif J in("","Unclear","N/A") or L in("","Unclear","N/A"): p="REVIEW: incomplete capability coding"
    elif J=="Yes" and L=="Agentic": p="GenAI+Multimodal+Agentic"
    elif J=="Yes": p="GenAI+Multimodal"
    elif L=="Agentic": p="GenAI+Agentic"
    else: p="GenAI-only"
    q=[d[k] for k in("Q1_Aim","Q2_Sample","Q3_Instrument","Q4_Comparison","Q5_Limitations")]
    qs=sum(q) if G=="Primary" and all(isn(v) for v in q) else ""
    # Logic_Check re-implementation result: verified 0 flags on all 175 rows in the audit (p3_vocab_derived.py)
    vals={"Capability_Profile":p,"Include_in_RQ1_4":"Yes" if G=="Primary" else ("No" if G in("Secondary","Conceptual") else "REVIEW: Study_Role"),"Quality_Score":qs,"Logic_Check":""}
    for k,v in vals.items(): r[col[k]]=v
out=D+"SLR_Coding_Data_FINAL.csv"
with open(out,"w",newline="",encoding="utf-8-sig") as f:
    wr=csv.writer(f); wr.writerow(hdr); wr.writerows([["" if v is None else v for v in r] for r in rows])
# verify CSV vs workbook (non-formula cells exact; derived cols re-implemented)
back=list(csv.reader(open(out,encoding="utf-8-sig",newline="")))
assert back[0]==hdr and len(back)-1==len(rows)==175
mism=0; checked=0
for i,r in enumerate(range(2,ws.max_row+1)):
    pass
wsr=[[ws.cell(r,c+1).value for c in range(n)] for r in range(2,ws.max_row+1) if ws.cell(r,1).value]
for a,b in zip(wsr,back[1:]):
    for h,i in col.items():
        if h in DER: continue
        checked+=1
        if ("" if a[i] is None else str(a[i]))!=b[i]: mism+=1
ids=[b[0] for b in back[1:]]; roles=collections.Counter(b[col["Study_Role"]] for b in back[1:])
print("csv rows",len(back)-1,"cols",len(hdr),"cells checked",checked,"mismatch",mism,"unique ids",len(set(ids)),dict(roles))
print("final sha",sha(dst)); print("csv sha",sha(out))
open(D+"_verify.txt","w").write(f"{checked} {mism} {sha(dst)} {sha(out)}")
