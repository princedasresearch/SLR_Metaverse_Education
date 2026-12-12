"""Workbook cleanup v2 (reproducible). Reads the Working workbook, writes Working_v2 + Correction_Log.xlsx.
Never touches the Original workbook. Run: python -X utf8 -I cleanup_workbook_v2.py"""
import openpyxl, copy, datetime, collections
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.table import Table

BASE = "D:/Metaverse/SLR_Metaverse_Project/"
SRC = BASE + "01_Data/02_Working/SLR_Master_Workbook_Working.xlsx"
DST = BASE + "01_Data/02_Working/SLR_Master_Workbook_Working_v2.xlsx"
LOG = BASE + "03_Audit/Correction_Log.xlsx"
TODAY = datetime.date(2026, 12, 12).isoformat()
log = []  # dict rows
def L(sheet, cell, column, pid, old, new, reason, action, cat):
    log.append(dict(Log_ID=f"CL-{len(log)+1:04d}", Date=TODAY, Category=cat, Sheet=sheet, Cell=cell, Column=column,
                    Paper_ID=pid, Original_Value=old, Revised_Value=new, Reason=reason, Action_Taken=action))

wb = openpyxl.load_workbook(SRC)

# ---- 1. Agentic_Features EMPTY -> None (only after verification: Level in Conversational-only/None) ----
ws = wb["Coding"]
H = {ws.cell(1, c).value: c for c in range(1, ws.max_column + 1) if ws.cell(1, c).value}
n_empty = 0; flagged = []
for r in range(2, 177):
    v = ws.cell(r, H["Agentic_Features"]).value
    if isinstance(v, str) and v.strip().upper() == "EMPTY":
        n_empty += 1
        lvl = ws.cell(r, H["Agentic_Level"]).value; role = ws.cell(r, H["Study_Role"]).value
        evid = ws.cell(r, H["Agentic_Evid"]).value
        if role == "Primary" and lvl in ("Conversational-only", "None") and evid not in (None, ""):
            ws.cell(r, H["Agentic_Features"]).value = "None"
            L("Coding", ws.cell(r, H["Agentic_Features"]).coordinate, "Agentic_Features", ws.cell(r, 1).value, v, "None",
              f"Verified: Study_Role=Primary, Agentic_Level='{lvl}' (codebook: no agentic feature shown/scripted) and Agentic_Evid is filled, so 'EMPTY' means assessed-and-absent. Matches existing coding of C53 and S95 (Level=None, Features=None).",
              "Replaced", "Missing-value")
        else:
            flagged.append(ws.cell(r, 1).value)
print("EMPTY found:", n_empty, "flagged:", flagged)

# ---- 2. Ghost formulas ----
for rng in ("AX177:AX199", "BC177:BC186"):
    cells = [c for row in ws[rng] for c in row]
    assert all(isinstance(c.value, str) and c.value.startswith("=") for c in cells if c.value not in (None, ""))
    for c in cells:
        if c.value not in (None, ""):
            L("Coding", c.coordinate, ws.cell(1, c.column).value, None, c.value, "(cleared)",
              "Unused formula outside the data range (data ends at row 176; Paper_ID in column A is blank).", "Cleared", "Ghost formula")
            c.value = None

# ---- 3. Comments/notes ----
for s in wb:
    for row in s.iter_rows():
        for c in row:
            if c.comment:
                L(s.title, c.coordinate, s.cell(1, c.column).value, s.cell(c.row, 1).value if s.title != "Pre-Screening" else None,
                  "NOTE: " + c.comment.text, "(removed)", "Researcher instruction: remove all cell notes/comments. Text archived here.", "Removed", "Comment")
                c.comment = None

# ---- 4. Research_Questions ----
rq = wb["Research_Questions"]
def setv(sheet, coord, new, reason, cat):
    c = sheet[coord]; old = c.value
    if old != new:
        L(sheet.title, coord, sheet.cell(1, c.column).value, None, old, new, reason, "Revised", cat); c.value = new
setv(rq, "E5", "Is each capability only mentioned or proposed, implemented as a working prototype without reported testing, technically validated, or user-tested?",
     "Wording aligned to Capability_Evidence codebook categories (Mentioned = proposed/claimed/planned; Implemented = prototype without test; Technically-validated; User-tested). Coding taxonomy not changed.", "RQ")
