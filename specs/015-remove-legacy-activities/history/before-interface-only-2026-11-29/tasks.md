# Tasks: 移除舊獨立活動模式

**Input**: `specs/015-remove-legacy-activities/` 的 spec、plan、research、data-model、contracts、quickstart、legacy-inventory、diagram-review，以及 `diagrams/015-remove-legacy-activities-*` 三類圖。

**Prerequisites**: 同學圖意核對已由使用者回報；姓名／獨立紀錄未提供，不補造。基底為 master `acad9ca`，分支 `codex/015-remove-legacy-activities`，工作目錄 `D:/os_final/tmp/015-remove-legacy-activities`。進入實作前先完成 `$speckit-analyze`。

**Tests**: spec FR-012／FR-014、SC-001–SC-006及憲章明確要求自動與人工驗證，因此包含測試任務。每段先建立測試並確認失敗原因，再實作；所有現有測試／人工回報不能直接當015通過。

**Organization**: 依US1、US2、US3（P1）與US4（P2）分組。共52任務，生成時全部未完成。相對路徑均以本worktree為根；「建立測試／執行清理」都是後續implement工作，本輪不執行。

## Phase 1: Setup

**目標**：確定版本、授權及驗證基線，不動其他聊天室或日常資料。

- [ ] T001 核對目前分支、實作時最新 master、`specs/015-remove-legacy-activities/spec.md` 與 `specs/015-remove-legacy-activities/diagram-review.md` 的授權／圖審；在 `specs/015-remove-legacy-activities/validation.md` 記錄實際SHA及差異，程序限定015與SPECIFY_FEATURE_NO_PERSIST=1，不切根目錄分支或覆寫其feature指標。
- [ ] T002 依 `legacy-inventory.md` 補完整呼叫／路由／模板manifest到 `specs/015-remove-legacy-activities/removal-manifest.md`，每項列移除／保留／改寫、實際引用、共用理由與對應測試；明列classroom.js、teacher.py、grants及正式共用/activities路由不能整批刪。
- [ ] T003 在 `specs/015-remove-legacy-activities/validation.md` 記錄本worktree實跑的原Python／Node基線及環境；核對 `.gitignore` 已排除DB、backup、憑證、QA與暫存輸出，不新增依賴，不以舊637／117數字代替本輪執行。

## Phase 2: Foundational

**目標**：提供唯讀分類與合成資料支援，US1啟動前檢查和US2維護共用。

**關卡**：T001–T003完成後進行；T004–T008完成前不實作故事的產品／刪除行為。

- [ ] T004 在 `tests/legacy_cleanup_support.py` 建立已出貨002與最新schema的臨時資料builder及私有內容比較工具，涵蓋純舊、混合、無舊、無活動、未知結構、正式教師Google／grant引用與notes鏈；用明確SQL／schema建立舊資料，不啟動舊產品factory、不接真憑證或真Sheets。
- [ ] T005 [P] 在 `tests/unit/test_legacy_inventory.py` 先測F／L／P／D分類及schema allowlist，遵守「不能用activities.classroom_id或建立時間推導」與F「包含PREPARING／LIVE／CLOSED及關課、講義移除後歷史，全保留」；驗classrooms.current_activity_id矛盾、未知表／FK／影響目標trigger必須阻擋。
- [ ] T006 [P] 在 `tests/unit/test_legacy_dependencies.py` 先測 `data-model.md` 的notes文字關聯、完整origin／root閉包與共享保留；驗teacher grants、auth_instance／auth_browsers、講義版本、移除標記及attempts不被視為可刪，測「自指根允許、其他循環拒絕」。
- [ ] T007 在 `src/guided_notes/maintenance/__init__.py` 與 `src/guided_notes/maintenance/legacy_inventory.py` 實作無副作用的schema辨識、集合／依賴分類與私有邏輯摘要；遵守「集合在寫交易內重算；外部預覽不能當授權來源」，回傳候選／保留／阻擋資料但不初始化庫、恢復pending、建立新產品表或輸出私有內容。
- [ ] T008 執行T005／T006並核對三圖的Classify／Scope／Shared責任，在 `specs/015-remove-legacy-activities/validation.md` 記錄分類與保留摘要比較結果；將無副作用inventory介面固定供T011及US2使用，未測schema維持不支援。

