"""Read-only PRISMA reconciliation. Reads 01_Original workbook; writes nothing except stdout."""
import openpyxl, collections, re, json
P = "D:/Metaverse/SLR_Metaverse_Project/01_Data/01_Original/SLR_Master_Workbook_Original.xlsx"
wb = openpyxl.load_workbook(P, data_only=True)
fl = lambda x: int(x) if isinstance(x, (int, float)) and x == int(x) else x
norm = lambda s: re.sub(r"\W+", "", str(s).lower())
ps = wb["Pre-Screening"]
rows = {r: [ps.cell(r, c).value for c in range(1, 13)] for r in range(2, 352)}
out = {}
ids = {fl(v[0]): (r, v) for r, v in rows.items() if v[0] not in (None, "")}
out["ps_rows_with_id"] = len(ids); out["ps_rows_fully_empty"] = [r for r, v in rows.items() if all(x in (None, "") for x in v)]
dec = collections.Counter(v[11] if v[11] else "<blank>" for r, v in rows.items() if v[0] not in (None, ""))
out["decision_by_id_rows"] = dict(dec)
blank = [i for i, (r, v) in ids.items() if not v[11]]
out["placeholder_ids"] = (min(blank), max(blank), len(blank), sum(1 for i in blank if any(x not in (None, "") for x in ids[i][1][1:])))
block = [i for i in ids if isinstance(i, int) and i <= 255]
out["block_1_255_ids_present"] = len(block); out["block_missing_ids"] = [i for i in range(1, 256) if i not in ids]
dups = [(i, ids[i][1][1]) for i in ids if ids[i][1][11] == "Excluded" and re.match(r"\s*duplicate", str(ids[i][1][1]), re.I)]
tg = []
for i, t in dups:
    m = re.search(r"(\d+)", t); tgt = int(m.group(1)) if m else None
    tg.append((i, t, tgt, ids[tgt][1][11] if tgt in ids else "target-not-in-sheet", bool(ids[tgt][1][1]) if tgt in ids else None))
out["dup_labelled"] = len(dups); out["dup_target_decisions"] = dict(collections.Counter(x[3] for x in tg))
out["dup_targets"] = tg
ex = [v for i, (r, v) in ids.items() if v[11] == "Excluded" and not re.match(r"\s*duplicate", str(v[1]), re.I)]
out["excluded_non_dup"] = len(ex)
names = ["Peer Reviewed", "Education", "Metaverse", "GenAI", "Multimodal_AI", "Agentic_AI", "Framework"]
out["excluded_non_dup_has_criteria"] = sum(1 for v in ex if v[3] not in (None, ""))
out["excluded_with_at_least_one_No"] = sum(1 for v in ex if any(x == "No" for x in v[3:10]))
out["tier_by_decision"] = {d: dict(collections.Counter(v[10] for i, (r, v) in ids.items() if v[11] == d)) for d in ("Included", "Excluded")}
# Unaccessed
un = wb["Unaccessed_papers"]
U = [(fl(un.cell(r, 1).value), un.cell(r, 2).value, un.cell(r, 3).value, un.cell(r, 4).value) for r in range(3, 99) if un.cell(r, 1).value not in (None, "")]
real = [u for u in U if u[1]]
out["unaccessed_rows_with_data"] = len(real); out["unaccessed_status"] = dict(collections.Counter(u[3] for u in real))
pt = {norm(v[1]): (i, v[11]) for i, (r, v) in ids.items() if v[1]}
lm = wb["Literature _Matrix"]
mt = {norm(lm.cell(r, 3).value): lm.cell(r, 1).value for r in range(2, 177)}
mdoi = {str(lm.cell(r, 5).value).lower().strip(): lm.cell(r, 1).value for r in range(2, 177)}
def doi(u): return re.sub(r"^https?://(dx\.)?doi\.org/", "", str(u[2] or "")).lower().strip()
link = collections.Counter(); cd_link = []
for u in real:
    inps = pt.get(norm(u[1])); inlm = mt.get(norm(u[1])) or mdoi.get(doi(u))
    link[(u[3], inps[1] if inps else "not-in-PreScreening", "in-Matrix" if inlm else "not-in-Matrix")] += 1
    if u[3] and "Cant" in str(u[3]): cd_link.append((u[0], inps[1] if inps else None, inlm))
out["unaccessed_links"] = {" | ".join(map(str, k)): v for k, v in link.items()}
out["cant_download_links"] = cd_link
print(json.dumps(out, indent=1, default=str, ensure_ascii=False))
