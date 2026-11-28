# #15／#18 並行分工（2026-11-28）

使用者已在本對話確認先完成可獨立部分，並表示同學正在做#18。這是使用者對分工方式的確認，不冒稱已收到同學對每個檔案的新回覆。兩者各用獨立分支／worktree，基底最新master a8c7b8f。

## 本輪可做

- #15：共用branding.py、site/base與site.css；首頁、教師登入／歡迎／課程／工作區、notes講義／回填／報告／錯誤的品牌與版面。
- 學生加入頁只改品牌、欄位字詞與回首頁連結，不碰student-entry.js的組號／加入邏輯；已加入學生頁的導覽與資格另等整合。
- 保留唯一main、所有id／data／form action及腳本順序。教師與notes的JS先不改，用樣式相容既有DOM。
- Google按鈕沿官方外觀，不改登入流程。外部Cloud名稱操作／真Google驗收不在此次獨立實作中執行。

## 等#18後

`static/student-room.js`、`static/quiz-submission.js`、`templates/activities/student_room.html`、草稿保存／重新加入／pending／五類送答提示由後續整合處理。本輪不修改這三個既有共享檔案，也不新增student-view-drafts.js或宣稱已解決草稿返回問題。

#18負責驗空、狀態、accepted／failed、按鈕語意、每題提示及重試key／payload。#15提供.ui-field-error、.ui-feedback、.ui-connection-status與舊class相容。#18合併後再核對最新master、修改區塊及測試，不能用舊版本覆蓋對方。

新增草稿圖意仍待同學核對；它是延期階段的前置，不阻止已確認的品牌／教師頁先實作。Issue15整體不得提前結案。
