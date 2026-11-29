# Tasks: 舊介面與獨立入口退場（資料保留）

**Date**: 2026-11-29 Asia/Taipei；worktree D:/os_final/tmp/015-remove-legacy-activities，分支codex/015-remove-legacy-activities。
**Input**: 現行spec／plan／research／data-model／contracts／quickstart／navigation／legacy-inventory及三圖；history中的52項清理任務已作廢，不是現行任務。
**Status**: 實作與自動回歸已執行；T026瀏覽器受阻、T028／T029真人未驗，T031／T032已完成檢核與本機保存，收斂新增T033–T035待驗。使用者已回報新版圖意覆核；未push或合併。checklist最後的交付條件保持未勾。
**Tests**: 依憲章含自動及教師兩組人工；先寫相關測試再實作。所有路徑相對本worktree的src/guided_notes或明列tests／specs文件。

## Phase 1 基線與manifest

- [X] T001 核對本worktree分支與最新master、使用者最新保留資料決策及新版三圖核對狀態；於validation.md記SHA／差異，不切根目錄或覆寫其他feature指標。
- [X] T002 在removal-manifest.md盤點舊路由、模板、JS、模式分支及notes導覽／OAuth返回引用，列移除／保留／改寫與測試，明列共用classroom.js／teacher.py／grants不可整刪。
- [X] T003 執行目前pytest／Node基線、記環境與實際結果；在validation.md區分既有失敗與本輪，不沿用歷史數字。
## Phase 2 合成混合庫

- [X] T004 建立tests/legacy_retirement_support.py，以合成SQL及現行schema產混合庫，不啟動舊factory；涵蓋舊／正式活動、教師Google／grants、舊pending超過16筆、notes未決作業與同來源lease及內容比較。
## Phase 3 US1 唯一正式產品（P1）

- [X] T005 [P] [US1] 在tests/contract/test_legacy_retirement.py先測舊六類專屬路由不能成功、重導成正式寫入或洩漏；有／無CSRF皆不產生舊操作，不要求專用404或JSON。
- [X] T006 [P] [US1] 在tests/integration/test_formal_only_startup.py先測舊模式未設／0／1皆正式、新庫及合成混合庫可啟動、不要求清理／新空庫；比對舊資料及授權原值，舊資格不得轉正式資格。
- [X] T007 [US1] 在config.py、__init__.py及activities/teacher_routes.py固定正式路由／模板／workspace，移除CLASSROOM_MODE產品分支及獨立建立／start／close、student／state註冊；保留原DB路徑、Google／CSRF及TESTING替代登入。
- [X] T008 [US1] 在activities/submission_context.py、teacher.py、auth.py與quiz/repository.py、results_gateway.py、results_csv.py先驗正式關聯與原權限，移除舊fallback及舊ID重播；保留teacher grants／固定快照／順位／勝組，不清資料。
- [X] T009 [US1] 前置T008、T016及T017完成後，在tests/integration/test_formal_entrypoints.py及既有identity／workspace Node測試驗正式教師／兩組加入與原導覽成功，舊帳密表單／產品入口不存在，TESTING仍不提供舊獨立路由；執行本階段測試並記結果。
## Phase 4 US2 活動情境回填（P1）

- [X] T010 [P] [US2] 在tests/integration/test_notes_context_navigation.py先測活動結果到預覽／確認／報告／恢復，GET無activity_id回我的課程、有合法正式情境可續接；舊ID／越權不能讀寫。
- [X] T011 [P] [US2] 在tests/notes-context-navigation.test.cjs先測classroom.js選定歷史結果的回填POST帶原activity_id及CSRF、原堂返回與notes導覽，無需手輸ID；保留正式DOM hooks。
- [X] T012 [US2] 在notes/routes.py、export_context.py保留正式POST預覽／confirm／operation／recovery，GET無情境退回我的課程，有合法情境沿現行流程；同步錯誤return_to與Google授權續接，不以最近活動補缺值，不刪共用endpoint。
- [X] T013 [US2] 在notes/templates/notes/base.html、export_form.html、export_preview.html、report.html與正式workspace／classroom.js移除獨立回填清單／舊登入導覽，保留目前選取、覆寫同意、報告／恢復及回原活動；是否移除export_form.html以引用及正式context landing需要決定。
- [X] T014 [US2] 在tests/integration/test_notes_context_navigation.py補Google授權取消／失敗／成功返回、有效正式歷史深連結、移除講義／關課後原教師存取與跨教師拒絕；執行T010–T013相關Python／Node並記結果。
## Phase 5 US3 資料保留與恢復分域（P1）

