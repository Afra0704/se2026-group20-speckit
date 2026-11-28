# 014 教師匯出單場活動結果 CSV

- 分支 `codex/014-csv-results-export`
- 開發基底 `788772aa642feff15a6782a347ef915aa1eb4727`
- 日期 2026-11-28（台北時間）
- 來源 [規格](spec.md)與[組件、類別、時序圖](diagram-review.md)

## 摘要

在教師結果面板新增單場下載。以活動原題目定義補足無人作答小題，從既有正式結算結果取得所有組別的有效答案和順位，以結算快照的勝組識別核對後輸出 14 欄。依同一教師授權路徑處理目前活動與已關課的歷史活動。

## 技術環境

Python 3.13、Flask、SQLite、Jinja 與原生 JavaScript。使用標準庫 csv、既有 pytest、Node 測試。讀取範圍限單一活動與一個結算版本，完整驗證輸入後再生成附件，避免部分輸出。沿用既有結算恢復和教師驗權，無資料表、Google 權限或新套件需求。

## 憲章檢查

| 原則 | 設計前後核對 |
|---|---|
| 雙組協調、圖先行 | 使用者回報雙組確認欄位、空列、文字安全及授權範圍，且組員已審三圖。 |
| 匯入與回填 | 消費活動原題目與原結算，不更動講義識別、Google 資料與回填契約。 |
| 角色與資料保護 | 教師登入與課程歸屬先於結算檢查，最終讀取重新驗權。附件不快取，文字經安全表示。 |
| 驗證 | 以一位教師、至少兩組學生、單題與題組驗收。錯誤路由、歷史、Excel 開檔與 #17～#20 回歸獨立記錄。 |
| 追溯 | 實作時核對三圖責任和時序，Analyze／Converge、文件及組員互審納入交付。 |

## 專案結構及圖表落點

- 組件圖。教師面板 `src/guided_notes/static/classroom.js` 呼叫 `src/guided_notes/quiz/activity_routes.py` 的 CSV 入口。預計以 `src/guided_notes/quiz/results_csv.py` 管理輸出與授權讀取。重用 `activities/classroom_access.py`、`auth.py` 與 `quiz/settlement.py`。
- 類別圖。以活動固定 ID 組合原課程／課堂、正式結果與原題目。詳見 [資料模型](data-model.md)。
- 時序圖。初次授權後確認 CLOSED，有需要才在最終交易外嘗試既有恢復；同一唯讀快照內重驗權與讀資料，再輸出。教師面板按選取、顯示世代和下載嘗試驗證回覆。詳見 [契約](contracts/results-csv.md)。
- 測試規劃。`tests/contract/test_results_csv.py` 驗權、狀態及 HTTP 格式，`tests/integration/test_classroom_results_csv.py` 驗歷史與有效答案，`tests/classroom-results-csv.test.cjs` 驗選取與下載。真人與回歸見 [驗收指南](quickstart.md)。

依序完成資料來源與驗權、CSV 轉換、教師面板及回歸。行為及證據對應 FR-001～FR-008、SC-001～SC-005。