**Checkpoint**：可從合成庫取得可信分類；尚無資料刪除功能。

## Phase 3: US1 — 只使用目前正式課堂流程（P1，MVP）

**Goal**：舊設定不再選出第二套產品，舊專屬操作退場，正式教師／學生仍走同一流程。

**Independent Test**：使用乾淨正式臨時庫，模式未設／0／1均進正式首頁；舊六類路由拒絕且零寫入，正式課堂建立／加入／讀題／開關仍成功。這個MVP不含清理，不能用在仍含L的正式庫或宣稱Issue21已結案。

### 先建立測試

- [ ] T009 [P] [US1] 在 `tests/contract/test_legacy_retirement.py` 先測 `contracts/product-retirement.md` 的舊POST /activities、/start、/close、/activity-memberships、/result-access與舊GET /state回404；驗無重定向／自動OAuth／請求重放、無資料新增或權限擴張，API錯誤不洩漏舊內容。
- [ ] T010 [P] [US1] 在 `tests/integration/test_formal_only_startup.py` 先測未設與舊變數0／1、舊測試配置不會啟用獨立模式；驗全新正式庫可正常初始化；既有庫有L時須在初始化副作用與recover_pending前停止，未知／純舊庫不自動轉Google正式庫、建立身份或清空資料。

### 實作與接線

- [ ] T011 [US1] 修改 `src/guided_notes/config.py`、`src/guided_notes/__init__.py`、`src/guided_notes/db.py`，移除產品CLASSROOM_MODE分支與舊環境變數選擇，預設DB仍為classroom-007.sqlite3；對既有庫接T007唯讀preflight先於schema變更／recover_pending，新正式庫沿正常初始化；保留既有classroom_migration資料保護及明確TESTING登入限制。
- [ ] T012 [US1] 在 `src/guided_notes/activities/teacher_routes.py` 與 `src/guided_notes/__init__.py` 移除舊獨立建立／start／close及student／state成功路由註冊，保留/teacher、Google導向及正式課堂／CSRF；本任務先解除產品呼叫，不先刪尚待移轉測試引用的舊模組。
- [ ] T013 [US1] 在 `src/guided_notes/activities/submission_context.py`、`src/guided_notes/activities/teacher.py`、`src/guided_notes/quiz/repository.py`、`src/guided_notes/quiz/results_gateway.py`、`src/guided_notes/quiz/results_csv.py` 只保留正式課堂scope與原角色投影；舊活動ID含原key重播須先經正式關聯檢查而拒絕，不先回舊操作內容；保留store_activity、固定題目／display及原順位／結算算法。
- [ ] T014 [US1] 在 `src/guided_notes/auth.py`、`src/guided_notes/notes/export_context.py`、`src/guided_notes/notes/routes.py` 與 `src/guided_notes/workspace/import_flows.py` 移除非課堂成功投影／舊student fallback，保持teacher grants／Google實例／授權、原堂回填、未知恢復及notes CLI的既有安全邊界；不因退場清除整個登入session或瀏覽器儲存。
- [ ] T015 [US1] 在 `src/guided_notes/templates/site/_navigation.html`、`src/guided_notes/notes/templates/notes/base.html`、`src/guided_notes/templates/activities/student_join.html` 及 `src/guided_notes/__init__.py` 固定導向正式Google／workspace／課堂入口，移除因模式變化選舊模板的分支；保留新品牌、必要警示與原DOM／腳本順序。
- [ ] T016 [US1] 在 `tests/integration/test_formal_entrypoints.py` 建立正式教師與學生成功旅程，並以 `tests/identity-ui.test.cjs`、`tests/workspace-ui.test.cjs`（新建或更新正式DOM行為案例）核對回首頁／登入／加入／原錯誤；受控替代登入只在TESTING，不建立第二套獨立活動測試app。
- [ ] T017 [US1] 執行T009／T010／T016與相關正式課堂回歸，在 `specs/015-remove-legacy-activities/validation.md` 記錄MVP可驗證範圍及仍待US2／US4移轉的舊測試；保存可測增量但不將未完成的整體測試稱全綠。

## Phase 4: US2 — 清除可棄用獨立活動資料（P1）