setv(rq, "C11", "For which educational functions, domains, and education levels are these systems designed, and how explicitly are they grounded in pedagogical theory?",
     "No Learner_Group field exists. Edu_Level (K-12, Higher-ed, Professional, Vocational, Not-reported) is the only coded learner-population variable, so 'learner groups' was narrowed to 'education levels'.", "RQ")
setv(rq, "E18", "What designs, sample sizes, and comparison conditions are used, and is any follow-up or delayed measurement reported?",
     "Follow-up duration is not coded. Only presence of follow-up/delayed measurement is available (Eval_Design = Longitudinal). 'follow-up periods' narrowed to presence of follow-up.", "RQ")
setv(rq, "C21", "What technical, methodological, pedagogical, ethical, and deployment limitations do the included studies report, how do these limitations relate to the capability, architecture, and evidence patterns identified in RQ1 to RQ4, and what cross-study research gaps can be synthesized from the reported limitations, proposed future directions, and evidence patterns?",
     "No dedicated research-gap field exists. The gap component is made explicit and defined as a transparent synthesis from Limitation_*, Future_* and evidence fields (Analysis_Map #19). No RQ5.4 added.", "RQ")
# alignment columns
hdr = ["Coding_Columns", "Analysis_Map_Ref", "Expected_Output", "Answerability", "Revision_Note", "Main_RQ_Alignment"]
base_style = rq["E1"]
for i, h in enumerate(hdr):
    c = rq.cell(1, 6 + i, h); c.font = copy.copy(base_style.font); c.fill = copy.copy(base_style.fill); c.border = copy.copy(base_style.border); c.alignment = Alignment(wrap_text=True, vertical="top")
A = {
 2: ("GenAI_Type; GenAI_Evid", "#3", "Table + bar chart (multi-label counts); N/A shown separately", "Fully answerable", "Unchanged"),
 3: ("Multimodal; Multimodal_Evid; Capability_Profile", "#3", "Bar chart / counts (Yes, No, Unclear)", "Fully answerable", "Unchanged"),
 4: ("Agentic_Level; Agentic_Features; Agentic_Evid", "#3", "Bar charts (level; multi-label features)", "Fully answerable", "Unchanged. Non-codebook values (Single-agent, Multi-agent) need a researcher decision before counting."),
 5: ("Capability_Evidence; CapEvidence_Evid; Study_Role; Capability_Profile", "#3, #9", "Table of Capability_Evidence counts; cross-tab with Capability_Profile", "Fully answerable for Primary system papers; proposed-only concepts are identified through Study_Role = Conceptual and Capability_Evidence = Mentioned", "Revised wording (Mentioned/Implemented/Technically-validated/User-tested). Values 'Demonstrated' and 'None' are not in the codebook: researcher decision pending."),
 7: ("Arch_Pattern; Arch_Specify; ClosedLoop_Evid", "#4", "Bar chart; table of Arch_Specify descriptions; descriptive synthesis", "Partially answerable: components and data flows exist only as free-text Arch_Specify", "Unchanged. Report component and data-flow findings descriptively."),
 8: ("Closed_Loop; ClosedLoop_Evid; Arch_Pattern", "#4", "Heat map Arch_Pattern x Closed_Loop", "Fully answerable", "Unchanged"),
 9: ("Platform; Deployment", "#5", "Bar chart (multi-label); table of Deployment counts", "Fully answerable", "Unchanged"),
 11: ("Instructional_Role; Role_Specify", "#6", "Bar chart of roles (sparse roles grouped)", "Fully answerable", "Unchanged"),
 12: ("Domain; Edu_Level; Study_Role", "#2", "Bar charts; Domain x Edu_Level table; N/A reported separately", "Fully answerable (education level is the learner-population proxy)", "Unchanged. Edu_Level values 'Higher-Education' and 'Secondary' differ from codebook labels: decision pending."),
 13: ("Theory_Grounding; Study_Role", "#7", "Bar chart (Integrated, Cited-only, None)", "Fully answerable", "Unchanged"),
 14: ("Capability_Profile; Arch_Pattern; Instructional_Role", "#6", "Instructional_Role x Capability_Profile matrix", "Partially answerable: sparse cells, descriptive only", "Unchanged"),
 16: ("Eval_Type", "#8", "Bar chart (multi-label)", "Fully answerable", "Unchanged"),
 17: ("Eval_Type (Learning-outcome vs Usability-perception, Technical, Qualitative); Study_Role", "#8", "Derived counts from multi-label Eval_Type", "Fully answerable", "Unchanged"),
 18: ("Eval_Design; Sample_Size; Comparison_Type; Eval_Evid", "#8", "Tables of designs, sample sizes (median, range), comparison types", "Fully answerable for designs, sample sizes and comparisons. Only presence of follow-up (Eval_Design = Longitudinal) is answerable; follow-up length is not coded.", "Revised: 'follow-up periods' replaced by presence of follow-up or delayed measurement."),
 19: ("Claimed_Benefit; Claim_Supported; Claim_Evid; Evidence_Grade", "#10", "Stacked bar Claim_Supported by Evidence_Grade; claims table", "Fully answerable (Claimed_Benefit is free text: group thematically)", "Unchanged"),
 21: ("Limitation_Cat; Limitation_Theme; Limitation_Evidence; Limitation_Other_Specify", "#11", "Bar charts; verbatim 'Other' table", "Fully answerable", "Unchanged"),
 22: ("Limitation_Theme; Arch_Pattern; Capability_Profile; Evidence_Grade", "#13", "Heat map; table", "Partially answerable: sparse groups, descriptive only, no inference", "Unchanged"),
 23: ("Future_Cat; Future_Theme; Future_Evidence; Future_Other_Specify", "#12", "Bar chart; limitation-to-future alignment", "Fully answerable", "Unchanged"),
}
MAIN = {2: "RQ1.1 to RQ1.4 all map to coded fields (Analysis #3, #9).", 7: "RQ2.1 to RQ2.3 map to coded fields; components and data flows are descriptive (Analysis #4, #5).",
        11: "Functions, domains and education levels are coded; learner groups beyond education level are not (Analysis #2, #6, #7).",
        16: "RQ4.1 to RQ4.4 map to coded fields; follow-up length is not coded (Analysis #8 to #10, #14).",
        21: "Limitations and future directions are coded. Research gaps are a derived thematic synthesis (Analysis #11 to #13, #19), not a coded variable."}
