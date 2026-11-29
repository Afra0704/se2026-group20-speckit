# 016 操作與驗收

工作樹D:/os_final/tmp/016-anonymous-discussion。沿用專案既有啟動設定，正式DB操作先停止舊服務並備份；本輪自動測試僅暫存fixture DB，不操作日常資料／Google憑證。

自動：於本工作樹設定PYTHONPATH=src，用D:/os_final/.venv/Scripts/python.exe -m pytest tests/integration/test_discussion.py -q；Node用node --test tests/discussion-wall.test.cjs；最後全套pytest與Node回歸。

人工（教師＋兩組獨立瀏覽器，記日期／操作者／版本／預期實際／延遲）：

1. 單題＋題組兩組作答，一組重送，結束結算。
2. 教師結果按挑選匿名講評，選同題兩份答案，預覽；尚未發布學生不變，發布兩組5秒內顯示相同匿名題目與卡片。
3. 講評中無具名學生結果，直接請求也無來源；教師CSV與回填仍可用。
4. 換題、換答案、關閉各三次並記延遲。兩教師分頁舊版操作拒絕；關閉恢復原結果。
5. 重整／背景回前景／新加入取最新牆；斷網或掛起請求5秒內撤下，重連不重現舊牆。
6. 新活動、關課、碼重用及重新加入無殘留。錯堂、匿名、學生管理請求與錯CSRF拒絕。
7. 窄螢幕、中文換行長答案與HTML文字正常，不執行內容；題組不漏小題。答案自含組名由老師預覽時檢查。

2026-11-29本聊天室使用者已逐例回報M01–M07通過，M03三輪同步約1秒；範圍及來源限制見[manual-acceptance.md](manual-acceptance.md)。課堂碼重用另以隔離自動測試補驗，不混稱真人操作。交付已建立[PR #32](https://github.com/Afra0704/se2026-group20-speckit/pull/32)，產品commit為474ec11；最終審查與合併狀態見[交付檢核](../../docs/016-anonymous-discussion-delivery.md)。
