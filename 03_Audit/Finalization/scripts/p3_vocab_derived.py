import openpyxl, collections, json, re
R="d:/Metaverse/SLR_Metaverse_Project/"; O=R+"03_Audit/Finalization/"
P=R+"01_Data/02_Working/SLR_Master_Workbook_PartA_Verified_v1.xlsx"
wb=openpyxl.load_workbook(P); ws=wb["Coding"]; hdr=[c.value for c in ws[1]]
cb=wb["General_codebook"]; ch=[c.value for c in cb[1]]
allowed=collections.defaultdict(set); multi={}; ctext={}
for r in cb.iter_rows(min_row=2,values_only=True):
    if r[0] and r[1]: allowed[r[1]].add(str(r[2]).strip()); multi[r[1]]=(str(r[9]).strip()=="Yes"); ctext[(r[1],str(r[2]).strip())]=r[0]
rows=[]
for r in range(2,ws.max_row+1):
    if ws.cell(r,1).value: rows.append({h:ws.cell(r,i+1).value for i,h in enumerate(hdr) if h})
out={}
print("codebook variables:",len(allowed))
cols=[v for v in allowed if v in hdr]
noncb=[]; 
for v in cols:
    cnt=collections.Counter(); papers=collections.defaultdict(list)
    for d in rows:
        x=d[v]
        if x in(None,""): cnt["<blank>"]+=1; continue
        toks=[t.strip() for t in str(x).split(";")] if multi[v] else [str(x).strip()]
        for t in toks:
            if t not in allowed[v] and t not in("N/A",): cnt[t]+=1; papers[t].append(d["Paper_ID"])
    if cnt: noncb.append((v,dict(cnt),{k:papers[k] for k in papers})); 
for v,c,p in noncb: print(v,c if len(c)<8 else dict(list(c.items())[:8]),"...")
json.dump(noncb,open(O+"scripts/_noncb.json","w"),default=str)
print("codebook vars not in header:",[v for v in allowed if v not in hdr])
print("allowed N/A in codebook?",{v:("N/A" in allowed[v]) for v in cols})
# derived fields
def nz(x): return "" if x is None else str(x).strip()
bad=collections.Counter(); prof=collections.Counter(); chk=collections.Counter(); inc=collections.Counter(); qs=[]
for d in rows:
    G=nz(d["Study_Role"]); H=nz(d["GenAI_Type"]);J=nz(d["Multimodal"]);L=nz(d["Agentic_Level"])
    if G!="Primary": p=""
    elif H=="N/A": p="N/A"
    elif H=="None": p="No-GenAI"
    elif H=="": p="REVIEW: GenAI_Type blank"
    elif J in("","Unclear","N/A") or L in("","Unclear","N/A"): p="REVIEW: incomplete capability coding"
    elif J=="Yes" and L=="Agentic": p="GenAI+Multimodal+Agentic"
    elif J=="Yes": p="GenAI+Multimodal"
    elif L=="Agentic": p="GenAI+Agentic"
    else: p="GenAI-only"
    prof[p]+=1
    inc["Yes" if G=="Primary" else ("No" if G in("Secondary","Conceptual") else "REVIEW: Study_Role")]+=1
print("Capability_Profile (re-implemented):",dict(prof)); print("Include_in_RQ1_4:",dict(inc))
# Logic_Check port
def logic(d):
    G=nz(d["Study_Role"]);out=[]
    na=lambda k: nz(d[k])=="N/A"
    if G not in("Primary","Secondary","Conceptual"): out.append("Invalid Study_Role")
    sysf=["GenAI_Type","Multimodal","Agentic_Level","Capability_Evidence","Arch_Pattern","Closed_Loop","Platform","Deployment","Instructional_Role"]
    if G!="Primary" and any(not na(k) for k in sysf): out.append("NonPrimary system fields: review")
    pf=["Domain","Edu_Level","Theory_Grounding","Eval_Type","Eval_Design","Claim_Supported","Evidence_Grade","Q1_Aim","Q2_Sample","Q3_Instrument","Q4_Comparison","Q5_Limitations"]
    if G!="Primary" and any(not na(k) for k in pf): out.append("NonPrimary primary-only fields: review")
    if G=="Primary" and any(d[k] in(None,"") for k in ["GenAI_Type","Multimodal","Agentic_Level","Capability_Evidence","Arch_Pattern","Closed_Loop","Platform","Deployment","Instructional_Role"]): out.append("Primary system fields blank")
    q=[d[k] for k in("Q1_Aim","Q2_Sample","Q3_Instrument","Q4_Comparison","Q5_Limitations")]
    isn=lambda v: isinstance(v,(int,float)) and not isinstance(v,bool)
    if G=="Primary" and sum(isn(v) for v in q)!=5: out.append("Q1-Q5 incomplete")
    if G=="Primary" and d["Q4_Comparison"]==1 and d["Comparison_Type"]=="No-comparison": out.append("Q4 conflicts with Comparison_Type")
    if G=="Primary" and d["Q4_Comparison"]==0 and d["Comparison_Type"] not in("No-comparison","N/A"): out.append("Q4 conflicts with Comparison_Type")
    if G=="Primary" and d["Q2_Sample"]==1 and not isn(d["Sample_Size"]): out.append("Q2=1 but Sample_Size not numeric")
    if G=="Primary" and d["Evidence_Grade"]=="E4" and d["Comparison_Type"]=="No-comparison": out.append("E4 but no comparison")
    if G=="Primary" and d["Evidence_Grade"] in("E3","E4") and "learning-outcome" not in nz(d["Eval_Type"]).lower(): out.append("E3/E4 without Learning-outcome")
    if nz(d["Agentic_Level"])=="Agentic" and nz(d["Agentic_Features"]) in("","EMPTY","None","N/A"): out.append("Agentic feature missing")
    if nz(d["Closed_Loop"])=="Full" and nz(d["Agentic_Level"])!="Agentic": out.append("Full closed-loop but Agentic_Level not Agentic")
    if G=="Primary" and d["Claim_Supported"] is not None and nz(d["Claimed_Benefit"])=="No-claim" : pass
    if G=="Primary" and nz(d["Claim_Supported"])=="No-claim" and nz(d["Claimed_Benefit"]) not in("No-claim","N/A"): out.append("Claimed_Benefit conflicts with No-claim")
    if nz(d["Venue_Type"])!="" and nz(d["Venue_Type"]) not in("Journal","Conference","Book-chapter","Other"): out.append("Invalid Venue_Type")
    return "; ".join(out)
flagged=collections.Counter(); ex=[]
for d in rows:
    r=logic(d); chk[r or "(pass)"]+=1
print("Logic_Check re-implementation (flags):",dict(chk.most_common(12)))