**Goal**：明確選定一個庫，預設只盤點；apply先備份，再刪安全舊專屬集合，失敗回滾、正式資料不變。

**Independent Test**：不經Flask factory，在合成混合庫驗dry-run／apply／NOOP、純舊庫、舊專屬completed／未完成／unknown notes鏈與專屬lease可丟棄、跨正式阻擋依賴、busy與注入失敗；對照備份、保留集合內容及trigger，舊資料為0、正式差異為0。

### 先建立測試

- [ ] T018 [P] [US2] 在 `tests/contract/test_legacy_maintenance_cli.py` 先測維護CLI的「--database ABS_PATH 必填，必須是存在的明確檔案」、預設唯讀與「apply必填，新檔且與來源不同，不覆寫」的backup條件；驗不建立缺失來源、不掃描其他庫、不經create_app／OAuth／recover_pending、不註冊HTTP清理端點。
- [ ] T019 [P] [US2] 在 `tests/integration/test_legacy_cleanup.py` 先測混合庫基本清理及保留內容、只讀盤點不寫入／不建備份、SQLite backup的完整性／WAL、正式F與P摘要不變；遵守「不可只比總筆數」及「表的sqlite_sequence計數不重設」。
- [ ] T020 [P] [US2] 在 `tests/integration/test_legacy_cleanup_failures.py` 先測backup失敗／已有檔、備份後來源改動、writer忙碌、trigger移除後／刪子表後／還原時／commit前故障；驗SQL回滾、無半刪、兩個DELETE及所有UPDATE trigger原樣、foreign_keys仍ON，無法確認rollback時非零退出。
- [ ] T021 [P] [US2] 在 `tests/integration/test_legacy_cleanup_notes.py` 先測無FK文字關聯、舊專屬completed／queued／writing／recovering／unknown／needs_attention／blocks_source整鏈及operation專屬lease可清；驗同source的正式lease仍保留，鏈碰F／P、正式lease、歸屬不明／未知結構或非根自循環時整批阻擋，來源／catalog／教師與Google資料不變，不進行Sheets回讀或寫入。

### 實作與接線

