# 015 技術決策與研究

2026-11-29。依master acad9ca靜態盤點，另以唯讀研究核對SQLite與Python官方文件；未啟動應用、未開啟使用者DB、未實測清理。

## R1 唯一正式模式

**決策**：移除正式程式對CLASSROOM_MODE的產品分支與環境變數選擇，只保留課程／課堂；既有環境變數即使為0或未設也不恢復舊產品。預設正式DB路徑維持目前classroom-007.sqlite3，不重新命名既有檔案。測試fixtures的test_password可保留，但只有TESTING明確啟用，且也走課堂。

**理由**：單純把預設改True仍保留第二套成功路徑；完全刪除測試替代授權則迫使回歸使用真Google，沒有必要。**替代**：保留隱藏舊模式開關、另建第二factory都不採用。

## R2 清理是獨立維護命令，不是啟動副作用

**決策**：規劃maintenance/legacy_activities.py的獨立入口，不經create_app或recover_pending。明確--database，預設唯讀盤點；--apply才允許執行，必須--backup。先停舊服務；資料庫不存在時不建立，結構未知時拒絕。正式啟動不自動刪資料，先檢查無舊獨立活動；有殘留則提示維護，不先執行結算恢復。

**理由**：現factory會初始化schema與恢復pending，不能拿它來檢查尚未確認的舊庫。也不掃描刪所有sqlite或直接換新空白庫。**替代**：HTTP刪除端點、自動purge、重建教師／授權庫皆不採。

## R3 識別以關聯，不依名稱或年代

**決策**：以activities中無classroom_activities關聯的集合為候選，再檢查classrooms.current_activity_id、所有FK與已知文字關聯、未知schema、trigger與回填鏈；不存在activities.classroom_id欄位。單獨002庫與目前庫只接受實際已出貨且經測試的結構，不自動將舊獨立庫轉正式庫或繼承其中全域token。

**理由**：活動識別、名稱、階段和檔名都不能區分已結束正式歷史。未知資料或依賴不能猜測可刪。**替代**：按時間、code格式、清空activities、清空整個DB皆不採。

## R4 一致備份與原子刪除

**決策**：使用sqlite3.Connection.backup建立獨立、不可覆蓋的備份；比對備份與取得BEGIN IMMEDIATE後目標的邏輯內容／schema摘要，一旦不同即停止而不是使用過期範圍。備份讀取連線須在刪除前關閉。寫入連線交易前啟用且確認foreign_keys=ON；以SQL COMMIT／ROLLBACK操作，失敗不依賴autocommit=True下無效的Connection.rollback()。不用executescript或關閉外鍵。

**理由**：原檔copy可能漏掉WAL；備份後至鎖定前可能有人寫入，需檢測變動。SQLite一次只有一個writer，BEGIN IMMEDIATE可讓忙碌明確失敗；外鍵設定在交易內切換無效。[Python 3.13 backup及交易控制](https://docs.python.org/3.13/library/sqlite3.html#sqlite3.Connection.backup)、[SQLite transaction](https://www.sqlite.org/lang_transaction.html)、[SQLite foreign keys](https://www.sqlite.org/foreignkeys.html#fk_enable)。

**替代**：直接copy、先關FK、大範圍重新建schema、不核對備份時間點皆不採。這是官方語意及設計選擇，Windows檔案權限、WAL／busy與中斷回滾仍待實測。

## R5 不可變保護只在受控交易內暫移指定DELETE trigger

**決策**：只允許activity_displays_no_delete、quiz_settlements_immutable_delete兩個已核對定義的DELETE trigger，交易中暫移、刪目標、依原SQL還原，檢查定義一致後才commit。UPDATE trigger保持，外鍵保持ON。定義異常、未知影響trigger、還原失敗即rollback。

**理由**：已發布結果與顯示快照預設禁止刪除，但使用者已授權刪舊活動；同一交易保留正式不可變約束比全域放寬安全。DDL屬SQLite寫入交易，沿用db.py逐句execute的既有設計。[SQLite transactions](https://www.sqlite.org/lang_transaction.html)。**替代**：永久移除trigger或對所有活動放行不採。

## R6 回填與共享資料

**決策**：依使用者2026-11-29澄清，舊獨立開發作業無須恢復。停止相關服務後，可刪完整落在候選舊活動範圍的回填鏈及其operation專屬lease，無論是否完成、unknown或blocks_source；同來源的正式lease不得連帶刪。混用正式根／正式鎖或不明歸屬仍整批阻擋，不回讀或寫Sheets。來源、講義／版本、命名、移除標記、教師grant與Google資料保留。attempts無可證明的活動歸屬，保留。

**理由**：notes_export_previews.activity_id無FK，單靠外鍵檢查會漏；auth_browsers連到teacher grant，誤刪會靜默解除登入。**替代**：依同來源連帶全刪、僅看FK、刪全部grants、無條件釋放過期來源lease均不採。

## R7 舊schema兼容殼與測試

**決策**：本輪不為「乾淨」重建共用activities.code、grants.membership_id或相關FK所需空表；它們可作讀取既有庫的兼容結構，舊資料會清空，正式程式不可再發行舊student grant／獨立活動。是否另做物理schema瘦身不納入本輪。建立測試移轉對照，保留核心斷言、搬到課堂fixtures；舊成功路由測試改退場拒絕。

**理由**：移除模式的可觀察目標是零舊產品入口／成功操作，非任意drop所有舊欄。重建教師授權表風險大且不增加使用者價值。**替代**：以測試總數不下降當標準、直接刪舊測試或保留獨立測試factory皆不採。

研究後沒有待釐清技術選型。尚未實測／人工／新OpenSpec確認是驗證狀態，不改寫為研究已通過。
