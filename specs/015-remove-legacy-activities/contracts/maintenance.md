# 015 維護契約：取消資料清理

2026-11-29使用者最新決定保留資料、只移除舊介面與入口。本檔留下狀態說明以免舊連結被誤用。

不提供maintenance.legacy_activities、不提供--apply／--backup或HTTP purge，不要求先清理舊資料才能啟動。不刪舊回填／lease、不drop trigger／關FK／重設序列。不以master還原取代資料保護，也不改用新空庫。

既有015清理與備份方案已封存history/before-interface-only-2026-11-29，不是現行操作說明。測試可建立合成臨時庫，真人可用既有隔離QA的獨立副本作測試準備；這不是新增產品維護工具或刪除日常庫的授權。
