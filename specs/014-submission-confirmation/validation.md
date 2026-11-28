# 014 驗證

2026-11-28，使用者接受未知先鎖定／確認後改答，並回報同學已核對。姓名／外部紀錄及OpenSpec新確認未提供。新PNG按已確認規則產出，沒有冒認逐張審圖完成。

Specify：三類puml已建立於diagrams/014-submission-confirmation-*。Java24／PlantUML1.2026.10、UTF-8、failfast2、tpng產同目錄PNG；類別初稿單行屬性語法失敗，改為多行後重新批次渲染成功（退出0）。

Plan：Component／Class／Sequence對應既有fields Map、pending及原API，無資料或憑證變更。任務8項，FR001–006、SC001–004及7個故事情境有任務對應，所有任務均有來源；analyze未發現新增規格衝突。原#18未知可編輯與新規則差異為明確版本取代，非並存要求。本次不為有限UI規則建立新API／schema。

尚未執行實作、自動／瀏覽器／真人測試。後續分別補實際結果，不預填通過。

## 實作及自動驗證完成

以下更新前述實作前狀態，沒有把使用者的規則確認當作真人功能驗收。

- 新增tests/submission-confirmation.test.cjs共9項，先4通過／5失敗；改實作後完整Node104 passed、0 failed／skipped（362.54毫秒）。舊A1測試改為真fields掛點驗原文唯讀／持久恢復，保留同key/body與阻止重複操作斷言。
- 完整Python621 passed、1 skipped、98 subtests passed（122.98秒）。Windows POSIX跨時區skip保持；只用測試暫存庫，不碰真Google與日常DB。
- Chrome158.0.8127.37、正式Flask模板與真SQLite受理、合成Google／recorded Sheets：題組所有欄位唯讀及原文、另一題不鎖、真201後回覆丟失、F5同scope顯示原文且不自動送、確認同操作受理筆數維持1、成功解鎖、改B用新key提交且筆數變2，共7組受控檢查通過。390px圖及browser-check.json見evidence/。未當成真人驗收或所有瀏覽器矩陣。
- 測試工具第一次將fixture路由放在首請求後遭Flask拒絕，移到請求前註冊；第一次瀏覽器過早操作表單，補document.readyState=complete後重跑成功。沒有放寬產品安全或改業務程式繞過測試。
- 三圖對應：pending.body.items依合法id回填fields；readonly在busy／awaiting時開啟；confirming控制確認進度；原send／isLatest／isVisible與#17資格原封不動。沒有新後端查詢API，確認可核對或補送同一操作，提示已明說。
- #18舊規格／計畫／契約／模型加新版優先說明，保留舊驗收歷史。無新套件、schema、scope或憑證改動。

## 交付檢核

Analyze：6FR＋4SC、3故事7情境均有T001–T008對應，未映射任務0，無未解技術歧義或新規格衝突。Converge：功能程式與已確認規則相符，剩T008真人及新PNG實際複核紀錄待回報，已有任務追蹤，不宣稱全部完成或關閉新迭代。原#18已完成／關閉不受影響；#15獨立草稿與Google品牌仍待完成。

後續使用者驗收：送A後模擬回覆遺失，確認框內A唯讀；F5仍顯示A並唯讀；確認成功後解鎖，改B再提交，教師核對當前答案B與原順位。另題組／A1／另一題不被鎖的人工狀態若未操作，不預填通過。

## 人工驗收補齊

2026-11-28，使用者在整合版本875d0c9完成本輪6／6案例，每步逐項回報通過，詳見[人工驗收](manual-acceptance.md)。涵蓋單題、F5、確認後改答、題組／其他題隔離、429／503／A1及取消／確認重新加入。真受理後回覆遺失與未呼叫後端的合成錯誤分開記錄，教師原文／順位由使用者核對。

T008人工工作已完成，8項任務均已依證據更新；本次僅文件修改，不重跑或重複計入既有621 Python／98子測試、104 Node及7受控瀏覽器結果。前述真人未執行為歷史狀態，由本段更新。使用者的同學規則確認保持原來源，不冒認新PNG獨立審查紀錄；#15普通草稿與Google品牌、後續正式PR互審均不代勾。
