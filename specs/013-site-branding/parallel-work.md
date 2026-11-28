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

## 使用者授權直接整合 #18（2026-11-28）

使用者本次要求將同學已完成的 Issue18 一次融入，故不再等待其先合併 master。本次以 master a8c7b8f 為共同基底，將 PR26 的 f300a0b06f7c1f33f56455636b0d666880ebe30e 合入 codex/013-site-branding，保留兩邊提交歷史；並非合併或推送 master，也不表示同學新時序圖已複核。

- 共同需求只發生兩份新增紀錄的文字衝突，保留兩者。
- student-room.js、quiz-submission.js、http.py 與 submission_gateway.py 沿用同學原實作；不以舊檔覆蓋。新增錯誤欄位、五類提示、原樣重試及 A1 阻擋均保留。
- student_room.html 接入 #15 共用底板及品牌；保留全部 DOM 掛點、CSRF、page protocol、腳本先後與 #17 終態。一般回首頁連結暫不開放，避免尚未實作的草稿保存承諾被破壞；原重新加入／返回加入／已結束入口保持。
- #18 的欄位錯誤與每題 feedback 沿用其 DOM／ARIA，補共同樣式；全域連線提示與題目回饋分開。
- 本次可完成既有 #18 與品牌呈現整合，不包含未審的新草稿 adapter，也不修改真 Google 品牌設定。教師加兩組人工及 A1 更新圖複核仍待執行／回報。

## 014後續操作規則整合

2026-11-28，使用者在18＋3人工驗收後接受新規則並回報同學核對：送出中／未知鎖定原答案，確認原操作後才可修改重新提交。此修正以獨立014分支、規格／三圖／計畫／任務、測試及4b727db提交落實，現整合到#15；#18既有交付維持為歷史，不重開舊Issue。

新版本QuizSubmission在已驗證pending scope回填原body並唯讀，#15普通草稿adapter不得在未決時覆蓋它或重新引入「未知可編輯」。這不等於#15未送草稿home返回已實作，也不將使用者對014規則核對當作#15新增草稿圖審通過。
