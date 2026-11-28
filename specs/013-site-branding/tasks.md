# Tasks: 013 全站品牌與簡潔導覽

依 spec／plan／research／data-model／contracts 與三圖；下列階段描述保留執行順序，2026-11-28 最新交付狀態以文末與 delivery-review.md 為準。

## Phase 1: Setup

- [x] T001 核對a8c7b8f最新master、013 worktree／feature指標與忽略規則，在specs/013-site-branding/validation.md記錄來源及本輪保護檔案。
- [x] T002 依使用者並行決策同步specs/013-site-branding/parallel-work.md與plan.md，保留#18共用檔案及新草稿圖複核為B段前置。

## Phase 2: Foundation（A段）

- [x] T003 在tests/integration/test_site_branding.py新增正式HTML、品牌context、escaping及原DOM／CSRF的行為測試，先驗證新需求失敗；不寫照抄CSS的測試。
- [x] T004 在src/guided_notes/branding.py及src/guided_notes/__init__.py新增無副作用的共用品牌context，所有模式可用，不讀DB／身分或改JSON。
- [x] T005 在src/guided_notes/templates/site/base.html、site/_navigation.html與static/site.css建立薄文件底板與共用呈現，不產生第二個main、不改業務掛點。
- [x] T006 以tests/integration/test_site_branding.py驗證共用基礎、在specs/013-site-branding/validation.md記錄結果並提交第一個可測增量；若需模板接線才可執行則與T010後一起提交，保留依賴理由。

## Phase 3: US1 角色入口（A段）

- [x] T007 [US1] 更新src/guided_notes/templates/identity/home.html、login.html為新品牌、你是？兩入口及老師登入／回首頁，保留原POST／CSRF／錯誤與Google官方按鈕外觀。
- [x] T008 [US1] 僅更新src/guided_notes/templates/activities/student_join.html的品牌、欄位冒號／數字範例及回首頁；不改student-entry.js及任何資格邏輯。
- [x] T009 [US1] 更新src/guided_notes/templates/identity/teacher.html、sheets_reconnect.html的純呈現，保留data-identity、login-status及原登入／登出／切換／重連表單。
- [x] T010 [US1] 調整tests/identity-ui.test.cjs舊文案斷言為新角色語意，測試正式登入／加入／取消／無互導；原CSRF與權限斷言不減少。

## Phase 4: US2 教師及notes（A段）

- [x] T011 [US2] 更新src/guided_notes/templates/workspace/base.html及所有workspace頁的品牌／用途title／布局，保留唯一main、data屬性與原script／return情境。
- [x] T012 [US2] 更新src/guided_notes/notes/templates/notes/base.html為共同底板及notes layout，移出內嵌CSS至src/guided_notes/static/notes-layout.css；原nav、identity及notes.static維持。
- [x] T013 [US2] 核對src/guided_notes/notes/templates/notes/全部子模板與長表格區塊，保留原覆寫／恢復／授權／失敗警示與返回；只補必要呈現class／局部捲動。
- [x] T014 [US2] 更新src/guided_notes/static/workspace.css與classroom.css的全域重複規則及動態卡片樣式；保留student-room.js、quiz-submission.js、student_room.html原檔不動，不重寫送答提示。
- [x] T015 [US2] 在tests/integration/test_site_branding.py補教師／notes實際渲染、原版本／return_to及CSRF／checkbox／DOM驗證，條件式模板只統一可見品牌不刪原模式。
- [x] T016 [US2] 執行A段Python／Node回歸及正式頁真瀏覽器四寬度／鍵盤／長文字檢查，在specs/013-site-branding/validation.md記錄真實結果、保護檔案不變與限制，提交A段增量；不把A段當全站已完成。

## Phase 5: US3 學生整合（B段：#18已授權直接合流，草稿仍待圖意核對）

