"""Builds 03_Audit/Value_Harmonization_Map.xlsx. Read-only on workbooks. Nothing is applied to any Coding sheet."""
import openpyxl, collections, re, hashlib
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as L
ORIG = "D:/Metaverse/SLR_Metaverse_Project/01_Data/01_Original/SLR_Master_Workbook_Original.xlsx"
OUT = "D:/Metaverse/SLR_Metaverse_Project/03_Audit/Value_Harmonization_Map.xlsx"
sha = hashlib.sha256(open(ORIG, "rb").read()).hexdigest()
wb = openpyxl.load_workbook(ORIG, data_only=True)
ws = wb["Coding"]; H = {ws.cell(1, c).value: c for c in range(1, 56) if ws.cell(1, c).value}
rows = {ws.cell(r, 1).value: r for r in range(2, 177)}
cell = lambda pid, h: f"{L(H[h])}{rows[pid]}"
val = lambda pid, h: ws.cell(rows[pid], H[h]).value
pdf = lambda pid: ("Core" if pid[0] == "C" else "Supporting") + f"\\{pid}.pdf"
PDFDIR = "C:\\Users\\HP\\Downloads\\Final-Selected-Papers\\"
# codebook
cb = collections.OrderedDict(); cbrow = {}
for r in wb["General_codebook"].iter_rows(min_row=2, values_only=True):
    if r[0]:
        cb.setdefault(r[1], []).append(str(r[2]).strip()); cbrow[(r[1], str(r[2]).strip())] = r[0]
multi = {}
for r in wb["General_codebook"].iter_rows(min_row=2, values_only=True):
    if r[0]: multi[r[1]] = str(r[9]).strip().lower().startswith("y")
def tokens(pid, h):
    x = val(pid, h); return [p.strip() for p in str(x).split(";")] if multi.get(h, False) or ";" in str(x) else [str(x).strip()]
def swap(pid, h, old, new):
    parts = [p.strip() for p in str(val(pid, h)).split(";")]
    return "; ".join(new if p == old else p for p in parts)
def papers_with(h, token):
    return [pid for pid in rows if token in tokens(pid, h)]
sheets = {}
# ---- Approved ----
A = []
for pid in papers_with("Edu_Level", "Higher-Education"):
    if val(pid, "Edu_Level") == "Higher-Education":
        A.append(("A1", pid, "Edu_Level", "Higher-Education", "Higher-ed", "Label variant: same concept as codebook Higher-ed ('University or college learners').", cbrow[("Edu_Level", "Higher-ed")], "Researcher decision B, 2026-12-12"))
for pid in papers_with("Future_Cat", "Ethical"):
    A.append(("A2", pid, "Future_Cat", "Ethical", "Ethics", "Label variant: codebook Ethics = 'privacy, fairness, safety, or responsible use'. Only this token is replaced; other tokens in the cell are unchanged.", cbrow[("Future_Cat", "Ethics")], "Researcher decision B, 2026-12-12"))
approved = []
for mid, pid, h, old, new, why, code, appr in A:
    approved.append([f"HM-{len(approved)+1:03d}", "Approved - NOT applied", pid, "Coding", cell(pid, h), h, val(pid, h), old, new, swap(pid, h, old, new), why, code, appr, "No (stored separately; original Coding value unchanged)"])
