# 舊獨立活動盤點與刪除邊界

2026-11-29，Asia/Taipei，基底master `acad9ca0b6b4ec3baada071665836bde32945598`。以下為程式／DDL靜態閱讀事實及候選處置，非已刪除結果。只盤點repo，不開啟或清理任何使用者DB。

## 決策來源

- Issue #21 原本要求先決定舊資料保留方式；使用者本輪明確授權「所有舊的獨立活動都可以刪掉，保留最後版本就行」。本規格因此不再要求提供舊獨立活動歷史查閱／遷移到課堂。
- 最新版本指目前正式「課程→課堂→活動」產品流程，含已結束的正式活動與講義歷史；不能據此只保留最新一場正式活動或最新一版講義。
- Google憑證、原正式課堂、講義／來源、結果／回填／恢復／CSV資料都不在這次刪除授權內。舊資料清除方式及schema調整在plan定義；specify只規範邊界。

## 可移除／改寫的候選

| 類別 | 路徑／證據 | 處置方向 |
| --- | --- | --- |
| 產品模式選擇 | config.py 的環境變數預設使 CLASSROOM_MODE 取真假；__init__.py 依此註冊 rooms 或 student/state，選不同學生模板及啟用workspace | 正式產品只保留課堂流程，不再以開關恢復舊產品；舊變數值不影響正式模式 |
| 獨立活動建立／開關 | activities/teacher_routes.py 的 POST /activities、/activities/<id>/start、/close；factory目前只在課堂模式攔404 | 移除舊操作能力，不能改成自動轉呼新課堂操作；共用教師頁與驗權另保留 |
| 獨立加入與恢復 | activities/student_routes.py 的 /activity-memberships、/activities/<id>/result-access，呼叫 membership.join／restore 並設定 membership_proof | 舊入口與其專屬憑證退場，不轉成課堂資格 |
| 獨立狀態 | activities/state_routes.py 以membership.activity_scope提供 /activities/<id>/state | 不再提供舊狀態頁／讀取；正式課堂狀態是 /classrooms/<id>/state |
| 舊模板／JS | templates/activities/teacher.html、student.html 均引用activity-sync.js；factory及teacher_routes按舊模式選模板 | 候選刪除；先移除實際呼叫再刪，保留共用style／submission功能 |
| 舊服務分支 | activities/membership.py；submission_context.py、quiz/repository.py、results_gateway.py、notes/export_context.py 中的非CLASSROOM_MODE分支 | 獨立活動專屬邏輯移除，正式分支及共用服務保留並簡化 |
| 舊啟動／文件 | README及舊里程碑／quickstart存在分模式啟動、init_teacher與舊帳密流程 | 當前操作只寫Google教師＋課堂；既有SpecKit／協作證據標歷史，不破壞繳交追溯 |

## 必須保留或先拆責任

| 路徑／項目 | 呼叫關係證據／原因 |
| --- | --- |
| static/classroom.js | workspace/classroom.html 正式教師課堂引用，仍有CSV、歷史與原堂回填；不是舊獨立專用JS，不能整檔刪 |
| static/quiz-submission.js | teacher／student正式頁共用，含未知鎖定與確認、原key／payload；保留 |
| static/student-entry.js、student-room.js、student-view-drafts.js | 最新分頁資格、課堂加入／重入、草稿與終態；保留 |
| /activities/<id>/submissions、/results、/results.csv | 正式課堂仍以活動ID送答、查結果及下載；保留路徑，依正式課堂關聯與原權限拒絕舊ID |
| activities/teacher.py 的 store_activity／固定題目及display保存 | classroom_routes.py仍建立固定活動快照；不能整檔刪除，只移除沒有正式呼叫的包裝 |
| auth.py、teachers、grants | require_teacher與Google auth_browsers仍依teacher grant驗證；grants同時支援舊student與正式teacher，不能整表刪 |
| activities／questions／activity_displays、quiz_* | 正式活動及結算仍依賴；刪舊活動是依關聯刪特定記錄，不是DROP全部共用表 |
| notes_*、Google與workspace模組 | 動態匯入、固定版本、來源與作業復原保留；CLI或provider不能因曾被舊測試呼叫就刪除 |
| 明確TESTING下的test_password／外部服務fixture | 正式服務目前禁止非TESTING帳密；可保留受控替代邊界，但測試須走正式課堂流程，不重新註冊舊成功路由 |

## 舊網址處理提案（本輪預設）

- `/`、`/teacher`、`/teacher/login`、`/student` 是最新流程仍使用的入口，保留並始終走正式身分／課堂流程。
- 獨立建立、獨立開始／結束、獨立加入、獨立活動恢復與獨立狀態等專屬路徑移除後回找不到（plan預設404）；不轉送舊POST、不把活動碼當課堂碼、不提供恢復老模式開關。
- 正式共用活動ID路徑保留；舊獨立ID依正式關聯查詢不得成功，即使教師登入或偽造角色header，也不產生舊CSV或回填作業。
- 一般HTML錯頁可提供回首頁，JSON操作錯誤不包含舊答案或其他組資料；具體媒體協商、錯誤碼及路由清單留plan定義。

## 清理識別與風險（已驗證靜態事實）

1. `activities` **沒有classroom_id欄位**；正式活動由`classroom_activities(activity_id,classroom_id)`關聯。`classroom_access.requested_activity`使用此表與activities JOIN。不能虛構`activities.classroom_id IS NULL`當刪除條件。
2. 候選舊獨立活動是不在`classroom_activities`中的活動；若schema無法辨識、參照異常或有混合依賴，停止清理並保留原狀，不能猜測它一定可以刪。
3. 相關記錄有questions、activity_displays、舊activity_groups／memberships、舊student grants、quiz_submissions／effective／settlements。teacher grants、attempts等共用記錄不得全部刪除。
4. `activity_displays_no_delete`禁止刪除快照。plan須設計受控清理方式與恢復保護，不能以一般全域放寬不可變／外鍵規則處理；本輪未更動trigger。
5. notes_export_previews.activity_id是文字關聯，沒有直接activities外鍵；FK檢查不會涵蓋所有舊預覽／作業。notes_write_operations有origin／root鏈、notes_write_items、export_context及source_leases，必須沿實際依賴追蹤。
6. 使用者確認仍在開發、舊獨立紀錄可丟棄：先停止相關服務；queued／writing／recovering、未知結果及來源阻塞不再單獨構成阻擋。可證明只屬舊活動的整條回填與專屬鎖可刪，不先恢復、不改成完成、不回讀或寫Sheets；與正式作業交疊或歸屬不明仍停止。
7. 不掃描刪除整個Downloads、tmp、所有sqlite檔或其他worktree；只處理使用者／啟動設定明確指定的應用庫。舊獨立DB可棄用，不代表把其中教師／授權搬到新庫或承接舊全域token。

## 測試與交付盤點要求

舊獨立活動的正常測試改為正式課堂fixture或退場拒絕測試。每一個受影響的順位、原文、冪等、截止、權限、題組、交易及回讀恢復斷言都須有移轉對應；只因刪掉失敗測試導致數目下降不算通過。新受控fixture仍可用合成Google／Sheets，但不能令正式產品有第二套模式。原637 Python／117 Node是master前次交付歷史，本輪尚未執行實作或回歸，不沿用作本功能通過數字。

本清單為初步呼叫關係證據；plan須逐項查完整引用，tasks指定刪除／保留／改寫及測試去向，implement後再核對零殘留產品入口。
