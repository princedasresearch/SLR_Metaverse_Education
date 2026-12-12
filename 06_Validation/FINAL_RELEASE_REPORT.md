# Final Release Report — SLR-Metaverse v1.0 (2026-12-12)

**Release type:** preservation-based finalization. No coding value, formula, sheet or format was changed.

| Item | Value |
|---|---|
| Final dataset | `01_Data/03_Final/SLR_Master_Workbook_FINAL_v1.0.xlsx` |
| SHA256 | `30614465865e54101b737bc4dc59e8061ac3964155d8827d6cd15ba2a42f1bd5` (byte-identical to `PartA_Verified_v1`, checked by direct byte comparison) |
| Coding export | `01_Data/03_Final/SLR_Coding_Data_FINAL.csv`, SHA256 `b60c99034391a3f66f26ef67c442b7c65a64c4d9baffa118efede87c877bf030`; 175 rows; 8,925 non-formula cells matched the workbook, 0 differences; the four formula-derived columns hold Python-recomputed values (see `FINAL_DATASET_STATUS.md`) |
| Release commit | `d57842d8d4a29e70a05f08bd848d2a4619431cf8` — "Finalize SLR-Metaverse research archive v1.0" |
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

## IRR files in the repository (addendum, all tracked in Git; nothing withheld)
All 44 files under `07_IRR/` are committed, with the same bytes as on disk (hashes re-verified; see below). New: `07_IRR/README.md`. Groups:
- **Inputs and provenance:** `IRR_Project/Original_Inputs/` (Plan, Coder 1, Coder 2 blind sheet), `IRR_Project/Normalized_Working/` (normalized Coder 2 copy and normalization log), `IRR_Project/Decision_Logs/IRR_Decision_Confirmation_v4_input.xlsx`, legacy copies in `07_IRR/Input/` and `07_IRR/Output/`.
- **Statistical outputs:** `IRR_Project/Results/` (`IRR_Results_Preconsensus.xlsx` with Cohen/weighted kappa, per-label, bootstrap CI, agreement, exclusion, S49 sensitivity and reproducibility sheets; `IRR_Results_Addendum.xlsx`; `results.json`); scripts in `IRR_Project/Analysis/`.
- **Verification:** `Results/IRR_Verification.json`, `Reports/IRR_Report_Preconsensus.docx`, `Manifests/` (original and final SHA256 inventories, `IRR_Manifest.txt`), `07_IRR/IRR_Project_Package.zip` and its `.sha256.txt`.
- **Decisions and closure:** `Reports/IRR_Final_Closure_Report.docx`, `Reports/IRR_Closure_Addendum.docx`, `Reports/IRR_Final_Closure_Addendum.docx`, `Decision_Logs/` (final closure log, decision log, codebook clarification log, `Archive/`), `Disagreement_Resolution/` (consensus columns blank), `07_IRR/FINAL_IRR_ARCHIVE_INDEX.md`.
- **Withheld:** none. Confidentiality of the coder sheets was not flagged; the repository scan found no personal data. Deleted Round 2 files cannot be uploaded.
- **Remote status:** not pushed (no remote). Remote presence of the IRR files could not be confirmed and is not claimed.

## Correction recorded after the first commits
The first commit (`d57842d`) stored 39 text files with converted line endings, so their committed bytes differed from the on-disk bytes that the recorded checksums refer to. Commit `38b610c` re-stored them byte-exact (`.gitattributes` `* -text`). At that commit all 193 tracked files equal their on-disk bytes, the 33-file IRR closure inventory matches 33/33, the 19-file release inventory 19/19, and the original ZIP matches its checksum file. Commits so far: `d57842d` (release), `675b44e` (report), `3dc4d82` (IRR README), `38b610c` (byte-exact fix), plus the commit holding this note. Still not pushed (no remote). Remote verification of IRR files cannot be performed until a remote exists.

## GitHub publication (verified 2026-12-12)
| Item | Value |
|---|---|
| Repository | https://github.com/princedasresearch/SLR_Metaverse_Education |
| Branch | `main` (tracks `origin/main`) |
| Remote's earlier commit | `6f507af` ("Initial project structure for Metaverse Education SLR"), preserved as an ancestor |
| Integration | normal merge (`--allow-unrelated-histories -s ours`) of `6f507af` into local `main`; merge commit `c76411d5b88e580e3391cc5d4fa074067fa80aca`; resulting tree identical to local commit `c054a9e` (0 differing files). The skeleton's 25 files (three empty Excel templates, empty markdown files, `.gitkeep` placeholders) are not in the current tree and remain recoverable from `6f507af`. |
| Push | normal fast-forward push `6f507af..c76411d`; no force, no history rewrite |
| Verified from a fresh clone | remote `main` = `c76411d`; 193 tracked files on remote = 193 local, same list, identical bytes; 45 IRR files present; IRR closure inventory 33/33, release inventory 19/19; original IRR ZIP SHA256 `2b835c80b20ea764...` matches its checksum file; final workbook byte-identical to `PartA_Verified_v1` (SHA256 `30614465865e5410...`); no PDFs, secret patterns or e-mail strings; no skeleton paths in the tree |
| Not verified | the checks above ran on a clone made after the push, not through GitHub's web interface |
| This note | committed afterwards as a normal commit on top of `c76411d` and pushed the same way |

## History rewrite (2026-12-12, approved by the researcher)
All commits were rewritten so that author and committer are the single account `princedasresearch`, and AI co-author trailers were removed. File contents are unchanged (tree identical before and after). Every commit hash changed; the hashes above are the new ones. `main` was updated with `--force-with-lease`, which supersedes the earlier statements that no history was rewritten. The initial skeleton commit remains an ancestor under its new hash. A bundle of the previous history is kept outside the repository. AI assistance was used in preparing this repository; disclose it in the manuscript as the target journal requires.
