# 015 資料分類與維護狀態

本輪不新增產品資料實體或改寫正式活動識別。Class圖為概念分類，以下映射目前schema。

## 集合

- F：存在classroom_activities關聯的activities；包含PREPARING／LIVE／CLOSED及關課、講義移除後歷史，全保留。
- L：activities中不在F的候選。若被classrooms.current_activity_id或其他正式資料引用，分類矛盾，整批阻擋。不能用activities.classroom_id或建立時間推導。
- P：所有正式記錄＋共享身分、grants中teacher_id非空者、Google／auth_instance／auth_browsers、課程／課堂／分頁資格／presence、notes來源／匯入／catalog／題目及命名、移除標記、無法證明舊專屬的attempts。
- D：以L為根已停止相關服務、可證明專屬且未與P交疊的記錄。集合在寫交易內重算；外部預覽不能當授權來源。

## 依賴與刪除順序

| 類別 | 條件與先後 |
| --- | --- |
| 舊notes回填鏈 | 由notes_export_previews.activity_id屬L開始，沿write_operations的preview_id／origin_operation_id／root_operation_id與export_context追完整閉包。鏈碰F／P、歸屬不明或不支援結構則阻擋。已停止相關服務且整條鏈只屬L時，不論completed／queued／writing／recovering／unknown／needs_attention／blocks_source均可丟棄：先刪鏈內operation專屬source_leases、export_context與write_items，再operation子代到根、export_previews；同來源的正式lease保留，不以source_id整批刪鎖；自指根允許、其他循環拒絕 |
| 正式notes資料 | import_previews、sources、imports、catalogs、題目／填空／bindings、課程歸屬與移除記錄不因活動刪除而刪除 |
| 舊受理結果 | quiz_effective先於quiz_submissions；quiz_settlements僅L，必要DELETE trigger暫移須限維護交易 |
| 舊顯示與題目 | activity_displays僅L；questions待引用它的quiz資料刪除後才刪 |
| 舊加入 | 舊memberships.activity_id屬L，僅刪teacher_id為空且membership_id命中的grants，接著memberships、activity_groups；teacher grants不動 |
| 活動根 | 最後刪activities中L，F及其連結表不動 |

共用表不DROP；舊專用表如仍被既有FK結構引用可為空兼容殼，不能被新版產品用來運作舊流程。

## 範圍／報告（維護輸出，不宣稱新DB表）

輸入含絕對database路徑、dry-run／apply、apply時獨立backup路徑。內部含schema allowlist版本、候選ID集合、各表待刪數、保留摘要、阻擋原因及備份內容摘要。輸出只含schema分類、數量、備份位置、結果碼；不輸出答案、姓名、cookie、token、JSON快照或憑證。

狀態：INSPECTED→BLOCKED，或INSPECTED→BACKED_UP→LOCKED_REVALIDATED→DELETING→VERIFIED→COMMITTED。任何commit前失敗→ROLLED_BACK；備份與重算不一致→ABORTED_SOURCE_CHANGED，尚未刪。空集合→NOOP，可重跑。

## 保留驗證

使用保留集合與schema的私有記憶體摘要比較，輸出只顯示相同／不同；表的sqlite_sequence計數不重設。檢查FK與無FK文字鏈、兩個DELETE及原UPDATE trigger定義、保留result_version及auth_instance不變。不可只比總筆數（等量誤刪／新增會漏）。全部通過才commit；失敗用SQL ROLLBACK，若失敗無法確認則非零退出、停服務並保留原庫／備份，不自動覆蓋檔案。
