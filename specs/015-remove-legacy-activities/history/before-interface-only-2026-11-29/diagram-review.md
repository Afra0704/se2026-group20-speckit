# 015 三圖、規格與plan狀態

2026-11-29，Asia/Taipei，基底acad9ca。specify先建立三類puml及同目錄PNG：

- [Component](../../diagrams/015-remove-legacy-activities-component.png)：唯一正式產品、已退場入口與獨立維護責任，清理不寫Sheets。
- [Class](../../diagrams/015-remove-legacy-activities-class.png)：正式課堂關聯與候選舊活動／專屬依賴／共享保留資料，清理範圍是概念紀錄。
- [Sequence](../../diagrams/015-remove-legacy-activities-sequence.png)：舊入口拒絕、盤點阻擋或備份後原子清理／回滾、正式歷史繼續使用。

實際命令：

```powershell
& 'C:/Program Files/Java/jdk-24/bin/java.exe' '-Djava.awt.headless=true' -jar D:/os_final/tmp/tools/plantuml-1.2026.10.jar -charset UTF-8 -failfast2 -tpng diagrams/015-remove-legacy-activities-component.puml diagrams/015-remove-legacy-activities-class.puml diagrams/015-remove-legacy-activities-sequence.puml
```

退出0；三份PNG簽章、chunk CRC、IEND與影像資料解壓核對通過，Codex已逐圖目視無截字遮擋。這是CLI與目視產物檢查，不是功能測試。

使用者先要求繼續規劃，後透過本聊天室明確回覆「同學已核對，可以進入plan」。記為同學圖意核對完成，姓名與獨立紀錄未提供，不補造GitHub approve或OpenSpec新確認。品質checklist16／16屬spec品質，不代表實作／人工驗收。

## plan對照

Component的Classify與Cleanup分別落於規劃中的maintenance inventory與cleanup／CLI，正式服務沿用原模組。Class的課堂關聯依classroom_activities，沒有臆造activities.classroom_id；保留teacher grants及Google／notes共享資料。Sequence的備份／writer重驗／原子清理採research R4–R6，不走factory副作用，不改回填或分頁協定。

備份後來源變動停止、兩個指定DELETE trigger在同交易還原及測試移轉，均是已審圖中安全檢核／保留驗證的落實細節，沒有新增角色或互動方向，本輪不需為檔案配置重繪。若tasks／implement發現須改回填、權限或清理邊界，必須先同步圖與再核對。

尚無015產品實作可對碼；plan產物完成不標清理成功。無before／after specify／plan extensions.yml hooks可執行。未操作DB、未改產品、未commit／push。

## 2026-11-29 使用者澄清後圖意變更

三圖改為：停服務後，舊專屬未完成／未知回填與operation專屬鎖可直接丟棄；只有與正式資料交疊、歸屬或結構不明仍阻擋，不提供舊恢復入口。正式歷史與來源內容保留。前次同學核對是更新前版本的歷史證據；本次變更圖意待同學再次複核，不補造確認。CLI重產及靜態檢查見本次工具結果，不代表實作驗證。