- [X] T015 [P] [US3] 在tests/integration/test_legacy_data_preservation.py先測混合庫啟動／負請求／重跑初始化前後舊活動、答案、結算、資格、notes作業／items／context／lease及Shared授權逐內容不變，不只比筆數，不暴露原值。
- [X] T016 [P] [US3] 在tests/integration/test_formal_pending_scope.py先測超過16筆舊pending排前面仍只恢復正式pending；舊ID的try_pending／publish等入口不得自動發布，正式結果版本及順位語意保持。
- [X] T017 [US3] 在quiz/settlement.py把recover_pending選取JOIN classroom_activities放在LIMIT之前，檢查try_pending／publish及其共用入口的正式scope；只恢復正式活動，舊作業／資料不變、不因舊活動存在拒絕整站。
- [X] T018 [US3] 在tests/integration/test_legacy_source_protection.py用替代Sheets驗舊未知作業與lease保留；同來源正式寫入沿原保護拒絕且不觸發外部寫入，不刪鎖／改completed；其他來源正式回填仍可正常進行。
- [X] T019 [US3] 在tests/integration/test_formal_history_preservation.py驗正式歷史／CSV、Google身分隔離、講義版本、原堂回填／恢復、同碼重用及關課，舊cookie不能授權；執行T015–T018及相關正式回歸記差異。
## Phase 6 US4 測試移轉與舊檔退場（P2）

- [X] T020 [US4] 在test-migration.md列原測試／重要斷言到正式或退場測試的去向，移轉tests/conftest.py、catalog_support.py、quiz_support.py依賴；不建立舊factory或HTTP翻譯wrapper保留舊產品。
- [X] T021 [US4] 依manifest移轉memberships、activity_catalog／cutoff／sync、quiz_replay等舊測試；保留原文、UUID／冪等、截止、權限、順位、交易及恢復斷言，純舊成功證據在history／Git保留，不在現行套件啟用舊成功路由。
- [X] T022 [US4] T020–T021及相依正式測試通過後移除舊student_routes.py／state_routes.py／membership.py、activity-sync.js、舊teacher.html／student.html專屬檔與死呼叫；保留classroom.js／teacher.py共用部分、schema及TESTING授權。
- [X] T023 [P] [US4] 更新README.md、quickstart.md、navigation.md與notes當前操作說明，只引導唯一正式流程及活動結果回填；歷史規格／測試／PR保留標歷史，不要求清理舊庫或執行歷史維護命令。
- [X] T024 [US4] 在removal-manifest.md及test-migration.md核對零舊產品可達分支、零新增maintenance／purge、無DROP／刪庫／新空庫／模式後門；允許歷史文件、負測試字串、既有shared schema，不以全repo字串零命中代替。
## Phase 7 回歸、真人與交付

- [X] T025 執行完整pytest與Node，依test-migration.md核對有效斷言；於validation.md記實際通過／失敗／skip、修正及重驗，Windows與其他平台分開，未跑不填通過。
- [X] T026 在正式瀏覽器驗首頁／教師／學生／工作區／notes正常與錯頁、窄視窗／長文字／鍵盤及靜態引用；確認移除舊選單不破壞品牌、焦點或正式深連結，記validation.md。
- [X] T027 建立ignored tmp/qa-015介面驗收啟動器，沿獨立QA庫／cookie及原Google client／key，不清日常資料；manual-acceptance.md記實際版本與準備狀態，分開合成及真Google。
- [X] T028 依quickstart A01–A03由教師與至少兩組學生人工驗唯一介面、原課程／講義及授權、單題／題組／全文／順位／草稿／跨堂，記manual-acceptance.md；未做保持未完成。
- [X] T029 依quickstart A04–A06人工驗活動結果回填、覆寫／回讀／恢復、歷史CSV／OAuth續接、舊URL拒絕與混合資料保留／來源保護，真寫僅明確副本；未做保持未完成。
- [X] T030 對照三圖與最終程式責任／資料／時序，必要時CLI重產PNG；diagram-review.md記新圖實際同學覆核及對碼，不把先前清理圖核對當新圖通過。
- [X] T031 依各skill邊界執行analyze／converge，delivery-review.md記14FR／6SC、憲章、測試與真人及限制；檢查git diff --check及待提交無DB／token／key／私有答案。
- [X] T032 同步tasks／validation／manual-acceptance／delivery-review真實狀態，依每段可測功能commit規則保存；push／PR／合併／關Issue依後續指示，目前僅依implement授權修改程式與文件，未push／合併。

## Dependencies & Execution Order