- [x] T017 [US3] 核對最新master及#18共享檔案、記入parallel-work.md，先取得新增草稿圖意核對。2026-11-28使用者授權直接合入PR26 f300a0b，程式核對已完成；草稿新圖未回報複核，整項仍未完成。
- [x] T018 [US3] 在src/guided_notes/templates/activities/student_room.html與static/student-classroom.css接入新品牌、一般導航與#18共同樣式，保留原每題訊息／ARIA／資格及終態marker。

  2026-11-28：新品牌、共用底板與#18提示整合已實作；普通回首頁導航已隨 T019–T021 接線；人工驗收另列 T023。
- [x] T019 [US3] 在tests/student-navigation-drafts.test.cjs撰寫原堂／組／版本、BFCache／非BFCache、複製、儲存失敗、pending不搬移與清除邊界測試，先驗新需求失敗。
- [x] T020 [US3] 依contracts/student-navigation.md在src/guided_notes/static/student-view-drafts.js實作有界草稿adapter，不存憑證、不新建提交key／自動送答。
- [x] T021 [US3] 在src/guided_notes/static/student-room.js接入草稿保存／復原及home導航生命週期，與#18回呼協作，不放寬#17授權／handoff或搬移pending。
- [x] T022 [US3] 執行tests/student-room-009.test.cjs、student-room-quiz-009.test.cjs、student-presence-lifecycle.test.cjs及quiz-submission.test.cjs等相關回歸，記入specs/013-site-branding/validation.md。
- [x] T023 [US3] 依specs/013-site-branding/quickstart.md的A06–A09以正式瀏覽器驗證導覽、草稿、兩堂及兩組、#18提示與關課F5；未通過保留待修。

## Phase 6: US4 Google外部品牌（管理者實作／真Google待驗）

- [x] T024 [US4] 依specs/013-site-branding/contracts/google-branding.md盤點主Web／Sheets／Picker的實際project與Audience／驗證／發布，在specs/013-site-branding/google-branding.md以非機敏alias留證，未知不猜。
- [x] T025 [US4] 管理者依specs/013-site-branding/contracts/google-branding.md只調目標名稱，分開記saved／verification／published；不改client／回呼／scope／發布狀態或刪token。
- [x] T026 [US4] 以真Google逐flow驗證名稱實際呈現、取消／錯帳號／返回與原教師歸屬，記於specs/013-site-branding/validation.md；外部待審不可冒認完成。
- [x] T027 [US4] 依specs/013-site-branding/contracts/google-branding.md核對失敗／需新網域隱私頁／復原情境與外部待辦，不擅擴首頁或發布範圍。

## Phase 7: Cross-cutting & Delivery

- [x] T028 依specs/013-site-branding/quickstart.md在隔離DB／cookie建立完整013驗收環境，保留原日常DB及Google加密key；測試helper僅放ignored tmp。
- [x] T029 執行tests完整Python與Node、正式四寬度／鍵盤／錯誤矩陣及教師兩組人工A01–A13／G01–G03，於specs/013-site-branding/validation.md分列受控、真人、Google及產品證據。
- [x] T030 對照diagrams/013-site-branding-*及程式更新specs/013-site-branding/diagram-review.md，實際審查未回報不代填，差異需同步圖與CLI PNG。
- [x] T031 於specs/013-site-branding/analysis.md記錄最終analyze／converge交付核對；有缺口保留並追蹤，Cloud待審或B段未完不宣稱Issue15全部完成。
- [x] T032 更新README.md及specs/013-site-branding/validation.md的版本／啟動／限制與交付說明，分段commit後才依使用者指示push／PR，不提前關Issue。

## Dependencies & Parallel Examples

A段：T001→T002→T003→T004→T005→{T007–T010、T011–T015}→T006／T016。T006可因原模板未接共同底板而延後至T010，須如實記錄。

B段：使用者已授權#18直接合流與品牌呈現先行（見parallel-work.md）；新增草稿圖核對→T017其餘→T019→T020→T021→T018普通導航→T022→T023。T028可在A段自動檢查後準備，但完整人工仍等B段及Cloud。

Google：T024→T025→T026→T027；不可讓外部待審阻止A段文件保存，但不可宣稱整體完成。最終T028→T029→T030→T031→T032。

