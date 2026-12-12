#!/usr/bin/env python
"""
IRR_Verify.py - independent re-computation of the IRR results.

Differences from IRR_Analysis.py: pair selection is re-implemented with plain Python rules, kappa and weighted kappa come from
scikit-learn (cohen_kappa_score), and the bootstrap loop is a plain Python loop calling scikit-learn on each replicate
(same SeedSequence draws, so replicates are comparable). Compares every row of Results/results.json.

Usage: python -I IRR_Verify.py [--root <IRR_Project>]
"""
import argparse, collections, json, math, warnings, zlib
from pathlib import Path
import numpy as np
import openpyxl
from sklearn.metrics import cohen_kappa_score

warnings.filterwarnings("ignore")
SEED = 2026; NBOOT = 2000
ORD = {"Evidence_Grade": ["E0", "E1", "E2", "E3", "E4"], "Capability_Evidence": ["Mentioned", "Implemented", "Technically-validated", "User-tested"],
       "Closed_Loop": ["No", "Partial", "Full"], "Agentic_Level": ["None", "Conversational-only", "Agentic"]}
EIGHT = {"GenAI_Type", "Capability_Evidence", "Arch_Pattern", "Domain", "Theory_Grounding", "Eval_Type", "Eval_Design", "Comparison_Type"}
EXC = {"S49", "S64", "C28"}

def rd(p):
    ws = openpyxl.load_workbook(p, data_only=True)["Coding"]
    h = [c.value for c in ws[1]]
    d = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[h.index("Paper_ID")]:
            d[r[h.index("Paper_ID")]] = dict(zip(h, r))
    return d

def kap(a, b, labels, w):
    if len(a) == 0:
        return float("nan")
    return float(cohen_kappa_score(a, b, labels=labels, weights=("linear" if w else None)))