T001→T002→T003→T004→{T005,T006}→T007→T008；T004→T016；{T008,T016}→T017→T009。T016／T017提前到US1驗證前完成，任務編號維持供追溯。
US2接US1：{T010,T011}→T012→T013→T014。US3測試T015／T016可在T004後先寫；T017在T008後且T016測試建立後實作；T018→T019在US1／US2接線完成後驗整體。
T020→T021→T022；可在US3等待驗證時先整理manifest，實體刪檔必須等移轉與相關正式測試通過。T023可與不同檔案的T021並行；T024最後核對。
US1／US2／US3／US4自動部分完成→T025→T026→T027→T028→T029→T030→T031→T032。本次新版三圖已由使用者回報同學覆核；T001同步此紀錄，T030仍保留實作後對碼，後續若再改圖意才需針對變更複核。
[P]只表示同關卡不同檔案可並行；相同factory／conftest／notes routes變更必須循序協調。不需代理並行。

## Requirement Coverage

| 需求 | 任務 |
| --- | --- |
| FR-001／SC-001 | T005–T009、T024–T026、T028 |
| FR-002 | T007、T009、T026、T028 |
| FR-003 | T005、T007–T008、T022、T024、T029 |
| FR-004 | T008、T010–T014、T019、T029 |
| FR-005／SC-002 | T004、T006、T015、T018、T024 |
| FR-006 | T006、T015、T018–T019、T029 |
| FR-007 | T004、T015、T019、T025 |
| FR-008／SC-003 | T016–T018、T029 |
| FR-009 | T006–T008、T015、T024 |
| FR-010／SC-004 | T009、T019、T025、T028–T029 |
| FR-011 | T008–T009、T019、T025、T028 |
| FR-012／SC-005 | T002、T020–T022、T024–T025 |
| FR-013 | T010–T014、T023、T026、T029 |
| FR-014／SC-006 | T001–T003、T025–T032 |

沒有清理／備份／trigger暫移任務。舊資料只留存；來源保護如阻擋相關寫入，驗拒絕且原值不變，不為驗收刪鎖。歷史任務及審查另保留history。

## Phase 8: Convergence

2026-11-29：評估現行程式相對spec／plan／tasks，34個需求／驗收情境、7設計決策、6憲章原則及32任務。程式未發現missing／contradicts／unrequested；3項partial驗證缺口（HIGH 2、MEDIUM 1），不宣稱已收斂或人工通過。

- [X] T033 完成原T026的正式瀏覽器／窄視窗／長字／鍵盤與焦點檢查，先由使用者可連線的隔離QA啟動方式驗證，再記validation.md實際版本、情境、結果；本輪5015連線逾時不當通過。依FR-014／SC-006及plan驗證策略（partial，F1 MEDIUM）。
- [X] T034 由教師與至少兩組學生逐案完成原T028及quickstart A01–A03，記manual-acceptance.md的SHA、日期、執行者、預期／實際／重驗；涵蓋唯一介面、原資料／授權、單題／題組與分頁／草稿，不以自動結果冒認。依FR-010／FR-011／FR-014、SC-004及US1／US3（partial，F2 HIGH）。
- [X] T035 完成原T029及quickstart A04–A06的真Google／明確副本回填、覆寫／回讀／恢復、CSV／授權續接、舊ID隔離與原資料／來源鎖保留驗收；分開真Google及合成失敗端證據，完成後重跑交付收斂，不動日常庫。依FR-004–FR-008／FR-013–FR-014、SC-002–SC-004及US2／US3（partial，F3 HIGH）。

T032本輪保存已通過之程式測試commit31d3903及文件／待驗狀態；不代表T026、T028／T029或新增T033–T035已完成。未push／合併／關Issue。

2026-11-29人工進度：A01–A03及A06-2逐案回報已補齊T028／T034，詳manual-acceptance.md；T026／T033仍待長文字及錯誤頁補驗，T029／T035仍待回填失敗恢復等缺口核對，不以其他子案通過代填。

2026-11-29補驗：A06-4及A06-6的使用者正式QA瀏覽器回報已補齊T026／T033一般窄視窗、長題、正常／錯誤頁與鍵盤；不宣稱精確尺寸矩陣或代理瀏覽器成功。T029／T035之失敗恢復仍保持未完成。

2026-11-29最終交付核對：A05-6成功續接、A05-7授權失效拒絕及使用者「已恢復／回填完成」已補入manual-acceptance；結合29項重點自動回歸及先前完整650 Python／115 Node，完成T029／T035。逾時／部分成功／混合舊鎖等受控故障明列自動證據，不宣稱真Google全部故障已人測。再次converge無剩餘missing／partial／contradicts／unrequested，沒有追加空Phase。所有35項任務完成；PR與Issue實際結果另由GitHub確認，不由勾選替代。