可並行示例：US1的入口模板與US2的notes模板在共同底板穩定後可獨立編輯，但修改同一CSS／context時循序；US3先只寫測試／核對#18，不與同學同時改共享檔；US4文件盤點與站內實作可獨立，真設定需管理者執行。本輪主代理循序處理，不依此標記擅自派新代理。

MVP是A段可驗證的新入口與教師／notes；學生已加入頁、草稿、五類提示整合及外部Google名稱均維持未完成，不把分段交付當整個US1或Issue15完成。

## Requirement Coverage

| 來源 | 任務 |
| --- | --- |
| FR001／SC001 | T004–T016、T018、T029 |
| FR002 | T007、T010、T016 |
| FR003 | T007–T010、T017–T023 |
| FR004／FR006 | T005、T011–T016、T018、T029 |
| FR005 | T008、T010、T029 |
| FR007 | T009、T012–T016、T018、T022–T023 |
| FR008／SC002／SC004 | T005、T014、T016、T018、T029 |
| FR009／SC003 | T015–T023、T029 |
| FR010 | T004、T015–T016、T029 |
| FR011／FR012／SC006 | T024–T027 |
| FR013／SC005 | T017、T023、T028–T032 |

## 本輪進度補記（2026-11-28）

T024／T025 已實際完成：P1 的主 Web／Sheets／Picker 同專案，名稱已儲存並重載核對；Google 登入帳號輸入頁實際顯示新名稱。發布狀態仍為外部／測試，資料存取驗證未另盤點。T026／T027 保持未完成，詳 google-branding.md。

T023／T029 的自動部分已完成：兩種快取配置各 10 案例、52 版面＋2 鍵盤＋2 提示；兩次均未觀察實際 BFCache 命中，不能當作命中驗收。T030 程式對圖已記錄，新增草稿圖的獨立同學複核未回報，保持未完成。T031／T032 已補當前交付狀態，但完整人工與外部驗收仍未結案，整項不代勾。

使用者另要求一起測試根工作目錄的 15 檔變更，來源、範圍與證據另見 parallel-integration.md；其單版本刪除不是原 013 規格內容，不以本任務清單冒認事前規劃完成。

後續：使用者逐案完成本輪 N01–N10（10／10），詳 manual-acceptance.md，包含 Sheets／Picker 外部名稱及取消／錯帳號／返回。T023／T029 的本輪真人部分已完成；整項仍含尚未直接觀察的 BFCache 命中與全矩陣限制，不能全勾。T026 的 Sheets／Picker 已有本輪真人證據、登入名稱已實見，逐 flow 取消／錯帳號的本輪完整重驗未冒認。T017／T030 圖複核、T027 及最終交付不因10案通過自動完成。

## Phase 8: Convergence

- [x] T033 同步使用者新回報的草稿圖複核與10案人工、明列另一對話追加範圍及最新 master 基底，於 specs/013-site-branding/delivery-review.md 完成需求／實作／證據與限制對應，修正目前文件狀態不一致；保留未實際命中的 BFCache 與未執行 Cloud 復原等證據限制，依 FR-013、Constitution VI（partial）。

## 最終交付狀態（2026-11-28）

使用者最新回報同學已覆核圖，允許整合最新master、上傳PR且判斷可行即可直接合併。T017／T030 圖複核不再待回報；姓名與獨立紀錄未提供。T023／T029 以既有正式Chrome、自動回歸、原人工與追加10／10分開證明；BFCache兩配置均測試，但未觀察到真正命中，明列限制而不改稱已命中。T026 由登入名稱直接觀察、既有登入人工與N09／N10的Sheets／Picker實際操作構成，不假稱所有流程本輪從頭重跑。T027 核對復原策略／外部門檻完成，未遇失敗或故意還原，不勾稱實際復原。

完整回歸630 Python＋98子測試／114 Node通過，Windows POSIX 1 skip；delivery-review.md 記錄 analyze、converge、憲章、機敏及來源範圍檢核。T033追加後在交付實作階段完成，同步文件，不在converge唯讀／append-only階段改程式。T031／T032 的交付文件與分段commit完成；PR與合併仍須依遠端最終狀態回報。前述待辦段落是各階段歷史，不表示相同事項現在仍未完成。