- [ ] T022 [US2] 在 `src/guided_notes/maintenance/legacy_cleanup.py` 實作明確路徑、私有read-only連線與SQLite Connection.backup；備份須新檔、不覆蓋、不與來源別名指向同檔、非web/static／Git追蹤路徑，核對可讀／完整性與邏輯schema摘要，權限不比原DB寬鬆；失敗不得進入刪除。
- [ ] T023 [US2] 在 `src/guided_notes/maintenance/legacy_cleanup.py` 取得私有writer前確認foreign_keys=ON，以BEGIN IMMEDIATE鎖定；採現有0.25秒timeout、最多3次並有界短退避，重算T007範圍與備份摘要；不同則SOURCE_CHANGED、busy則DATABASE_BUSY，未刪即退出，備份reader須先關閉。
- [ ] T024 [US2] 在 `src/guided_notes/maintenance/legacy_cleanup.py` 同一交易內僅暫移已核對原定義的activity_displays_no_delete與quiz_settlements_immutable_delete；保留UPDATE trigger，拒絕未知影響trigger，預備依原SQL恢復；不使用executescript、writable_schema或foreign_keys=OFF。
- [ ] T025 [US2] 在 `src/guided_notes/maintenance/legacy_cleanup.py` 依T007完整閉包刪安全notes舊鏈：先按operation_id刪舊專屬source_leases及export_context／write_items，再operation子代到根及export_previews；停止相關服務後不因舊作業未完成／unknown／blocks_source而阻擋，不先恢復或以source_id整批刪鎖；遵守「自指根允許、其他循環拒絕」，鏈碰F／P或歸屬不明不得局部刪，notes匯入／來源／版本／命名／移除記錄不刪。
- [ ] T026 [US2] 在 `src/guided_notes/maintenance/legacy_cleanup.py` 依D集合刪quiz_effective先於quiz_submissions、舊settlements／displays、舊student grants／memberships／activity_groups、questions，最後刪L活動；遵守「僅刪teacher_id為空且membership_id命中的grants」，不DROP共用表、不重設序列或刪無法證明歸屬的attempts。
- [ ] T027 [US2] 在 `src/guided_notes/maintenance/legacy_cleanup.py` 原樣還原兩個DELETE trigger，核對D清空、P逐內容／schema摘要、FK及無FK文字鏈、result_version／auth_instance不變後才SQL COMMIT；任一步錯誤檢查in_transaction並SQL ROLLBACK，不能依賴autocommit=True下的Connection.rollback()或自動覆蓋檔案。
- [ ] T028 [US2] 在 `src/guided_notes/maintenance/legacy_activities.py` 接CLI解析與安全報告，完成「INSPECTED→BACKED_UP→LOCKED_REVALIDATED→DELETING→VERIFIED→COMMITTED」、BLOCKED／ROLLED_BACK／ABORTED_SOURCE_CHANGED／NOOP結果；輸出只schema分類、數量、備份位置、code，依下方退出碼表回傳，不輸出答案／姓名／cookie／token／JSON快照。
- [ ] T029 [US2] 在 `src/guided_notes/maintenance/legacy_inventory.py` 與 `tests/integration/test_legacy_cleanup_schemas.py` 核對實際出貨002／最新結構的可選notes／Google表白名單，缺表不自動補齊；純舊庫只清舊活動、不變Google正式庫，不支援／多餘影響依賴則拒絕，保留其餘資料。
- [ ] T030 [US2] 在 `tests/integration/test_legacy_cleanup_reentry.py` 驗空集合「空集合→NOOP，可重跑」、兩次清理與正常正式初始化不復活，teacher grant／Google binding／既有講義與原結果內容不變；新backup檔才准再次apply，不為重跑覆蓋原backup。
- [ ] T031 [US2] 在 `tests/integration/test_legacy_cleanup_restore.py` 以合成副本演練停連線、驗證backup、保留故障原檔及離線恢復；在 `specs/015-remove-legacy-activities/quickstart.md` 記錄已核對的Windows絕對路徑與流程，禁止覆蓋運行中DB、跨shell遞迴刪除或處理未選定其他庫。
- [ ] T032 [US2] 在 `tests/contract/test_legacy_maintenance_privacy.py` 驗正常／錯誤／異常log與stdout／stderr都不含合成答案、姓名、teacher grant、token與原snapshot；核對report、backup路徑權限及無Web可下載備份入口，保留摘要只在記憶體比較。
- [ ] T033 [US2] 執行T018–T032，對照Sequence的阻擋／備份／清理／驗證／回滾／NOOP，在 `specs/015-remove-legacy-activities/validation.md` 記每階段failpoint與重驗結果；實際apply只在臨時副本，不將本機日常或前聊天室庫當目標。

## Phase 5: US3 — 保留最新成果與正式歷史（P1）

**Goal**：退場及清理前後正式教學、授權、歷史、CSV、原堂回填與本頁資格都不變。

**Independent Test**：在清理前已建好的正式課堂／教師／講義與歷史資料上，清除同庫的舊獨立資料；重新啟動後以原身分走正式流程並核對內容，另以一師兩組執行quickstart A01–A08。

