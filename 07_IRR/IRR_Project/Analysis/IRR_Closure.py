#!/usr/bin/env python
"""
IRR_Closure.py - closes the pre-consensus statistical phase WITHOUT recomputing the baseline statistics.

It (1) records and re-checks the SHA256 of the immutable baseline files, (2) writes Results/IRR_Results_Addendum.xlsx
(N/A treatment, literal raw agreement, non-codebook impact, Rule 9 trigger table), (3) writes Reports/IRR_Closure_Addendum.docx and
Remediation/IRR_Rule9_Remediation_Plan.docx, (4) updates the decision log and codebook clarification log (previous versions archived),
(5) appends a closure section to the manifest, regenerates SHA256_inventory.txt and the ZIP.
The only new numbers are literal-string raw agreement counts (a documented methodological correction requested by the researcher)
and descriptive frame counts used to size the remediation sample. No kappa is recalculated.

Usage: python -I IRR_Closure.py [--root <IRR_Project>]
"""
import argparse, collections, datetime, hashlib, json, os, shutil, zipfile
from pathlib import Path
import openpyxl
import docx
from docx.shared import Pt
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter as L

BASELINE = ["Results/IRR_Results_Preconsensus.xlsx", "Results/results.json", "Results/IRR_Verification.json", "Reports/IRR_Report_Preconsensus.docx",
            "Analysis/IRR_Analysis.py", "Analysis/IRR_Verify.py", "Analysis/IRR_Package_Builder.py", "Disagreement_Resolution/IRR_Disagreement_Resolution.xlsx",
            "Original_Inputs/IRR_Plan_36.xlsx", "Original_Inputs/IRR_Coder1_Sheet_36.xlsx", "Original_Inputs/IRR_Coder2_Blind_Sheet_36.xlsx",
            "Normalized_Working/IRR_Coder2_Blind_Sheet_36_Normalized.xlsx", "Normalized_Working/IRR_Coder2_Normalization_Log.xlsx"]
ORDINAL = ["Evidence_Grade", "Capability_Evidence", "Closed_Loop", "Agentic_Level"]
NOMINAL = ["Multimodal", "Theory_Grounding", "Claim_Supported", "Eval_Design", "Comparison_Type", "Domain", "Edu_Level", "Arch_Pattern", "Instructional_Role"]
MULTI = ["GenAI_Type", "Eval_Type"]
HF = Font(bold=True, color="FFFFFF"); FILL = PatternFill("solid", fgColor="1F3864"); WRAP = Alignment(wrap_text=True, vertical="top")

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def md5(p): return hashlib.md5(open(p, "rb").read()).hexdigest()

def write_xlsx(path, sheets):
    wb = openpyxl.Workbook(); wb.remove(wb.active)
    for name, header, rows, w in sheets:
        ws = wb.create_sheet(name[:31]); ws.append(header)
        for r in rows: ws.append(["" if v is None else v for v in r])
        for c in ws[1]: c.font = HF; c.fill = FILL; c.alignment = WRAP
        for i, x in enumerate(w, 1): ws.column_dimensions[L(i)].width = x
        for row in ws.iter_rows(min_row=2):
            for c in row: c.alignment = WRAP
        ws.freeze_panes = "A2"
        if ws.max_row > 1: ws.auto_filter.ref = ws.dimensions
    wb.save(path)

