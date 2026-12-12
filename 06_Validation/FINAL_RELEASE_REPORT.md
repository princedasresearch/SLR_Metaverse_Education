# Final Release Report — SLR-Metaverse v1.0 (2026-12-12)

**Release type:** preservation-based finalization. No coding value, formula, sheet or format was changed.

| Item | Value |
|---|---|
| Final dataset | `01_Data/03_Final/SLR_Master_Workbook_FINAL_v1.0.xlsx` |
| SHA256 | `30614465865e54101b737bc4dc59e8061ac3964155d8827d6cd15ba2a42f1bd5` (byte-identical to `PartA_Verified_v1`, checked by direct byte comparison) |
| Coding export | `01_Data/03_Final/SLR_Coding_Data_FINAL.csv`, SHA256 `b60c99034391a3f66f26ef67c442b7c65a64c4d9baffa118efede87c877bf030`; 175 rows; 8,925 non-formula cells matched the workbook, 0 differences; the four formula-derived columns hold Python-recomputed values (see `FINAL_DATASET_STATUS.md`) |
| Release commit | `9a20f04833be29f6972b5cacf7ddedb20fba3657` — "Finalize SLR-Metaverse research archive v1.0" |
| Branch | `main` |
| Remote | **none configured** |
| Push status | **NOT PUSHED.** The directory was not a Git repository; I initialised it locally. No remote URL was supplied, and the GitHub CLI (`gh`) is not installed, so no repository could be created or pushed to. No push was attempted, none is claimed. |
| Follow-up commit | this report and `.gitattributes` (`* -text`, so checksummed text files are not rewritten with CRLF on Windows checkout) are committed in a second commit, "Add final release report" |

## Verification (executed)
- Final workbook equals PartA byte-for-byte: yes.
- CSV exists and corresponds to the workbook: yes (175 unique Paper_IDs; Primary 96, Secondary 57, Conceptual 22).
- IRR archive unchanged: all 33 files in `SHA256_inventory_Final_Closure.txt` match; original ZIP checksum matches; no IRR script was run and no Kappa recalculated.
- SHA256 inventory for final artifacts: `08_Research_Archive/SHA256_inventory_Release_v1.0.txt` (19 files, all verified).
- Sensitive files: secrets and e-mail scans found nothing (earlier QA); 0 PDFs tracked.
- Excluded from the commit (ignored): `IEEE_access_Template/cdxrhtbjgszv.pdf`, `IEEE_access_Template/.../access.pdf` (PDFs are not redistributed; provenance of the first was never confirmed). Research PDFs were never in the repository. `.claude/` lies outside the project root.
- Included: all data, audit reports, scripts, IRR archive (including the original ZIP), documentation, template sources, `.gitignore.proposed`.
- Working tree: clean after the second commit (see command output in the session).

## Known research limitations (unchanged, disclosed)
101 non-codebook values; blank `Coder`/`Row_Confidence`; PRISMA counts 323/68/80 not independently traceable; empty codebook file and empty manuscript/validation placeholders; IRR sampling frame 75 vs 79/78; Coder 2 exposure not verified at paper level; Eval_Type Usability-perception and Qualitative kappa 0.6087 below target (Plan Rule 9 not implemented, researcher-approved deviation); Round 2 cancelled and its working files deleted at researcher instruction; consensus not undertaken; title wording differs across documents; RQ1–RQ5 analyses not run.

## Remaining blocker
Push only: add a remote, for example
`git remote add origin <https-url-of-an-existing-empty-GitHub-repository>` then `git push -u origin main`.
The single missing detail is that repository URL (with credentials already available in this machine's Git configuration).
