# PR #28 與最新 master 的整合審查

2026-11-28（Asia/Taipei）。使用者要求審查同學新 PR、融入最新版本並人工測試。目標為 [PR #28](https://github.com/Afra0704/se2026-group20-speckit/pull/28)，作者 itsusername15，來源提交 `e13a3cf3e45d28c2a6a8788c17af30fae5a33153`，原基底 `788772a`。本次以最新 master `5992e8d` 建立獨立 `codex/integrate-pr28-csv`，根目錄15個未提交檔案及013工作目錄不變。

## 審查判定

目前未發現阻擋進入人工驗收的程式缺陷；這不是正式 approve 或合併許可。原 PR 仍 Draft，人工／Excel與最終收斂未完成，不把原PR測試數字當本機結果。

| 項目 | 核對／處理 |
| --- | --- |
| 教師驗權 | 下載依 require_teacher／原課程與課堂歸屬，偽造角色 header 不給學生權限；初次檢查後，結算恢復在交易外，最終快照再驗權 |
| 固定結果 | 從 quiz_settlements 與原活動 questions 投影，核對版本、題目集合、有效組別及勝組答案；不從目前講義、在線名單或教師逐次送答明細補造 |
| 與最新版歷程不同 | 教師面板可保留3次送答，但CSV只含兩組最後有效答案；已補整合斷言，重播原key不多一筆 |
| 歷史及單版本刪除 | 新版 notes_version_removals 不應阻止原活動CSV；已補在指定版本刪除後仍與原下載逐byte一致的測試 |
| 安全文字／下載 | 標準csv writer、UTF-8 BOM、14欄、公式／控制字元只改輸出表示、檔名不進路徑或控制字元、no-store；實際Excel仍須人工確認 |
| 前端時序 | 下載綁選定活動與原畫面世代，連按停用、晚回不下載、格式不符不下載並釋放object URL；另補網路、409、401、非JSON503回覆可重試且不下載的測試 |

## 衝突處理

只有 `docs/shared-requirements.md` 與 `tests/result-writeback-entry.test.cjs` 兩處文字衝突。共同需求同時保留014未知先鎖定、Issue15交付與Issue27確認；測試同時保留教師逐次送答及CSV／回填並列驗證。`classroom.js` 自動合併後逐段核對，保留新品牌、送答明細局部表格與原回填表單，再新增CSV按鈕，未以舊檔覆蓋。

補測初版曾因未帶教師結果header及Node VM跨realm TypeError產生測試夾具失敗；修正測試請求／VM環境後通過，未為此修改產品授權或錯誤處理。

## 實際驗證

- 原CSV後端專項5項通過；補上最新版歷程及單版本刪除後仍5項通過（1.70秒）。
- 前端專項與結果入口整合9項通過（86.46ms），包含新增1項多分支錯誤恢復測試。
- 完整Node：117 passed、0failed／skipped，523.58ms。
- 完整Python：635 passed、1 Windows POSIX skipped、98 subtests passed，135.51秒；結果也同步 validation.md，不引用同學626項當整合版結果。

三圖責任／資料流與目前程式一致，沒有授權或資料來源的設計變更，不為解文字衝突重繪PNG。這是Codex程式對圖複核，不冒稱同學已複核本次整合版。Windows Excel執行檔存在，但尚未以Excel開原始下載檔或記錄實際版本，不標通過。

## 人工環境

本機 ignored helper `D:/os_final/tmp/start-qa-pr28-csv.cmd` 指向此工作目錄、`qa-pr28-csv.sqlite3`、專用cookie `guided_notes_qa_pr28_csv`。首次以SQLite一致性backup從原013隔離QA只讀複製，後續重跑沿同庫，不改日常／原013 DB。沿用原Web client及加密key，沒有要求貼憑證或新增Google scope。Picker環境變數需由啟動CMD承接；CSV功能不需要Picker或新Google授權。

`--check` 已確認Web／Picker JSON有效及新專用DB能初始化；只有本機安全狀態輸出，未啟動5000。使用原Google回呼時先手動停止舊5000服務，新cookie使教師／學生需重新登入／加入，這不代表資料遺失。人工8案見 manual-acceptance.md，逐案回報後才記完成。

本機整合程式已保存為5288ecb（merge parents為5992e8d與e13a3cf），完整回歸使用此相同產品程式；後續只增加審查／啟動／待驗記錄，不重跑全套。沒有push、更新同學PR或合併master；8案人工等待逐案回報。

## 逐案人工後判定

C01–C08已全部由使用者回報通過，Excel版本已提供，原「未開原始CSV／尚未記版本」為歷史狀態，以manual-acceptance.md為準。未回報本輪產品失敗；仍未發現阻擋目前測試範圍的缺陷。兩份講義的CSV人工覆蓋、原作者最新整合版複核與最終交付任務不可被8案代替。本次只保存本機文件，不擅自更新／批准／合併同學仍為舊基底的PR。