def boot(a, b, labels, w, key):
    n = len(a)
    rng = np.random.default_rng(np.random.SeedSequence([SEED, zlib.crc32(key.encode("utf-8"))]))
    idx = rng.integers(0, n, size=(NBOOT, n))
    vals = []
    for row in idx:
        aa = [a[i] for i in row]; bb = [b[i] for i in row]
        vals.append(kap(aa, bb, labels, w))
    v = np.array(vals); ok = ~np.isnan(v)
    lo, hi = (np.percentile(v[ok], [2.5, 97.5]) if ok.sum() >= 2 else (float("nan"), float("nan")))
    return int(ok.sum()), int((~ok).sum()), float(lo), float(hi)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--root", default=None); args = ap.parse_args()
    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    J = json.load(open(root / "Results/results.json", encoding="utf-8"))
    C1 = rd(root / "Original_Inputs/IRR_Coder1_Sheet_36.xlsx"); C2 = rd(root / "Normalized_Working/IRR_Coder2_Blind_Sheet_36_Normalized.xlsx")
    cbws = openpyxl.load_workbook(root / "Original_Inputs/IRR_Coder1_Sheet_36.xlsx", data_only=True)["Codebook_extract"]
    cb = collections.defaultdict(set)
    for r in cbws.iter_rows(min_row=2, values_only=True):
        if r[0] and r[1]: cb[r[0]].add(str(r[1]).strip())
    plan = openpyxl.load_workbook(root / "Original_Inputs/IRR_Plan_36.xlsx", data_only=True)["Collapse_Maps"]
    cm = {"Arch_Pattern": {}, "Instructional_Role": {}}; cur = None
    for r in plan.iter_rows(values_only=True):
        if r[0] is None: continue
        if str(r[0]).startswith("Arch_Pattern (codebook"): cur = "Arch_Pattern"; continue
        if str(r[0]).startswith("Instructional_Role (codebook"): cur = "Instructional_Role"; continue
        if cur and r[1]: cm[cur][str(r[0]).strip()] = str(r[1]).strip()
    ids = list(C1)
    prim = [p for p in ids if C1[p]["Study_Role"] == "Primary" and C2[p]["Study_Role"] == "Primary"]
    s = lambda v: None if v is None else str(v)
    out = []; bad = 0
    def toks(v): return [t.strip() for t in str(v).split(";") if t.strip()]
    for r in J["records"]:
        var, lab, variant = r["variable"], r["label"], r["variant"]
        a = b = None; labels = None; w = False; key = None
        if r["method"].startswith("% agreement only (Plan)"):
            q = [(s(C1[p][var]), s(C2[p][var])) for p in prim]
            q = [x for x in q if x[0] not in (None, "N/A", "Unclear") and x[1] not in (None, "N/A", "Unclear")]
            n = len(q); m = sum(x == y for x, y in q)
            ok = (n == r["n_valid"] and m == r["matches"]); out.append((r["row_id"], var, "pct-only", ok, "", "")); bad += (not ok); continue
        if var == "Study_Role":
            a = [C1[p][var] for p in ids]; b = [C2[p][var] for p in ids]; labels = ["Primary", "Secondary", "Conceptual"]; key = "Study_Role|"
        elif var in ("Limitation_Theme", "Future_Theme"):
            sel = [p for p in ids if p not in EXC]
            a = ["Yes" if lab in toks(C1[p][var]) else "No" for p in sel]; b = ["Yes" if lab in toks(C2[p][var]) else "No" for p in sel]
            labels = ["No", "Yes"]; key = f"{var}|{lab}|"
        elif var in ORD:
            sc = ORD[var]; sel = [p for p in prim if not (var in EIGHT and p == "S49") and s(C1[p][var]) in sc and s(C2[p][var]) in sc]
            a = [s(C1[p][var]) for p in sel]; b = [s(C2[p][var]) for p in sel]; labels = sc; w = True; key = f"{var}||primary"
        elif var in ("GenAI_Type", "Eval_Type"):
            sel = []
            for p in prim:
                if var in EIGHT and p == "S49": continue
                x, y = s(C1[p][var]), s(C2[p][var])
                if x in (None, "N/A", "Unclear") or y in (None, "N/A", "Unclear"): continue
                if any(t not in cb[var] for t in toks(x) + toks(y)): continue
                sel.append(p)
            a = ["Yes" if lab in toks(C1[p][var]) else "No" for p in sel]; b = ["Yes" if lab in toks(C2[p][var]) else "No" for p in sel]
            labels = ["No", "Yes"]; key = f"{var}|{lab}|"
            if r["method"].startswith("% agreement only (sparse"):
                n = len(a); m = sum(x == y for x, y in zip(a, b)); ok = (n == r["n_valid"] and m == r["matches"] and a.count("Yes") == r["pos1"] and b.count("Yes") == r["pos2"])
                out.append((r["row_id"], f"{var}: {lab}", "sparse pct", ok, "", "")); bad += (not ok); continue
        else:  # nominal
            comp = variant.startswith("companion")
            sel = []
            for p in prim:
                if var in EIGHT and p == "S49": continue
                x, y = s(C1[p][var]), s(C2[p][var])
                if x is None or y is None or "Unclear" in (x, y): continue
                if comp and "N/A" in (x, y): continue
                if x != "N/A" and x not in cb[var]: continue
                if y != "N/A" and y not in cb[var]: continue
                sel.append(p)
            mp = (lambda v: v if v == "N/A" else cm[var].get(v, "UNMAPPED:" + v)) if var in cm else (lambda v: v)
            a = [mp(s(C1[p][var])) for p in sel]; b = [mp(s(C2[p][var])) for p in sel]
            labels = sorted(set(a) | set(b)); key = f"{var}||{'companion' if comp else 'primary'}"
        if var in ("Limitation_Theme", "Future_Theme") and r["method"].startswith("% agreement only (sparse"):
            n = len(a); m = sum(x == y for x, y in zip(a, b)); ok = (n == r["n_valid"] and m == r["matches"] and a.count("Yes") == r["pos1"] and b.count("Yes") == r["pos2"])
            out.append((r["row_id"], f"{var}: {lab}", "sparse pct", ok, "", "")); bad += (not ok); continue
        k = kap(a, b, labels, w); vv, uu, lo, hi = boot(a, b, labels, w, key)
        kk = None if math.isnan(k) else round(k, 4)
        ok = (len(a) == r["n_valid"] and sum(x == y for x, y in zip(a, b)) == r["matches"] and kk == r["kappa"] and vv == r["reps_valid"] and uu == r["reps_undef"]
              and (None if math.isnan(lo) else round(lo, 4)) == r["ci_lo"] and (None if math.isnan(hi) else round(hi, 4)) == r["ci_hi"])
        out.append((r["row_id"], f"{var}{(': ' + lab) if lab else ''} [{variant[:9]}]", "kappa+bootstrap", ok, f"n={len(a)} kappa={kk} CI=({round(lo,4)},{round(hi,4)}) valid={vv} undef={uu}", ""))
        bad += (not ok)
    # S49 sensitivity
    se = J["sensitivity"]; sc = ORD["Capability_Evidence"]
    sel = [p for p in prim if p != "S49" and s(C1[p]["Capability_Evidence"]) in sc and s(C2[p]["Capability_Evidence"]) in sc]
    base_a = [s(C1[p]["Capability_Evidence"]) for p in sel]; base_b = [s(C2[p]["Capability_Evidence"]) for p in sel]
    for sc_ in se["scenarios"]:
        a = base_a + [sc_["position"]]; b = base_b + [s(C2["S49"]["Capability_Evidence"])]
        k = round(kap(a, b, sc, True), 4)
        vv, uu, lo, hi = boot(a, b, sc, True, f"Capability_Evidence|S49|hyp-{sc_['position']}")
        ok = (k == sc_["kappa"] and vv == sc_["valid"] and uu == sc_["undefined"] and round(lo, 4) == sc_["lo"] and round(hi, 4) == sc_["hi"])
        out.append(("SENS", "S49 sensitivity " + sc_["position"], "kappa+bootstrap", ok, f"kappa={k}", "")); bad += (not ok)
    res = dict(rows_checked=len(out), mismatches=bad, details=[dict(row=o[0], item=o[1], kind=o[2], match=o[3], note=o[4]) for o in out],
               implementation="scikit-learn cohen_kappa_score + independent pair selection + plain-loop bootstrap")
    json.dump(res, open(root / "Results/IRR_Verification.json", "w", encoding="utf-8"), indent=1)
    print("rows checked:", len(out), "| mismatches:", bad)
    for o in out:
        if not o[3]: print("MISMATCH", o)

if __name__ == "__main__":
    main()
