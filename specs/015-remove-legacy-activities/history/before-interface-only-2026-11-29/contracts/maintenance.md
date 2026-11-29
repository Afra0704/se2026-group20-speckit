# 015 維護清理契約（尚未實作）

候選命令：`python -m guided_notes.maintenance.legacy_activities`，是本機維護CLI，不註冊HTTP或繞過教師登入入口。

| 參數 | 規則 |
| --- | --- |
| --database ABS_PATH | 必填，必須是存在的明確檔案；不使用app預設、不建立空檔，不遞迴掃描 |
| --apply | 未提供時僅read-only盤點；提供才可能清理，使用者已授權本範圍，不新增逐筆人工批准 |
| --backup ABS_PATH | apply必填，新檔且與來源不同，不覆寫；不可位於web/static、不可被Git追蹤，應位於私有或ignored測試路徑 |

## 執行序

1. 停止針對該庫的服務，唯讀確認已支援的實際schema及完整分類；不經factory初始化、OAuth或恢復pending。
2. dry-run回數量及阻擋理由、不建backup、不寫目標。apply遇阻擋不得部分清理。
3. 以SQLite backup產生一致副本，驗證可讀、完整性與邏輯摘要；備份失敗不碰來源。輸出不含副本內容。
4. 私有writer在交易外確認foreign_keys=ON，以BEGIN IMMEDIATE鎖定；busy有限重試後非零退出。
5. 在交易內重算範圍並將目前邏輯內容／schema摘要與備份比對；不同即停止，不能信任舊dry-run。備份read連線先關閉。
6. 僅暫移兩個白名單DELETE trigger，逐句刪集合D（含已停服務的舊專屬未完成／未知回填及operation專屬lease）；不使用executescript、writable_schema或foreign_keys=OFF。
7. 依原SQL恢復trigger；檢查D清空、P內容與schema不變及FK／文字鏈一致；SQL COMMIT。任一步出錯先SQL ROLLBACK再非零退出。

## 結果

| code | 意義 |
| --- | --- |
| READY／COMPLETED／NOOP | 盤點可清理、已驗證完成、無候選；退出0，彼此不可混稱 |
| UNSUPPORTED_SCHEMA／INVALID_PATH | 未知結構、路徑不合法；未改資料 |
| UNSAFE_DEPENDENCY | 跨正式共享鏈／正式來源lease或不明歸屬；未改資料；舊專屬回填的未完成／未知狀態及專屬lease本身不構成阻擋 |
| BACKUP_FAILED／SOURCE_CHANGED／DATABASE_BUSY | 備份失敗、備份後來源變動、無法取得writer；未刪資料 |
| CLEANUP_FAILED／PRESERVATION_MISMATCH | 交易或驗證失敗，回滾；必須非零退出 |

退出碼細分在tasks定案，所有錯誤非零。結果含模式、候選／各表刪除數、保留驗證狀態及backup路徑；除非本機診斷明確需要，不輸出活動ID，更不輸出答案／grant／OAuth資料。

## 支援與恢復邊界

只接受本repo已出貨且在fixtures覆蓋的002獨立結構與最新正式結構。未知表／FK／影響目標的trigger不放行；已知Google／notes可選表以白名單辨識，沒有某功能表不能自動建表補齊。只有舊獨立庫清空活動後也不自動變成Google正式庫；缺少正式身分實例時提示選正式庫，保留其餘資料。

備份包含應用資料與加密憑證，依原DB同等或更嚴權限保存，不可對外服務或上傳。正常失敗以rollback保留來源；離線還原須停止所有連線、先保留故障原檔並驗證備份，不能自動覆蓋運行中的DB或任意遞迴刪目錄。這些命令本輪均未執行。

## 舊開發作業丟棄政策（2026-11-29）

apply前停止該庫所有服務／背景作業；不得與舊worker並行。已證明整鏈專屬L的回填，不因狀態未完成／unknown／blocks_source而要求恢復；先依operation_id刪其專屬lease，再依data-model刪子資料。只共享source本身不連帶刪正式lease。交疊F／P、無法證明歸屬或結構未知仍阻擋。清理不呼叫Google，不將作業改成completed，不回復雲端既有內容。
