#!/usr/bin/env python
"""
IRR_Analysis.py - pre-consensus inter-rater reliability analysis (36-paper IRR sample).

Reads (never modifies):
  Original_Inputs/IRR_Plan_36.xlsx                    authoritative protocol
  Original_Inputs/IRR_Coder1_Sheet_36.xlsx            Coder 1 (original)
  Original_Inputs/IRR_Coder2_Blind_Sheet_36.xlsx      Coder 2 (original, used only for integrity checks)
  Normalized_Working/IRR_Coder2_Blind_Sheet_36_Normalized.xlsx   Coder 2 analytical copy (30 leading-newline cells trimmed)
  Normalized_Working/IRR_Coder2_Normalization_Log.xlsx

Writes: Results/IRR_Results_Preconsensus.xlsx and Results/results.json

Usage:  python -I IRR_Analysis.py [--root <IRR_Project folder>]
Seed: 2026 (Plan). Bootstrap: 2,000 paired percentile replicates, resampling paper-level pairs together.
"""
import argparse, collections, datetime, hashlib, json, math, os, platform, re, sys, zlib
import numpy as np
import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter as L

SEED = 2026
NBOOT = 2000
TARGET = 0.61
EXPECTED_MD5 = {
    "IRR_Plan_36.xlsx": "89931a4ccd53b37cc8e638f8cb96b451",
    "IRR_Coder1_Sheet_36.xlsx": "51cb9022f17b2ccb50d0812228e8e798",
    "IRR_Coder2_Blind_Sheet_36.xlsx": "90274c08a4143658440767ee5d3e0fea",
    "IRR_Coder2_Blind_Sheet_36_Normalized.xlsx": "808d718dc1510cfd63ef6008709f1486",
}
ORDINAL = {
    "Evidence_Grade": ["E0", "E1", "E2", "E3", "E4"],
    "Capability_Evidence": ["Mentioned", "Implemented", "Technically-validated", "User-tested"],
    "Closed_Loop": ["No", "Partial", "Full"],
    "Agentic_Level": ["None", "Conversational-only", "Agentic"],
}
NOMINAL = ["Multimodal", "Theory_Grounding", "Claim_Supported", "Eval_Design", "Comparison_Type",
           "Domain", "Edu_Level", "Arch_Pattern", "Instructional_Role"]
COLLAPSED = ["Arch_Pattern", "Instructional_Role"]
MULTI_B = {"GenAI_Type": ["LLM-text", "Speech-synthesis", "None"],
           "Eval_Type": ["Usability-perception", "Qualitative", "Technical", "Learning-outcome"]}
QCOLS = ["Q1_Aim", "Q2_Sample", "Q3_Instrument", "Q4_Comparison", "Q5_Limitations"]
THEMES = ["Limitation_Theme", "Future_Theme"]
S49_EIGHT = ["GenAI_Type", "Capability_Evidence", "Arch_Pattern", "Domain", "Theory_Grounding",
             "Eval_Type", "Eval_Design", "Comparison_Type"]          # Decision 7
THEME_EXCL = {"S49", "S64", "C28"}                                  # approved theme-pair exclusion
NA_STR = "N/A"