for r, vals in A.items():
    for i, v in enumerate(vals):
        c = rq.cell(r, 6 + i, v); c.alignment = Alignment(wrap_text=True, vertical="top")
        L("Research_Questions", c.coordinate, hdr[i], None, None, v, "Added alignment of sub-question to coding columns, analysis, output and answerability.", "Added", "RQ alignment")
for r, v in MAIN.items():
    c = rq.cell(r, 11, v); c.alignment = Alignment(wrap_text=True, vertical="top")
    L("Research_Questions", c.coordinate, "Main_RQ_Alignment", None, None, v, "Added main-question alignment summary.", "Added", "RQ alignment")
for col, w in zip("FGHIJK", (38, 14, 38, 42, 46, 46)): rq.column_dimensions[col].width = w

# ---- 5. Analysis_Map ----
am = wb["Analysis_Map"]
def find_row(n):
    for r in range(2, 21):
        if am.cell(r, 1).value == n: return r
def append_note(n, add, reason):
    r = find_row(n); c = am.cell(r, 7); old = c.value; new = (old + " " if old else "") + add
    L("Analysis_Map", c.coordinate, "Notes", None, old, new, reason, "Revised", "Analysis_Map"); c.value = new
append_note(2.0, "Education level (Edu_Level) is the only learner-population variable coded; no separate learner-group field exists.", "Aligns RQ3 wording with available coding.")
append_note(3.0, "Codebook labels for Capability_Evidence: Mentioned (proposed, claimed or planned), Implemented (prototype without test), Technically-validated, User-tested. Observed values 'Demonstrated' (6) and 'None' (1) are not codebook labels: report separately until the researcher decides.", "Aligns RQ1.4 wording with codebook categories.")
append_note(8.0, "Follow-up: only presence of follow-up or delayed measurement is analysed (Eval_Design = Longitudinal). Follow-up duration is not coded and is not analysed.", "Aligns RQ4.3 with available coding.")
append_note(11.0, "Feeds the research-gap synthesis (#19).", "Cross-reference to new analysis.")
append_note(12.0, "Feeds the research-gap synthesis (#19).", "Cross-reference to new analysis.")
new_row = am.max_row if am.cell(am.max_row,1).value else 19
for r in range(2, 200):
    if am.cell(r, 1).value is None: new_row = r; break
