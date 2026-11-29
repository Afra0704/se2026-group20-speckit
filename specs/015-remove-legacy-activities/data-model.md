# 015 資料保留與操作邊界

本輪不新增表、不刪列、不重設序列、不drop表／trigger、不備份／搬庫，也不新增資料清理工具。

- F：有classroom_activities關聯的活動，含準備中、進行中、已結束及關課／講義移除後歷史；沿原權限操作。
- L：無正式關聯的既有獨立活動及專屬questions、displays、quiz、memberships／grants、notes預覽／作業／items／context／lease；資料保留但不提供舊產品操作。
- Shared：教師、Google instance／bindings、grants／auth_browsers、課程、課堂、講義來源／版本／名稱及移除標記；保持原歸屬，不能因移除舊程式而DROP相依表。
- WritebackContext：教師＋原course／classroom／activity／固定import_version；現有服務確認後產生，不信任URL的ID就是權限。

## 恢復與來源保護
啟動settlement恢復只挑F，JOIN在LIMIT前；舊pending不自動更新。所有共用結果／重試／回填入口先拒絕L。舊回填作業、未完成狀態及鎖不動；同來源若被既有保護占用，拒絕該次正式寫入，不假裝成功、不刪lease或另做舊恢復頁。

## 可驗證的不變量
在合成混合庫比較啟動前後L及其相依列的逐內容摘要，另比Shared授權歸屬；不用只有筆數或整個DB檔hash代替。正式初始化必要結構相容與正式活動的正常寫入分開列預期。對舊ID負請求前後無新增／更新／刪除；不輸出答案、token、grant或snapshot。沒有015清理狀態機或刪除順序。