# ---- Conditional ----
C = [
 ("S95", "Edu_Level", "Secondary", "K-12", "Verify in the S95 PDF that the learners called 'Secondary' are school students (codebook K-12 = primary or secondary school learners). The token Higher-Education in the same cell is covered by approved rule A1 and would become Higher-ed.", "Edu_Level"),
 ("C14", "Agentic_Level", "Multi-agent", "Agentic", "Verify individually that C14 explicitly describes at least one agentic feature (codebook AGL-01 lists memory and multi-agent coordination). Workbook evidence: 8 generative agents with memory-retrieve structures operating autonomously.", "Agentic_Level"),
 ("S99", "Agentic_Level", "Multi-agent", "Agentic", "Verify individually that S99 explicitly describes agent coordination (workbook evidence: auction-based mechanism coordinating AVs and RSUs) and that it counts as an agentic feature under AGL-01.", "Agentic_Level"),
 ("C53", "Closed_Loop", "None", "No", "Verify against codebook 'No' = one-way interaction with no perception of state and no adaptation. Workbook: Agentic_Level = None for C53.", "Closed_Loop"),
 ("S95", "Closed_Loop", "None", "No", "Verify against codebook 'No' definition. Workbook: Agentic_Level = None for S95; the paper describes a conceptual 4-layer model tested with ML/SEM on public datasets.", "Closed_Loop"),
]
cond = []
for pid, h, old, new, ver, ctx in C:
    ev = {"Edu_Level": "Role_Specify", "Agentic_Level": "Agentic_Evid", "Closed_Loop": "ClosedLoop_Evid"}[h]
    cond.append([f"HC-{len(cond)+1:03d}", "Conditional - do NOT apply", pid, "Coding", cell(pid, h), h, val(pid, h), old, new, swap(pid, h, old, new), ver, str(val(pid, ev))[:300], PDFDIR + pdf(pid), "Pending PDF verification and researcher approval"])
# ---- HOLD ----
HD = []
def add(group, pid, h, tok, note):
    ctx = {"Capability_Evidence": "CapEvidence_Evid", "Agentic_Level": "Agentic_Evid", "Eval_Type": "Eval_Evid", "Limitation_Cat": "Limitation_Evidence", "Future_Cat": "Future_Evidence", "Closed_Loop": "ClosedLoop_Evid"}[h]
    theme = {"Limitation_Cat": "Limitation_Theme", "Future_Cat": "Future_Theme"}.get(h)
    HD.append([f"HH-{len(HD)+1:03d}", group, pid, "Coding", cell(pid, h), h, val(pid, h), tok, (str(val(pid, theme)) if theme else ""), str(val(pid, ctx))[:300], PDFDIR + pdf(pid), note, "HOLD: no recode without row-level evidence and researcher approval"])
for pid in papers_with("Capability_Evidence", "Demonstrated"): add("Researcher HOLD", pid, "Capability_Evidence", "Demonstrated", "Which codebook level (Implemented, Technically-validated, User-tested) does the paper itself support? Quote and page.")
for pid in papers_with("Agentic_Level", "Single-agent"): add("Researcher HOLD", pid, "Agentic_Level", "Single-agent", "Does the paper describe any listed agentic feature (planning, memory, tool use, environment interaction, adaptation, multi-agent coordination), or only conversation?")
for pid in papers_with("Capability_Evidence", "None"): add("Researcher HOLD", pid, "Capability_Evidence", "None", "Capability_Evidence has no None code. Was a system built (Implemented), tested on data (Technically-validated), or only proposed (Mentioned)?")
for pid in papers_with("Limitation_Cat", "Methodological"): add("Researcher HOLD", pid, "Limitation_Cat", "Methodological", "Which codebook Limitation_Cat codes (Small-sample, Short-duration, Other, and so on) does the paper's limitation text support? Is Limitation_Other_Specify needed?")
for pid in papers_with("Limitation_Cat", "Technical"): add("Researcher HOLD", pid, "Limitation_Cat", "Technical", "As above: Latency, Hallucination, Memory, Grounding, Scalability, Cost or Other?")
for pid in papers_with("Limitation_Cat", "Ethical"): add("Researcher HOLD", pid, "Limitation_Cat", "Ethical", "Privacy, Bias, Accessibility or Other? (Limitation_Cat has no Ethics code.)")
for pid in papers_with("Future_Cat", "Methodological"): add("Researcher HOLD", pid, "Future_Cat", "Methodological", "Larger-study, Longitudinal or Other?")
for pid in papers_with("Future_Cat", "Technical"): add("Researcher HOLD", pid, "Future_Cat", "Technical", "Multi-modal-extension or Other?")
for pid in papers_with("Eval_Type", "Quantitative-tracking"): add("Researcher HOLD", pid, "Eval_Type", "Quantitative-tracking", "What is measured: system behaviour (Technical), user perception, or learning? Quote the measure.")
for pid in papers_with("Eval_Type", "Quantitative"): add("Carried over, not yet decided", pid, "Eval_Type", "Quantitative", "Method label, not a measured construct: which Eval_Type codes does the measure support?")
for pid in papers_with("Eval_Type", "Mixed-methods"): add("Carried over, not yet decided", pid, "Eval_Type", "Mixed-methods", "Which Eval_Type codes (for example Usability-perception and Qualitative) do the measures support?")
for pid in rows:
    if val(pid, "Closed_Loop") == "None" and pid == "C25": add("Carried over, not yet decided", pid, "Closed_Loop", "None", "Depends on the Agentic_Level decision (Single-agent HOLD). Does the NPC perceive state and adapt?")
