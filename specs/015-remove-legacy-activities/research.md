# 015 技術決策（最新：介面退場、資料保留）

2026-11-29；依acad9ca程式靜態閱讀及使用者最新指示。研究階段未啟動app或開啟DB；後續implement僅執行合成測試與QA，結果另見validation.md。

## R1 唯一正式產品
移除CLASSROOM_MODE選擇而非只改預設True。Google教師、學生課堂碼／數字組別及原workspace保留。明確TESTING的test_password可留作正式測試替代端，產品不得提供舊帳密。

## R2 留資料，不做清理
取消maintenance/legacy_activities、backup／purge／restore、F/L/P/D刪除分類及trigger暫移。舊活動、結果、資格、回填作業與lease原值保留；存在舊資料不阻止整站啟動。先前方案留history供協作追溯，不執行其命令。

## R3 共用服務依正式關聯驗權
activities沒有classroom_id，使用classroom_activities JOIN。送答、結果、CSV、notes預覽／報告／恢復先確認F及原角色再服務；舊資料留存不表示可用舊資格查閱。保留teachers／grants／auth_browsers／Google instance及相依schema，無必要重建。

## R4 啟動恢復必須分域
現quiz/settlement.py recover_pending從所有未發布settlement按rowid LIMIT16取候選；新版須先JOIN正式活動再LIMIT，並檢查try_pending等入口，讓舊作業不被自動發布也不擠掉正式恢復。這是程式靜態事實與設計選擇，不是已測試結果。

## R5 回填保留服務、移除獨立首頁
現classroom.js會POST /teacher/notes/export-previews並帶activity_id；notes/routes.py同路徑GET提供獨立清單，base.html仍有其導覽。保留POST與預覽／confirm／operation／recovery；GET缺情境回我的課程，帶有效正式情境可續接。同步錯誤／OAuth return_to及返回連結，不按檔名刪整個notes功能。

## R6 舊鎖只留存，不暗中放寬來源保護
留存舊lease／unknown可能阻擋相同來源的正式寫入，沿既有衝突拒絕並提示，不刪鎖、改狀態或啟動舊回填產品。這是保留資料的明確限制，需測且不能宣稱所有來源必然可寫。

## R7 測試及證據
有效原文、UUID、順位、截止、交易、權限與恢復斷言改走正式課堂或純服務；不保留舊成功factory。歷史文件／測試結果／Git／PR標歷史保留，過期015方案封存。U1專用錯誤格式與U2強制備份皆取消；仍驗舊操作不能成功及資料不變。
