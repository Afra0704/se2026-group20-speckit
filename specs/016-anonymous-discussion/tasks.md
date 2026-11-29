# Tasks: 016 匿名答案講評牆

## Phase 1: Setup

- [x] T001 記錄規則／三圖／雙組確認並完成clarify：specs/016-anonymous-discussion/spec.md、docs/shared-requirements.md。
- [x] T002 完成設計與契約：specs/016-anonymous-discussion/plan.md、research.md、data-model.md、contracts/discussion.md、quickstart.md。

## Phase 2: Foundation

- [x] T003 新增加法schema及版本／撤牆trigger，visible=1必有wall、visible=0必為NULL：src/guided_notes/discussion/schema.sql、db.py。

## Phase 3: US1 選答與發布

- [x] T004 [US1] 先測完整題組、最終答案、空選擇與越權發布：tests/integration/test_discussion.py。
- [x] T005 [US1] 實作已結算候選與原子發布，expected_version非負整數、group_ids非空不重複整數：src/guided_notes/discussion/service.py、routes.py、__init__.py。
- [x] T006 [US1] 教師挑選／預覽／發布與匿名卡片：static/discussion-teacher.js、discussion-wall.js、discussion.css及workspace/classroom.html。

## Phase 4: US2 更新與關閉

- [x] T007 [US2] 版本衝突、關課／新活動／開始同交易撤牆及重啟測試：tests/integration/test_discussion.py。
- [x] T008 [US2] 接state與學生同步、5秒狀態租期、清除及舊回覆防護：activities/classroom_routes.py、static/student-room.js、templates/activities/student_room.html。
- [x] T009 [US2] 教師跨頁版本、關閉、網路回覆未知先核對：static/discussion-teacher.js、classroom.js。

## Phase 5: US3 匿名權限

- [x] T010 [US3] 學生具名結果閘門與恢復：quiz/results_gateway.py、activities/classroom_routes.py。
- [x] T011 [US3] 測匿名白名單、錯堂／CSRF、教師CSV不變、關閉恢復：tests/integration/test_discussion.py。
- [x] T012 [US3] Node測同步租期、舊版本、HTML文字、教師草稿與學生切換：tests/discussion-wall.test.cjs。

## Phase 6: Validation

- [x] T013 執行相關及全套Python／Node回歸、diff檢查並記錄：specs/016-anonymous-discussion/validation.md。
- [x] T014 核對三圖對碼、重新CLI渲染並完成analyze／converge：diagrams/016-anonymous-discussion-*、specs/016-anonymous-discussion/validation.md。
- [x] T015 教師加兩組完成quickstart人工驗收並記操作者／commit／延遲：specs/016-anonymous-discussion/validation.md。2026-11-29本聊天室使用者逐例回報M01–M07通過；版本為b425981＋工作樹摘要，無新增產品commit，姓名未提供。

## Dependencies and delivery

T001→T002→T003→US1→US2→US3→驗證。可平行機會：後端測試與獨立前端渲染測試；此輪同一代理依序執行。每故事有上列獨立測試，安全可交付MVP必須同時具發布、關閉及匿名隔離。未完成人工不宣稱全部交付。

## Phase 7: Convergence

- [x] T016 完成T015的真人教師加兩組驗收，依SC-001／SC-002／SC-004及憲章V記錄操作者、版本、每種操作三次同步延遲與預期實際；將證據補入specs/016-anonymous-discussion/validation.md（原partial，HIGH）。M03三輪依使用者回報均約1秒，為估計非逐次儀器測量；其餘逐例回報及來源限制見manual-acceptance.md。

## Phase 8: Convergence — 交付審查

- [x] T017 依FR-009拒絕教師較晚抵達的舊版發布／恢復讀取／候選狀態回覆，避免蓋回另一分頁已同步的新版本；修正src/guided_notes/static/discussion-teacher.js並在tests/discussion-wall.test.cjs加入發布回覆晚於新版同步的測試（原partial，HIGH，已修正；Node121通過）。