- [ ] T034 [P] [US3] 在 `tests/integration/test_formal_history_after_cleanup.py` 補清理前後正式歷史、同名活動、講義單版本移除、關課／同碼重用、CSV及回填preview／operation／恢復的一致性，逐項核對原活動ID、答案、順位、勝組、結果／講義版本及台北分鐘時間，不以最新活動替代歷史。
- [ ] T035 [P] [US3] 在 `tests/student-formal-retirement.test.cjs` 補舊活動cookie／暫存不能授權正式頁、原#17兩堂／複製／重入／F5終態，以及#15草稿／014未知唯讀確認與同key重試；驗清舊索引不對整個sessionStorage／pending／另一頁資料做clear。
- [ ] T036 [US3] 在 `tests/integration/test_google_identity_after_cleanup.py` 以合成Google完整正式app建資料、插入合成舊資料、離線CLI清理，再啟動同正式庫，驗原teacher grants、auth_browsers、auth_instance、教師課程隔離與授權歸屬保持；匿名／學生／他教師不能藉舊ID或偽造角色讀結果／CSV／回填。
- [ ] T037 [US3] 在 `tests/integration/test_formal_notes_after_retirement.py` 補混合題組與另一題數／移位講義的動態辨識→固定活動→正式結果→回填／回讀／恢復回歸，核對來源格式／合併格／標號及原文；只用替代Sheets和臨時DB，與後續真副本驗收分列。
- [ ] T038 [US3] 依 `specs/015-remove-legacy-activities/quickstart.md` 建立本機ignored `tmp/qa-015/launch.py` 的正式流程專用DB／cookie啟動器，沿原Web client與加密key，使用一致backup而非清空／重用身份；記到 `specs/015-remove-legacy-activities/manual-acceptance.md`，由使用者操作A01–A04（一師兩組、兩入口、全文／題組、草稿／未知、跨堂）。
- [ ] T039 [US3] 依quickstart A05–A07由使用者驗正式歷史／CSV、原堂回填預覽、真副本回填回讀／未知恢復與舊網址／舊資格拒絕，在 `specs/015-remove-legacy-activities/manual-acceptance.md` 記版本、日期、操作、預期與實際；真寫入只用明確測試副本，未做分支保持待驗，不以自動結果代替真人。
- [ ] T040 [US3] 依quickstart A08在合成混合資料副本由使用者核對dry-run、清理／保留數、backup、舊未完成／未知回填與專屬鎖直接丟棄、正式同來源鎖保留、重跑及失敗恢復；於 `specs/015-remove-legacy-activities/manual-acceptance.md` 分開標真人、Codex受控工具與自動證據，不更動日常或其他聊天室資料庫。

## Phase 6: US4 — 團隊只維護一套正式產品（P2）

**Goal**：可追查每個舊檔案和重要測試的去向；現行文件只有正式啟動方式，歷史證據不破壞。

**Independent Test**：逐項比對removal-manifest與測試移轉表，重要斷言都有對應；舊檔刪除後可收集／執行新測試，依README啟動只有正式產品。

- [ ] T041 [US4] 在 `specs/015-remove-legacy-activities/test-migration.md` 列每個受影響舊測試／斷言→保留正式測試或退場拒絕的對應與理由；由 `tests/conftest.py`、`tests/catalog_support.py`、`tests/quiz_support.py` 起移轉共用fixtures，不能用自動翻譯舊HTTP請求的wrapper掩蓋舊路由仍被依賴。
- [ ] T042 [US4] 依移轉表將 `tests/contract/test_memberships.py`、`tests/integration/test_activity_cutoff.py`、`tests/integration/test_activity_catalog.py`、`tests/integration/test_activity_sync.py`、`tests/integration/test_quiz_replay.py` 及其manifest列出的依賴改走正式課堂／page scope或純服務測試；保留權限、原文、UUID／冪等、截止、順位／勝組、交易及恢復斷言，不把失敗測試直接刪掉稱通過。
- [ ] T043 [US4] T041／T042及相關正式測試通過後，依 `specs/015-remove-legacy-activities/removal-manifest.md` 移除 `src/guided_notes/activities/student_routes.py`、`src/guided_notes/activities/state_routes.py`、`src/guided_notes/activities/membership.py`、`src/guided_notes/static/activity-sync.js` 與 `src/guided_notes/templates/activities/student.html`／`src/guided_notes/templates/activities/teacher.html` 的舊專用檔；保留仍用的共用JS／函式、schema兼容殼與明確TESTING的init-teacher，不誤刪classroom_membership或Google教師驗證。
- [ ] T044 [P] [US4] 更新 `README.md` 與 `specs/015-remove-legacy-activities/quickstart.md`，當前啟動不要求模式開關、不指舊獨立頁；舊庫停止／盤點／清理及backup／恢復有可重現說明，notes診斷CLI不被寫成繞過教師授權方式。
- [ ] T045 [P] [US4] 依manifest檢查 `src/guided_notes/` 的路由、引用與可達分支及 `tests/` 的產品依賴，移除剩餘能啟動舊產品的模式判斷／死引用；允許保留歷史文件、負測試字串及必要兼容schema，將檢查結果記入 `specs/015-remove-legacy-activities/test-migration.md`，不以全repo字串零命中取代可達性驗證。
- [ ] T046 [US4] 在 `docs/shared-requirements.md`、`specs/015-remove-legacy-activities/legacy-inventory.md`、`specs/015-remove-legacy-activities/diagram-review.md` 與 `specs/015-remove-legacy-activities/test-migration.md` 同步最終移除／保留結果及舊文件歷史標示；保留002／003等協作與SpecKit證據，不補造同學／OpenSpec新確認，也不把保留正式歷史寫成只剩最新一筆。

