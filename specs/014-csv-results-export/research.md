# Phase 0 設計研究

## 正式結果與空題

- **決策**。同一唯讀快照讀取活動固定題目、正式 results 和 snapshot。用固定 question_id／item_id 驗證對應。題目及小題的結構以活動建立時保存的 questions 為準。所有作答組別只從 results 取，勝組只從 snapshot 的 winner_group_id 取，與 results 一致才輸出。
- **理由**。settlement.question_result() 的無人作答題 groups 和 winner_items 為空。固定活動定義可提供空題小題清單；原匯入選擇、目前在線名單和新版講義不提供同一歷史語意。唯讀查詢需按原題目位置並驗證結算結構。
- **替代**。只讀 get_ended_snapshot() 會遺漏非勝組，只讀公開 JSON 會失去部分內部映射，只讀目前講義會混入新版資料。

## 教師授權與恢復

- **決策**。下載路徑固定教師角色，每次由 require_teacher(db) 與 owned_classroom(db, teacher, ...) 驗證，另核對原活動教師一致。先驗權再視需要在讀取交易外調用 try_pending。最終讀取同一交易內重新驗權與固定版本。
- **理由**。通用結果路徑支援師生投影；下載明確包含全組原答案，不能依角色標頭選擇。關課、講義清單移除不構成原教師禁止讀取的條件。
- **替代**。前端保護或沿用學生結算投影均不足；另建結算流程會增加寫入路徑。

## 序列化與下載

- **決策**。標準 csv writer 以逗號、雙引號跳脫、CRLF、全欄引號及 UTF-8 BOM 產出。可控文字照已確認的單引號前綴規則；辨認半形與對應全形公式起始符、Unicode 空白／控制或格式字元，僅用於偵測，不重寫答案。Excel 驗收針對原始下載檔。
- **理由**。CSV 引號負責結構跳脫，安全文字前綴另外處理試算表的公式解讀。不同試算表及另存再開對前綴的行為可能不同，須在操作說明註明保護適用範圍。參考 [Python csv](https://docs.python.org/3.13/library/csv.html) 與 [OWASP CSV Injection](https://community.owasp.org/attacks/CSV_Injection)。
- **替代**。手動串接或只加雙引號不足。更改已確認的匯出文字前綴或改成其他檔案格式須另行確認。
