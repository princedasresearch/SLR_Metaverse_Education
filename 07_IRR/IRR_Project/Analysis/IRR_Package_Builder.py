#!/usr/bin/env python
"""
IRR_Package_Builder.py - builds the report (docx), disagreement-resolution workbook, decision log, codebook-clarification log,
manifest, SHA256 inventory and ZIP from Results/results.json (produced by IRR_Analysis.py) and the decision workbook.

Usage: python -I IRR_Package_Builder.py [--root <IRR_Project>]   (run IRR_Analysis.py and IRR_Verify.py first)
"""
import argparse, collections, datetime, hashlib, json, math, os, platform, sys, zipfile
from pathlib import Path
import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter as L
import docx
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

PDFS = {"S92": "C:/Users/HP/Downloads/All-Papers/Supporting/S92.pdf", "C20": "C:/Users/HP/Downloads/All-Papers/Core/C20.pdf", "S49": "C:/Users/HP/Downloads/All-Papers/Supporting/S49.pdf"}
CALIB = ("Prior to the formal inter-rater reliability assessment, the two coders jointly discussed three calibration papers, representing the Primary, "
         "Secondary, and Conceptual study roles, to clarify the application of the coding framework. These calibration papers were not included in the 36-paper "
         "IRR sample. The formal reliability assessment was subsequently conducted on the independently coded 36-paper sample.")
EVID_PAGES = {
    "S92": ("PDF pp.3-5 (printed pp.36-38); especially PDF pp.4-5 (printed 37-38)", "ChatGPT-3.5 used in two lessons to generate exercises (PDF p.4); 8 of 25 students joined beta testing (PDF p.5); planned class divisions of the experiment not carried out."),
    "C20": ("PDF pp.1-5; especially PDF pp.4-5 (printed 29-30)", "Simulation-based comparison, 60 subjects in two groups of 30 (PDF p.4); results in Table 3 (PDF p.5). Simulation is not real-world deployment."),
    "S49": ("PDF pp.1, 4, 8, 17; full 23-page text searched", "Technical cognitive architecture and benchmark evaluation; no education/student/teaching/instruction/learner terms in the text layer."),
}
HF = Font(bold=True, color="FFFFFF"); FILL = PatternFill("solid", fgColor="1F3864"); WRAP = Alignment(wrap_text=True, vertical="top")

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def md5(p): return hashlib.md5(open(p, "rb").read()).hexdigest()