def load_coding(p):
    ws = openpyxl.load_workbook(p, data_only=True)["Coding"]
    h = [c.value for c in ws[1]]
    return h, {r[h.index("Paper_ID")]: dict(zip(h, r)) for r in ws.iter_rows(min_row=2, values_only=True) if r[h.index("Paper_ID")]}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--root", default=None); args = ap.parse_args()
    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    today = datetime.date.today().isoformat()
    (root / "Remediation").mkdir(exist_ok=True); (root / "Decision_Logs/Archive").mkdir(exist_ok=True)
    base_before = {b: sha(root / b) for b in BASELINE}
    J = json.load(open(root / "Results/results.json", encoding="utf-8"))
    R = J["records"]
    H1, C1 = load_coding(root / "Original_Inputs/IRR_Coder1_Sheet_36.xlsx")
    H2, C2 = load_coding(root / "Normalized_Working/IRR_Coder2_Blind_Sheet_36_Normalized.xlsx")
    cbws = openpyxl.load_workbook(root / "Original_Inputs/IRR_Coder1_Sheet_36.xlsx", data_only=True)["Codebook_extract"]
    cb = collections.defaultdict(dict)
    for r in cbws.iter_rows(min_row=2, values_only=True):
        if r[0] and r[1]: cb[r[0]][str(r[1]).strip()] = (r[2], r[3], r[4])
    prim = J["primary_ids"]
    s = lambda v: None if v is None else str(v)
    def toks(v): return [t.strip() for t in str(v).split(";") if t.strip()]
    def valid_text(var, v):
        if v is None: return "blank"
        v = str(v).strip()
        if v == "N/A": return "N/A (not a codebook value)"
        ts = toks(v) if var in ("Limitation_Theme", "Future_Theme", "GenAI_Type", "Eval_Type") else [v]
        bad = [t for t in ts if t not in cb[var]]
        return "codebook-valid" if not bad else "NON-CODEBOOK: " + "; ".join(bad)

    # ------------------------------------------------------------ 1. N/A treatment table
    rec = lambda var, variant="primary", label="": [r for r in R if r["variable"] == var and r["variant"].startswith(variant) and r["label"] == label]
    nap = collections.defaultdict(list)
    for var, pid, x, y in J["na_pairs"]: nap[var].append(pid)
    na_rows = []
    for var in ["Multimodal", "Edu_Level", "Arch_Pattern", "Instructional_Role"]:
        p, c = rec(var)[0], rec(var, "companion")[0]
        na_rows.append([var, "Nominal (literal N/A kept as a response category)", p["n_valid"], p["pct"], p["kappa"], f"{p['ci_lo']} to {p['ci_hi']}", c["n_valid"], c["pct"], c["kappa"], f"{c['ci_lo']} to {c['ci_hi']}", len(nap[var]), ", ".join(sorted(nap[var])), "Primary = response-level kappa with literal N/A; companion = N/A pairs excluded (sensitivity)."])
    for var in ORDINAL:
        p = rec(var)[0]
        na_rows.append([var, "Ordinal (N/A has no ordinal position)", p["n_valid"], p["pct"], p["kappa"], f"{p['ci_lo']} to {p['ci_hi']}", "", "", "", "", len(nap[var]), ", ".join(sorted(nap[var])) or "none", "N/A-versus-substantive pairs excluded from weighted kappa and reported as disagreements; valid ordered-pair n shown. No ordinal N/A sensitivity (not approved)."])
    g = rec("GenAI_Type", label="LLM-text")[0]
    na_rows.append(["GenAI_Type (per label)", "Multi-label (N/A is not absence)", g["n_valid"], "see per-label rows", "see per-label rows", "", "", "", "", "", len(nap["GenAI_Type"]), ", ".join(sorted(nap["GenAI_Type"])), "S92 Coder 2 N/A kept out of all three per-label kappas; original disagreement preserved in the raw record."])
    na_hdr = ["Variable", "Treatment", "Primary valid n", "Primary % agreement", "Primary kappa (baseline)", "Primary 95% CI", "Companion valid n", "Companion % agreement", "Companion kappa", "Companion 95% CI", "N/A-vs-value pairs (count)", "Paper_IDs", "Note"]

    # ------------------------------------------------------------ 2. literal raw agreement
    raw_rows = []
    for var in ORDINAL + NOMINAL + MULTI:
        n = m = nv = 0; setm = 0; nc_pairs = []
        for p in prim:
            x, y = s(C1[p][var]), s(C2[p][var])
            if x is None or y is None: continue
            n += 1; m += int(x == y)
            if var in MULTI: setm += int(set(toks(x)) == set(toks(y)))
            vx, vy = valid_text(var, x), valid_text(var, y)
            if vx.startswith("NON-CODEBOOK") or vy.startswith("NON-CODEBOOK"): nc_pairs.append(p)
        base = rec(var)[0] if var in ORDINAL + NOMINAL else None
        raw_rows.append([var, n, m, round(100 * m / n, 2) if n else None, (setm if var in MULTI else ""), (round(100 * setm / n, 2) if var in MULTI and n else ""),
                         (base["raw_matches"] if base else ""), (base["raw_pct"] if base else ""), len(nc_pairs), ", ".join(nc_pairs),
                         "Literal exact string match of the stored cell values (Coder 2 normalized). A pair with identical non-codebook strings would count as agreement; validity is reported separately." +
                         (" Baseline raw column compared Plan collapse-map groups; for this data the literal and group-based counts are numerically identical." if var in ("Arch_Pattern", "Instructional_Role") else "")])
    raw_hdr = ["Variable", "Both-present pairs", "Literal exact matches", "Literal % agreement", "Set-equal matches (multi-label)", "Set-equal %", "Baseline raw matches", "Baseline raw %", "Pairs with a non-codebook value", "Paper_IDs", "Note"]

    # ------------------------------------------------------------ 3. non-codebook impact
    nc_rows = []
    nvalid = {r["variable"]: r["n_valid"] for r in R if r["variant"] == "primary"}
    for e in J["exclusions"]:
        if e["code"] not in ("DECISION7_S49", "INVALID_LABEL", "NONCODEBOOK_THEME"): continue
        var = e["variable"]
        if var in ("Limitation_Theme", "Future_Theme"):
            tr = "Theme pair excluded from every per-label kappa/agreement for this theme variable; unmapped labels not treated as absence"
            imp = "Tier A themes: n 36 -> 33 for each label (labels analysed: %d)" % len([r for r in R if r["variable"] == var])
            v1, v2 = valid_text(var, e["coder1"]), valid_text(var, e["coder2"])
        else:
            tr = {"DECISION7_S49": "Excluded from this analysis by Decision 7 (S49 non-codebook labels); S49 retained elsewhere", "INVALID_LABEL": "Invalid Coder 2 label preserved; pair left out of this variable's kappa (no mapping)"}[e["code"]]
            nv_ = [r["n_valid"] for r in R if r["variable"] == var and r["variant"] == "primary"]
            imp = f"Tier B valid n = {nv_[0] if nv_ else '?'} of 19" + (" (per-label rows)" if var in MULTI else "")
            v1, v2 = valid_text(var, e["coder1"]), valid_text(var, e["coder2"])
        literal = "literal strings identical" if e["coder1"] == e["coder2"] else "literal strings differ (raw mismatch)"
        nc_rows.append([e["paper_id"], var, e["coder1"], e["coder2"], v1, v2, tr, imp, literal, e["decision"]])
    nc_hdr = ["Paper_ID", "Variable", "Coder 1 original value", "Coder 2 value (normalized)", "Coder 1 validity", "Coder 2 validity", "Current treatment", "Denominator impact", "Raw literal outcome", "Decision basis"]

    # ------------------------------------------------------------ 4. Rule 9 trigger
    trig = []
    for lab in ("Usability-perception", "Qualitative"):
        r = [x for x in R if x["variable"] == "Eval_Type" and x["label"] == lab][0]
        cm = J["confusion"][r["cm_id"]]["matrix"]
        trig.append([lab, r["n_valid"], r["pos1"], r["pos2"], r["matches"], r["pct"], r["kappa"], r["ci_lo"], r["ci_hi"], r["reps_undef"], f"No/No {cm[0][0]}; C1 No & C2 Yes {cm[0][1]}; C1 Yes & C2 No {cm[1][0]}; Yes/Yes {cm[1][1]}", "Plan Rule 9 trigger (point estimate < 0.61, unrounded)"])
    trig_hdr = ["Label", "Valid n", "Positives C1", "Positives C2", "Matches", "% agreement", "Kappa (baseline, unchanged)", "CI lower", "CI upper", "Undefined reps", "Confusion (rows Coder 1, cols Coder 2)", "Status"]
    write_xlsx(root / "Results/IRR_Results_Addendum.xlsx", [
        ("README", ["Item", "Content"], [["Status", "Addendum to the immutable pre-consensus baseline. No kappa or CI was recomputed. Baseline files are unchanged (SHA256 recorded in Manifests)."],
            ["Adds", "N/A treatment table; literal-string raw agreement (documented correction); non-codebook impact table; Rule 9 trigger table."],
            ["Date", today]], [20, 140]),
        ("NA_Treatment", na_hdr, na_rows, [24, 36, 10, 10, 10, 16, 10, 10, 10, 16, 10, 24, 80]),
        ("Raw_Literal_Agreement", raw_hdr, raw_rows, [24, 10, 10, 10, 12, 10, 10, 10, 12, 30, 90]),
        ("NonCodebook_Impact", nc_hdr, nc_rows, [9, 22, 36, 36, 30, 30, 60, 44, 28, 40]),
        ("Rule9_Trigger", trig_hdr, trig, [22, 8, 9, 9, 9, 9, 12, 9, 9, 9, 52, 36]),
    ])

    # ------------------------------------------------------------ 5. Rule 9 remediation plan (docx)
    d = docx.Document(); d.styles["Normal"].font.name = "Calibri"; d.styles["Normal"].font.size = Pt(10.5)
    def table(doc, header, rows, size=8.5):
        t = doc.add_table(rows=1, cols=len(header)); t.style = "Table Grid"
        for i, h in enumerate(header):
            c = t.rows[0].cells[i]; c.text = ""; rr = c.paragraphs[0].add_run(h); rr.bold = True; rr.font.size = Pt(size)
        for row in rows:
            cells = t.add_row().cells
            for i, v in enumerate(row):
                cells[i].text = ""; rr = cells[i].paragraphs[0].add_run("" if v is None else str(v)); rr.font.size = Pt(size)
    # frame counts (descriptive only)
    wb = openpyxl.load_workbook(root.parent.parent / "01_Data/02_Working/SLR_Master_Workbook_PartA_Verified_v1.xlsx", read_only=True, data_only=True)
    rows_ = list(wb["Coding"].iter_rows(values_only=True)); HH = list(rows_[0]); ix = {n: i for i, n in enumerate(HH) if n}
    primw = [r for r in rows_[1:] if r[0] and r[ix["Study_Role"]] == "Primary"]
    irrset = set(C1)
    excl_ids = {"C19", "C42", "C58", "S40", "S95"}
    frame = [r for r in primw if r[0] not in irrset and r[0] not in excl_ids]
    tcount = collections.Counter(); nonval = 0
    for r in frame:
        ts = [t.strip() for t in str(r[ix["Eval_Type"]]).split(";")]
        for t in ts: tcount[t] += 1
        if any(t not in cb["Eval_Type"] for t in ts): nonval += 1
    nonids = sorted(r[0] for r in primw if any(t.strip() not in cb["Eval_Type"] for t in str(r[ix["Eval_Type"]]).split(";")))
    allnon = len(nonids)
    non_in_irr = sorted(set(nonids) & irrset)
    qual = sum(1 for r in frame if "Qualitative" in str(r[ix["Eval_Type"]])); notqual = len(frame) - qual
    d.add_heading("Plan Rule 9 Remediation Proposal: Eval_Type", 0)
    d.add_paragraph("Status: PROPOSAL for researcher approval. No recoding has started; no Paper_IDs have been chosen; no sampling procedure has been executed. The pre-consensus baseline results are preserved unchanged. Date: %s." % today)
    d.add_heading("1. Trigger", 1)
    d.add_paragraph("IRR Plan, Rule 9: \"Target: kappa of at least 0.61 (substantial) for every variable. Below that: sharpen the codebook rule, re-code that variable for all papers, and second-code a fresh sample for it.\" Two Eval_Type label-level estimates are below 0.61 on their unrounded value (0.6087). The instruction is applied as written and is not waived.")
    table(d, trig_hdr, trig)
    d.add_paragraph("Note: all other point estimates are at or above 0.61, so Rule 9 is triggered only for Eval_Type. Nine estimates have a bootstrap lower bound below 0.61 (see the baseline report); these are not Rule 9 triggers under the Plan's point-estimate wording, but they are reported as imprecise.")
    d.add_heading("2. Disagreements contributing to each low kappa", 1)
    d.add_paragraph("The five papers below are the only Eval_Type label-level disagreements for these two labels (valid n = 18; S49 excluded). Coder values come from the independent coder sheets. The evidence descriptions are the coders' own notes in the sheets; they have NOT been checked against the PDFs for this proposal and should be adjudicated from the PDFs in the consensus stage.")
    dis = [
        ["Usability-perception", "S83", "Qualitative; Learning-outcome", "Usability-perception; Qualitative; Learning-outcome", "Coder 2 adds the label", "Randomized comparison (supportive vs contrarian AI personas) measuring discourse performance and agency (Coder 2 note: E4). The coder notes do not show which perception or experience measure Coder 2 relied on."],
        ["Usability-perception", "C69", "Technical", "Technical; Usability-perception", "Coder 2 adds the label", "Evidence cited by both coders: professional experts rated the fidelity of generated responses (about 90% agreement with the master's materials). Boundary question: do expert acceptability ratings of system output count as Technical only, or also as perception measures?"],
        ["Qualitative", "C2", "Usability-perception; Qualitative", "Usability-perception", "Coder 1 adds the label", "Evaluation by 15 expert reviewers performing tasks, with NASA-TLX and TAM (Coder 2 note). Boundary question: do task-based expert reviews with open comments count as 'qualitative data analysed'?"],
        ["Qualitative", "S92", "Usability-perception", "Usability-perception; Qualitative", "Coder 2 adds the label", "Beta testers' feedback on functionality and content validity; Coder 2 note refers to 'qualitative feedback in a single-group trial'. Boundary question: is informal feedback without a described analysis Qualitative?"],
        ["Qualitative", "C13", "Learning-outcome; Usability-perception; Qualitative", "Learning-outcome; Usability-perception", "Coder 1 adds the label", "Experimental vs control group (30 + 30), learning outcomes measured directly (Coder 2 note). The coder notes do not show which qualitative data Coder 1 relied on."],
    ]
    table(d, ["Low-kappa label", "Paper_ID", "Coder 1 Eval_Type", "Coder 2 Eval_Type", "Direction", "Coder-note summary and boundary question"], dis)
    d.add_paragraph("Pattern: for Usability-perception both disagreements are Coder 2 additions (Coder 2 coded the label for 16 papers, Coder 1 for 14). For Qualitative the three disagreements split two to one (Coder 1 adds twice, Coder 2 once). With only 18 valid papers, a single disagreement lowers kappa noticeably, which is why both labels land at the same value (0.6087); the sparse pattern is a sign of boundary ambiguity in the definitions rather than of a systematic coder bias.")
    d.add_heading("3. Current codebook wording (Codebook_extract)", 1)
    table(d, ["Label", "Definition", "Include when", "Exclude when"], [[k, *cb["Eval_Type"][k]] for k in ("Usability-perception", "Qualitative", "Technical", "Learning-outcome", "None")])
    d.add_heading("4. Proposed clarification of the two label definitions (not yet in the codebook)", 1)
    d.add_paragraph("The following wording is proposed for researcher review. It only sharpens the existing definitions; it adds no category. It would be applied only after approval and recorded as a new codebook version with the old wording preserved.")
    d.add_paragraph("Usability-perception (proposed): code when the paper reports measures of intended users' experience of the system: usability, engagement, satisfaction, perceived workload, acceptance, or perceived usefulness, collected by questionnaire, rating, or self-report from the people who use or experience the system (learners, teachers, or other end users). Do NOT code it for: (a) ratings by domain experts of the correctness, fidelity or acceptability of the system's output unless those experts also rate their own experience of using the system; (b) objective learning or performance tests (Learning-outcome); (c) system metrics (Technical).")
    d.add_paragraph("Qualitative (proposed): code when the paper collects qualitative data (interviews, observations, focus groups, or free-text feedback) AND states that these data were analysed or reports them as findings (themes, categories, coded excerpts, or quoted responses). Do NOT code it for: (a) closed-scale surveys only; (b) a passing mention that comments were received, with no analysis or reported content; (c) qualitative terms used only for the study design.")
    d.add_paragraph("Inclusion and exclusion examples (illustrative, drawn from the definitions above rather than from specific papers): INCLUDE Usability-perception: a SUS or NASA-TLX questionnaire completed by students using the system. EXCLUDE: a panel of industrial designers rating whether generated answers match source material (Technical). INCLUDE Qualitative: semi-structured interviews with a described thematic analysis. EXCLUDE: a Likert-only satisfaction survey, or a sentence noting that participants 'gave positive feedback'. Borderline cases (expert reviewers who both rate output and report on their own experience; free-text comments with a brief summary only) should be resolved with the explicit tests above and logged.")
    d.add_paragraph("The five disagreement papers (S83, C69, C2, S92, C13) are to be adjudicated against these tests from the PDFs during consensus; no value is changed here.")
    d.add_heading("5. Scope of variable-level recoding", 1)
    d.add_paragraph("Plan wording: re-code that variable for all papers. Proposed scope: Eval_Type (all four labels, plus the 'None' value for papers with no evaluation) for all 96 Primary papers in the corpus. The other 79 papers (Secondary and Conceptual) carry N/A for Eval_Type by codebook and are not recoded. The original 19 Primary IRR papers are recoded under the clarified wording as well, but their original independent baseline values remain preserved separately.")
    d.add_paragraph(f"A further reason for a full pass: the working workbook contains non-codebook Eval_Type strings (for example Quantitative, Mixed-methods, Quantitative-tracking) in {allnon} of the 96 Primary papers. Recoding under the clarified wording is where these would be reviewed. No mapping is proposed or applied here.")
    d.add_heading("6. Fresh independent second-coded sample: proposed design", 1)
    d.add_paragraph("Nothing below has been executed. The frame sizes are descriptive counts from the working workbook, with no Paper_ID chosen.")
    table(d, ["Item", "Proposal"], [
        ["Eligible frame", f"Primary papers (96) minus the 19 papers of the original IRR sample, minus the calibration papers C19 and C42 (Primary), minus the role-unresolved Primary papers C58, S40 and S95 = {len(frame)} papers. Second-coder independence: none of the five disagreement papers is eligible."],
        ["Current coding in the frame (Coder 1 workbook values)", f"Qualitative present in {qual} papers, absent in {notqual}; Usability-perception present in {tcount.get('Usability-perception',0)}; Technical {tcount.get('Technical',0)}; Learning-outcome {tcount.get('Learning-outcome',0)}; {nonval} papers carry a non-codebook Eval_Type string. These counts are workbook values coded before clarification and are used only for sizing and stratification."],
        ["Suggested sample size", "n = 40 (minimum acceptable n = 30). Eval_Type is a single variable, so the second coder's workload is small. With about 40 papers, each label of interest has enough positives for a kappa to be computed under the Plan's sparse-label rule; kappa confidence intervals will still be wide and the round can estimate reliability but cannot guarantee a CI above 0.61."],
        ["Stratification", f"Stratify on the workbook's Qualitative flag: 20 papers with the label and 20 without (available: {qual} and {notqual}), so that the label with the lower prevalence has enough positives. Draw without replacement."],
        ["Selection procedure", "Before drawing: (1) researcher approves the clarified definitions and sample size; (2) three calibration papers are drawn from the frame and removed from it; (3) sort the remaining Paper_IDs, draw the sample with numpy default_rng using a seed fixed in advance and recorded in the plan (proposed seed 2027); (4) record the full selected list, its SHA256 and the script; (5) shuffle the blind order with the same seed scheme. The draw is run only after approval."],
        ["Coding", "Coder 2 codes Eval_Type only, blind to Coder 1's values and to the original baseline, from the PDFs and the clarified definitions. Coder 1 codes the same papers independently (recoding all 96 Primary papers covers this)."],
        ["Statistics", "Same methods as the baseline: per-label kappa for the four labels, % agreement, paired percentile bootstrap (2,000 replicates), same undefined-replicate reporting, same sparse-label rule, computed before consensus."],
        ["Success rule", "Per-label point estimate >= 0.61 with the CI reported; if not met, repeat the Rule 9 cycle. No claim of acceptability is made from a point estimate alone."],
    ])
    d.add_heading("7. Separation of the baseline and the remedial round", 1)
    for t in ["Baseline results (IRR_Results_Preconsensus.xlsx, results.json, report) are immutable and stay the pre-remediation reliability record. Their SHA256 values are in the manifest.",
              "Round 2 uses new files in a new folder (proposed Remediation_Round2/), with new sheet names, new seed, new blind order and a separate results workbook. No baseline file is overwritten.",
              "The manuscript would report both: the baseline Eval_Type reliability below target, the codebook change, and the Round 2 reliability.",
              "Consensus discussion for the original 36 papers stays a separate step and does not feed Round 2."]:
        d.add_paragraph(t, style="List Bullet")
    d.add_heading("8. Researcher approvals required before any action", 1)
    for t in ["Approve or edit the proposed clarified definitions (section 4).", "Approve scope of recoding (section 5), including handling of non-codebook Eval_Type strings.",
              "Approve sample size, stratification and the exclusion list (section 6).", "Approve who recodes (Coder 1) and who second-codes (Coder 2), and the calibration procedure.",
              "Confirm whether Coder 2's prior exposure to the earlier 18-paper sample affects eligibility (unresolved)."]:
        d.add_paragraph(t, style="List Number")
    d.add_heading("9. Limitations of this proposal", 1)
    d.add_paragraph("The disagreement analysis rests on coder notes, not on a PDF re-reading. Clarified wording is a hypothesis about the cause of disagreement. Sample counts use pre-clarification workbook coding.")
    d.save(root / "Remediation/IRR_Rule9_Remediation_Plan.docx")

    # ------------------------------------------------------------ 6. closure addendum (docx)
    a = docx.Document(); a.styles["Normal"].font.name = "Calibri"; a.styles["Normal"].font.size = Pt(10.5)
    a.add_heading("Closure Addendum to the Pre-Consensus IRR Report", 0)
    a.add_paragraph("Date: %s. The baseline statistics are unchanged; this addendum records final decisions that close the pre-consensus statistical phase and supersedes the statements listed in section 6." % today)
    a.add_heading("1. N/A treatment", 1)
    for t in ["Nominal variables: the primary response-level Cohen's kappa keeps literal N/A as a distinct observed category. The companion kappa with N/A pairs removed is a sensitivity analysis. Applicability disagreement counts are reported separately. N/A is not described as structural non-applicability where the PDF evidence does not establish it (none of the nine pairs).",
              "Ordinal variables: N/A has no ordinal position; N/A-versus-substantive pairs are excluded from the primary weighted kappa, reported as disagreements, and the valid ordered-pair denominator is shown. No ordinal N/A sensitivity analysis was approved.",
              "S92 GenAI_Type: Coder 2's N/A is not converted to absence; the pair stays out of the three per-label kappas, and the disagreement is reported."]:
        a.add_paragraph(t, style="List Bullet")
    table(a, na_hdr[:6] + na_hdr[6:11], [r[:11] for r in na_rows], 7.5)
    a.add_heading("2. Raw agreement", 1)
    a.add_paragraph("Raw agreement uses exact literal-string matching. If both coders entered the same string, raw agreement is recorded even for a non-codebook string; codebook validity is reported separately. For Arch_Pattern and Instructional_Role the baseline raw column compared Plan groups; the literal raw agreement is added in the addendum workbook as the documented correction, and the counts turned out to be numerically identical (16/19 and 17/19).")
    table(a, ["Variable", "Pairs", "Literal matches", "Literal %", "Baseline raw matches", "Pairs with non-codebook value"], [[r[0], r[1], r[2], r[3], r[6], r[8]] for r in raw_rows], 8)
    a.add_heading("3. Non-codebook values", 1)
    a.add_paragraph("All original text is preserved, nothing is mapped, no unmapped theme label is treated as absence, and the approved exclusions are unchanged. The full list with denominator impact is in IRR_Results_Addendum.xlsx (NonCodebook_Impact, %d rows)." % len(nc_rows))
    table(a, ["Paper", "Variable", "Coder 1", "Coder 2", "Treatment", "Denominator impact"], [[r[0], r[1], r[2], r[3], r[6], r[7]] for r in nc_rows if r[1] not in ("Limitation_Theme", "Future_Theme")], 7.5)
    a.add_paragraph("Theme variables: S49, S64 and C28 theme pairs are excluded from all per-label theme analyses (n 36 to 33 per label).")
    a.add_heading("4. Collapse maps", 1)
    a.add_paragraph("Both collapse maps are APPROVED exactly as in the Plan: Arch_Pattern in seven groups and Instructional_Role in four groups. Unmatched labels remain unmapped and no category was added.")
    a.add_heading("5. Closed decisions and unresolved facts", 1)
    a.add_paragraph("Closed (not reopened): the 36-paper sample, the normalized Coder 2 copy, the calibration disclosure, the S92/C20/S49 reviews, the Demonstrated exclusion and four-position sensitivity, the eight S49 exclusions, the sparse-label rule, and preservation of invalid labels.")
    a.add_paragraph("Unresolved: the 75 versus 79/78 sampling-frame difference; Coder 2's prior exposure to the earlier 18-paper sample; invalid Coder 2 labels (Nio, Non-agentic, Non-generative-AI, Single-group in Comparison_Type) that may need coder clarification; future consensus discussions. Plan Rule 9 remediation for Eval_Type is proposed separately and not started.")
    a.add_heading("6. Statements in the baseline report that this addendum supersedes", 1)
    for t in ["Section 15 and the codebook log said approval of the collapse maps was not documented: they are now APPROVED.",
              "Section 6 described handling of N/A in nominal variables as an analytic choice: it is now the approved primary treatment.",
              "The baseline raw all-pairs column compared Plan groups for Arch_Pattern and Instructional_Role; literal raw agreement is now provided as well (numerically identical)."]:
        a.add_paragraph(t, style="List Bullet")
    a.save(root / "Reports/IRR_Closure_Addendum.docx")

    # ------------------------------------------------------------ 7. decision log and codebook log updates
    dl = root / "Decision_Logs/IRR_Decision_Log.xlsx"
    arch_dl = root / "Decision_Logs/Archive/IRR_Decision_Log_v1_preclosure.xlsx"
    if arch_dl.exists(): shutil.copy2(arch_dl, dl)
    else: shutil.copy2(dl, arch_dl)
    cl_ = root / "Decision_Logs/Codebook_Clarification_Log.xlsx"
    arch_cl = root / "Decision_Logs/Archive/Codebook_Clarification_Log_v1_preclosure.xlsx"
    if arch_cl.exists(): shutil.copy2(arch_cl, cl_)
    else: shutil.copy2(cl_, arch_cl)
    wb = openpyxl.load_workbook(dl)
    ws = wb["Decision_History"]
    new = [
        ("C1", "Nominal N/A handling", "Literal N/A is a distinct observed category in the primary nominal response-level kappa; no mapping; companion kappa (N/A pairs excluded) kept as sensitivity; applicability disagreement counts reported separately; N/A not described as structural non-applicability where PDF evidence does not establish it.", "APPROVED"),
        ("C2", "Ordinal N/A handling", "No ordinal position for N/A; N/A-versus-substantive pairs excluded from primary weighted kappa; disagreements and valid ordered-pair n reported; no additional ordinal N/A sensitivity unless separately approved.", "APPROVED"),
        ("C3", "S92 GenAI_Type", "Coder 2 N/A not converted to absence; S92 pair kept out of the affected per-label kappas; original disagreement and denominator reported.", "APPROVED"),
        ("C4", "Raw agreement and non-codebook values", "Exact literal-string matching for raw agreement (identical non-codebook strings count as raw agreement); codebook validity reported separately; originals preserved; never auto-mapped; unmapped theme labels never absence; approved exclusions unchanged; impact table prepared.", "APPROVED"),
        ("C5", "Collapse maps", "Arch_Pattern (seven groups) and Instructional_Role (four groups) APPROVED exactly as in the Plan; unmatched labels unmapped.", "APPROVED"),
        ("C6", "Plan Rule 9", "Triggered for Eval_Type: Usability-perception 0.6087 and Qualitative 0.6087. Remediation proposal prepared; no recoding, sampling or Paper_ID selection until the researcher approves the design.", "PROPOSAL - AWAITING APPROVAL"),
        ("C7", "Baseline preservation", "Pre-consensus statistics, report and verification are the immutable baseline; closure tables are in a separate addendum.", "APPROVED"),
    ]
    for n_ in new: ws.append([n_[0], today, "Researcher final post-analysis instructions", n_[1], n_[2], n_[3], "", ""])
    wa = wb["Analyst_Decisions"]
    for row in wa.iter_rows(min_row=2):
        if row[0].value == "AD1": row[4].value = "APPROVED (closure C1)"
        if row[0].value == "AD2": row[4].value = "APPROVED (closure C3)"
        if row[0].value == "AD5": row[4].value = "SUPERSEDED by closure C4 (literal-string raw agreement added)"
        if row[0].value == "AD6": row[4].value = "NOT PERFORMED - needs separate approval (closure C2)"
        if row[0].value == "AD7": row[4].value = "PROVISIONAL (nine pairs; consistent with PDF evidence)"
    wo = wb["Outstanding_Issues"]
    for row in wo.iter_rows(min_row=2):
        if row[0].value == "OI1": row[1].value = "RESOLVED: collapse-map design APPROVED as in the Plan (closure C5)."
        if row[0].value == "OI4": row[1].value = "RESOLVED: raw agreement uses literal-string matching (closure C4)."
        if row[0].value == "OI5": row[1].value = "CLOSED: ordinal N/A sensitivity not approved (closure C2)."
    wo.append(["OI9", "Plan Rule 9 remediation for Eval_Type awaiting researcher approval of the design."])
    wo.append(["OI10", "Remaining: 75 vs 79/78 frame; Coder 2 prior exposure; invalid Coder 2 labels; consensus discussions."])
    wb.save(dl)
    wb = openpyxl.load_workbook(cl_); ws = wb["Clarifications"]
    for row in ws.iter_rows(min_row=2):
        if row[0].value == "CC12": row[5].value = "APPROVED exactly as in the Plan (Arch_Pattern 7 groups, Instructional_Role 4 groups); unmatched labels stay unmapped. " + str(row[5].value); row[6].value = "None (approved)"
    ws.append(["CC18", "Plan Rule 9", "-", "Eval_Type: Usability-perception, Qualitative", "kappa 0.6087 each", "Label boundaries unclear: expert rating of system output vs user perception; free-text feedback vs analysed qualitative data. Proposal in Remediation/IRR_Rule9_Remediation_Plan.docx.", "Approval of clarified wording"])
    ws.append(["CC19", "Non-codebook values in the working workbook", "frame papers", "Eval_Type", "Quantitative, Mixed-methods, Quantitative-tracking", f"Found in {allnon} of 96 Primary papers in the working workbook ({chr(44).join(nonids)}); in the IRR sample: {chr(44).join(non_in_irr) or chr(110)+chr(111)+chr(110)+chr(101)}. Not mapped.", "Decision at the Eval_Type recoding stage"])
    wb.save(cl_)

    # ------------------------------------------------------------ 8. baseline check, manifest, inventory, zip
    base_after = {b: sha(root / b) for b in BASELINE}
    same = base_before == base_after
    mp = root / "Manifests/IRR_Manifest.txt"
    txt = open(mp, encoding="utf-8").read()
    if "== CLOSURE UPDATE ==" in txt: txt = txt.split("== CLOSURE UPDATE ==")[0].rstrip() + "\n"
    cl = ["", "== CLOSURE UPDATE == (%s)" % today, "Baseline files unchanged by closure (SHA256 before = after): %s" % ("YES" if same else "NO")]
    for b in BASELINE: cl.append(f"  {b}: {base_after[b]}")
    cl += ["New in closure: Results/IRR_Results_Addendum.xlsx, Reports/IRR_Closure_Addendum.docx, Remediation/IRR_Rule9_Remediation_Plan.docx, Analysis/IRR_Closure.py;",
           "Updated: Decision_Logs/IRR_Decision_Log.xlsx, Decision_Logs/Codebook_Clarification_Log.xlsx (v1 copies in Decision_Logs/Archive/); Manifests/IRR_Manifest.txt (this file).",
           "No kappa or CI recomputed during closure. Literal raw agreement and descriptive frame counts are the only new numbers."]
    open(mp, "w", encoding="utf-8").write(txt + "\n".join(cl) + "\n")
    inv = [f"{sha(p)}  {p.relative_to(root).as_posix()}" for p in sorted(root.rglob("*")) if p.is_file() and p.name != "SHA256_inventory.txt"]
    open(root / "Manifests/SHA256_inventory.txt", "w", encoding="utf-8").write("\n".join(inv) + "\n")
    zp = root.parent / "IRR_Project_Package.zip"
    if zp.exists(): zp.unlink()
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(root.rglob("*")):
            if p.is_file(): z.write(p, "IRR_Project/" + p.relative_to(root).as_posix())
    open(root.parent / "IRR_Project_Package.zip.sha256.txt", "w").write(f"{sha(zp)}  IRR_Project_Package.zip\n")
    print("baseline unchanged:", same, "| zip sha256:", sha(zp), "| non-codebook rows:", len(nc_rows), "| frame:", len(frame), "qual", qual, "notqual", notqual, "| non-codebook Eval_Type papers (all primary):", allnon)

if __name__ == "__main__":
    main()
