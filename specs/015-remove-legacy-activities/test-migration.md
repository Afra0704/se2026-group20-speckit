# 015 測試移轉與證據對照

2026-11-29，基底acad9ca，現行程式只提供正式課堂；歷史產品來源與測試仍可由Git／PR及history追溯。不依賴舊HTTP成功路由，不在post()攔截／翻譯舊請求。

## 共用fixture
- tests/conftest.py的app改為正式schema與課程catalog provider；activity明確經formal_support.create_activity建立課程／課堂活動，joined使用數字1／2。
- tests/formal_support.py只組裝現行API：建立課程／課堂、原堂start／finish、正式classrooms state／原活動results；測試明確呼叫這些helper，不把舊URL偷換成新URL，不修改HTTP回應投影。
- tests/quiz_support.py移除/activities建立分支，published_quiz永遠建立正式活動；DTO的q1／i1-1是合成識別，不是產品模式。
- tests/catalog_support.py的legacy參數只控制測試DTO的識別字，不啟動舊產品；保留原文／識別斷言。

| 原測試／斷言 | 現行對應／處置 |
| --- | --- |
| contract/test_teacher_activities.py | 正式start／finish、同瀏覽器教師／學生角色、CSRF；跨教師沿正式課程404隱藏歸屬 |
| contract/test_memberships.py | 數字同組合併、非法名稱、學生不能管理、cookie恢復及禁止新送；活動結束仍可加入，關堂拒絕由截止競態／現有009測試覆蓋 |
| contract/test_quiz_submission.py、test_quiz_progress.py、test_quiz_visibility.py | 原UUID／完整題組／空白／私密性及教師逐次紀錄仍保留；教師沒有學生資格時沿正式401 |
| contract/test_runtime_providers.py | 轉正式course provider缺失／display缺失／無假資料fallback；不測舊建立API成功 |
| integration/test_activity_catalog.py／sync.py | 固定版本／題數／題組及一師兩組phase／no-store，正式state.activity投影明確寫在斷言 |
| integration/test_activity_cutoff.py | 共用writer鎖兩種提交／截止順序、原文與交易回滾；關堂競態改鎖classroom_access／classroom_routes，不使用已退場teacher_routes |
| integration/test_quiz_replay.py／settlement.py | 原key重播、不同內容衝突、最後有效答案、順位／勝組、不可變結果及重啟恢復保持 |
| integration/test_import_routes.py／student_question_text.py | 直接正式建立，跨版本匯入保留course_id；single／mixed／moved、HTML轉義、來源答案私密性、長文字及保存全文不變 |
| integration/test_export_previews.py／export_routes.py／writeback_restart.py | 合成勝組改為原堂真正group_id，保留答案原文、每題批次、覆寫、部分失敗、未知回讀及原勝組不變 |
| integration/test_course_catalogs.py | 以SQL合成舊活動證據驗指派前後不變，不再啟動舊產品；course adapter缺失用受控替代端驗503 |
| integration/test_notes_foundation.py／site_branding.py／time_display_routes.py | 導覽改我的課程，無情境回填驗303；正式預覽與報告仍驗品牌、單main、授權、台北時間及JSON不變 |
| tests/activity-sync.test.cjs | 舊同步器測試來源存history/retired-tests；現行stale state／斷線恢復由classroom-sync、classroom-recovery、student-room測試驗證 |
| tests/student-question-text.test.cjs | 移除已刪activity-sync重複迴圈，保留正式classroom全文／原文／phase／識別與長字測試；正式student-room另有原測試 |
| tests/quiz-results.test.cjs | 移除舊client迴圈，正式結果labels／literal／XSS斷言保留 |
| tests/notes-ui.test.cjs | 去掉獨立活動handoff成功／失敗情境，加入JS不呼叫舊/activities、catalog無舊form；naming、回填按鈕防重送及不猜活動保留 |
| tests/result-writeback-entry.test.cjs | 重用既有正式DOM旅程，選定活動、CSRF、等待結算與返回原結果；履行T011，不新增重複同實作測試 |
| integration/test_export_context_history.py、test_classroom_notes_integration.py、test_google_notes_integration.py | 重用完整正式歷史、Google隔離、雙入口及固定版本／原堂恢復回歸，履行T014／T019 |

## 本輪新增
contract/test_legacy_retirement.py：舊模式0／1／未設及退場負矩陣。integration/test_formal_only_startup.py、test_formal_pending_scope.py、test_legacy_data_preservation.py、test_legacy_source_protection.py、test_notes_context_navigation.py：混合庫不變、超過16舊pending的正式恢復、舊preview／operation拒絕、過期／有效／阻塞舊鎖保留、無情境返回及無舊導覽。

## 實跑結果
Python 650 passed、1 Windows POSIX skip、98 subtests passed；Node115 passed。637→650增加13項Python；Node117→115少舊同步器1項及全文舊client重複1項，其他舊成功handoff為同一測試檔內子情境，正式對應如上。數字不是唯一完成依據；真人與真Google未驗，不宣稱已交付。
