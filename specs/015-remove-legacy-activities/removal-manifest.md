# 015 入口與共用依賴處置

| 來源 | 處置 | 依賴／驗證 |
| --- | --- | --- |
| config／factory CLASSROOM_MODE | 移除產品選擇；唯一正式產品 | old flag 0/1/unset、混合資料啟動 |
| teacher_routes獨立create/start/close | 移除註冊及處理函式 | 舊路由負矩陣；正式classroom_routes正矩陣 |
| student_routes／membership | 移除舊加入及恢復 | 數字classroom_membership／tabs保留 |
| state_routes | 舊路由移除；state_view是classroom_routes共用，先抽至activity_state.py | 正式全文／題組／phase測試 |
| activity-sync.js、舊teacher/student.html | 移轉斷言後刪 | 正式student-entry/room、classroom.js保留 |
| teacher.py／classroom.js | 保留正式store/transition、結果／CSV／回填；刪舊fallback | 正式歷史／原堂接線 |
| notes GET export-previews | 無ID回我的課程；有正式ID保留單活動續接，移除跨活動清單 | notes-context-navigation、授權返回 |
| notes POST預覽／confirm／operation／recovery | 保留共用並驗正式關聯 | 原堂回填、恢復、越權拒絕 |
| quiz恢復 | 先JOIN正式活動再LIMIT，舊ID不自動發布 | 超過16筆舊pending＋正式pending |
| DB／Google／grants／notes lease | 全部保留，無maintenance或purge | 混合庫內容摘要及來源保護 |
| 歷史開發文件／Git／PR | 保留；過期015方案在history標歷史 | test-migration與現行README |
