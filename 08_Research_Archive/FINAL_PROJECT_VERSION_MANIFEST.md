# Final Project Version Manifest — 2026-12-12
**Project state: NOT FROZEN.** Hashes below were computed from the files at the time of writing. The master workbook is listed as an *authoritative candidate*, not a final dataset. The complete per-file list (every file in the repository) is `03_Audit/Finalization/PROJECT_FILE_INVENTORY.csv`. Historical archives (earlier workbook versions, IRR `Archive/` folders, `_backup`) are retained in place.

| Relative path | Version | Status | SHA256 | Source version | Date finalized | Notes |
|---|---|---|---|---|---|---|
| `01_Data/01_Original/SLR_Master_Workbook_Original.xlsx` | original | Historical (immutable) | `a055ea633e07fb4fd731d7b1171bb181a51e6d3729df0782efb679ea2676a745` | - | 2026-12-12 | Original export |
| `01_Data/02_Working/SLR_Master_Workbook_PartA_Verified_v1.xlsx` | PartA_Verified_v1 | Authoritative candidate — NOT FROZEN | `30614465865e54101b737bc4dc59e8061ac3964155d8827d6cd15ba2a42f1bd5` | Working_v3 + harmonization + Part A | 2026-12-12 | Lineage tip |
| `01_Data/02_Working/SLR_Master_Workbook_Harmonized_v1.xlsx` | Harmonized_v1 | Historical | `91b8473d8e2f6472798408de7653eee3ff646a807f19c6441fa5f3c7ac2d2898` | Working_v3 | 2026-12-12 | Ancestor |
| `01_Data/02_Working/SLR_Master_Workbook_Working_v3.xlsx` | Working_v3 | Historical | `bb2033fae89d2fde702297ff215646bcc73007a71345f365e429cc2bd90feec3` | Working_v2 | 2026-12-12 | Ancestor |
| `01_Data/02_Working/SLR_Master_Workbook_Working_v2.xlsx` | Working_v2 | Historical | `f668e1205674ff96fa1541cf5ab544b4fb14ab7ba2ad00eeaa5a7d8a29e72aa1` | Original | 2026-12-12 | Ancestor |
| `01_Data/Codebook/SLR_Codebook.xlsx` | - | UNRESOLVED (empty placeholder) | `9270c2d6b9c5351da62e58877cc99041aca622c810366fbab80b840df70b8c8f` | - | 2026-12-12 | Codebook is the General_codebook sheet |
| `03_Audit/Correction_Log.xlsx` | - | Authoritative (audit) | `20c0a79c43b19eca63e8a938f5779dd7494dc8c3b4e33b9073e29d23f4f76c7a` | - | 2026-12-12 |  |
| `03_Audit/Harmonization_Log.xlsx` | - | Authoritative (audit) | `7e9e65417f48ff07ada7cb659bf803743ac72783c48b4a85fc0e1b2c51e46fb4` | - | 2026-12-12 |  |
| `03_Audit/Value_Harmonization_Map.xlsx` | - | Authoritative (audit) | `eda9ace0ce3a6d56ef84d3391b16a7c434066131f8bec1af96f5cd36c7845233` | - | 2026-12-12 |  |
| `03_Audit/Analysis19_Specification_v1.1.md` | v1.1 | Authoritative (analysis spec) | `0bad58a5041dbe35725987c295c02864dae97326e59ebf55d9d10434a49473d0` | v1 | 2026-12-12 | Awaits RQ approvals |
| `03_Audit/PRISMA_Reconciliation_Report.md` | - | Authoritative (open items) | `abea246b03867d22174e88603d6b9e1f011efd69fda29f5f1a34f78aa737643f` | - | 2026-12-12 | PRISMA unresolved |
| `03_Audit/Finalization/WORKBOOK_VERSION_COMPARISON.xlsx` | - | Authoritative (this audit) | `7230b2399ca86951c90396deeec25a610dbcd814730125d15e1dc85ad88def83` | - | 2026-12-12 |  |
| `03_Audit/Finalization/DECISION_REGISTER.md` | - | Authoritative (this audit) | `9d39f34619827ab29132288eda449d1c08629f2bbbcbad7c5f237cd6b5ca256f` | - | 2026-12-12 |  |
| `03_Audit/Finalization/Data_Dictionary_DRAFT.md` | draft | Draft | `eeab99b3e967a69874ff376d052a25f0e975dc7e5ace55eb2141488ae67a1572` | PartA_Verified_v1 | 2026-12-12 |  |
| `04_Analysis/ANALYSIS_EXECUTION_PLAN.md` | - | Plan (no results) | `124ce344511b97584a87e11b21d678066a602db7236153b29c2db314e6f9eb8c` | - | 2026-12-12 |  |
| `05_Manuscript/MANUSCRIPT_READINESS_AUDIT.md` | - | Audit | `4814e47777c90a15acdb753c8c52f561cf0d71473cf21fdd2656ab768b3c78ae` | - | 2026-12-12 | Manuscript files empty |
| `06_Validation/FINAL_PROJECT_QA_REPORT.md` | - | Authoritative (QA) | `98d6bb733f86db912727d17592fc102dad97ccc30d5b19352a0002e359c4c945` | - | 2026-12-12 | Overall not pass |
| `07_IRR/FINAL_IRR_ARCHIVE_INDEX.md` | - | Authoritative (IRR index) | `d763b727838e1ec68048a01e21dc22853e2506dbdf6ffd557c70548e61e82dff` | - | 2026-12-12 |  |
| `07_IRR/IRR_Project_Package.zip` | original | Authoritative (IRR baseline archive, unmodified) | `2b835c80b20ea764047d775057a1dfefc015d41c16ea9d68df67c787b69a2646` | - | 2026-12-12 |  |
| `07_IRR/IRR_Project/Results/IRR_Results_Preconsensus.xlsx` | baseline | Authoritative (IRR final) | `863a9b22ea4da8c4c801d9cef685666899d8180ecea62ad6566a40d4b691b6c3` | - | 2026-12-12 |  |
| `07_IRR/IRR_Project/Results/IRR_Verification.json` | - | Authoritative (IRR) | `eb5dc6a0aaf7dd6ad1a95b7930c987afd17d57fc15f749c53ff11b7a43b965eb` | - | 2026-12-12 | 51 rows, 0 mismatches |
| `07_IRR/IRR_Project/Reports/IRR_Report_Preconsensus.docx` | baseline | Authoritative (IRR) | `86d61ccfc6b8a3d2e9586c77fad66c8e190d39620412c6a194749a89721ebce6` | - | 2026-12-12 |  |
| `07_IRR/IRR_Project/Reports/IRR_Final_Closure_Report.docx` | final | Authoritative (IRR closure) | `943c45318d3d6c9b7f612cb0e30d941ec42a8b4b9a7860f7bdbc9d1b472f2184` | - | 2026-12-12 |  |
| `07_IRR/IRR_Project/Decision_Logs/IRR_Final_Closure_Decision_Log.xlsx` | final | Authoritative (IRR closure) | `bf7cb5ab2140b33de29f2da7ecb1269b0ec052e628dd242f8e9445139b32f464` | - | 2026-12-12 |  |
| `07_IRR/IRR_Project/Manifests/IRR_Manifest.txt` | closure-updated | Authoritative (IRR) | `854dd901944355c226e789d8acbe9cefac6ab38c0d3f3d7cf66058ee0298f052` | earlier manifest archived | 2026-12-12 |  |
| `07_IRR/IRR_Project/Manifests/SHA256_inventory_Final_Closure.txt` | - | Authoritative (IRR) | `956fcc5eec46f17848d2e38378dbc823281c19d1a79baafe354222a389924605` | - | 2026-12-12 |  |
| `07_IRR/IRR_Project/Analysis/IRR_Analysis.py` | - | Authoritative (IRR) | `d884591c2a99c5f44f8e346e37ae154134519115389eafea2bdeb8b647356dae` | - | 2026-12-12 |  |
| `07_IRR/IRR_Project/Analysis/IRR_Verify.py` | - | Authoritative (IRR) | `35e2792d6c253515587a66f6b611d9554fd359ed56e8cbdf6c8130b681267ceb` | - | 2026-12-12 |  |
| `07_IRR/IRR_Project/Analysis/IRR_Package_Builder.py` | - | Authoritative (IRR) | `f6dad41a9ae4acdf5d892b40352d55f97b18c10745987309006c4af2b8532fd6` | - | 2026-12-12 |  |
| `03_Audit/Finalization/PROJECT_FILE_INVENTORY.csv` | - | Authoritative (this audit) | `03d2ec098881b54a3ccffe90d84825119829cf7ef7c95455898bc0d488d4f6aa` | - | 2026-12-12 | covers all files except itself |
| `README_REVIEWER_FINAL.md` | - | Draft for release | `e8a30f811fed00e8eb6d3e78d0f3dd6a204d2bf481f1926fe404c38f108d2d77` | - | 2026-12-12 |  |

Not listed because they do not exist: final master workbook, final codebook, final data dictionary, PRISMA final, analysis outputs, manuscript source.
