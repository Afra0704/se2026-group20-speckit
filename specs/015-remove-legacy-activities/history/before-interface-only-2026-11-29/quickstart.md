# 015 實作後驗證指南

**目前只有spec／plan，下面維護模組與測試尚未實作，不要現在對真DB執行。** 本輪未清理資料、未建立QA庫、未改Google或產品程式。此檔供tasks／implement落實後驗證。

## 版本與前置

工作目錄 `D:/os_final/tmp/015-remove-legacy-activities`，分支codex/015-remove-legacy-activities，基底acad9ca。沿用Python3.13既有venv、Node、Java／PlantUML，不為清理升版套件。另建ignored `tmp/qa-015`，用測試builder產生混合新舊庫；真人正式流程使用由原隔離QA以SQLite一致性backup複製的另一專用庫／cookie，沿原Web client與加密key，不以新DB重用教師號碼承接舊token。

不得把清理目標設成根目錄日常庫或全域找sqlite；記錄明確絕對路徑。先停止該測試庫的所有服務，再測apply。與其他聊天室的worktree／庫分開。

## 自動檢查（implement後）

```cmd
cd /d D:\os_final\tmp\015-remove-legacy-activities
set "PYTHONPATH=D:\os_final\tmp\015-remove-legacy-activities\src"
"D:\os_final\.venv\Scripts\python.exe" -m pytest tests -q
node --test tests/*.test.cjs
```

不能設定固定通過數字；在測試移轉manifest比較每個必要斷言。原master637 Python／117 Node是歷史，不是015已執行結果。

必測：模式未設／0／1皆正式；舊路由404且不寫入；共用結果／送答／CSV仍成功；匿名／學生／跨教師拒絕；清理read-only、混合／純舊／無舊、未知schema、錯backup、來源變動、busy、中途失敗、兩個trigger恢復、teacher grants不變、舊專屬completed／未完成／unknown／阻塞鏈與專屬鎖可清，跨正式鏈／正式鎖或歸屬不明阻擋、重跑與初始化不復活。Windows檔案及WAL案例與其他平台限制分開記。

## 維護CLI驗證（候選介面）

先用fixture建立 `D:/os_final/tmp/qa-015/mixed.sqlite3`，其中活動及憑證全部為合成資料。以下命令在模組實作前不存在，不能當目前可執行功能：

```cmd
"D:\os_final\.venv\Scripts\python.exe" -m guided_notes.maintenance.legacy_activities --database D:\os_final\tmp\qa-015\mixed.sqlite3
```

預期只報候選／保留／阻擋數，資料不變，不建backup。確認沒有阻擋後：

```cmd
"D:\os_final\.venv\Scripts\python.exe" -m guided_notes.maintenance.legacy_activities --database D:\os_final\tmp\qa-015\mixed.sqlite3 --apply --backup D:\os_final\tmp\qa-015\before-cleanup.sqlite3
```

預期先建立新備份、重驗範圍並清理、核對正式保留內容及保護規則；backup已存在則拒絕覆寫。第二次apply改用另一個新backup路徑，預期NOOP、不復活舊活動、不改正式內容。故障／busy／unknown／錯誤schema預期非零退出，無半刪結果。驗證以私有摘要／安全資料比較，不將DB或原答案貼進repo。

還原演練只在合成副本：停所有連線、保留故障檔、先驗備份，再由受控步驟離線還原；不得覆蓋運行中的庫或刪整個資料夾。實際還原指令留implement依Windows已解析路徑定案。

## 真人正式流程（implement後逐案記錄）

| 案例 | 預期 |
| --- | --- |
| A01 首頁與原Google教師 | 無需模式設定；相同教師仍看原課程／講義，學生免Google |
| A02 兩入口匯入及另一版型 | 動態題數／全文／合併格位置正確，原授權歸屬不變 |
| A03 教師＋兩組單題／題組 | 建立即可閱讀、開始才能答，整組送答，原順位／勝組一致 |
| A04 草稿／未知與兩堂 | F5／返回草稿保留；未知原文唯讀確認、不自動新送；另一堂／重新加入與終態不受舊資格影響 |
| A05 正式歷史／CSV | 原活動／結果版本／最後有效答案一致，關課及講義移除後仍可由原教師存取 |
| A06 回填／回讀／恢復 | 原堂原版本、覆寫同意、回讀及未知恢復保持；真寫入只用副本且沿明確操作 |
| A07 舊入口／舊憑證 | 舊建立／加入／狀態／恢復失敗，不建資料；共用URL舊ID不能取得結果／CSV／回填 |
| A08 隔離清理與保留 | 有授權的舊獨立資料清除，正式教師／授權／講義／歷史保留；舊未完成／未知回填與專屬鎖可丟棄，重跑及失敗復原有記錄；雲端內容不變 |

每案記程式版本、日期、操作者、資料代稱、預期、實際及失敗重驗。組員、Codex受控操作、真Google與替代端分開；未執行保持待驗。回歸必須有另一題數／版型證據，若只自動測則明確記錄，不冒認真人兩份。

## 完成前

核對舊檔引用與路由manifest、測試移轉、三圖對碼／必要重繪、analyze／converge、機敏與版本、同學互審，再依使用者指示commit／PR。正式活動／講義版本仍需保留，不能因「最後版本」清整庫。