## Phase 7: Polish & Cross-Cutting

- [ ] T047 執行本分支完整pytest與Node，依 `specs/015-remove-legacy-activities/test-migration.md` 核對重要斷言保留而非固定總數，在 `specs/015-remove-legacy-activities/validation.md` 記實際通過／失敗／skip、修正及重驗；未跑的Windows／Linux差異不冒認跨平台通過。
- [ ] T048 以正式產品模板及瀏覽器驗首頁／教師／學生／工作區／結果／CSV／notes正常與必要錯頁、長題目／窄視窗／鍵盤，結果記入 `specs/015-remove-legacy-activities/validation.md`；確保刪舊CSS／JS未破壞新品牌／焦點／局部表格，受控端不當真Google驗收。
- [ ] T049 檢查 `.gitignore`、待提交清單、`src/guided_notes/maintenance/`與驗收附件無DB／backup／金鑰／token或未遮罩私有內容，並執行git diff --check；於 `specs/015-remove-legacy-activities/validation.md` 只記狀態／路徑，不輸出機敏命中值。
- [ ] T050 對照 `diagrams/015-remove-legacy-activities-component.puml`、`diagrams/015-remove-legacy-activities-class.puml`、`diagrams/015-remove-legacy-activities-sequence.puml` 與最終程式，於 `specs/015-remove-legacy-activities/diagram-review.md` 記模組／資料／時序對應及實際同學複核；必要時CLI重產同目錄PNG並再核對，未回報審查不得代填。
- [ ] T051 執行本功能 `$speckit-analyze` 與 `$speckit-converge` 交付檢核，依各skill的唯讀／append-only邊界處理，將實作後結果、14FR／6SC覆蓋、憲章、未完成／限制記於 `specs/015-remove-legacy-activities/delivery-review.md`；缺口修正及重驗後才宣稱完成。
- [ ] T052 同步 `specs/015-remove-legacy-activities/tasks.md`、`specs/015-remove-legacy-activities/validation.md`、`manual-acceptance.md`、`delivery-review.md` 的實際狀態與版本，依使用者「每段可測功能commit」保存增量；只有在另獲上傳／合併指示及交付檢核完成後才push／開PR／關Issue21，不因任務文件已產生而提前執行。

## Dependencies & Execution Order

### 基礎及故事順序

```text
T001 → T002 → T003 → T004 → {T005, T006} → T007 → T008
                                                    ├─ US1: {T009,T010} → T011 → T012 → T013 → T014 → T015 → T016 → T017
                                                    └─ US2: {T018,T019,T020,T021} → T022 → … → T033
US1 + US2 → US3: {T034,T035} → T036 → T037 → T038 → T039 → T040
US1 + US2 + US3自動部分 → US4: T041 → T042 → T043 → {T044, T045} → T046
US3人工 + US4 → T047 → T048 → T049 → T050 → T051 → T052
```

- 方括號[P]只代表同一個已達關卡內、不同檔案的獨立工作可並行；不授權同時改同一檔案，也不代表本輪要派代理。
- US1與US2可在foundation後分別驗證。US1使用乾淨正式庫；US2不經factory，所以不必等產品先能啟動含L的庫。兩者共享inventory若需改介面，先同步再測，不同時改同一檔。
- US3需要US1的唯一正式scope和US2的清理完成，才能證明「清理前後」；其中T034與T035可獨立寫測試，執行整體驗證仍等US1／US2。
- US4的manifest／README草稿可提前整理；實際fixture移轉、測試執行與刪舊檔依T041–T043順序，不可讓舊檔先被刪再找斷言去向。US4可在US3等待真人期間做完其自動及文件工作。
- T022–T027都修改legacy_cleanup.py，嚴格循序；T025／T026的資料順序以data-model及實際FK為準，不得因表名或task編號將相依資料同時刪除。
- 每個邏輯增量先測相關範圍、通過再commit；完整回歸與真人分開。不為「看起來完成」先勾所有任務。

