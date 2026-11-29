# 015 舊介面盤點與資料保留邊界

2026-11-29，基底acad9ca。靜態程式閱讀，不是已移除／已測試結果。使用者最新要求覆蓋先前「刪舊資料」範圍；舊方案在history留存。

| 項目 | 證據／處置 |
| --- | --- |
| 產品模式 | config.py／__init__.py按CLASSROOM_MODE選路由與模板；改唯一正式產品，不留可啟用開關 |
| 舊登入／活動 | teacher_routes.py的獨立建立／start／close及舊teacher.html、student.html退場；保留Google入口與正式共用store_activity |
| 舊加入／恢復／狀態 | student_routes.py、state_routes.py、membership.py、activity-sync.js在正式呼叫與測試移轉完成後移除 |
| 獨立回填清單 | notes/routes.py GET export-previews及notes/base.html導覽可開獨立回填頁；無活動情境改回我的課程，有正式情境保留授權續接 |
| 共用回填 | classroom.js已POST export-previews帶activity_id，保留；notes POST預覽、confirm、report／recovery與合法正式深連結保留 |
| 共用活動API | submissions／results／CSV保留，正式classroom_activities JOIN先於權限投影與重播；無activities.classroom_id欄位 |
| 啟動恢復 | quiz/settlement.py recover_pending目前全域挑未發布記錄LIMIT16；改先限定正式活動再LIMIT及檢查其他呼叫，舊pending不變 |
| 資料與鎖 | 所有舊／正式資料、teacher grants、Google instance、auth_browsers、notes來源／版本／operations／lease保留；不DROP表或trigger、不清理或搬庫 |
| 共享前端 | classroom.js、quiz-submission、student-entry／room／drafts、identity／workspace／import-flow／time_views是正式功能，不能因舊名稱整檔刪 |
| 測試與文件 | 有效斷言轉正式／退場測試；歷史SpecKit／圖／PR／測試證據保留標歷史，現行README不引導舊產品 |

舊lease／未決回填可能仍阻擋同來源寫入；本輪保留此保護，不復活舊恢復產品、不刪鎖、不冒認回填完成。既有合法初始化可作必要非破壞相容，但不得因L存在而要求purge或自動改寫L。未知結構仍安全報錯，不能猜測／清空。