# --------------------------------------------------------------------------- utilities
def md5(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()

def sha256(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def clean(v):
    return None if v is None or (isinstance(v, str) and v.strip() == "") else (v if not isinstance(v, str) else v)

def norm_str(v):
    """Raw value as string, exactly as stored (no trimming here: normalization was done in the working copy)."""
    if v is None:
        return None
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v)

def kappa_fn(k, weights=None):
    """Return a function (a_idx, b_idx) -> kappa using category indices 0..k-1; nan if undefined."""
    if weights is None:
        W = 1.0 - np.eye(k)           # disagreement weights: 0 on diagonal, 1 off diagonal
    else:
        i = np.arange(k)
        W = np.abs(i[:, None] - i[None, :]) / max(k - 1, 1)  # linear disagreement weights
    def f(a, b):
        n = len(a)
        if n == 0:
            return float("nan")
        O = np.bincount(a * k + b, minlength=k * k).reshape(k, k) / n
        r = O.sum(1); c = O.sum(0)
        E = np.outer(r, c)
        do = (W * O).sum(); de = (W * E).sum()
        if de < 1e-12:
            return float("nan")
        return 1.0 - do / de
    return f

def boot_ci(a, b, fn, key):
    """Paired percentile bootstrap. a,b integer-coded numpy arrays of the SAME papers."""
    n = len(a)
    ss = np.random.SeedSequence([SEED, zlib.crc32(key.encode("utf-8"))])
    rng = np.random.default_rng(ss)
    idx = rng.integers(0, n, size=(NBOOT, n))
    vals = np.array([fn(a[i], b[i]) for i in idx])
    ok = ~np.isnan(vals)
    nv = int(ok.sum()); nu = NBOOT - nv
    if nv >= 2:
        lo, hi = np.percentile(vals[ok], [2.5, 97.5])
    else:
        lo = hi = float("nan")
    return dict(valid=nv, undefined=nu, undef_pct=100.0 * nu / NBOOT, lo=float(lo), hi=float(hi),
                degenerate=bool(nv >= 2 and abs(hi - lo) < 1e-12))

def stability(p):
    return "Generally stable (<=10% undefined)" if p <= 10 else ("Caution (>10-20% undefined)" if p <= 20 else "Unstable (>20% undefined)")

def fnum(x, nd=4):
    return None if x is None or (isinstance(x, float) and math.isnan(x)) else round(float(x), nd)

# --------------------------------------------------------------------------- loading
def load_coding(path):
    ws = openpyxl.load_workbook(path, data_only=True)["Coding"]
    hdr = [c.value for c in ws[1]]
    rows = {}
    order = []
    for r in range(2, ws.max_row + 1):
        pid = ws.cell(r, hdr.index("Paper_ID") + 1).value
        if pid is None:
            continue
        if pid in rows:
            raise SystemExit(f"Duplicate Paper_ID {pid} in {path}")
        rows[pid] = {h: ws.cell(r, i + 1).value for i, h in enumerate(hdr)}
        rows[pid]["_row"] = r
        order.append(pid)
    return hdr, rows, order

def load_codebook(path):
    ws = openpyxl.load_workbook(path, data_only=True)["Codebook_extract"]
    cb = collections.defaultdict(set)
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[0] and r[1]:
            cb[r[0]].add(str(r[1]).strip())
    return cb

def load_plan(path):
    wb = openpyxl.load_workbook(path, data_only=True)
    sample = []
    for r in wb["Sample_36"].iter_rows(min_row=2, values_only=True):
        if r[1]:
            sample.append(dict(order=r[0], pid=r[1], role=r[2], tier=r[3], stratum=r[4]))
    variables = [r for r in wb["Variables"].iter_rows(min_row=2, values_only=True) if r[0]]
    cm = {"Arch_Pattern": {}, "Instructional_Role": {}}
    cur = None
    for r in wb["Collapse_Maps"].iter_rows(values_only=True):
        if not r or r[0] is None:
            continue
        if str(r[0]).startswith("Arch_Pattern (codebook"):
            cur = "Arch_Pattern"; continue
        if str(r[0]).startswith("Instructional_Role (codebook"):
            cur = "Instructional_Role"; continue
        if cur and r[1]:
            cm[cur][str(r[0]).strip()] = str(r[1]).strip()
    template = [r[0] for r in wb["Report_Template"].iter_rows(min_row=2, values_only=True)
                if r[0] and r[1] in ("A", "B")]
    plan_text = [c.value for c in wb["Plan"]["A"] if c.value]
    return sample, variables, cm, template, plan_text

# --------------------------------------------------------------------------- integrity
def integrity(root):
    out = {"files": [], "checks": [], "norm_rows": [], "pass": True}
    paths = {
        "IRR_Plan_36.xlsx": root / "Original_Inputs/IRR_Plan_36.xlsx",
        "IRR_Coder1_Sheet_36.xlsx": root / "Original_Inputs/IRR_Coder1_Sheet_36.xlsx",
        "IRR_Coder2_Blind_Sheet_36.xlsx": root / "Original_Inputs/IRR_Coder2_Blind_Sheet_36.xlsx",
        "IRR_Coder2_Blind_Sheet_36_Normalized.xlsx": root / "Normalized_Working/IRR_Coder2_Blind_Sheet_36_Normalized.xlsx",
        "IRR_Coder2_Normalization_Log.xlsx": root / "Normalized_Working/IRR_Coder2_Normalization_Log.xlsx",
        "IRR_Decision_Confirmation (v4 input)": root / "Decision_Logs/IRR_Decision_Confirmation_v4_input.xlsx",
    }
    for name, p in paths.items():
        m = md5(p); s = sha256(p)
        exp = EXPECTED_MD5.get(name)
        ok = (exp is None) or (m == exp)
        out["files"].append(dict(file=name, path=str(p), md5=m, sha256=s, expected_md5=exp or "", match=("n/a" if exp is None else ("PASS" if ok else "FAIL"))))
        if not ok:
            out["pass"] = False
    # originals in the source Input folder (if present) must equal the project copies
    src = root.parent / "Input"
    for name in ("IRR_Plan_36.xlsx", "IRR_Coder1_Sheet_36.xlsx", "IRR_Coder2_Blind_Sheet_36.xlsx"):
        sp = src / name
        if sp.exists():
            same = md5(sp) == md5(paths[name])
            out["checks"].append(("Source Input/%s identical to project copy" % name, "PASS" if same else "FAIL"))
            out["pass"] &= same
    # workbook-wide comparison original vs normalized Coder 2
    wo = openpyxl.load_workbook(paths["IRR_Coder2_Blind_Sheet_36.xlsx"])
    wn = openpyxl.load_workbook(paths["IRR_Coder2_Blind_Sheet_36_Normalized.xlsx"])
    same_sheets = wo.sheetnames == wn.sheetnames
    out["checks"].append(("Same worksheet names/order in original and normalized Coder 2", "PASS" if same_sheets else "FAIL"))
    diffs = []; cells = 0; style_diffs = 0
    def sig(c):
        f = c.font; fl = c.fill; al = c.alignment
        return (f.name, f.sz, f.b, f.i, str(f.color.rgb if f.color else None), fl.fill_type, str(fl.fgColor.rgb),
                al.wrap_text, al.horizontal, al.vertical, c.number_format)
    for n in wo.sheetnames:
        a, b = wo[n], wn[n]
        if a.dimensions != b.dimensions:
            diffs.append((n, "dimensions", a.dimensions, b.dimensions))
        for row in a.iter_rows():
            for c in row:
                cells += 1
                d = b[c.coordinate]
                if c.value != d.value:
                    diffs.append((n, c.coordinate, c.value, d.value))
                if sig(c) != sig(d):
                    style_diffs += 1
        for k, v in a.column_dimensions.items():
            if b.column_dimensions[k].width != v.width:
                style_diffs += 1
    out["checks"].append(("Cells compared across all worksheets", str(cells)))
    out["checks"].append(("Content differences (original vs normalized)", str(len(diffs))))
    out["checks"].append(("Formatting differences (font/fill/alignment/number format/column width)", str(style_diffs)))
    # compare to the log
    lg = openpyxl.load_workbook(paths["IRR_Coder2_Normalization_Log.xlsx"], data_only=True)["Log"]
    lh = [c.value for c in lg[1]]
    log_rows = [dict(zip(lh, [c.value for c in r])) for r in lg.iter_rows(min_row=2) if r[0].value]
    out["checks"].append(("Rows in normalization log", str(len(log_rows))))
    logged = {}
    for r in log_rows:
        logged[("Coding", r["Cell"])] = r
    diff_cells = {(d[0], d[1]): d for d in diffs}
    ok_all = set(logged) == set(diff_cells) and len(log_rows) == 30
    pids = set()
    for key, r in logged.items():
        d = diff_cells.get(key)
        orig = d[2] if d else None; new = d[3] if d else None
        good = (d is not None and repr(orig) == r["Original value (repr)"] and repr(new) == r["New value (repr)"]
                and isinstance(orig, str) and orig.lstrip() == new and orig[:len(orig) - len(new)].strip("\n") == "")
        # paper id check
        ws = wn["Coding"]; row = ws[key[1]].row
        pid = ws.cell(row, 2).value
        pids.add(pid)
        good = good and (pid == r["Paper_ID"])
        out["norm_rows"].append(dict(log_id=r["Log_ID"], paper_id=r["Paper_ID"], column=r["Column"], cell=key[1],
                                     leading_removed=repr(orig[:len(orig) - len(new)]) if d else "",
                                     status="PASS" if good else "FAIL"))
        ok_all &= good
    out["checks"].append(("All normalization-log entries match actual original/normalized differences (30 cells)", "PASS" if ok_all else "FAIL"))
    out["checks"].append(("Unique papers affected by normalization", str(len(pids))))
    ok_all &= (len(pids) == 20)
    out["checks"].append(("No content difference outside the 30 logged cells", "PASS" if set(diff_cells) == set(logged) else "FAIL"))
    out["checks"].append(("Formatting preserved", "PASS" if style_diffs == 0 else "FAIL"))
    out["pass"] &= ok_all and style_diffs == 0 and same_sheets
    return out, paths

# --------------------------------------------------------------------------- main analysis
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    args = ap.parse_args()
    from pathlib import Path
    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    res_dir = root / "Results"; res_dir.mkdir(exist_ok=True)

    integ, paths = integrity(root)
    if not integ["pass"]:
        print("INPUT INTEGRITY FAILED - stopping before analysis")
        for f in integ["files"]:
            print(f)
        for c in integ["checks"]:
            print(c)
        json.dump(integ, open(res_dir / "integrity_failed.json", "w"), indent=1, default=str)
        sys.exit(2)

    sample, variables, cmaps, template, plan_text = load_plan(paths["IRR_Plan_36.xlsx"])
    h1, C1, ord1 = load_coding(paths["IRR_Coder1_Sheet_36.xlsx"])
    h2, C2, ord2 = load_coding(paths["IRR_Coder2_Blind_Sheet_36_Normalized.xlsx"])
    cb1 = load_codebook(paths["IRR_Coder1_Sheet_36.xlsx"])
    cb2 = load_codebook(paths["IRR_Coder2_Blind_Sheet_36_Normalized.xlsx"])
    checks = []
    def chk(name, cond, detail=""):
        checks.append((name, "PASS" if cond else "FAIL", detail))
        if not cond:
            integ["pass"] = False
    chk("Plan sample = 36 Paper_IDs", len(sample) == 36)
    chk("Coder 1, Coder 2 (normalized) and Plan have identical Paper_ID sets", set(C1) == set(C2) == {s["pid"] for s in sample})
    chk("Identical blind order in Plan, Coder 1 and Coder 2", ord1 == ord2 == [s["pid"] for s in sample])
    chk("No duplicate Paper_IDs", len(ord1) == len(set(ord1)) == 36)
    chk("Coder 1 and Coder 2 headers identical", h1 == h2)
    chk("Codebook_extract identical in both coder sheets", cb1 == cb2)
    roles1 = collections.Counter(C1[p]["Study_Role"] for p in ord1)
    chk("Sample composition 19 Primary / 12 Secondary / 5 Conceptual", roles1 == {"Primary": 19, "Secondary": 12, "Conceptual": 5}, str(dict(roles1)))
    chk("Plan Study_Role matches Coder 1", all(s["role"] == C1[s["pid"]]["Study_Role"] for s in sample))
    cb = cb1
    pids = ord1
    primary = [p for p in pids if C1[p]["Study_Role"] == "Primary" and C2[p]["Study_Role"] == "Primary"]
    chk("Tier B set = papers both coders code as Primary (19)", len(primary) == 19, str(len(primary)))
    if not integ["pass"]:
        print("Alignment checks failed:", [c for c in checks if c[1] == "FAIL"])
        sys.exit(3)

    records = []; exclusions = []; confusion = {}; freqs = {}; disagreements = []; applic = []

    def add_excl(var, label, pid, v1, v2, code, reason, dec):
        exclusions.append(dict(variable=var, label=label or "", paper_id=pid, coder1=v1, coder2=v2, code=code, reason=reason, decision=dec))

    def status_of(var, v, valid):
        if v is None or (isinstance(v, str) and v.strip() == ""):
            return "blank"
        s = norm_str(v)
        if s == NA_STR:
            return "NA"
        if s == "Unclear":
            return "Unclear"
        return "ok" if s in valid else "invalid"

    def conf_matrix(cats, a, b):
        m = [[0] * len(cats) for _ in cats]
        for x, y in zip(a, b):
            m[cats.index(x)][cats.index(y)] += 1
        return m

    def make_record(**kw):
        base = dict(row_id="", tier="", variable="", label="", vtype="", method="", variant="primary", sample_n=None,
                    both_present=None, n_valid=None, n_excluded=None, exclusion_summary="", matches=None, pct=None,
                    raw_n=None, raw_matches=None, raw_pct=None, kappa=None, ci_lo=None, ci_hi=None,
                    reps_req=None, reps_valid=None, reps_undef=None, undef_pct=None, ci_stability="", pos1=None, pos2=None,
                    sparse="", status="", target="", prevalence="", freq="", notes="", cm_id="")
        base.update(kw)
        return base

    def prevalence_note(a, b):
        parts = []
        for nm, x in (("C1", a), ("C2", b)):
            c = collections.Counter(x)
            if c:
                top, cnt = c.most_common(1)[0]
                share = cnt / len(x)
                if share >= 0.9:
                    parts.append(f"{nm}: '{top}' = {share:.0%}")
        return ("High prevalence imbalance (>=90%): " + "; ".join(parts)) if parts else ""

    def target_text(kappa, lo, undef_pct, n, vtype_note=""):
        if kappa is None or (isinstance(kappa, float) and math.isnan(kappa)):
            return "Kappa undefined: no statistical conclusion"
        t = "Point estimate >= 0.61 (unrounded)" if kappa >= TARGET else "Point estimate < 0.61 (unrounded)"
        if lo is not None and not (isinstance(lo, float) and math.isnan(lo)):
            t += "; CI lower bound " + (">= 0.61" if lo >= TARGET else "< 0.61")
        return t + "; reliability not inferred from the point estimate alone (n=%d)" % n

    def run_kappa(key, cats, a_vals, b_vals, weights):
        k = len(cats); ci_ = {c: i for i, c in enumerate(cats)}
        a = np.array([ci_[x] for x in a_vals], dtype=np.int64); b = np.array([ci_[x] for x in b_vals], dtype=np.int64)
        fn = kappa_fn(k, weights="linear" if weights else None)
        kap = fn(a, b)
        bs = boot_ci(a, b, fn, key) if len(a) else dict(valid=0, undefined=NBOOT, undef_pct=100.0, lo=float("nan"), hi=float("nan"), degenerate=False)
        return kap, bs, a, b

    def finish_kappa_record(rec, kap, bs, a_vals, b_vals):
        rec["kappa"] = fnum(kap)
        rec["ci_lo"] = fnum(bs["lo"]); rec["ci_hi"] = fnum(bs["hi"])
        rec["reps_req"] = NBOOT; rec["reps_valid"] = bs["valid"]; rec["reps_undef"] = bs["undefined"]
        rec["undef_pct"] = round(bs["undef_pct"], 2); rec["ci_stability"] = stability(bs["undef_pct"])
        if bs["degenerate"]:
            rec["ci_stability"] += "; degenerate CI (all valid replicates identical)"
        rec["status"] = "Kappa undefined (no category variation / expected disagreement = 0)" if rec["kappa"] is None else "Computed"
        rec["target"] = target_text(kap, bs["lo"], bs["undef_pct"], len(a_vals))
        rec["prevalence"] = prevalence_note(a_vals, b_vals)

    def freq_text(a, b, cats):
        c1 = collections.Counter(a); c2 = collections.Counter(b)
        return "; ".join(f"{c}: {c1.get(c,0)}/{c2.get(c,0)}" for c in cats if c1.get(c, 0) or c2.get(c, 0))

    rid = 0
    def nid(prefix):
        nonlocal rid
        rid += 1
        return f"{prefix}{rid:03d}"

    # ---------------- Tier A: Study_Role
    a = [C1[p]["Study_Role"] for p in pids]; b = [C2[p]["Study_Role"] for p in pids]
    cats = ["Primary", "Secondary", "Conceptual"]
    kap, bs, ai, bi = run_kappa("Study_Role|", cats, a, b, False)
    rec = make_record(row_id=nid("R"), tier="A", variable="Study_Role", vtype="Nominal (3)", method="Cohen's kappa",
                      sample_n=36, both_present=36, n_valid=36, n_excluded=0, matches=sum(x == y for x, y in zip(a, b)),
                      raw_n=36, raw_matches=sum(x == y for x, y in zip(a, b)), freq=freq_text(a, b, cats),
                      notes="All 36 pairs identical; role-unresolved papers were excluded from the sample by design (Study_Role gate), so agreement overstates reliability for hard cases.")
    rec["pct"] = round(100 * rec["matches"] / 36, 2); rec["raw_pct"] = rec["pct"]
    finish_kappa_record(rec, kap, bs, a, b)
    records.append(rec); confusion[rec["row_id"]] = dict(variable="Study_Role", cats=cats, matrix=conf_matrix(cats, a, b), c1_rows=True)
    rec["cm_id"] = rec["row_id"]

    # ---------------- Tier A: themes (per-label yes/no)
    theme_labels = {}
    for t in THEMES:
        theme_labels[t] = sorted(cb[t])
    analysis_set = [p for p in pids if p not in THEME_EXCL]
    def tokens(v):
        return [x.strip() for x in str(v).split(";") if x.strip()] if v not in (None, "") else None
    theme_straddle = []
    for t in THEMES:
        labs = theme_labels[t]
        # papers excluded
        for p in pids:
            if p in THEME_EXCL:
                add_excl(t, "all labels", p, norm_str(C1[p][t]), norm_str(C2[p][t]), "NONCODEBOOK_THEME",
                         "Coder 1 theme labels are not codebook labels; presence of codebook labels cannot be classified; not treated as absence", "Approved S49/S64/C28 theme-pair exclusion (Decision 7 / Part 6)")
        valid_p = []
        for p in analysis_set:
            t1 = tokens(C1[p][t]); t2 = tokens(C2[p][t])
            bad = [x for x in (t1 or []) if x not in cb[t]] + [x for x in (t2 or []) if x not in cb[t]]
            if t1 is None or t2 is None or bad:
                add_excl(t, "all labels", p, norm_str(C1[p][t]), norm_str(C2[p][t]), "UNEXPECTED_THEME_VALUE", "blank or non-codebook token found outside the approved exclusions", "Part 6")
                continue
            valid_p.append((p, set(t1), set(t2)))
        for lab in labs:
            a = ["Yes" if lab in s1 else "No" for _, s1, _ in valid_p]
            b = ["Yes" if lab in s2 else "No" for _, _, s2 in valid_p]
            p1 = a.count("Yes"); p2 = b.count("Yes")
            sparse = (p1 < 3 and p2 < 3)
            straddle = (min(p1, p2) < 3 <= max(p1, p2))
            rec = make_record(row_id=nid("R"), tier="A", variable=t, label=lab, vtype="Multi-label theme (yes/no per label)",
                              method="% agreement only (sparse label)" if sparse else "Per-label Cohen's kappa",
                              sample_n=36, both_present=len(valid_p) + 0, n_valid=len(valid_p), n_excluded=36 - len(valid_p),
                              exclusion_summary="S49, S64, C28 theme pairs excluded (non-codebook labels); not treated as absence",
                              matches=sum(x == y for x, y in zip(a, b)), pos1=p1, pos2=p2, freq=freq_text(a, b, ["Yes", "No"]))
            rec["pct"] = round(100 * rec["matches"] / len(a), 2)
            rec["raw_n"] = len(a); rec["raw_matches"] = rec["matches"]; rec["raw_pct"] = rec["pct"]
            rec["sparse"] = "Yes: positives <3 for both coders (Plan Rule 4 and Variables sheet readings agree)" if sparse else ("AMBIGUOUS threshold wording" if straddle else "No")
            if straddle:
                theme_straddle.append((t, lab, p1, p2))
            if sparse:
                rec["status"] = "% agreement only; kappa not calculated (Plan sparse-label rule)"
                rec["target"] = "Not assessed against kappa target"
            else:
                kap, bs, ai, bi = run_kappa(f"{t}|{lab}|", ["No", "Yes"], a, b, False)
                finish_kappa_record(rec, kap, bs, a, b)
                confusion[rec["row_id"]] = dict(variable=f"{t}: {lab}", cats=["No", "Yes"], matrix=conf_matrix(["No", "Yes"], a, b), c1_rows=True)
                rec["cm_id"] = rec["row_id"]
            records.append(rec)
            for (p, s1, s2) in valid_p:
                if (lab in s1) != (lab in s2):
                    disagreements.append(dict(paper_id=p, variable=f"{t}: {lab}", coder1="Yes" if lab in s1 else "No", coder2="Yes" if lab in s2 else "No",
                                              coder2_original="", type="Theme label presence disagreement", tier="A", kind="theme"))

    # ---------------- Tier B
    def valid_set(var):
        return set(cb[var])
    BVARS_ORD = list(ORDINAL)
    na_pairs = []   # applicability disagreements
    def pair_iter(var):
        for p in primary:
            yield p, C1[p][var], C2[p][var]

    def tierb_common_exclusions(var):
        """Yield (pid, v1, v2, state) with state in ok / excluded:<code>."""
        for p, x, y in pair_iter(var):
            sx = status_of(var, x, valid_set(var)); sy = status_of(var, y, valid_set(var))
            yield p, norm_str(x), norm_str(y), sx, sy

    # --- ordinal
    for var in BVARS_ORD:
        scale = ORDINAL[var]
        a = []; b = []; used = []
        raw_n = 0; raw_m = 0; exs = collections.Counter()
        for p, x, y, sx, sy in tierb_common_exclusions(var):
            if x is not None and y is not None:
                raw_n += 1; raw_m += int(x == y)
            if var in S49_EIGHT and p == "S49":
                add_excl(var, "", p, x, y, "DECISION7_S49", "S49 excluded from this Tier B analysis (non-codebook label)", "Decision 7"); exs["Decision 7 (S49)"] += 1
                continue
            if sx == "NA" or sy == "NA":
                if sx == "NA" and sy == "NA":
                    add_excl(var, "", p, x, y, "BOTH_NA", "Both coders N/A", "Plan"); exs["both N/A"] += 1
                else:
                    add_excl(var, "", p, x, y, "NA_VS_VALUE", "Applicability disagreement: N/A has no ordinal position; structural non-applicability NOT established; original values preserved", "Decision 2/3/5 (D1c)"); exs["N/A vs value"] += 1
                    na_pairs.append((var, p, x, y))
                continue
            if sx != "ok" or sy != "ok" or x not in scale or y not in scale:
                code = "UNCLEAR_MISSING" if "Unclear" in (x, y) else "INVALID_LABEL"
                add_excl(var, "", p, x, y, code, "Value outside the Plan ordinal scale / codebook (or Unclear=missing); not mapped", "Part 6 / Plan Rule 3"); exs["non-codebook / invalid / Unclear"] += 1
                continue
            a.append(x); b.append(y); used.append(p)
        kap, bs, ai, bi = run_kappa(f"{var}||primary", scale, a, b, True)
        rec = make_record(row_id=nid("R"), tier="B", variable=var, vtype="Ordinal", method="Linear-weighted Cohen's kappa (Plan scale, k=%d)" % len(scale),
                          sample_n=19, both_present=raw_n, n_valid=len(a), n_excluded=19 - len(a),
                          exclusion_summary="; ".join(f"{k}: {v}" for k, v in exs.items()) or "none",
                          matches=sum(x == y for x, y in zip(a, b)), raw_n=raw_n, raw_matches=raw_m, freq=freq_text(a, b, scale),
                          notes="Valid-pair kappa excludes N/A and non-codebook pairs. Raw all-pairs agreement counts them as literal non-matches (treatment of non-codebook pairs in the raw record is open question Q3).")
        rec["pct"] = round(100 * rec["matches"] / len(a), 2) if a else None
        rec["raw_pct"] = round(100 * raw_m / raw_n, 2) if raw_n else None
        finish_kappa_record(rec, kap, bs, a, b)
        rec["cm_id"] = rec["row_id"]
        confusion[rec["row_id"]] = dict(variable=var, cats=scale, matrix=conf_matrix(scale, a, b), c1_rows=True)
        records.append(rec)
        for p, x, y, sx, sy in tierb_common_exclusions(var):
            if x != y:
                pass
        for p in primary:
            x = norm_str(C1[p][var]); y = norm_str(C2[p][var])
            if x != y:
                typ = "N/A vs value (applicability)" if NA_STR in (x, y) else ("Non-codebook / invalid label" if (x not in scale or y not in scale) else "Substantive disagreement")
                disagreements.append(dict(paper_id=p, variable=var, coder1=x, coder2=y, coder2_original="", type=typ, tier="B", kind="single"))
        # S49 Capability_Evidence sensitivity
        if var == "Capability_Evidence":
            sens = []
            s49c1 = norm_str(C1["S49"][var]); s49c2 = norm_str(C2["S49"][var])
            for pos in scale:
                aa = a + [pos]; bb = b + [s49c2]
                kap2, bs2, _, _ = run_kappa(f"{var}|S49|hyp-{pos}", scale, aa, bb, True)
                sens.append(dict(scenario=f"Hypothetical: Coder 1 'Demonstrated' placed at {pos}", position=pos, n=len(aa), pct=round(100 * sum(x == y for x, y in zip(aa, bb)) / len(aa), 2),
                                 kappa=fnum(kap2), lo=fnum(bs2["lo"]), hi=fnum(bs2["hi"]), valid=bs2["valid"], undefined=bs2["undefined"], undef_pct=round(bs2["undef_pct"], 2), stability=stability(bs2["undef_pct"])))
            ks = [s["kappa"] for s in sens if s["kappa"] is not None]
            primary_n = len(a)
            sens_summary = dict(coder1_value=s49c1, coder2_value=s49c2, primary_n=primary_n, primary_kappa=rec["kappa"], scenarios=sens,
                                kappa_min=min(ks) if ks else None, kappa_max=max(ks) if ks else None,
                                note="Hypothetical supplementary sensitivity bounds only; these are not codebook mappings and the original 'Demonstrated' value is unchanged.")

    # --- nominal single-label
    def map_group(var, v):
        if v is None:
            return None
        if var in COLLAPSED:
            if v == NA_STR:
                return NA_STR
            return cmaps[var].get(v, "UNMAPPED:" + v)
        return v
    na_literal_variants = []
    for var in NOMINAL:
        nominal_valid = valid_set(var)
        a = []; b = []; used = []; exs = collections.Counter()
        raw_n = 0; raw_m = 0
        a_v = []; b_v = []  # companion valid-only
        n_pairs_na = 0
        for p, x, y, sx, sy in tierb_common_exclusions(var):
            gx, gy = map_group(var, x), map_group(var, y)
            if x is not None and y is not None:
                raw_n += 1; raw_m += int(gx == gy)
            if var in S49_EIGHT and p == "S49":
                add_excl(var, "", p, x, y, "DECISION7_S49", "S49 excluded from this Tier B analysis (non-codebook label)", "Decision 7"); exs["Decision 7 (S49)"] += 1
                continue
            if sx in ("blank", "Unclear") or sy in ("blank", "Unclear"):
                add_excl(var, "", p, x, y, "MISSING", "blank or Unclear=missing", "Plan Rule 3"); exs["missing"] += 1
                continue
            if sx == "invalid" or sy == "invalid":
                add_excl(var, "", p, x, y, "INVALID_LABEL", "Invalid / non-codebook label; not mapped; cannot be retained under the Plan categories", "Part 6"); exs["invalid label"] += 1
                continue
            if (sx == "NA") != (sy == "NA"):
                n_pairs_na += 1
                na_pairs.append((var, p, x, y))
                add_excl(var, "", p, x, y, "NA_RETAINED_LITERAL", "N/A vs value: structural non-applicability NOT established; included in primary kappa as literal 'N/A' response (companion row excludes it)", "Decision 2/5 (D1c)"); exs["N/A vs value (kept as literal response in primary)"] += 1
                a.append(gx); b.append(gy); used.append(p)
                continue
            if sx == "NA" and sy == "NA":
                add_excl(var, "", p, x, y, "BOTH_NA", "Both coders N/A", "Plan"); exs["both N/A"] += 1
                continue
            a.append(gx); b.append(gy); used.append(p); a_v.append(gx); b_v.append(gy)
        # a_v only collects non-NA pairs; recompute to be consistent
        a_v = [gx for gx, gy in zip(a, b) if gx != NA_STR and gy != NA_STR]
        b_v = [gy for gx, gy in zip(a, b) if gx != NA_STR and gy != NA_STR]
        cats = sorted(set(a) | set(b))
        kap, bs, _, _ = run_kappa(f"{var}||primary", cats, a, b, False)
        vt = "Nominal, collapsed to Plan groups" if var in COLLAPSED else "Nominal"
        rec = make_record(row_id=nid("R"), tier="B", variable=var, vtype=vt,
                          method="Cohen's kappa" + (" on Plan collapse-map groups" if var in COLLAPSED else ""),
                          sample_n=19, both_present=raw_n, n_valid=len(a), n_excluded=19 - len(a),
                          exclusion_summary="; ".join(f"{k}: {v}" for k, v in exs.items()) or "none",
                          matches=sum(x == y for x, y in zip(a, b)), raw_n=raw_n, raw_matches=raw_m, freq=freq_text(a, b, cats),
                          notes=("Primary variant keeps N/A as a distinct observed response (Part 6: retain unmatched raw string); a companion row removes N/A pairs. " if n_pairs_na else "") +
                                ("Collapse map = Plan Collapse_Maps exactly; unmatched labels stay unmapped. " if var in COLLAPSED else ""))
        rec["pct"] = round(100 * rec["matches"] / len(a), 2) if a else None
        rec["raw_pct"] = round(100 * raw_m / raw_n, 2) if raw_n else None
        finish_kappa_record(rec, kap, bs, a, b)
        rec["cm_id"] = rec["row_id"]
        confusion[rec["row_id"]] = dict(variable=var + (" (groups)" if var in COLLAPSED else ""), cats=cats, matrix=conf_matrix(cats, a, b), c1_rows=True)
        records.append(rec)
        if n_pairs_na:
            cats2 = sorted(set(a_v) | set(b_v))
            kap2, bs2, _, _ = run_kappa(f"{var}||companion", cats2, a_v, b_v, False)
            rec2 = make_record(row_id=nid("R"), tier="B", variable=var, vtype=vt, method="Cohen's kappa (companion)",
                               variant="companion: valid Plan-category pairs only (N/A pairs removed)", sample_n=19, both_present=raw_n,
                               n_valid=len(a_v), n_excluded=19 - len(a_v), exclusion_summary=rec["exclusion_summary"] + "; plus N/A pairs removed",
                               matches=sum(x == y for x, y in zip(a_v, b_v)), raw_n=raw_n, raw_matches=raw_m, freq=freq_text(a_v, b_v, cats2),
                               notes="Companion analysis, reported next to the primary variant for transparency.")
            rec2["pct"] = round(100 * rec2["matches"] / len(a_v), 2) if a_v else None
            rec2["raw_pct"] = rec["raw_pct"]
            finish_kappa_record(rec2, kap2, bs2, a_v, b_v)
            rec2["cm_id"] = rec2["row_id"]
            confusion[rec2["row_id"]] = dict(variable=var + " (companion, N/A removed)", cats=cats2, matrix=conf_matrix(cats2, a_v, b_v), c1_rows=True)
            records.append(rec2)
        for p in primary:
            x = norm_str(C1[p][var]); y = norm_str(C2[p][var])
            gx, gy = map_group(var, x), map_group(var, y)
            if gx != gy:
                if NA_STR in (x, y):
                    typ = "N/A vs value (applicability)"
                elif (x not in nominal_valid and x is not None) or (y not in nominal_valid and y is not None):
                    typ = "Non-codebook / invalid label"
                else:
                    typ = "Substantive disagreement" + (" (after collapse)" if var in COLLAPSED else "")
                disagreements.append(dict(paper_id=p, variable=var, coder1=x, coder2=y, coder2_original="", type=typ, tier="B", kind="single"))
            elif var in COLLAPSED and x != y:
                disagreements.append(dict(paper_id=p, variable=var, coder1=x, coder2=y, coder2_original="", type="Within-group difference (agree after collapse)", tier="B", kind="collapsed-within"))

    # --- per-label multi (GenAI_Type, Eval_Type)
    multi_straddle = []
    for var, labs in MULTI_B.items():
        valid_pairs = []; exs = collections.Counter(); other_tokens = collections.Counter()
        for p in primary:
            x, y = C1[p][var], C2[p][var]
            sx = status_of(var, x, valid_set(var)); sy = status_of(var, y, valid_set(var))
            xs, ys = norm_str(x), norm_str(y)
            if var in S49_EIGHT and p == "S49":
                add_excl(var, "all labels", p, xs, ys, "DECISION7_S49", "S49 excluded from this Tier B analysis (non-codebook label)", "Decision 7"); exs["Decision 7 (S49)"] += 1; continue
            if sx == "NA" or sy == "NA":
                add_excl(var, "all labels", p, xs, ys, "NA_VS_VALUE", "N/A is not a label judgement and is not absence; pair left out of per-label kappas; kept in raw record", "Decision 2 (D1c)"); exs["N/A vs value"] += 1
                na_pairs.append((var, p, xs, ys)); continue
            toks1 = tokens(x) or []; toks2 = tokens(y) or []
            bad = [t for t in toks1 + toks2 if t not in valid_set(var)]
            if sx in ("blank", "Unclear") or sy in ("blank", "Unclear") or bad:
                add_excl(var, "all labels", p, xs, ys, "INVALID_LABEL" if bad else "MISSING", "Non-codebook token (%s) or missing; not mapped; not treated as absence" % ", ".join(bad), "Part 6"); exs["invalid/missing"] += 1; continue
            for t in toks1 + toks2:
                if t not in labs:
                    other_tokens[t] += 1
            valid_pairs.append((p, set(toks1), set(toks2)))
        for lab in labs:
            a = ["Yes" if lab in s1 else "No" for _, s1, _ in valid_pairs]; b = ["Yes" if lab in s2 else "No" for _, _, s2 in valid_pairs]
            p1 = a.count("Yes"); p2 = b.count("Yes"); sparse = p1 < 3 and p2 < 3; straddle = min(p1, p2) < 3 <= max(p1, p2)
            rec = make_record(row_id=nid("R"), tier="B", variable=var, label=lab, vtype="Multi-label (yes/no per label)",
                              method="% agreement only (sparse label)" if sparse else "Per-label Cohen's kappa", sample_n=19, both_present=19,
                              n_valid=len(a), n_excluded=19 - len(a), exclusion_summary="; ".join(f"{k}: {v}" for k, v in exs.items()) or "none",
                              matches=sum(x == y for x, y in zip(a, b)), pos1=p1, pos2=p2, freq=freq_text(a, b, ["Yes", "No"]),
                              notes="Only the Plan's main labels are analysed; other codebook labels in cells are ignored (counts: %s)." % (dict(other_tokens) or "none"))
            rec["pct"] = round(100 * rec["matches"] / len(a), 2); rec["raw_n"] = len(a); rec["raw_matches"] = rec["matches"]; rec["raw_pct"] = rec["pct"]
            rec["sparse"] = "Yes: positives <3 for both coders" if sparse else ("AMBIGUOUS threshold wording" if straddle else "No")
            if straddle:
                multi_straddle.append((var, lab, p1, p2))
            if sparse:
                rec["status"] = "% agreement only; kappa not calculated (Plan sparse-label rule)"; rec["target"] = "Not assessed against kappa target"
            else:
                kap, bs, _, _ = run_kappa(f"{var}|{lab}|", ["No", "Yes"], a, b, False)
                finish_kappa_record(rec, kap, bs, a, b)
                rec["cm_id"] = rec["row_id"]
                confusion[rec["row_id"]] = dict(variable=f"{var}: {lab}", cats=["No", "Yes"], matrix=conf_matrix(["No", "Yes"], a, b), c1_rows=True)
            records.append(rec)
        for p in primary:
            x, y = norm_str(C1[p][var]), norm_str(C2[p][var])
            if x != y:
                if p == "S49" and var in S49_EIGHT:
                    typ = "Non-codebook label (excluded, Decision 7)"
                elif NA_STR in (x, y):
                    typ = "N/A vs value (applicability)"
                elif any(t not in valid_set(var) for t in (tokens(x) or []) + (tokens(y) or [])):
                    typ = "Non-codebook / invalid label"
                else:
                    typ = "Label-set difference"
                disagreements.append(dict(paper_id=p, variable=var, coder1=x, coder2=y, coder2_original="", type=typ, tier="B", kind="multi"))

    # --- Q1-Q5
    for q in QCOLS:
        a = []; b = []
        for p in primary:
            x, y = norm_str(C1[p][q]), norm_str(C2[p][q])
            if x in (None, NA_STR, "Unclear") or y in (None, NA_STR, "Unclear"):
                add_excl(q, "", p, x, y, "MISSING_OR_NA", "missing/N/A", "Plan"); continue
            a.append(x); b.append(y)
            if x != y:
                disagreements.append(dict(paper_id=p, variable=q, coder1=x, coder2=y, coder2_original="", type="Binary item disagreement", tier="B", kind="single"))
        rec = make_record(row_id=nid("R"), tier="B", variable=q, vtype="Binary", method="% agreement only (Plan)", sample_n=19,
                          both_present=len(a), n_valid=len(a), n_excluded=19 - len(a), matches=sum(x == y for x, y in zip(a, b)),
                          freq=freq_text(a, b, ["1", "0"]), status="% agreement only", target="Not assessed (Plan: % agreement only; kappa unstable at near-ceiling prevalence)",
                          prevalence=prevalence_note(a, b))
        rec["pct"] = round(100 * rec["matches"] / len(a), 2); rec["raw_n"] = len(a); rec["raw_matches"] = rec["matches"]; rec["raw_pct"] = rec["pct"]
        records.append(rec)

    # ---------------- Coder 2 original vs normalized value for disagreements
    wo = openpyxl.load_workbook(paths["IRR_Coder2_Blind_Sheet_36.xlsx"], data_only=True)["Coding"]
    ho = [c.value for c in wo[1]]
    orig2 = {}
    for r in range(2, wo.max_row + 1):
        pid = wo.cell(r, ho.index("Paper_ID") + 1).value
        if pid:
            orig2[pid] = {h: wo.cell(r, i + 1).value for i, h in enumerate(ho)}
    for d in disagreements:
        v = d["variable"].split(":")[0]
        d["coder2_original"] = norm_str(orig2[d["paper_id"]].get(v)) if v in orig2[d["paper_id"]] else ""

    # ---------------- Variable classification
    classification = []
    for r in variables:
        var = r[0]
        classification.append(dict(variable=var, tier=r[1], papers=r[2], plan_type=r[3], plan_statistic=r[4], plan_categories=r[5], plan_note=r[6],
                                   analysis_treatment=("Linear-weighted kappa" if var in ORDINAL else "Per-label yes/no kappa (sparse labels: % agreement only)" if var in THEMES or var in MULTI_B else
                                                       "Cohen's kappa" if var in NOMINAL or var == "Study_Role" else "% agreement only")))
    classification.append(dict(variable="Agentic yes/no (derived)", tier="-", papers="sampling frame", plan_type="Derived", plan_statistic="not analysed", plan_categories="", plan_note="Only describes the sampling-frame stratification; original Agentic_Level categories are analysed.", analysis_treatment="Not used in reliability statistics"))

    # ---------------- Applicability assessments (analyst assessment of codebook definitions and PDF evidence)
    EV = {
        "S92": "PDF p.4 (printed p.37): four lessons with 3D models and two lessons with 360-degree images; ChatGPT-3.5 used in two lessons to generate language exercises (Fig. 1 shows prompt/exercise); PDF p.5 (printed p.38): foreign students invited as beta testers, 8 of 25 present opted in, functionality/content validity evaluated, progress monitored via interactions, planned class divisions of the actual experiment not carried out; PDF p.3 (printed p.36): EON-XR assistant described.",
        "C20": "PDF p.4 (printed p.29) Sec. 5.1: 60 subjects, Group A (traditional terminal) / Group B (immersive terminal), 30 each, Unity 3D simulation, BIM-based Daxing airport environment, HRV/eye-tracking and questionnaires; PDF p.5 (printed p.30): Table 3 comparisons; the text layer of PDF p.5 does not expose the Figure 2 data-source statement (n=1000 per researcher digest, not re-verified here). No real-world deployment data found in the text layer (terms 'real-world/real world' absent).",
        "S49": "PDF p.1 abstract: LLM 'System 1', symbolic logic 'System 2', decentralized multi-blockchain memory; PDF p.8 Fig. 1 cognitive loop and timing tables; PDF p.17: HotpotQA (113k Wikipedia QA), CPU-based Ollama/DeepSeek comparison, 54.0% exact match, 30 tasks. Full-text search of all 23 pages: no occurrence of education, student, teaching, instruction or learner.",
    }
    applic_rows = [
        ("S92", "GenAI_Type", "LLM-text", NA_STR, "Applicable", "Codebook GenAI_Type: LLM-text = a large language model generates text. ChatGPT-3.5 generated exercises (PDF p.4). N/A is not a GenAI_Type codebook value.", "Not structural non-applicability: pair NOT excluded as inapplicable; per-label kappas leave the pair out because N/A is not a label judgement (not absence)."),
        ("S92", "Multimodal", "No", NA_STR, "Applicable", "The GenAI component (ChatGPT prompt and output) is textual (PDF p.4); the surrounding XR platform's media do not by themselves make the GenAI model multimodal. A Yes/No judgement is possible.", "Not structural non-applicability; N/A kept as distinct literal response in primary kappa; companion row removes it."),
        ("S92", "Agentic_Level", "Conversational-only", NA_STR, "Applicable", "A GenAI component exists, so an Agentic_Level (None / Conversational-only / Agentic) can be assigned; the paper describes ChatGPT generating exercises with no described agentic features. The value itself is not assessed here.", "Not structural non-applicability; ordinal: no weight for N/A, pair excluded from weighted kappa, kept in raw record."),
        ("S92", "Capability_Evidence", "User-tested", NA_STR, "Applicable", "Testing is described (PDF p.5: 8 student beta testers evaluating functionality and content validity); a Capability_Evidence level applies. The planned controlled comparison was not carried out.", "Not structural non-applicability; ordinal: pair excluded from weighted kappa, kept in raw record."),
        ("S92", "Arch_Pattern", "Generative-content-pipeline", NA_STR, "Applicable", "ChatGPT exercise generation inside the EON-XR course (PDF p.4) is a system component whose pattern can be coded; N/A is not an Arch_Pattern codebook value.", "Not structural non-applicability; literal 'N/A' kept as its own group (unmapped) in primary kappa; companion removes it."),
        ("S92", "Closed_Loop", "No", NA_STR, "Applicable", "A system with a GenAI component exists; Closed_Loop (No / Partial / Full / Unclear) can be assigned. The digest and PDF text do not describe a perceive-adapt loop; the value itself is not assessed here.", "Not structural non-applicability; ordinal: pair excluded from weighted kappa, kept in raw record."),
        ("C20", "Evidence_Grade", "E2", NA_STR, "Applicable (codebook has no N/A grade)", "The paper reports a simulation-based comparative participant study (PDF pp.4-5). Evidence_Grade is a separate scale from Capability_Evidence. Control-comparison alone does not establish User-tested or a higher grade (researcher decision). The E-grade definitions are learner/teacher-based while the participants are airport passengers: a codebook-definition question is logged, not resolved.", "Not structural non-applicability; ordinal: pair excluded from weighted kappa; kept in raw record. Both original values preserved."),
        ("S49", "Instructional_Role", NA_STR, "Non-instructional-technical", "Applicable", "The codebook value Non-instructional-technical covers an AI technical component with no teaching function, which matches the paper (PDF pp.1, 8, 17 and the full-text search). Coder 1's N/A is a distinct response and is not equated with it.", "Not structural non-applicability; Plan collapse map: Coder 2 -> 'Technical / other'; Coder 1 N/A stays unmapped literal 'N/A'."),
        ("S49", "Edu_Level", NA_STR, "Not-reported", "Applicable", "Codebook Edu_Level: Not-reported = level not stated. The paper reports no learner population or education level (full-text search). N/A, Not-reported and None are distinct.", "Not structural non-applicability; literal 'N/A' kept as its own category in primary kappa; companion removes it."),
    ]
    applic = [dict(paper_id=a[0], variable=a[1], coder1=a[2], coder2=a[3], determination=a[4], rationale=a[5], treatment=a[6], evidence=EV[a[0]]) for a in applic_rows]

    # ---------------- Sensitivity summary & overall
    kinds = collections.Counter()
    for r in records:
        if r["variant"] == "primary" or r["variant"].startswith("companion"):
            kinds[r["method"].split(" (")[0] if r["method"].startswith("Cohen") else r["method"]] += 0
    n_nominal_kappa = sum(1 for r in records if r["kappa"] is not None and "Linear" not in r["method"] and r["variant"] == "primary" and r["tier"] in ("A", "B"))
    summary = dict(
        records=len(records),
        primary_records=sum(1 for r in records if r["variant"] == "primary"),
        companion_records=sum(1 for r in records if r["variant"].startswith("companion")),
        weighted=sum(1 for r in records if "Linear" in r["method"]),
        cohen_nominal_variable=sum(1 for r in records if r["method"].startswith("Cohen") and r["variant"] == "primary"),
        per_label_kappa=sum(1 for r in records if r["method"] == "Per-label Cohen's kappa"),
        pct_only_sparse=sum(1 for r in records if r["method"].startswith("% agreement only (sparse")),
        pct_only_plan=sum(1 for r in records if r["method"] == "% agreement only (Plan)"),
        undefined_kappa=sum(1 for r in records if r["kappa"] is None and r["method"] not in ("% agreement only (Plan)",) and not r["method"].startswith("% agreement only (sparse")),
        total_undefined_reps=sum((r["reps_undef"] or 0) for r in records),
        total_requested_reps=sum((r["reps_req"] or 0) for r in records),
        rows_with_undefined_reps=sum(1 for r in records if (r["reps_undef"] or 0) > 0),
        exclusions=len(exclusions),
        theme_straddle=theme_straddle, multi_straddle=multi_straddle,
    )
    jr = dict(integrity=integ, align_checks=checks, records=records, exclusions=exclusions, confusion=confusion,
              disagreements=disagreements, applicability=applic, sensitivity=sens_summary, classification=classification,
              summary=summary, collapse_maps=cmaps, template=template, seed=SEED, nboot=NBOOT,
              environment=dict(python=sys.version, numpy=np.__version__, openpyxl=openpyxl.__version__, platform=platform.platform(),
                               script_sha256=sha256(__file__), run_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")),
              primary_ids=primary, analysis_set_themes=analysis_set, na_pairs=[list(x) for x in na_pairs])
    json.dump(jr, open(res_dir / "results.json", "w", encoding="utf-8"), indent=1, default=str)
    write_workbook(jr, res_dir / "IRR_Results_Preconsensus.xlsx")
    print(json.dumps(summary, indent=1, default=str))

# --------------------------------------------------------------------------- workbook writer
def write_workbook(jr, out):
    HF = Font(bold=True, color="FFFFFF"); FILL = PatternFill("solid", fgColor="1F3864"); WRAP = Alignment(wrap_text=True, vertical="top")
    wb = openpyxl.Workbook(); wb.remove(wb.active)
    def sheet(name, header, rows, widths=None):
        ws = wb.create_sheet(name[:31]); ws.append(header)
        for r in rows:
            ws.append(["" if v is None else v for v in r])
        for c in ws[1]:
            c.font = HF; c.fill = FILL; c.alignment = WRAP
        for i, h in enumerate(header, 1):
            ws.column_dimensions[L(i)].width = (widths[i - 1] if widths else min(max(12, len(str(h)) + 2), 40))
        for row in ws.iter_rows(min_row=2):
            for c in row:
                c.alignment = WRAP
        ws.freeze_panes = "A2"
        if ws.max_row > 1:
            ws.auto_filter.ref = ws.dimensions
        return ws
    R = jr["records"]; S = jr["summary"]
    sheet("README", ["Item", "Content"], [
        ["Title", "IRR pre-consensus results: 36-paper IRR sample, Coder 1 vs Coder 2 (normalized working copy)"],
        ["Status", "Pre-consensus reliability only. These values are NOT consensus values. Computed by IRR_Analysis.py from the original independent coder values."],
        ["Data", "Coder 1 original; Coder 2 normalized copy (30 leading-newline cells trimmed; originals unchanged)."],
        ["Method", "Cohen's kappa (nominal), linear-weighted kappa on the Plan ordinal scales, per-label yes/no kappa for multi-label fields, % agreement only for sparse labels and Q1-Q5. 2,000 paired percentile bootstrap replicates, seed " + str(jr["seed"]) + "."],
        ["Sample", "36 papers (19 Primary, 12 Secondary, 5 Conceptual) for Tier A; the 19 papers both coders code as Primary for Tier B."],
        ["Denominators", "Every row reports its own valid n. Valid-pair n (used for kappa) differs from the raw all-pairs n (N/A and non-codebook pairs included as literal non-matches)."],
        ["Interpretation", "Plan target kappa >= 0.61. Point estimates are not described as acceptable on their own; CI, prevalence and n are reported."],
        ["Sheets", ", ".join(["Summary", "Variable_Classification", "Primary_Results", "Detailed_Results", "Agreement", "Cohen_Kappa", "Weighted_Kappa", "Bootstrap_CI", "Category_Frequencies", "Confusion_Matrices", "Sparse_Label_Results", "Applicability_Analysis", "Exclusion_Register", "S49_Sensitivity", "Disagreements", "Input_Integrity", "Reproducibility"])],
    ], [22, 150])
    summ = [
        ["Result rows (all variants)", S["records"]], ["Primary-variant rows", S["primary_records"]], ["Companion rows", S["companion_records"]],
        ["Weighted-kappa results", S["weighted"]], ["Variable-level Cohen's kappa results (Study_Role + nominal)", S["cohen_nominal_variable"]],
        ["Per-label kappa results", S["per_label_kappa"]], ["Agreement-only: sparse labels", S["pct_only_sparse"]], ["Agreement-only: Q1-Q5", S["pct_only_plan"]],
        ["Kappa undefined (point estimate)", S["undefined_kappa"]], ["Bootstrap replicates requested (all rows with CI)", S["total_requested_reps"]],
        ["Undefined bootstrap replicates (all rows)", S["total_undefined_reps"]], ["Rows with >=1 undefined replicate", S["rows_with_undefined_reps"]],
        ["Exclusion-register entries", S["exclusions"]], ["Input integrity", "PASS" if jr["integrity"]["pass"] else "FAIL"],
    ]
    sheet("Summary", ["Metric", "Value"], summ, [60, 24])
    sheet("Variable_Classification", ["Variable", "Tier", "Papers", "Plan type", "Plan statistic", "Plan categories", "Plan note", "Analysis treatment"],
          [[c["variable"], c["tier"], c["papers"], c["plan_type"], c["plan_statistic"], c["plan_categories"], c["plan_note"], c["analysis_treatment"]] for c in jr["classification"]], [24, 6, 12, 14, 40, 60, 40, 44])
    cols = ["row_id", "tier", "variable", "label", "vtype", "method", "variant", "sample_n", "both_present", "n_valid", "n_excluded", "exclusion_summary", "matches", "pct",
            "raw_n", "raw_matches", "raw_pct", "kappa", "ci_lo", "ci_hi", "reps_req", "reps_valid", "reps_undef", "undef_pct", "ci_stability", "pos1", "pos2", "sparse", "status", "target", "prevalence", "freq", "notes"]
    heads = ["Row_ID", "Tier", "Variable", "Label", "Variable type", "Method", "Variant", "Sample n (variable scope)", "Both coders present n", "Valid paired n", "Excluded n", "Exclusions", "Exact matches (valid pairs)",
             "% agreement (valid pairs)", "Raw all-pairs n", "Raw matches", "Raw % (all pairs, literal)", "Kappa", "CI lower", "CI upper", "Requested reps", "Valid reps", "Undefined reps", "Undefined %", "CI stability",
             "Positives C1", "Positives C2", "Sparse label", "Statistic status", "Target 0.61 status", "Prevalence note", "Category freq (C1/C2)", "Notes"]
    widths = [8, 5, 20, 30, 20, 30, 24, 10, 10, 10, 9, 40, 10, 10, 9, 9, 10, 9, 9, 9, 9, 9, 9, 9, 28, 8, 8, 24, 36, 48, 36, 40, 60]
    def tab(name, rows_):
        sheet(name, heads, [[r[c] for c in cols] for r in rows_], widths)
    tab("Primary_Results", [r for r in R])
    tab("Detailed_Results", R)
    sheet("Agreement", ["Row_ID", "Variable", "Label", "Variant", "Valid paired n", "Exact matches", "% agreement (valid pairs)", "Raw all-pairs n", "Raw matches", "Raw % (all pairs)", "Note"],
          [[r["row_id"], r["variable"], r["label"], r["variant"], r["n_valid"], r["matches"], r["pct"], r["raw_n"], r["raw_matches"], r["raw_pct"], r["exclusion_summary"]] for r in R], [8, 22, 30, 24, 10, 10, 12, 10, 10, 10, 60])
    ck = ["row_id", "variable", "label", "variant", "n_valid", "pct", "kappa", "ci_lo", "ci_hi", "reps_valid", "reps_undef", "undef_pct", "ci_stability", "target", "prevalence"]
    ch = ["Row_ID", "Variable", "Label", "Variant", "Valid paired n", "% agreement", "Cohen's kappa", "CI lower", "CI upper", "Valid reps", "Undefined reps", "Undefined %", "CI stability", "Target status", "Prevalence"]
    cw = [8, 22, 30, 28, 10, 10, 10, 10, 10, 9, 9, 9, 30, 50, 36]
    sheet("Cohen_Kappa", ch, [[r[c] for c in ck] for r in R if r["kappa"] is not None or r["method"].startswith(("Cohen", "Per-label"))] if False else
          [[r[c] for c in ck] for r in R if (r["method"].startswith("Cohen") or r["method"] == "Per-label Cohen's kappa")], cw)
    sheet("Weighted_Kappa", ch, [[r[c] for c in ck] for r in R if "Linear" in r["method"]], cw)
    sheet("Bootstrap_CI", ["Row_ID", "Variable", "Label", "Variant", "Kappa", "Requested reps", "Valid reps", "Undefined reps", "Undefined %", "CI lower (2.5th pct)", "CI upper (97.5th pct)", "Stability flag", "Seed", "Resampling unit"],
          [[r["row_id"], r["variable"], r["label"], r["variant"], r["kappa"], r["reps_req"], r["reps_valid"], r["reps_undef"], r["undef_pct"], r["ci_lo"], r["ci_hi"], r["ci_stability"], jr["seed"], "paired papers (same indices for both coders)"] for r in R if r["reps_req"]], [8, 22, 30, 28, 9, 9, 9, 9, 9, 12, 12, 40, 7, 34])
    sheet("Category_Frequencies", ["Row_ID", "Variable", "Label", "Variant", "Category counts C1/C2 (valid pairs)"], [[r["row_id"], r["variable"], r["label"], r["variant"], r["freq"]] for r in R], [8, 22, 30, 28, 120])
    cmrows = []
    for rid_, c in jr["confusion"].items():
        cats = c["cats"]
        cmrows.append([rid_, c["variable"], "rows = Coder 1 / columns = Coder 2"] + [""] * 0)
        cmrows.append(["", "", ""] + cats)
        for i, cat in enumerate(cats):
            cmrows.append(["", "", cat] + c["matrix"][i])
    wsx = sheet("Confusion_Matrices", ["Row_ID", "Variable", "Coder 1 \\ Coder 2"] + [f"c{i}" for i in range(1, 12)], cmrows, [8, 34, 34] + [14] * 11)
    sheet("Sparse_Label_Results", ["Row_ID", "Variable", "Label", "Positives C1", "Positives C2", "Valid paired n", "% agreement", "Raw matches", "Status"],
          [[r["row_id"], r["variable"], r["label"], r["pos1"], r["pos2"], r["n_valid"], r["pct"], r["matches"], r["status"]] for r in R if r["method"].startswith("% agreement only (sparse")], [8, 22, 34, 10, 10, 10, 10, 10, 60])
    sheet("Applicability_Analysis", ["Paper_ID", "Variable", "Coder 1", "Coder 2", "Determination", "Rationale (codebook + PDF evidence)", "Treatment in analysis", "PDF evidence (pages)"],
          [[a["paper_id"], a["variable"], a["coder1"], a["coder2"], a["determination"], a["rationale"], a["treatment"], a["evidence"]] for a in jr["applicability"]], [8, 20, 24, 24, 24, 80, 70, 90])
    sheet("Exclusion_Register", ["Variable", "Label", "Paper_ID", "Coder 1 value", "Coder 2 value", "Code", "Reason", "Decision basis"],
          [[e["variable"], e["label"], e["paper_id"], e["coder1"], e["coder2"], e["code"], e["reason"], e["decision"]] for e in jr["exclusions"]], [22, 14, 9, 36, 36, 22, 80, 40])
    se = jr["sensitivity"]
    rows_s = [["Primary (S49 pair excluded)", "-", se["primary_n"], "", se["primary_kappa"], "", "", "", "", "", ""]]
    for s in se["scenarios"]:
        rows_s.append([s["scenario"], s["position"], s["n"], s["pct"], s["kappa"], s["lo"], s["hi"], s["valid"], s["undefined"], s["undef_pct"], s["stability"]])
    rows_s.append(["Hypothetical minimum kappa", "", "", "", se["kappa_min"], "", "", "", "", "", ""])
    rows_s.append(["Hypothetical maximum kappa", "", "", "", se["kappa_max"], "", "", "", "", "", ""])
    rows_s.append(["Note", se["note"], "", "", "", "", "", "", "", "", ""])
    sheet("S49_Sensitivity", ["Scenario", "Placement", "Valid paired n", "% agreement", "Weighted kappa", "CI lower", "CI upper", "Valid reps", "Undefined reps", "Undefined %", "Stability"], rows_s, [56, 22, 10, 10, 10, 10, 10, 9, 9, 9, 34])
    sheet("Disagreements", ["Paper_ID", "Variable", "Coder 1", "Coder 2 (normalized)", "Coder 2 (original)", "Type", "Tier"],
          [[d["paper_id"], d["variable"], d["coder1"], d["coder2"], d["coder2_original"], d["type"], d["tier"]] for d in jr["disagreements"]], [9, 34, 40, 40, 40, 40, 6])
    ir = [[f["file"], f["path"], f["md5"], f["sha256"], f["expected_md5"], f["match"]] for f in jr["integrity"]["files"]]
    ir.append([]); ir += [[c[0], c[1]] for c in jr["integrity"]["checks"]]; ir.append([]); ir += [[c[0], c[1], c[2]] for c in jr["align_checks"]]
    ir.append([]); ir.append(["Normalization row check", "Paper_ID", "Column", "Cell", "Leading chars removed", "Status"])
    ir += [[n["log_id"], n["paper_id"], n["column"], n["cell"], n["leading_removed"], n["status"]] for n in jr["integrity"]["norm_rows"]]
    sheet("Input_Integrity", ["File / check", "Path / result", "MD5 / detail", "SHA256", "Expected MD5", "Match"], ir, [60, 70, 40, 70, 36, 10])
    env = jr["environment"]
    sheet("Reproducibility", ["Item", "Value"], [["Random seed", jr["seed"]], ["Bootstrap replicates", jr["nboot"]], ["CI method", "paired percentile (2.5th/97.5th) over valid replicates"], ["Weighting", "linear, fixed Plan scale"], ["Python", env["python"]], ["numpy", env["numpy"]], ["openpyxl", env["openpyxl"]], ["Platform", env["platform"]], ["Script SHA256", env["script_sha256"]], ["Run (UTC)", env["run_utc"]], ["Command", "python -I Analysis/IRR_Analysis.py --root <IRR_Project>"]], [30, 120])
    wb.save(out)

if __name__ == "__main__":
    main()
