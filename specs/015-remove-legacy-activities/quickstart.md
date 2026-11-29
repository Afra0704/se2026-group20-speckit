# 015 實作後驗證指南（介面退場、資料保留）

程式與自動回歸已完成，完整瀏覽器與真人仍待驗；不得執行history中的清理指令。本輪無資料維護CLI。

## 前置與自動驗證
工作目錄D:/os_final/tmp/015-remove-legacy-activities，使用既有Python3.13 venv及Node。合成混合庫需包含正式與舊活動、舊pending／回填鎖及教師授權，不啟動舊產品建資料。真人測試沿獨立QA庫／cookie、原Web client及加密key，不清空日常資料或承接別庫token。

```cmd
cd /d D:\os_final\tmp\015-remove-legacy-activities
set "PYTHONPATH=D:\os_final\tmp\015-remove-legacy-activities\src"
D:\os_final\.venv\Scripts\python.exe -m pytest tests -q
node --test tests/*.test.cjs
```

不沿用歷史通過數。驗舊設定三種值只進正式流程；舊專屬路由不能成功；正式共用成功；資料逐內容不變；舊pending超過16筆不影響正式恢復；舊ID及回填深連結隔離；同來源鎖保留且阻止誤寫；notes導覽／OAuth返回無死連結。

## 人工驗收（待實作後逐案）
| 案例 | 操作與預期 |
| --- | --- |
| A01 唯一介面 | 首頁／Google教師／學生入口，無舊帳密與模式選擇；舊URL不能操作 |
| A02 原資料 | 原教師仍看課程／講義／正式歷史，授權不必重建；合成舊資料也保留 |
| A03 一師兩組 | 單題與題組、全文預覽、開始才填、原順位／結果、F5草稿及跨堂資格正常 |
| A04 活動回填 | 從指定已結束活動結果回填，不找ID；正確活動／講義／台北分鐘時間，無勝組略過、覆寫確認與回讀保持；真寫只用明確副本 |
| A05 歷史及續接 | 原歷史CSV、預覽／報告／恢復深連結及授權取消／返回原活動正常；沒有獨立回填清單 |
| A06 異常及資料保留 | 舊ID／舊資格／跨教師拒絕且資料不變；合成舊鎖擋相關寫入但不刪鎖、不阻止整站；正式pending仍恢復 |

每案記日期、操作者、SHA、情境、預期、實際及重驗；真Google、替代端及靜態圖分列。未執行保持待驗。

## 交付
更新後三圖核對→analyze→implement→自動及真人→對碼／converge→PR。保留歷史證據但不執行舊成功模式。無清理／備份／trigger還原驗收。

## 啟動隔離人工驗收（CMD）

先在同一CMD載入原有SECRET_KEY、Web client、加密key及Picker等本機設定，不把值貼進文件。`--source-db`改成你原本隔離QA庫的完整路徑，來源限D:/os_final/tmp內、必須存在；不要選日常instance庫。先停止使用者自己開的舊5000服務，再執行：

```cmd
cd /d D:\os_final\tmp\015-remove-legacy-activities
D:\os_final\.venv\Scripts\python.exe tmp\qa-015\launch.py --source-db "D:\os_final\tmp\你的隔離QA目錄\原QA.sqlite3"
```

啟動器顯示新的獨立QA副本位置及http://127.0.0.1:5000/；Google帳號須重新登入這個獨立cookie，同一Web client與加密key不變。該ignored helper只存在目前開發環境，非產品功能或交付維護命令；換機需依本說明建立隔離副本／原正常Flask啟動。無須模式開關，原DB不被覆寫。

## 2026-11-29交付狀態更新

程式、自動回歸、指定人工驗收及最終analyze／converge完成；上方待驗文字為階段歷史。依manual-acceptance.md與delivery-review.md分開採認真Google及替代端證據。使用者本次已授權上傳PR、通過檢核後直接合併並關閉Issue #21；不代表其他未回報人員已程式approve。
