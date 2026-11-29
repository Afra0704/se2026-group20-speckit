# 016 匿名答案講評牆交付檢核

日期：2026-11-29（Asia/Taipei）。交付與程式審查：Codex；人工操作：本聊天室使用者。最新狀態以本文件、PR及遠端master為準，016其他文件保留的「未提交／待驗收」為各階段歷史。

## 交付範圍與基底

教師在已結算活動選同題一份或多份完整有效答案，匿名預覽、發布、替換及關閉。學生僅見題目與匿名卡片；講評中同堂具名結果暫停，關閉恢復。版本檢查防止過期操作；5秒狀態租期、切堂／斷線清除與新活動／關課trigger撤牆保護同步。教師結果、CSV及回填沿原權限與不可變結算。

2026-11-29再次fetch並由GitHub API核對，master為`b4259817e954bad2717730278e54113940090155`，與016基底一致，無需合併衝突。本功能使用獨立`codex/016-anonymous-discussion`工作樹；未對主工作目錄執行checkout、reset、stash、clean、pull或覆寫。合併前另檢查PR head與master，若變動就停止合併並重新整合驗證。

## 審查與收斂

檢查spec／plan／contracts／tasks、15 FR、5 SC、13個驗收情境、16項原任務與6項憲章原則。雙組規則及原三圖由使用者回報確認，未提供具名或獨立紀錄。Codex審查涵蓋原堂授權、CSRF、學生白名單投影、讀寫交易、immutable候選、版本與回覆亂序、生命周期trigger及既有CSV／回填。

交付審查發現FR-009教師較晚發布回覆可能蓋回另一分頁已同步的新狀態，追加T017。新增回歸測試先得到5通過／1失敗，修正`discussion-teacher.js`的發布、錯誤恢復與候選讀取版本防護後，完整Node121項通過。這是人工驗收後唯一產品檔變更；未改API、schema、答案或使用流程。原[人工驗收版本摘要](../specs/016-anonymous-discussion/evidence/source-manifest.json)保留，另存[交付版本摘要](../specs/016-anonymous-discussion/evidence/delivery-source-manifest.json)。亂序修正有受控自動驗證，不冒稱使用者重做真人案例。

最終analyze：需求均有實作／任務對應，無未解的CRITICAL／HIGH產品問題；converge原F1由M01–M07真人回報補足，T017由修正及回歸補足，不追加空白收斂階段。before／after hooks皆因無extensions.yml而不適用。

一般憲章要求另一位成員審查程式PR；本次使用者明確要求「審查與檢核通過後直接合併」，因此依本輪授權由Codex執行程式審查與條件合併，不等待新增組員核准、不冒認同學已核准程式PR，也不修改憲章。PR會以COMMENT留下Codex審查結果，不偽造APPROVED。

## 驗證證據

| 檢核 | 實際結果 |
| --- | --- |
| Python全套 | `PYTHONPATH=src; D:/os_final/.venv/Scripts/python.exe -m pytest tests -q --tb=short`：662 passed、1 skipped、98 subtests passed，141.14秒 |
| Node全套 | `node --test tests/*.test.cjs`：121 passed、0 failed，360.36ms |
| PlantUML | Java24／PlantUML1.2026.10重新產三圖，CLI退出碼0 |
| 差異格式 | `git diff --check`通過 |
| 機敏內容 | 待提交文字檔掃描未發現真Google API key、OAuth bearer、GitHub token或私鑰；未含DB／session secret／Google設定檔 |
| 版本一致 | 人工驗收後只有上述教師亂序防護產品檔改動；交付manifest記錄最終來源SHA256 |
| 資料保留 | 其他工作樹修改及拍攝DB／session key／Google設定共21個保護檔案SHA256均相同；檢查清單保留在repo外tmp，不提交機敏檔或其內容 |

唯一略過為Windows不適用的POSIX三時區測試；本次未改時間模組，不宣稱本輪重跑Linux。現有GitHub workflow僅對時間相關路徑觸發；PR若無check-run，不混稱遠端CI已跑全套，以本表本機完整回歸為證據。

## 人工與Chrome證據

[人工紀錄](../specs/016-anonymous-discussion/manual-acceptance.md)：使用者逐例回報M01–M07通過，教師加兩組涵蓋選答預覽／匿名發布、三輪換題／換答案／關閉、雙教師頁、學生重整與原組新頁、斷線／重連／重新加入、建立新活動／關課／新堂、CSV、回填預覽及390px裝置模擬。M03估計約1秒，沒有逐次儀器量測、操作者姓名或瀏覽器版本；SC-001一分鐘操作時間未獨立量測。回填停在預覽，未確認新一輪真Sheets寫回。

另有真Chrome158合成資料自動操作，兩學生獨立contexts發布434／762ms、關閉978ms，手機無水平溢出、斷線／重連通過，截圖與browser.json見016 evidence。碼重用為pytest隔離補驗，非真人同碼案例。

## 交付清單

- [x] spec、clarify、plan、research、data-model、contracts、tasks及三類圖與程式對應。
- [x] M01–M07、Chrome自動及pytest／Node證據來源與限制分開記錄。
- [x] T017審查缺口修正並通過回歸；其他已完成任務不代勾人工未操作分支。
- [x] 最新master基底、schema加法升級、敏感內容及資料保留檢查完成。
- [x] 使用者本次授權commit／push／PR／審查後直接合併，並記錄未新增組員程式核准的差異。

PR：[匿名講評牆 #32](https://github.com/Afra0704/se2026-group20-speckit/pull/32)。產品與首輪交付提交：`474ec1168e03f08e4ab9f70d9ca97bb087358e03`；其後僅補PR／提交連結文件，不變更產品。最終PR狀態與合併commit由上述連結核對。

合併只在相同head、master未變且無失敗／待完成的遠端檢查時執行；不強推master、不使用保護繞過、不刪來源分支或其他工作樹。不將合併當作部署，原拍攝啟動器與資料庫保留原樣。