## Parallel Examples per Story

| 故事 | 可並行範圍（前置均已完成後） | 必須循序／共用檔案 |
| --- | --- | --- |
| US1 | T009路由契約與T010啟動整合測試 | T011–T016改factory／scope／模板，按相依順序 |
| US2 | T018 CLI、T019基本保留、T020失敗、T021 notes鏈測試 | T022–T027同cleanup檔；schema分類改動需回跑foundation |
| US3 | T034後端歷史與T035學生Node生命週期 | T036／T037整合環境先穩定，再準備／執行真人 |
| US4 | T043完成後T044 README／quickstart與T045程式可達性檢查 | conftest／共用fixtures先移轉，T046最後彙整文件 |

## 維護CLI退出碼細分

依maintenance契約留到tasks定案的欄位，在此固定；T018／T028同時遵守，不另改契約的成功／失敗語意。

| 退出碼 | report code |
| --- | --- |
| 0 | READY／COMPLETED／NOOP，依實際模式與結果分開 |
| 2 | INVALID_PATH／UNSUPPORTED_SCHEMA，含參數不合法 |
| 3 | UNSAFE_DEPENDENCY |
| 4 | BACKUP_FAILED |
| 5 | SOURCE_CHANGED |
| 6 | DATABASE_BUSY |
| 7 | CLEANUP_FAILED／PRESERVATION_MISMATCH，含無法確認rollback時的失敗狀態 |

report不將失敗假裝成功；詳細rollback是否完成只用安全狀態表達，不輸出原資料。backup與來源相同／已有backup屬INVALID_PATH，寫新backup途中失敗屬BACKUP_FAILED。

## Requirement Coverage

| 來源 | 任務 |
| --- | --- |
| FR-001／SC-001 | T009–T012、T015–T017、T045、T047–T048 |
| FR-002 | T009–T011、T015–T016、T038、T044 |
| FR-003 | T009、T012–T014、T039、T043、T045 |
| FR-004 | T013–T014、T034–T037、T039 |
| FR-005／SC-002 | T004–T008、T019–T021、T025–T027、T033、T036、T040 |
| FR-006 | T006–T007、T019、T025–T027、T030、T034、T036、T040 |
| FR-007 | T018–T020、T022–T023、T027、T031–T033、T049 |
| FR-008 | T020–T027、T029、T031–T033、T040 |
| FR-009／SC-003 | T010–T011、T018–T020、T029–T033、T040 |
| FR-010 | T013、T034、T037–T039、T047 |
| FR-011 | T013–T014、T035、T038–T039、T047 |
| FR-012／SC-005 | T002、T004、T041–T043、T045–T047 |
| FR-013 | T044–T046、T048 |
| FR-014／SC-006 | T001–T003、T008、T017、T033、T038–T040、T046–T052 |
| SC-004 | T034–T040、T047–T048 |

## Implementation Strategy

先完成setup／foundation，再以US1「乾淨正式庫只顯示正式流程」作MVP；不先觸碰真舊資料。US2完成臨時庫的清理／備份／rollback後，US3證明正式資料與完整師生流程不變，再完成US4實體舊檔與測試整理及交付。

這是已授權舊模式清理的實作安排，不是清空DB或只保留最新正式活動的授權。新的模組／測試檔名皆為待建立目標，尚未存在不表示已實作。tasks產生後先analyze，再implement；未執行測試、真人、圖對碼、commit或PR均保持未完成。

## 2026-11-29 澄清套用與分析待辦

本次同步T021／T025／T040及相關設計：舊專屬未完成／未知回填及鎖可丟棄，不再要求先恢復。T001／T022／T025／T040須核對停止該庫全部服務與背景作業；同來源正式lease不得以source_id連帶刪。T041–T046保留歷史開發證據，現行測試不得靠開啟舊產品執行。52任務仍全未完成。

先前分析I1的「舊回填恢復入口」建議已由使用者澄清取代，不新增舊恢復功能；U1（退場狀態／CSRF及媒體格式）與U2（備份等待／取消）尚待補齊，不標已修正。變更後三圖須依T050再次由組員核對，不沿用前次圖審宣稱本次已核對。