# ---- Classification and inventory ----
POLICY = {"N/A": "N/A (missing-value policy label)", "Not-reported": "Not-reported (policy label)", "None": "None (policy label)", "Unclear": "Unclear (policy label)"}
free = {"Arch_Specify", "Role_Specify", "Claimed_Benefit"}
cls = []; inv = []
for v, codes in cb.items():
    has_other = "Other" in codes; numeric = codes == ["(number)"]; isfree = codes[0].startswith("(free text")
    if isfree: kind, why = "Free text by design", f"Codebook value is '{codes[0]}'"
    elif numeric: kind, why = "Numeric by design", "Codebook value is '(number)'; Not-reported and N/A are policy labels"
    elif has_other: kind, why = "Controlled list with an Other code", "Codebook has an 'Other' code (some definitions ask for 'Other: <words>' or a companion Specify field)"
    else: kind, why = "Controlled closed list", "No 'Other' code and no free-text value in the codebook; open coding is not stated"
    counts = collections.Counter(); who = collections.defaultdict(list)
    for pid in rows:
        x = val(pid, v)
        if x in (None, ""): continue
        parts = [p.strip() for p in str(x).split(";")] if (multi[v] or ";" in str(x)) else [str(x).strip()]
        for p in parts:
            if p in codes or kind in ("Free text by design",) : continue
            if kind == "Numeric by design" and re.fullmatch(r"\d+(\.0)?", p): continue
            if v == "Platform" and p.startswith("Other:"): continue
            if v in ("Q1_Aim", "Q2_Sample", "Q3_Instrument", "Q4_Comparison", "Q5_Limitations") and p in ("1", "0", "1.0", "0.0"): continue
            counts[p] += 1; who[p].append(pid)
    non = {p: n for p, n in counts.items() if p not in POLICY}
    pol = {p: n for p, n in counts.items() if p in POLICY}
    cls.append([v, kind, why, "Yes" if multi[v] else "No", len(codes), len(non), sum(non.values()), "; ".join(f"{p} ({n})" for p, n in pol.items()),
                "Not an error by itself: a non-codebook value needs a researcher decision (map, keep as open-coded, or recode through the correction protocol)." if non else "No non-codebook values found"])
    for p, n in sorted(counts.items(), key=lambda t: -t[1]):
        inv.append([v, kind, p, "Policy label" if p in POLICY else "Non-codebook value", n, ", ".join(who[p][:25]) + (" ..." if len(who[p]) > 25 else "")])
for r in cls:
    if r[0] == "Domain": r[8] += " Note: the codebook defines Engineering as including 'architecture, urban planning, and construction', so observed values such as Urban-Planning, Architecture and AECO may correspond to Engineering. Not mapped here."
    if r[0] == "Platform": r[8] = "Platform accepts 'Other: <2 to 4 words>'. " + r[8]
# ---- write ----
out = openpyxl.Workbook(); out.remove(out.active)
def sheet(name, head, data, widths):
    s = out.create_sheet(name); s.append(head)
    for r in data: s.append(r)
    for c in s[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="305496"); c.alignment = Alignment(wrap_text=True, vertical="top")
    for i, w in enumerate(widths, 1): s.column_dimensions[L(i)].width = w
    for row in s.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
    s.freeze_panes = "A2"; s.auto_filter.ref = s.dimensions
    return s
