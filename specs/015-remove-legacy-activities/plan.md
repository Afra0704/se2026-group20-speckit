# Implementation Plan: 舊介面與獨立入口退場（資料保留）

**Branch** codex/015-remove-legacy-activities；2026-11-29 Asia/Taipei；基底acad9ca，實作前核對最新master。使用者要求依最新範圍同步計畫，本輪已執行實作與自動回歸，真人與完整瀏覽器待驗。使用者已回報本次新版三圖經同學覆核；姓名與獨立紀錄未提供，不補填。

## Summary / Technical Context
沿現有Python3.13、Flask、Jinja、原生JS、SQLite及Google client，不新增套件、DB或身分系統。移除CLASSROOM_MODE產品選擇與舊專屬路由／模板；保留既有資料及共用表，不建立maintenance工具，不做purge、資料備份／還原或schema瘦身。預設正式DB路徑維持classroom-007.sqlite3，不搬動現有庫。

## Constitution Check
I：此為使用者最新介面範圍澄清，正式共同教學規則不變；不補造OpenSpec確認。II：三圖更新並CLI產PNG，使用者已回報本次圖意經同學覆核，實作後仍需對碼。III：Sheets動態匯入及正式回填不變。IV：原授權／CSRF／角色檢查保留，舊資料不因留存而公開。V：自動負矩陣、混合庫及一師兩組人工分列。VI：歷史方案封存，現行文件／任務一致，合併前analyze／converge。

## Architecture & Diagram Mapping
Component Entry／Workspace／Access／Activity沿現有模組；Activity結果→Writeback流程→Sheets。Retired無成功操作。Data只有既有正式及舊記錄，無Cleanup元件。
Class Course／Room／ActivityLink→Activity／WritebackContext；既有LegacyRecords只留存，不能轉成正式資格。保留grants及其共用FK結構，不為清除程式而重建資料表。
Sequence 正式登入→課堂→活動結果→已驗權回填→預覽／覆寫／回讀／報告／恢復；舊入口拒絕。舊作業與來源保護仍在，衝突拒絕本次寫入，不解除鎖。

## Modules / Files
- config.py、__init__.py：固定正式產品，註冊原classroom／Google／workspace；不以舊變數復活產品。
- activities/teacher_routes.py、auth.py：保留Google及TESTING替代授權，移除舊成功操作；TESTING不註冊獨立產品。
- activities/submission_context.py、teacher.py、quiz/repository.py、results_gateway.py、results_csv.py：正式JOIN及權限先於重播／回傳，保留固定題目及順位算法。
- quiz/settlement.py：recover_pending查詢在LIMIT之前以classroom_activities限定正式活動；try_pending／publish等可被入口呼叫處均不得自動處理舊ID。避免舊pending占滿16筆而餓死正式恢復。
- notes/export_context.py、routes.py及templates/notes/base.html：正式關聯與教師驗權；移除無活動情境的獨立回填選單／首頁，不刪共用POST預覽、confirm、report、recovery。處理原OAuth return_to與返回連結，不讓url_for指向已刪endpoint。
- static/classroom.js及正式workspace模板：保留結果回填動作，沿既有POST傳原activity_id，不要求老師輸入ID；保留結果選取與原堂返回。
- student-entry／room／drafts、quiz-submission、time_views及Google身分／Sheets／Picker保留。
- 刪舊student_routes.py／state_routes.py／membership.py、activity-sync.js、舊teacher.html／student.html須先移除正式引用及移轉測試。classroom.js與teacher.py不可整檔刪。

## Data / Startup
不因庫中存在L拒絕啟動，不先盤點要求清理。沿既有正式初始化與必要非破壞相容邏輯；限制恢復只處理F。舊紀錄及lease保持原值，不回讀／寫雲端、不更新舊作業。正式來源被既有鎖／未決作業保護時沿原衝突處理，保持可定位提示及不誤寫；本輪不新增解除／恢復舊作業功能。資料內容比較以指定表／欄位，不以整個SQLite檔位元組相同判定（正式初始化可有必要結構處理）。

## Routes & UX
見contracts/product-retirement.md及navigation.md。舊路由移除後沿既有框架／安全錯誤，不為舊網址新增專用回應層。已登入教師GET export-previews無activity_id時統一回「我的課程」，不猜目前課程或活動；未登入沿既有驗權。帶合法正式activity_id可保留context landing供授權續接，再從該活動操作。POST同路徑仍是正式共用預覽API。

## Test Strategy / Order
1 先manifest及實際baseline；混合合成庫不使用舊factory建立。
2 路由退場、唯一模式、正式成功及資料不變測試先行；固定模式及權限。US1階段驗證T009須等T016／T017完成，不能在舊pending仍會被自動結算時宣稱混合庫資料保留通過。
3 先篩正式pending再LIMIT，驗超過limit的舊pending、直接舊ID、正式恢復；驗同來源舊鎖保留且本次寫入被拒絕。
4 notes介面／OAuth／深連結／返回接線；移轉舊fixtures／斷言後刪專屬檔。
5 全pytest／Node、正式版面、真Google與一師兩組人工；代替端證據分開。
6 三圖對碼、analyze／converge、機敏／版本／交付核對。不沿用637／117等歷史數字作本輪結果。

## Complexity Tracking
取消所有清理分類、備份、交易刪除與trigger暫移設計。保留舊DB結構是讀取既有資料所需，不是舊產品後門；只對正式流程提供操作。

## 2026-11-29交付狀態更新

程式、自動回歸、指定人工驗收及最終analyze／converge完成；上方待驗文字為階段歷史。依manual-acceptance.md與delivery-review.md分開採認真Google及替代端證據。使用者本次已授權上傳PR、通過檢核後直接合併並關閉Issue #21；不代表其他未回報人員已程式approve。
