# 016 規格、實作與驗證

日期：2026-11-29（Asia/Taipei）。執行者：Codex。

**交付更新**：使用者已授權整理、commit／push／PR及審查後直接合併；最終狀態、最新master與審查差異見[交付檢核](../../docs/016-anonymous-discussion-delivery.md)。本輪完整重跑為Python662＋98子測試（1 Windows POSIX略過）、Node121通過；T017教師舊回覆防護已補強。下方未提交／待PR文字保留為原階段紀錄，不代表最新交付狀態。

PR已建立：[#32](https://github.com/Afra0704/se2026-group20-speckit/pull/32)，產品及首輪交付提交`474ec1168e03f08e4ab9f70d9ca97bb087358e03`。之後補連結的提交僅改文件，產品及交付manifest相同；最終合併狀態以PR及交付檢核為準。

## 最新狀態：本機實作及本輪人工驗收完成，待程式PR互審／合併

2026-11-29本聊天室使用者已逐例回報M01–M07通過，M03按指示三輪換題／換答案／關閉／再發布均通過，同步估計約1秒。詳細預期、實際、操作者與證據限制見[真人驗收紀錄](manual-acceptance.md)。操作者記為本聊天室使用者，未提供姓名與瀏覽器版本；不冒認Codex執行真人操作。版本為基底b425981＋本分支未提交工作樹，原始碼摘要見[evidence/source-manifest.json](evidence/source-manifest.json)。

課堂碼重用並未要求真人重現，已新增受控隔離測試，證明舊堂公開牆與資格不隨相同碼轉入新堂；新增後功能測試檔12 passed（4.79秒）。本次只加測試／文件，未改產品程式，無需重跑既已通過的全套。先前全套數字仍是661 Python＋98子測試、Node120，不宣稱本次全套已跑662。

收斂複核：原F1真人證據缺口已由逐例回報補足，T015／T016已完成；15 FR、5 SC、13驗收情境與原計畫／任務現無已知未完成建置或本輪驗收項。具名程式PR互審及合併尚未執行，不將規則／三圖確認視為程式審查。驗收服務保留運行，原DB與Google憑證未覆寫。

以下保留本輪實作完成、真人測試開始前的紀錄；待驗項目以本段及manual-acceptance.md最新結果為準。

## 前階段：本機實作完成，真人驗收待執行

使用者其後回報「同學已確認 雙組已確認」，本輪已完成clarify、plan、tasks、analyze與產品實作。確認來源是本聊天室；姓名、獨立跨組紀錄未提供。下面「未改程式／尚待確認」為先前specify階段歷史，以本段為準。

工作樹仍是`codex/016-anonymous-discussion`、基底`b425981`，原主工作目錄未提交修改保留；本輪未commit／push／建立PR或遠端Issue，未合併master。未操作日常DB、真Google憑證或來源Sheets。驗證服務只綁127.0.0.1，合成Google provider與暫存fixture DB，非真人登入／課堂證據。

## 實作與自動驗證

- 教師結果新增挑選、同題完整有效答案勾選、匿名預覽、發布及關閉；預覽和發布順序以版本祕密雜湊保持一致，不沿用排名。舊版操作409，錯誤不改牆；回應未知先查狀態，不自動重送。
- 學生state同快照附匿名牆，公開只含題目與卡片；講評中清具名結果並拒絕舊回覆，關閉恢復原投影。5秒狀態租期、既有generation及AbortController處理掛起請求、背景／切堂／資格失效。
- 每堂加法schema與trigger於建立／開始活動、關課同交易撤牆；重啟保留講評及既有資料。學生最終結果讀取加閘門；教師CSV及結算保持，測試比較匯出位元組不變。
- Python全套：`PYTHONPATH=src; D:/os_final/.venv/Scripts/python.exe -m pytest tests -q --tb=short`，**661 passed、1 skipped、98 subtests passed**，123.51秒。略過是Windows不適用的POSIX真時區矩陣，不冒稱本輪Linux驗證。
- Node全套：`node --test tests/*.test.cjs`，**120 passed、0 failed**，344.66ms。
- 新功能Python11項：完整題組／最終有效答案、匿名白名單、空選擇／無人作答／pending、缺全文、錯堂／CSRF／越權、版本衝突、兩教師併發、生命週期、重啟與CSV不變。
- 新功能Node5項：安全文字、租期、舊版本、草稿不發布、匿名預覽、錯堂候選、過期操作不自動重送，以及真student-room整合下清具名結果／拒絕舊回覆／關閉恢復／請求掛起清除。
- 第一輪Python有1個舊頁面腳本清單斷言失敗，已將discussion-wall.js納入預期順序，完整重跑通過。第一輪Node有5個既有學生相容測試失敗，原因是teacher控制變數以false而非null表示不存在，已修正初始化並全套通過。暫存測試程式初期參數／瀏覽器導頁等待／沙箱隔離問題已修正；不混稱產品失敗或真人驗收。
- `git diff --check`通過。三張PlantUML已補對碼註記、CLI重新渲染退出碼0並由Codex逐張檢視；仍為原已確認概念關係，技術註記不冒認新增組員互審。

## 真實Chrome自動操作（合成資料）

Chrome158.0.8127.37、真Flask HTTP，教師與兩個獨立學生browser contexts。使用現有真模板／腳本及正式送答與結算服務，僅Google provider和課堂來源為合成fixture。

- 教師實際按結果→挑選→勾選兩份→發布，學生在草稿階段不變；匿名預覽與兩組卡片內容／順序相同，完整題組保留。
- 最後一次測量：兩組發布同步434ms／762ms，關閉兩組撤下並恢復具名正常結果978ms。
- 學生無來源組名、順位、勝組標記；講評標頭也不顯示自身組名。腳本樣式答案以文字顯示，不產生script節點。
- 390px手機無水平溢出；斷網撤下，重連取得目前牆；教師關閉後兩組恢復正常結果。
- [browser.json](evidence/browser.json)、[教師畫面](evidence/teacher.png)、[學生畫面](evidence/student.png)、[手機畫面](evidence/student-mobile.png)。兩輪均通過，最後證據如上；實測並非SC-002要求的真人各操作三次紀錄。

## 圖對碼與需求追溯

| 規格 | 程式／驗證對應 |
| --- | --- |
| FR-001–004 | discussion/routes.py與service.teacher_room/candidates/publish；教師discussion-teacher.js草稿／預覽 |
| FR-005–007 | service匿名public白名單、版本雜湊排序、results_gateway.read_results及classroom_routes.read_settled_activities閘門 |
| FR-008–012 | discussion/schema.sql撤牆trigger、service.save/check_version、classroom_routes.state、student-room.js與discussion-wall.js租期／版本 |
| FR-013–015 | 全域CSRF、service來源檢查、錯誤與文字渲染；測試CSV／結果不變 |
| 三圖Control／Wall／Projection | service/routes、discussion_states、state匿名欄位及discussion-wall.js |
| 三圖生命週期／授權 | schema triggers與既有classroom_access／classroom_membership |

## Analyze 與 Converge

實作前只讀分析：15 FR、5 SC、15 tasks皆有對應，功能需求覆蓋100%，無CRITICAL/HIGH規格衝突、無未對應任務。採用前輪澄清後無關鍵問題；所有before/after hooks檢查均無extensions.yml。

實作後只讀重核：15 FR、5 SC、3故事與13個驗收情境、各項技術決策及6項憲章原則；無已知未建置功能或越界功能。仍有1項HIGH partial：SC-001／002／004／憲章V的真人教師加兩組完整驗收缺證據，T015尚未完成；converge追加T016追蹤。不得以本輪Chrome自動操作或先前規則／三圖確認代替真人操作與程式PR互審。

## 尚待人工與交付

- 按[quickstart](quickstart.md)執行教師加兩組真人案例，特別是每種操作三次延遲、跨分頁、重整、新加入及切堂／關課。
- PR程式互審及合併尚未執行；本機工作樹未自動切換日常啟動器或部署。

以下保留早期specify檢核歷史。

## 基底與隔離

- 已 fetch `origin/master` 並以 `b425981` 建立 `codex/016-anonymous-discussion`，工作目錄 `D:/os_final/tmp/016-anonymous-discussion`。
- 原 `D:/os_final` 的未提交修改未搬動、清除或覆寫。本輪未改產品程式、DB、Google設定，未建立遠端Issue、commit、push或PR。
- 此工作樹不存在 `.specify/extensions.yml`，before／after specify hooks 不適用。採 `.specify/templates/spec-template.md` 章節與 sequential 下一可用016編號；已設定該工作樹 `.specify/feature.json`。

## 已執行

- 核對目前正式 `results_gateway.py`：教師另有全部送答歷程，而講評候選明定只用已結算最終有效答案；學生原有具名勝組結果，因此規格另加講評中結果暫停要求。
- 規格品質檢查15項通過，見 `checklists/requirements.md`；包含匿名範圍、關閉、亂序、競爭、題組、課堂生命週期與授權。
- Java24／PlantUML1.2026.10 CLI 產三張PNG，退出碼0：

```powershell
& 'C:/Program Files/Java/jdk-24/bin/java.exe' -jar D:/os_final/tmp/tools/plantuml-1.2026.10.jar -charset UTF-8 diagrams/016-anonymous-discussion-component.puml diagrams/016-anonymous-discussion-class.puml diagrams/016-anonymous-discussion-sequence.puml
```

- Codex逐張檢視PNG：中文字、組件／資料關係、發布與拒絕分支、學生匿名同步及關閉可讀，沒有裁切。此為AI視覺核對，不是組員圖意核對。
- `git diff --check` 通過；只有文件、圖及功能指標新增／更動。純規格階段未執行產品測試，不能宣稱實作已驗證。

## 尚待確認與後續門檻

- 使用者核對本輪預設：結束並結算後講評；同題一份／多份答案；講評中暫停學生具名結果，關閉恢復；新活動撤牆。
- 組員檢查三圖圖意。憲章II原文：「進入 `speckit.plan` 前，三類圖必須成功渲染並由組員檢查圖意。」
- 共同可見範圍新增規則須依憲章I記錄雙組同步確認；目前僅有本聊天室提出功能，不冒稱OpenSpec已確認。
- 前述確認後再進clarify／plan／tasks／analyze／implement／converge；自動測試、教師加兩組人工驗收與PR互審皆尚未執行。