readme = out.create_sheet("README")
for line in [
 ["Value_Harmonization_Map", ""],
 ["Status", "Researcher decisions of 2026-12-12 recorded. NOTHING in this file has been applied to any workbook. Original Coding values are unchanged."],
 ["Source workbook", "01_Data/01_Original/SLR_Master_Workbook_Original.xlsx (identical to Working.xlsx); SHA-256 " + sha],
 ["Sheets", "Approved_Map (approved, not applied); Conditional_Pending (verify first); HOLD_Values (no recode without row-level evidence); Variable_Classification; NonCodebook_Inventory; Provenance"],
 ["Rule", "Applying any row later must go through the correction protocol: Paper_ID, field, codebook definition, PDF page, old and new value in Correction_Log.xlsx, in a new working copy."],
 ["Not inferred", "No claim is made about why non-codebook values exist (no provenance for a separate coding pass has been given)."],
]: readme.append(line)
readme.column_dimensions["A"].width = 22; readme.column_dimensions["B"].width = 140
readme["A1"].font = Font(bold=True, size=14)
for r in readme.iter_rows():
    for c in r: c.alignment = Alignment(wrap_text=True, vertical="top")
sheet("Approved_Map", ["Map_ID", "Status", "Paper_ID", "Sheet", "Cell", "Column", "Original_Cell_Value", "Token_Original", "Token_Harmonized", "Harmonized_Cell_Value", "Rationale", "Codebook_Code_ID", "Approval", "Applied_To_Workbook"], approved, [9, 20, 9, 9, 8, 16, 28, 14, 14, 28, 60, 10, 28, 36])
sheet("Conditional_Pending", ["Map_ID", "Status", "Paper_ID", "Sheet", "Cell", "Column", "Original_Cell_Value", "Token_Original", "Token_Candidate", "Candidate_Cell_Value", "Verification_Required", "Workbook_Evidence", "PDF", "State"], cond, [9, 22, 9, 9, 8, 16, 28, 14, 14, 28, 70, 60, 70, 30])
sheet("HOLD_Values", ["Hold_ID", "Group", "Paper_ID", "Sheet", "Cell", "Column", "Original_Cell_Value", "Held_Token", "Related_Theme_Field", "Workbook_Evidence (first 300 chars)", "PDF", "Question_For_PDF_Check", "State"], HD, [9, 22, 9, 9, 8, 18, 30, 18, 40, 70, 60, 70, 36])
sheet("Variable_Classification", ["Variable", "Classification (from codebook definition)", "Basis", "Multi_Label", "Codebook_values", "Distinct_non_codebook_values", "Cells_with_non_codebook_values", "Policy labels present (not in this variable's list)", "Note"], cls, [22, 30, 50, 10, 12, 14, 14, 50, 80])
sheet("NonCodebook_Inventory", ["Variable", "Classification", "Observed_value", "Type", "Papers", "Paper_IDs (first 25)"], inv, [22, 30, 50, 22, 8, 80])
prov = [["Source file", ORIG], ["SHA-256", sha], ["Built by", "03_Audit/Audit_Reports/build_harmonization_map.py"], ["Date", "2026-12-12"],
        ["Decision B - approved", "Higher-Education -> Higher-ed; Future_Cat Ethical -> Ethics"],
        ["Decision B - conditional", "Secondary -> K-12 (verify S95 PDF); Multi-agent -> Agentic (verify C14 and S99 individually); Closed_Loop None -> No (verify C53 and S95 evidence)"],
        ["Decision B - HOLD", "Demonstrated; Single-agent; Capability_Evidence None; Methodological; Technical; Limitation_Cat Ethical; Quantitative-tracking"],
        ["Carried over, undecided", "Eval_Type Quantitative and Mixed-methods; Closed_Loop None for C25 (previously HOLD in the proposal)"],
        ["Withdrawn", "The earlier observation that non-codebook values cluster in 12 papers is withdrawn as an inference: there is no provenance for a separate coding pass."]]
sheet("Provenance", ["Item", "Detail"], prov, [28, 140])
out.move_sheet("README", offset=-10)
out.save(OUT)
print("approved", len(approved), "conditional", len(cond), "hold", len(HD), "classified vars", len(cls), "inventory rows", len(inv))
print(collections.Counter(r[1] for r in cls))