vals = [19.0, "Research-gap synthesis (derived, thematic)", "4.7 and 6",
        "Limitation_Theme, Future_Theme, Limitation_Cat, Future_Cat, Evidence_Grade, Claim_Supported, Capability_Profile, Arch_Pattern (Coding); Reported_Gaps, Review_Relevant_Gap (Literature _Matrix, free text)",
        "Table: cross-study research-gap register (gap statement, supporting Paper_IDs, supporting counts, evidence base); reuse Fig. 18.",
        "RQ5 (main question: research gaps)",
        "No new coding field and no RQ5.4. Procedure: (1) count papers per Limitation_Theme (#11) and per Future_Theme (#12); (2) build per-paper limitation-to-future pairs; (3) from #9, #10 and #13 list capability or architecture groups with weak Evidence_Grade or unsupported claims; (4) a candidate gap is a theme that is frequently reported as a limitation, or is not matched by proposed future work, or sits in a sparse or weak-evidence group; (5) the researcher fixes the thresholds before counting; (6) free-text Reported_Gaps and Review_Relevant_Gap are used only to corroborate and are coded thematically with Paper_ID traceability. Gap statements are review-author synthesis, not coded data. Use of the Matrix gap fields needs researcher approval."]
for i, v in enumerate(vals):
    c = am.cell(new_row, 1 + i, v); src = am.cell(new_row - 1, 1 + i)
    c.font = copy.copy(src.font); c.fill = copy.copy(src.fill); c.border = copy.copy(src.border); c.alignment = copy.copy(src.alignment); c.number_format = src.number_format
    L("Analysis_Map", c.coordinate, am.cell(1, 1 + i).value, None, None, v, "New analysis row defining a transparent research-gap synthesis.", "Added", "Analysis_Map")
tbl = am.tables["Table_5"]; tbl.ref = f"A1:G{new_row}"
if tbl.autoFilter is not None: tbl.autoFilter.ref = tbl.ref
am.row_dimensions[new_row].height = None

# ---- 6. Recalc on open ----
wb.calculation.fullCalcOnLoad = True
wb.save(DST)

# ---- Correction log workbook ----
lw = openpyxl.Workbook(); s = lw.active; s.title = "Correction_Log"
cols = ["Log_ID", "Date", "Category", "Sheet", "Cell", "Column", "Paper_ID", "Original_Value", "Revised_Value", "Reason", "Action_Taken"]
s.append(cols)
for e in log: s.append([ (str(e[k])[:32000] if e[k] is not None else None) for k in cols])
for c in s[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="305496")
s.freeze_panes = "A2"; s.auto_filter.ref = s.dimensions
for col, w in zip("ABCDEFGHIJK", (10, 11, 15, 20, 9, 22, 9, 60, 60, 70, 11)): s.column_dimensions[col].width = w
sm = lw.create_sheet("Summary"); cnt = collections.Counter((e["Category"], e["Action_Taken"]) for e in log)
sm.append(["Category", "Action_Taken", "Count"]);
for (k, a), n in sorted(cnt.items()): sm.append([k, a, n])
sm.append([]); sm.append(["Source workbook", "01_Data/02_Working/SLR_Master_Workbook_Working.xlsx (backup: 02_Working/_backup/)"])
sm.append(["Output workbook", "01_Data/02_Working/SLR_Master_Workbook_Working_v2.xlsx"]); sm.append(["Paper-level coding values changed", sum(1 for e in log if e["Category"] == "Missing-value")])
for c in sm[1]: c.font = Font(bold=True)
sm.column_dimensions["A"].width = 34; sm.column_dimensions["B"].width = 80
lw.save(LOG)
print("log rows", len(log), dict(cnt))