def write_xlsx(path, sheets, widths=None):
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

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--root", default=None); args = ap.parse_args()
    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    J = json.load(open(root / "Results/results.json", encoding="utf-8"))
    V = json.load(open(root / "Results/IRR_Verification.json", encoding="utf-8"))
    R = J["records"]; S = J["summary"]; se = J["sensitivity"]
    today = datetime.date.today().isoformat()

    # ------------------------------------------------------------------ disagreement resolution workbook
    dr = []
    for d in J["disagreements"]:
        ev = EVID_PAGES.get(d["paper_id"]) if d["paper_id"] in ("S92", "C20", "S49") and d["tier"] == "B" else None
        status = "Disagreement (pre-consensus)"
        if d["kind"] == "collapsed-within":
            status = "Agree after Plan collapse; raw labels differ"
        dr.append([f"D{len(dr)+1:03d}", d["paper_id"], d["variable"], d["coder1"], d["coder2_original"], d["coder2"], status,
                   ("Researcher evidence digest + PDF text check (this session)" if ev else "Coder sheets only (no PDF review recorded)"),
                   ev[0] if ev else "", d["type"], "", "", (ev[1] if ev else "")])
    for e in J["exclusions"]:
        if e["code"] == "NONCODEBOOK_THEME":
            dr.append([f"D{len(dr)+1:03d}", e["paper_id"], e["variable"], e["coder1"], "", e["coder2"], "Excluded pair (not classified)", "Coder sheets",
                       "", "Non-codebook Coder 1 theme labels (unmapped; not absence)", "", "", "No consensus fields filled; mapping requires researcher approval"])
    write_xlsx(root / "Disagreement_Resolution/IRR_Disagreement_Resolution.xlsx", [
        ("Disagreements", ["Reg_ID", "Paper_ID", "Variable", "Coder 1 value", "Coder 2 original value", "Normalized Coder 2 value", "Agreement status", "Evidence source", "PDF page", "Disagreement type", "Researcher decision", "Consensus value", "Notes"], dr, [8, 9, 34, 38, 38, 38, 26, 34, 40, 36, 24, 24, 60]),
        ("README", ["Item", "Content"], [["Purpose", "Register of pre-consensus disagreements for the researcher/coder discussion. Consensus and decision columns are intentionally blank."],
                                       ["Source", "IRR_Results_Preconsensus.xlsx / results.json (original independent coder values; Coder 2 normalized copy)."],
                                       ["Rule", "No consensus value has been invented. Original coder values are preserved. IRR statistics were computed before any discussion."]], [18, 120]),
    ])

    # ------------------------------------------------------------------ decision log
    dw = openpyxl.load_workbook(root / "Decision_Logs/IRR_Decision_Confirmation_v4_input.xlsx", data_only=True)
    prior = [r for r in dw["Decisions"].iter_rows(min_row=2, values_only=True) if r[0]]
    hist = [[r[0], "2026-12-12", "IRR_Decision_Confirmation v4 (earlier sessions)", r[1], r[2], r[3], r[4], r[5]] for r in prior]
    final = [
        ("F1", "Primary IRR sample", "Original 36-paper sample; no replacement; original independent values before consensus; Coder 2 normalized copy used.", "APPROVED"),
        ("F2", "S92 N/A disagreements", "Assess each of the six variables individually; exclude a pair only if structural non-applicability is established from PDF + codebook; do not map N/A.", "APPROVED"),
        ("F3", "C20 Evidence_Grade / capability evidence", "Preserve both coders' values; control-comparison alone does not establish User-tested or a higher grade; Capability_Evidence and Evidence_Grade are separate scales.", "APPROVED"),
        ("F4", "Arch_Pattern collapse map", "Use the exact Plan mapping; no new categories; unmapped labels stay unmapped.", "APPROVED"),
        ("F5", "Instructional_Role collapse map", "Use the Plan mapping; unmatched labels remain unmapped; S49 Instructional_Role and Edu_Level assessed from PDF and codebook.", "APPROVED"),
        ("F6", "Demonstrated (S49)", "Excluded from primary weighted kappa; sensitivity across all four ordinal positions; min and max reported; original value unchanged.", "APPROVED"),
        ("F7", "S49 Tier B limitation", "S49 excluded from eight Tier B analyses; remains in unaffected analyses; actual valid n reported.", "APPROVED"),
        ("F8", "Sparse labels", "Follow the Plan: % agreement only below the threshold; no kappa for Human-factors-usability, Pedagogical-design-content, Review-and-theory-development.", "APPROVED"),
        ("F9", "Calibration", "36-paper sample unchanged; calibration papers outside the sample; approved methodology paragraph used verbatim.", "APPROVED"),
        ("F10", "Sampling frame", "Plan's 75-paper statement preserved; 79/78 reported separately; no invented rule.", "APPROVED"),
        ("F11", "Statistical authorisation", "Pre-consensus calculation authorised: 2,000 paired percentile bootstrap replicates, fixed seed, undefined replicates reported, thresholds 10%/20%.", "APPROVED"),
    ]
    for f in final:
        hist.append([f[0], today, "Researcher master prompt", f[1], f[2], f[3], "", ""])
    pdfrows = [[a["paper_id"], a["variable"], a["coder1"], a["coder2"], a["determination"], a["rationale"], a["treatment"], a["evidence"]] for a in J["applicability"]]
    analyst = [
        ["AD1", "Nominal variables with an N/A-vs-value pair (Multimodal, Edu_Level, Arch_Pattern, Instructional_Role)", "Primary kappa keeps the literal 'N/A' response as its own category (structural non-applicability not established; N/A not mapped). A companion row removes the N/A pair.", "Analyst decision under Decisions 2, 5 and Part 6; researcher should confirm which variant is the headline.", "PROVISIONAL"],
        ["AD2", "Multi-label per-label kappas (GenAI_Type S92)", "N/A is not a label judgement and is not absence: pair left out of per-label kappas and kept in the raw record.", "Plan has no rule; avoids treating N/A as absence.", "PROVISIONAL"],
        ["AD3", "Bootstrap population", "Resampling is over valid paired papers of each statistic; percentile CI over valid replicates.", "Plan specifies bootstrap only.", "PROVISIONAL"],
        ["AD4", "CI for Tier A rows", "CIs computed for Study_Role and per-label theme kappas (Plan Report_Template has a CI column for each row).", "Plan header and template differ on CI for Tier A.", "PROVISIONAL"],
        ["AD5", "Raw all-pairs agreement", "Literal string equality over all both-present pairs; N/A and non-codebook pairs count as non-matches.", "Open question Q3 (raw-record treatment of non-codebook pairs) not decided by the researcher.", "PROVISIONAL"],
        ["AD6", "Supplementary literal-N/A nominal analysis for ordinal variables (C20, S92)", "Not computed; authorisation was not explicit.", "Part 5A allowed it only if the final decision workbook authorises it.", "NOT PERFORMED"],
        ["AD7", "Applicability conclusions", "None of the six S92 N/A values, C20 Evidence_Grade N/A or S49 N/A values was found to be structurally non-applicable.", "Based on codebook definitions and PDF text checked in this session; researcher may overrule.", "PROVISIONAL"],
    ]
    devs = [
        ["DV1", "Sparse-label rule", "None: Plan rule followed; ambiguity between 'both coders' and '<3 positives' does not change any result (no straddling labels)."],
        ["DV2", "N/A handling for nominal variables", "Plan is silent; literal N/A retained as a category in the primary variant (AD1)."],
        ["DV3", "75-paper frame", "Plan statement preserved; 79/78 reported; reason unresolved."],
        ["DV4", "Weighting", "Linear weights over the Plan's fixed ordinal scale (Plan: 'linear-weighted kappa')."],
        ["DV5", "Tier A themes", "S49, S64, C28 pairs excluded (approved); n=33 per label."],
    ]
    outst = [
        ["OI1", "Arch_Pattern and Instructional_Role maps are used exactly as in the Plan ('Proposed groups'); the Plan does not state researcher approval of its design (e.g. Pedagogical-framework grouped with Service-platform-architecture)."],
        ["OI2", "Prior exposure of Coder 2 to the earlier 18-paper sample is unconfirmed; blinding cannot be claimed as complete."],
        ["OI3", "Cause of the 79/78 vs 75 sampling-frame difference unresolved."],
        ["OI4", "Raw-record treatment of non-codebook pairs (Q3)."],
        ["OI5", "Authorisation of a supplementary literal-N/A nominal analysis for ordinal variables."],
        ["OI6", "Invalid Coder 2 labels (Nio, Non-agentic, Non-generative-AI, Single-group in Comparison_Type) await Coder 2 confirmation or researcher ruling; no mapping applied."],
        ["OI7", "Earlier ChatGPT-generated preliminary files were not supplied to this analysis and were not used."],
        ["OI8", "Consensus discussion has not taken place; no consensus values exist."],
    ]
    write_xlsx(root / "Decision_Logs/IRR_Decision_Log.xlsx", [
        ("Decision_History", ["ID", "Date logged", "Source", "Topic", "Decision / rule", "Status", "Affected", "Rationale / checks"], hist, [8, 12, 30, 34, 90, 24, 40, 70]),
        ("PDF_Applicability", ["Paper_ID", "Variable", "Coder 1", "Coder 2", "Determination", "Rationale", "Treatment", "PDF evidence"], pdfrows, [8, 20, 24, 24, 24, 80, 70, 90]),
        ("Analyst_Decisions", ["ID", "Item", "What was done", "Basis", "Status"], analyst, [8, 50, 90, 60, 18]),
        ("Plan_Deviations", ["ID", "Topic", "Deviation / note"], devs, [8, 36, 120]),
        ("Outstanding_Issues", ["ID", "Issue"], outst, [8, 150]),
    ])

    # ------------------------------------------------------------------ codebook clarification log
    cl = [
        ["CC1", "Invalid label", "C81", "Closed_Loop", "Nio (Coder 2)", "Not a Plan or codebook value; visually close to 'No'. Not mapped.", "Coder 2 confirmation or researcher ruling"],
        ["CC2", "Invalid label", "S49", "Comparison_Type", "Single-group (Coder 2)", "Valid for Eval_Design but not for Comparison_Type. Not mapped. S49 excluded from this analysis (Decision 7).", "Coder 2 confirmation"],
        ["CC3", "Invalid label", "S62", "Agentic_Level", "Non-agentic (Coder 2)", "Not a codebook value (codebook None = scripted, rule-based or fixed). Not mapped; pair excluded from weighted kappa.", "Coder 2 confirmation / ruling"],
        ["CC4", "Invalid label", "S62", "GenAI_Type", "Non-generative-AI (Coder 2)", "Not a codebook value (codebook None includes non-generative deep learning). Not mapped; pair left out of per-label kappas.", "Coder 2 confirmation / ruling"],
        ["CC5", "Non-codebook labels", "S49", "Arch_Pattern, Domain, Theory_Grounding, Eval_Design, Eval_Type, GenAI_Type, Capability_Evidence", "Coder 1 free-text/non-codebook labels", "Unmapped; S49 excluded from these eight analyses (Decision 7).", "Researcher review if a mapping is ever proposed"],
        ["CC6", "Non-codebook theme labels", "S49, S64, C28", "Limitation_Theme, Future_Theme", "Coder 1 raw labels (S49 8, S64 8, C28 7)", "Pairs excluded; unmapped labels never treated as absence.", "Researcher review"],
        ["CC7", "'Demonstrated'", "S49", "Capability_Evidence", "Demonstrated (Coder 1)", "Not on the Plan's four-level scale or in the codebook. Excluded from primary weighted kappa; four hypothetical placements reported as sensitivity bounds only.", "Researcher codebook decision"],
        ["CC8", "N/A vs value", "S92, C20, S49", "S92 x6; C20 Evidence_Grade; S49 Instructional_Role, Edu_Level", "N/A (one coder) vs substantive value", "N/A is not a codebook value for any Tier B variable. Plan has no N/A rule. Structural non-applicability not established from the PDFs for any pair.", "Plan/codebook rule for N/A on Primary papers"],
        ["CC9", "Evidence_Grade definition", "C20", "Evidence_Grade", "E2 (Coder 1) vs N/A (Coder 2)", "E-grade definitions refer to learner/teacher data while C20 studies airport passengers in a simulation; whether non-learner evaluations map to E1/E2 or N/A is not defined in the codebook.", "Codebook clarification (non-educational studies)"],
        ["CC10", "Capability_Evidence vs Evidence_Grade", "C20", "Capability_Evidence, Evidence_Grade", "User-tested (both coders) / E2 vs N/A", "Separate scales; a simulated participant comparison does not by itself establish a higher grade or real-world deployment.", "No change; reported"],
        ["CC11", "Coder 2 internal consistency", "C20", "Evidence note vs coded values", "'Framework remains conceptual without real-world deployment data' vs User-tested / Control-comparison / N/A", "Both coders' values preserved.", "Discussion at consensus stage"],
        ["CC12", "Collapse maps", "-", "Arch_Pattern (7 groups), Instructional_Role (4 groups)", "Plan 'Proposed groups'", "Used exactly as in the Plan. Pedagogical-framework and Service-platform-architecture share a group; Not-reported and Other share a group; Technical/other merges Non-instructional-technical and Other. Unmapped values stay unmapped.", "Researcher review of the map design"],
        ["CC13", "Sparse-label rule wording", "-", "Limitation_Theme / Future_Theme per-label", "Plan Rule 4 'both coders <3' vs Variables 'Themes with <3 positives'", "No label straddles the threshold after the approved exclusions (Human-factors-usability 1/1, Pedagogical-design-content 1/2, Review-and-theory-development 2/2), so results are unaffected.", "Plan wording clarification for future use"],
        ["CC14", "'Agentic yes/no' definition", "-", "Sampling frame", "Single-/Multi-agent not defined", "Only affects the sampling-frame description; original Agentic_Level categories analysed. No Single-/Multi-agent value occurs among the 36 papers.", "Plan clarification"],
        ["CC15", "75-paper frame", "-", "Sampling frame", "Plan: 75 (C58 left out); workbook: 79 / 78", "Unresolved; no rule invented.", "Plan author's frame list"],
        ["CC16", "Study_Role gate", "-", "Study_Role", "36/36 agreement", "Role-unresolved papers were excluded from the sample, so role agreement overstates reliability for hard cases.", "Report as a limitation"],
        ["CC17", "Q1/Q3 prevalence statement", "-", "Q1_Aim, Q3_Instrument", "Plan: Q1, Q3 equal 1 in 94-97% of Primary", "Workbook figures differ slightly (94/96 = 97.9%; 93/96 = 96.9%).", "Plan text correction"],
    ]
    write_xlsx(root / "Decision_Logs/Codebook_Clarification_Log.xlsx", [("Clarifications", ["ID", "Type", "Paper_ID(s)", "Variable(s)", "Value / issue", "Handling and note", "Needed from researcher"], cl, [7, 24, 16, 40, 40, 90, 40])])

    # ------------------------------------------------------------------ report (docx)
    d = docx.Document()
    st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10.5)
    def H(t, l=1): d.add_heading(t, level=l)
    def P(t): return d.add_paragraph(t)
    def table(header, rows, widths=None, size=8.5):
        t = d.add_table(rows=1, cols=len(header)); t.style = "Table Grid"
        for i, h in enumerate(header):
            c = t.rows[0].cells[i]; c.text = ""; r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(size)
        for row in rows:
            cells = t.add_row().cells
            for i, v in enumerate(row):
                cells[i].text = ""; r = cells[i].paragraphs[0].add_run("" if v is None else str(v)); r.font.size = Pt(size)
        return t
    fm = lambda x, nd=3: "-" if x is None or x == "" else f"{x:.{nd}f}"
    d.add_heading("Pre-Consensus Inter-Rater Reliability Report", 0)
    P("36-paper IRR sample, Coder 1 versus Coder 2 (independent, blind coding). Report date: %s. Status: pre-consensus reliability; these results are not consensus agreement." % today)
    P("Statistics were computed by IRR_Analysis.py from the original independent coder values (Coder 1 original; Coder 2 normalized working copy) and independently re-computed by IRR_Verify.py (%d rows checked, %d mismatches)." % (V["rows_checked"], V["mismatches"]))

    H("1. Introduction and IRR objective")
    P("The review examines generative, multimodal and agentic AI in metaverse and immersive learning environments. The objective of this assessment is to quantify the reproducibility of the coding framework, before any consensus discussion, using the researcher-approved IRR Plan: Study_Role and theme labels on all 36 papers (Tier A) and 20 coded variables on the 19 papers that both coders code as Primary (Tier B).")
    H("2. Sample design")
    P("The IRR sample contains 36 of 175 corpus papers: 19 Primary, 12 Secondary and 5 Conceptual (Primary 96, Secondary 57, Conceptual 22 in the corpus). The sample was drawn under the Plan (seed 2026, strata by evidence-grade group and agentic yes/no for Primary papers). It was not changed. The Plan states a Primary frame of 75 papers; the workbook audits reproduce 79 Primary papers with all six AI-system columns coded (78 without C58). The reason for the difference is unresolved, no inclusion rule was invented, and the Plan's statement is preserved. The allocation computed by largest-remainder proportional allocation on either the 79- or the 78-paper frame equals the sampled allocation, so this check does not distinguish them.")
    H("3. Calibration procedure")
    P(CALIB)
    P("Limitation: whether Coder 2 had previous exposure to any paper from the earlier 18-paper sample has not been confirmed. Complete blinding is therefore not claimed.")
    H("4. Data normalization and integrity")
    ifiles = J["integrity"]["files"]
    table(["File", "MD5", "SHA256 (first 16)", "Check"], [[f["file"], f["md5"], f["sha256"][:16], f["match"]] for f in ifiles])
    chk = {c[0]: c[1] for c in J["integrity"]["checks"]}
    P("")
    P("Normalization removed leading newline characters from 30 cells across 20 papers in the Coder 2 working copy; no label was mapped, corrected or replaced. Comparison of the original and normalized workbooks covered %s cells in all three worksheets: %s content differences (all 30 logged cells matched the log by cell, Paper_ID, old value and new value), %s formatting differences. The original Coder 1, Coder 2 and Plan files are unchanged (MD5 identical to the audited values)." % (chk["Cells compared across all worksheets"], chk["Content differences (original vs normalized)"], chk["Formatting differences (font/fill/alignment/number format/column width)"]))
    H("5. Variable classification")
    table(["Variable", "Tier", "Plan type", "Analysis treatment"], [[c["variable"], c["tier"], c["plan_type"], c["analysis_treatment"]] for c in J["classification"]])
    H("6. Statistical methodology")
    for t in [
        "Cohen's kappa was used for nominal variables; Arch_Pattern and Instructional_Role were compared on the Plan's collapse-map groups (used exactly as written, unmatched values left unmapped).",
        "Linear-weighted kappa was used for the Plan's ordinal scales (Evidence_Grade E0-E4; Capability_Evidence Mentioned < Implemented < Technically-validated < User-tested; Closed_Loop No < Partial < Full; Agentic_Level None < Conversational-only < Agentic) with weights taken over the fixed Plan scale. Unclear counts as missing.",
        "Multi-label fields (GenAI_Type, Eval_Type, Limitation_Theme, Future_Theme) were split into one yes/no variable per label. Labels with fewer than three positive papers for both coders receive percentage agreement only and no kappa.",
        "95% confidence intervals use a paired percentile bootstrap with 2,000 replicates and seed 2026: papers are resampled with replacement and both coders' values for each sampled paper are kept together. Replicates in which kappa is mathematically undefined (expected disagreement of zero) are counted as undefined, never as 1.000, and are reported separately. Reporting flags: up to 10% undefined = generally stable; more than 10-20% = caution; more than 20% = unstable (project reporting thresholds).",
        "Denominators are reported per variable: valid paired n (used for kappa) and raw all-pairs n (N/A and non-codebook pairs counted as literal non-matches). N/A, None, Not-reported and Unclear are never treated as interchangeable, and no unmapped label is treated as absence.",
        "Approved exclusions: S49 is excluded from eight Tier B analyses (GenAI_Type, Capability_Evidence, Arch_Pattern, Domain, Theory_Grounding, Eval_Type, Eval_Design, Comparison_Type); the theme pairs of S49, S64 and C28 are excluded from the per-label theme analyses (n=33). Invalid Coder 2 labels (S62, C81) exclude the affected pair from that variable's kappa.",
        "Nominal variables with an N/A-versus-value pair keep the literal 'N/A' response as a category in the primary variant, and a companion variant removes those pairs; ordinal variables cannot weight N/A, so those pairs are excluded from weighted kappa and kept in the raw record.",
    ]:
        P(t)
    prim = [r for r in R if r["variant"] == "primary"]
    def rows_for(filt):
        return [[r["variable"] + ((": " + r["label"]) if r["label"] else "") + ("" if r["variant"] == "primary" else " [companion]"), r["n_valid"], r["matches"], fm(r["pct"], 1), fm(r["kappa"]), (f"{r['ci_lo']:.3f} to {r['ci_hi']:.3f}" if r["ci_lo"] is not None else "-"), f"{r['reps_valid']}/{r['reps_undef']}", f"{r['undef_pct']:.1f}%" if r["undef_pct"] is not None else "-", r["raw_n"], fm(r["raw_pct"], 1)] for r in R if filt(r)]
    HD = ["Variable", "Valid n", "Matches", "% agr.", "Kappa", "95% CI", "Valid/undef. reps", "Undef. %", "Raw n", "Raw %"]
    H("7. Nominal-variable results")
    P("Study_Role and Tier B nominal variables (Cohen's kappa). Companion rows remove N/A pairs.")
    table(HD, rows_for(lambda r: r["variable"] == "Study_Role" or (r["tier"] == "B" and r["vtype"].startswith("Nominal"))))
    P("Per-label kappas for multi-label variables (Tier B).")
    table(HD, rows_for(lambda r: r["tier"] == "B" and r["vtype"].startswith("Multi-label") and r["kappa"] is not None))
    P("Per-label kappas for theme labels (Tier A, n=33).")
    table(HD, rows_for(lambda r: r["tier"] == "A" and r["vtype"].startswith("Multi-label") and r["kappa"] is not None))
    H("8. Ordinal-variable results")
    table(HD, rows_for(lambda r: "Linear" in r["method"]))
    P("Both coders used only three of the five Evidence_Grade levels (E1, E2, E4); agreement is almost entirely on the diagonal, so kappa values of 1.000 rest on small numbers of observations in few categories and are not by themselves evidence of high reliability.")
    H("9. Percentage agreement")
    P("Q1-Q5 (Plan: percentage agreement only) and sparse theme labels:")
    table(["Variable", "Valid n", "Matches", "% agreement", "Positives C1/C2", "Note"], [[r["variable"] + ((": " + r["label"]) if r["label"] else ""), r["n_valid"], r["matches"], fm(r["pct"], 1), (f"{r['pos1']}/{r['pos2']}" if r["pos1"] is not None else ""), r["prevalence"] or r["status"]] for r in R if r["method"].startswith("% agreement only")])
    H("10. Bootstrap confidence intervals")
    nk = sum(1 for r in R if r["reps_req"])
    P("Bootstrap intervals were computed for %d statistics (%d replicates requested each: %d in total). Undefined replicates in total: %d (%.2f%%); %d statistics had at least one undefined replicate. The highest undefined proportion was %.2f%%." % (nk, J["nboot"], S["total_requested_reps"], S["total_undefined_reps"], 100.0 * S["total_undefined_reps"] / max(S["total_requested_reps"], 1), S["rows_with_undefined_reps"], max((r["undef_pct"] or 0) for r in R)))
    flags = collections.Counter(r["ci_stability"].split(";")[0] for r in R if r["reps_req"])
    P("Stability flags: " + "; ".join(f"{k}: {v}" for k, v in flags.items()) + ".")
    deg = [r for r in R if r["reps_req"] and "degenerate" in r["ci_stability"]]
    P("%d statistics have degenerate percentile intervals (every valid replicate identical, e.g. kappa 1.000 with CI 1.000 to 1.000). Such an interval reflects perfect agreement in the observed data and is not evidence of precision." % len(deg))
    H("11. Sparse-category results")
    sp = [r for r in R if r["method"].startswith("% agreement only (sparse")]
    table(["Label", "Positives C1", "Positives C2", "Valid n", "% agreement"], [[r["variable"] + ": " + r["label"], r["pos1"], r["pos2"], r["n_valid"], fm(r["pct"], 1)] for r in sp])
    P("All three labels are below the Plan threshold under either wording of the rule; no kappa is reported for them.")
    H("12. Applicability disagreements")
    table(["Paper", "Variable", "Coder 1", "Coder 2", "Determination", "Treatment"], [[a["paper_id"], a["variable"], a["coder1"], a["coder2"], a["determination"], a["treatment"]] for a in J["applicability"]], size=8)
    P("")
    for pid in ("S92", "C20", "S49"):
        P(f"{pid}: {EVID_PAGES[pid][0]}. {EVID_PAGES[pid][1]}")
    P("Evidence basis: the researcher's evidence digest, with the quoted facts re-checked against the text layer of the three PDFs in this analysis session. Figure content that is not exposed in the text layer (for example the data-source statement of C20 Figure 2) was not re-verified. None of the nine N/A-versus-value pairs was found to be structurally non-applicable; they are retained as applicability disagreements.")
    H("13. S49 sensitivity analysis")
    P("S49's Coder 1 value for Capability_Evidence ('Demonstrated') is outside the Plan scale. The primary weighted kappa excludes the pair (n=%d, kappa %s). The four hypothetical placements below are supplementary sensitivity bounds, not codebook mappings; the original value is unchanged." % (se["primary_n"], fm(se["primary_kappa"])))
    table(["Scenario", "n", "% agr.", "Weighted kappa", "95% CI", "Undef. reps"], [[s["scenario"], s["n"], fm(s["pct"], 1), fm(s["kappa"]), f"{s['lo']:.3f} to {s['hi']:.3f}", f"{s['undefined']} ({s['undef_pct']:.1f}%)"] for s in se["scenarios"]])
    P("Hypothetical minimum kappa %s; maximum %s." % (fm(se["kappa_min"]), fm(se["kappa_max"])))
    H("14. Disagreements and codebook issues")
    ct = collections.Counter(x["type"] for x in J["disagreements"])
    table(["Disagreement type", "Count"], [[k, v] for k, v in ct.most_common()])
    P("Cell-level detail is in IRR_Disagreement_Resolution.xlsx (consensus fields left blank). Codebook issues (invalid labels, N/A on Primary papers, Evidence_Grade definition for non-learner studies, Demonstrated, collapse-map design) are listed in Codebook_Clarification_Log.xlsx.")
    H("15. Limitations")
    for t in [
        "Small samples: Tier B variables rest on 16 to 19 papers; confidence intervals are wide where agreement is not perfect, and perfect agreement yields degenerate intervals.",
        "Prevalence and category sparsity: several variables show high prevalence of a single category; Evidence_Grade uses only three of five levels; three theme labels are below the sparse threshold.",
        "Study_Role gate: papers with unresolved roles were excluded from the sample, so 36/36 role agreement overstates reliability for difficult cases.",
        "Approved exclusions reduce valid n (S49 in eight analyses; S49, S64 and C28 in theme analyses) and several N/A and non-codebook pairs were excluded; some disagreement is therefore not reflected in kappa and is reported separately.",
        "Unresolved sampling-frame statement (75 versus 79/78) and unconfirmed prior exposure of Coder 2 to the earlier 18-paper sample.",
        "Collapse maps are the Plan's proposed groups; approval of their design is not documented.",
        "Handling of N/A in nominal variables (literal category in the primary variant) is an analytic choice; the companion variant is reported alongside.",
    ]:
        d.add_paragraph(t, style="List Bullet")
    H("16. Methodological conclusion")
    kr = [r for r in R if r["kappa"] is not None and r["variant"] == "primary"]
    ge = [r for r in kr if r["kappa"] >= 0.61]
    below = [r for r in kr if r["kappa"] < 0.61]
    lowci = [r for r in kr if r["ci_lo"] is not None and r["ci_lo"] < 0.61]
    P("Of %d primary-variant kappa estimates, %d have an unrounded point estimate of at least 0.61 and %d fall below it (%s). For %d of the %d, the lower bound of the bootstrap interval is below 0.61, so the data do not establish that the target is met with confidence for those variables. Several estimates equal 1.000, resting on small n and near-ceiling prevalence. The Q1-Q5 items and three sparse theme labels are reported as percentage agreement only. These are pre-consensus results; the nine applicability disagreements, the non-codebook labels and the unresolved researcher decisions remain open and should be addressed before the dataset is frozen." % (len(kr), len(ge), len(below), "; ".join(f"{r['variable']}{(': ' + r['label']) if r['label'] else ''} = {r['kappa']:.4f}" for r in below) or "none", len(lowci), len(kr)))
    P("AI assistance disclosure: the analysis script, workbooks and this report were prepared with AI assistance (Claude) and must be reviewed and approved by the researcher.")
    d.save(root / "Reports/IRR_Report_Preconsensus.docx")

    # ------------------------------------------------------------------ manifest, inventory, zip
    pdf_h = {k: (sha(v) if os.path.exists(v) else "NOT FOUND") for k, v in PDFS.items()}
    lines = []
    A = lines.append
    A("IRR PRE-CONSENSUS ANALYSIS MANIFEST"); A("Generated: " + datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds") + " UTC"); A("")
    A("== INPUTS (project copies; originals in 07_IRR/Input unchanged) ==")
    for f in J["integrity"]["files"]:
        A(f"{f['file']}\n  path:   {f['path']}\n  MD5:    {f['md5']}\n  SHA256: {f['sha256']}\n  expected MD5 check: {f['match']}")
    A(""); A("== NORMALIZATION =="); A("Coder 2 working copy: leading newline characters removed from 30 cells in 20 papers; no other change (no mapping, no label correction). Verified against the log; formatting differences: 0.")
    A("Checks:"); [A(f"  {c[0]}: {c[1]}") for c in J["integrity"]["checks"]]
    A(""); A("== SAMPLE =="); A("36 papers: 19 Primary, 12 Secondary, 5 Conceptual. Tier B n = 19 (papers both coders code as Primary). Sample unchanged.")
    A(""); A("== STATISTICAL PARAMETERS =="); A("Cohen's kappa; linear-weighted kappa (fixed Plan scales); per-label yes/no kappa; % agreement. Bootstrap: 2,000 paired percentile replicates; 95% CI (2.5th/97.5th percentile of valid replicates); seed 2026 combined per statistic via SeedSequence([2026, crc32(statistic key)]). Undefined kappa never reported as 1.000. Stability thresholds: <=10% / >10-20% / >20% undefined.")
    A(""); A("== EXCLUSION RULES =="); A("Decision 7: S49 excluded from GenAI_Type, Capability_Evidence, Arch_Pattern, Domain, Theory_Grounding, Eval_Type, Eval_Design, Comparison_Type. Theme pairs of S49, S64, C28 excluded (n=33). Invalid/non-codebook labels not mapped; affected pairs left out of that variable's kappa. N/A pairs: ordinal -> excluded from weighted kappa; nominal -> literal N/A kept in primary, removed in companion; multi-label per-label -> left out.")
    A(f"Exclusion register entries: {S['exclusions']}")
    A(""); A("== SOFTWARE ==")
    env = J["environment"]; A(f"Python: {env['python']}"); A(f"numpy {env['numpy']}; openpyxl {env['openpyxl']}; python-docx {docx.__version__ if hasattr(docx,'__version__') else 'n/a'}"); A(f"Platform: {env['platform']}")
    try:
        import sklearn; A(f"scikit-learn {sklearn.__version__} (verification only)")
    except Exception: pass
    A(f"Analysis run (UTC): {env['run_utc']}")
    A(""); A("== PDFs consulted for applicability (read-only; text layer extracted in this session) ==")
    for k, v in PDFS.items(): A(f"{k}: {v}\n  SHA256: {pdf_h[k]}")
    A(""); A("== VERIFICATION =="); A(f"IRR_Verify.py: {V['rows_checked']} rows re-computed independently (scikit-learn + independent pair selection + plain-loop bootstrap); mismatches: {V['mismatches']}")
    A(""); A("== SUMMARY COUNTS =="); [A(f"{k}: {v}") for k, v in S.items() if not isinstance(v, list)]
    A(""); A("== UNRESOLVED LIMITATIONS =="); [A(f"- {o[1]}") for o in outst]
    A(""); A("== OUTPUT INVENTORY (SHA256 in Manifests/SHA256_inventory.txt) ==")
    manifest_path = root / "Manifests/IRR_Manifest.txt"
    outputs = ["Results/IRR_Results_Preconsensus.xlsx", "Results/results.json", "Results/IRR_Verification.json", "Reports/IRR_Report_Preconsensus.docx",
               "Analysis/IRR_Analysis.py", "Analysis/IRR_Verify.py", "Analysis/IRR_Package_Builder.py", "Disagreement_Resolution/IRR_Disagreement_Resolution.xlsx",
               "Decision_Logs/IRR_Decision_Log.xlsx", "Decision_Logs/Codebook_Clarification_Log.xlsx"]
    for o in outputs: A(f"{o}\n  SHA256: {sha(root / o)}\n  MD5: {md5(root / o)}")
    A("Manifests/IRR_Manifest.txt (this file)"); A("Manifests/SHA256_inventory.txt")
    open(manifest_path, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    inv = []
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.name != "SHA256_inventory.txt":
            inv.append(f"{sha(p)}  {p.relative_to(root).as_posix()}")
    open(root / "Manifests/SHA256_inventory.txt", "w", encoding="utf-8").write("\n".join(inv) + "\n")
    zp = root.parent / "IRR_Project_Package.zip"
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(root.rglob("*")):
            if p.is_file(): z.write(p, ("IRR_Project/" + p.relative_to(root).as_posix()))
    open(root.parent / "IRR_Project_Package.zip.sha256.txt", "w").write(f"{sha(zp)}  IRR_Project_Package.zip\n")
    print("built; zip sha256", sha(zp))

if __name__ == "__main__":
    main()
