# Implementation Plan: 全站品牌與簡潔導覽

**Branch**: `codex/013-site-branding` | **Date**: 2026-11-28（Asia/Taipei） | **Spec**: [spec.md](spec.md)

**Input**: `specs/013-site-branding/spec.md`、Issue #15、原型與三圖。Git fetch已核對最新master `a8c7b8fb77c6410cfe6a10a4416855932f421f0f`，目前分支與其0／0差異；保留全部未提交013文件。根目錄及其他worktree不切分支、不覆寫其feature指標。

## Summary

沿用Flask／Jinja與原生JS，以純呈現的品牌規則、薄共用HTML底板與共用CSS，統一角色入口、教師工作區、學生課堂及notes頁。既有角色版面、唯一main與DOM／腳本責任保留，不另建前端框架、身分或匯入系統。Google登入按鈕遵循官方樣式；Google應用名稱由既有Cloud專案的品牌設定處理，與站內發布及實際外部呈現分開驗收。

普通回首頁不得清草稿／pending：新增只管理未送草稿的前端保存介面，和#17合法作用域驗證配合；絕不為復原草稿放寬pending、原資格或重試key。這是達成已確認FR-003／FR-009所需的呈現層補強，並非#18送答狀態機改造。

## Technical Context

**Language/Version**: Python >=3.13,<3.14；原生JavaScript、Jinja HTML、CSS，沿用原鎖檔。

**Primary Dependencies**: pyproject既有Flask>=3.1,<4、Jinja>=3.1,<4、Google官方Python用戶端、cryptography；本輪不新增框架或套件、不為品牌調整升版。

**Storage**: SQLite原資料與加密授權不變、無schema migration；新增草稿為同分頁記憶體／sessionStorage有界資料，不含資格。外部品牌紀錄為人工文件，不新增產品資料表。

**Testing**: 原pytest、Node內建test；正式頁面真瀏覽器尺寸／鍵盤核對；教師與至少兩組學生人工及原Google授權實測。規劃階段不執行app factory或DB初始化。

**Target Platform**: 既有本機Windows與部署Python環境；Chrome／Edge／Firefox等目標瀏覽器於驗收記版本。320、390、768、1366 CSS px。

**Project Type**: 既有伺服器渲染web application，保持原路由、Blueprint與API契約。

**Performance Goals**: 首頁無新網路授權／第三方請求；不新增輪詢；#17每秒心跳、4秒判定與5秒驗收目標不改。版面無整頁水平溢出，表格局部捲動；不引入遠端字型依賴。

**Constraints**: 不改DB、package、route、cookie、client、scope、回呼；不改原答案／順位／勝組／版本／時間。Google外部設定本輪只規劃，不實際操作；本輪不commit／push。

**Scale/Scope**: 13 FR／6 SC、4故事15情境；所有正式HTML與動態UI、條件式保留模板及notes片段，非HTML資料回應不插品牌。#18五類送答狀態與訊息位置由該Issue負責。

## Constitution Check

| 原則 | 設計前檢核 | 設計後檢核 |
| --- | --- | --- |
| I 協調與追溯 | 使用者已確認品牌、簡潔方向及Google名稱；本日回報同學確認原版面／三圖 | 只補原規則的呈現與保留；OpenSpec新確認未回報，不補造。#18修改責任列交接，不代認已協商 |
| II Diagram First | 原三圖CLI成功；2026-11-28使用者回報同學確認，姓名／獨立紀錄未提供 | 依圖分模組；草稿保存為新增設計細節；Google按鈕依使用者本輪更正屬沿用既有官方規範，不是新提案，更新圖並重渲染，列再次核對，不冒稱新圖已審 |
| III 動態匯入／回填 | 沿用既有辨識與原堂固定版本 | 不改來源座標、寫入邏輯與格式；回填原確認及恢復測試保留 |
| IV 資料及權限 | 既有教師／學生／Google界線保留 | 純呈現context不呼叫身分服務；不信任前端nav／草稿作授權；憑證不進草稿／網址／文件 |
| V 自動與人工 | 原型及舊功能成績不當本輪新測試 | 正式頁、兩組、異常、真Google各列待驗；不直接使用日常DB測試 |
| VI 一致與交付 | 以013指定目錄及原master為基底 | 頁面／DOM／CSS／草稿／Google契約具體化；tasks、analyze、implement、converge與互審後續執行 |

結論：設計工作可進行，未發現需特許的憲章違反。審圖後草稿保存的設計細節及Cloud實況仍是明列的後續核對／執行門檻，不視為已驗收。

## Project Structure

### Documentation (this feature)

```text
specs/013-site-branding/
  spec.md, navigation.md, google-branding.md, diagram-review.md
  mockups/, checklists/requirements.md
  plan.md, research.md, data-model.md, quickstart.md
  contracts/ui-presentation.md
  contracts/student-navigation.md
  contracts/google-branding.md
  validation.md
```

`tasks.md`由下一階段產生，本輪不建立。

### Source Code (repository root，以下為未實作的檔案責任)

```text
src/guided_notes/
  branding.py                         # 新增：不可變名稱／字詞／標題純呈現資料
  __init__.py                         # 既有factory註冊無副作用Jinja品牌context
  templates/site/base.html            # 新增：head/title/style/body/script blocks
  templates/site/_navigation.html     # 新增：明確角色模式的導覽片段
  templates/identity/*.html            # 原登入／身分／重連，CSRF與用途保持
  templates/workspace/*.html           # 原工作區布局／唯一main與data掛點
  templates/activities/*.html          # 正式學生頁及保留條件模式／片段
  static/site.css                     # 新增：tokens／controls／focus／status
  static/classroom.css, workspace.css  # 僅保留各自布局，不重複全域主題
  static/student-classroom.css         # 學生布局與題目／終態
  static/question-text.css             # 全文換行規則保留
  static/student-view-drafts.js        # 新增：未送草稿的保存、驗證與清理介面
  static/student-room.js              # 小範圍草稿生命週期／導覽與class hooks
  static/classroom.js                  # 動態卡片樣式／必要返回文案；不改結果投影
  notes/templates/notes/*.html         # 原notes底板／預覽／報告／恢復／錯誤
  notes/static/notes.js                # 只調呈現hook，表單契約不變
```

測試預計新增品牌HTML覆蓋、DOM契約、樣式／正式頁瀏覽器與學生導覽草稿案例；沿用既有identity、workspace、#17、#19／#20、匯入與回填回歸。具體檔名及分段由tasks列出，不在本輪寫測試實作。

**Structure Decision**: 不把三套布局合併為一個巨大模板。site/base只提供文件骨架，各族底板保留main、role與腳本；品牌context全部模式可用，避免Google模式才注入導致測試或舊保留頁缺值。理由及替代方案見research R1–R4。

## 三圖落實與資料流

- Component：Brand→所有頁面映射branding.py、site/base、site.css；原Entry／Teacher／Student／Notes繼續呼叫原服務。學生草稿保存只接Student，不接提交或Google服務。管理者→Cloud品牌獨立於產品授權。
- Class：BrandPolicy、PageContext、UiMessage為呈現投影，不建立新教師或DB實體。DraftCheckpoint含原堂／組／活動／版本／operation_scope與未送字串，不含token；ExternalBrandRecord為人工變更與實際觀察證據。
- Sequence：入口不自動授權，Google登入仍原POST＋CSRF；原結果進notes保留return_to及selected activity；普通home導覽先保存當前草稿，返回先原服務驗權再恢復可確認的本頁草稿，其他狀態保持封存／終態而非自動送答。外部名稱分草稿／驗證／發布／實際觀察。

## Phase 0 — Research decisions

1. 維持既有技術與版本；Brand／base／CSS集中呈現，保留原路由／factory與資料服務。
2. CSS抽取共同reset與token後才接角色布局，不只加最後一層覆寫；Google按鈕是官方樣式例外。
3. 所有DOM id、唯一main、data屬性、script順序與表單欄位列相容契約。
4. 草稿與pending分離：未送文字不建立key，不修改QuizSubmission狀態；同頁原作用域可恢復才顯示，複製頁不得承接pending。
5. Cloud品牌按project去重，主Web client供登入／Sheets，Picker不同client仍未證明不同project；實況由管理者後續盤點。
6. 不把未審Cloud實況當技術方案未決；管理者操作、Google審核與真實呈現保留外部待驗，不假設立即生效。

研究無未解技術選型；研究中的實況待辦與必測瀏覽器證據不是已完成工作，詳research.md。

## Phase 1 — Design & Contracts

### A. 品牌與底板

完整名稱只在branding.py定義；提供固定用途標題與欄位字詞。title採「頁面用途 · 完整品牌」，需要時保留課程識別，動態文字必須escaped。Google品牌名稱供人核對同一目標，不從前端配置控制OAuth。

共同底板不新增第二個main、不改現有DOM掛點。保留GET無副作用、POST＋CSRF、no-store與原錯誤JSON；results.html等片段不另套完整文檔。條件模式不順帶刪除或重新設計。

### B. 樣式與導覽

順序為site.css → 角色布局CSS → question-text等功能CSS。從原CSS移除已抽出的全域顏色／button／main規則，再以角色class限定布局。保留[hidden]最高優先、disabled可讀、checkbox不拉滿、focus-visible清楚、min-width:0及overflow-wrap。table wrapper自行捲動，不全域overflow-x:hidden掩蓋問題。

首頁僅品牌／問句／兩入口。教師／學生入口回首頁；角色內返回原工作區／原堂／原活動，沿用可驗證的return_to/query值，不從任意URL讀取或擴張權限。刪除、覆寫、重新加入為有副作用確認，與普通返回分開。

### C. 學生普通導覽與草稿

這是目前程式缺口：pagehide／visibilitychange會經suspend清DOM，未送草稿未保存。新增前端草稿模組在input與畫面clear前擷取，依本頁operation_scope、原堂／組／活動／匯入版本／題目item識別保存。記憶體支援隱藏／BFCache；必要sessionStorage供合法同頁恢復。與原pending儲存鍵、token及resume索引分離。

返回／F5先取得原#17合法資格與原活動快照；同文件／已確認延續作用域可直接還原；同頁home→browser back即使新文件取得新operation_scope，也可在原堂、原組、原活動／版本全部由原服務驗證後，將未送文字複製到本頁新草稿作用域。只接受有本機home離開紀錄的back_forward導覽，不對全新／複製頁自動套用；navigation type僅控制UI復原意圖，不取代後端驗權；phase改變時僅依原規則禁用，不把草稿當已受理。原堂／原組／活動／版本無法驗證時不清封存草稿、不將其當新組答案、不自動送出；pending仍只接受#17原作用域延續證據，不因未送文字復原而轉移。實作須以正式瀏覽器驗證普通home→返回（含無BFCache）不造成靜默遺失；若無法保證，列失敗並補修／提出設計核對，不得僅加提示就宣稱SC通過。

儲存不可用時在離開前明確提示並允許留在原頁，不默默遺失；正常儲存／返回不得額外新增授權。重新加入成功、伺服器確認CLOSED／資格失效時，只清相應本頁草稿；封存不同scope不塗到新scope。待回覆操作原key與payload保持，由#18／#17管理。完整範圍與垃圾回收界線見student-navigation契約。

### D. 與Issue #18分工

#15擁有branding.py、site底板、共用CSS、角色導覽、動態卡片外觀及未送草稿保存適配；#18擁有QuizSubmission五類狀態、驗空、accepted／failed與每題訊息位置、按鈕語意。#15不修改QuizSubmission key／payload、重試／受理或排名；student-room.js共用修改以adapter生命週期與class hooks限定，#18接同一套.ui-field-error／.ui-feedback／.ui-connection-status。原message id先保留，不能先搬整個錯誤區破壞既有腳本。shared file責任與合併順序在tasks前核對，未回報不標已對齊。

### E. Google名稱操作設計

後續管理者分別確認主client與Picker的project；同project共用品牌只處理一次。名稱變更前紀錄現值及Audience／發布／驗證狀態；只改顯示名稱。原openid/email/profile、Sheets讀寫與Picker drive.file權限、client id、回呼、測試使用者及發布狀態全部保留。

saved、verified／published、observed分開留證據。等待Google處理則SC-006未通過，不能因站內完成關Issue；需要新增公開說明頁、隱私頁、網域或更動發布狀態時，先對齊新增範圍，不擅改極簡首頁。失敗按原紀錄復原名稱，不刪DB／token或換client。具體記錄格式見contracts/google-branding.md。

## 驗證與交付順序

P0 基線／頁面可達性與DOM盤點 → P1品牌context／薄底板／共同CSS → P2角色入口與教師頁 → P3學生／動態notes頁與安全導覽草稿 → P4正式頁視窗／鍵盤與原業務回歸 → P5真Google品牌及教師兩組人工 → tasks收斂／analyze／converge／互審。

每段完成可測試功能後commit；這是後續implement規劃，本輪不commit。原DB／授權不需初始化或遷移；失敗回復模板／樣式／本輪前端適配，既有資料與Google設定保持。Cloud名稱回復另受外部發布狀態約束，不能保證立即回復顯示。

## 需求與驗證對應

| 來源 | 設計／契約 | 後續驗證 |
| --- | --- | --- |
| FR-001／SC-001 | BrandPolicy、C-UI-01／02 | 全頁族正式HTML title／header及escaping，A01–A04、A12 |
| FR-002 | C-UI-05，首頁原型 | A01滑鼠／鍵盤及無OAuth網路呼叫 |
| FR-003 | C-NAV-01–04、DraftCheckpoint | A01／A05、A07–A08，BFCache及非BFCache回首頁返回 |
| FR-004 | C-UI-02／04 | 全頁族與動態內容，A03–A04、A09–A12 |
| FR-005 | 原#16規則、C-UI-05 | A05與原數字／第N組回歸 |
| FR-006 | PageContext、C-UI-05 | A03–A04／A10，原return_to及activity query保持 |
| FR-007 | UiMessage、C-UI-04／06 | A08／A10–A11，必要錯誤／確認與#18邊界 |
| FR-008／SC-002／SC-004 | C-UI-04 | A12四寬度及長文字、A13鍵盤／焦點／label |
| FR-009／SC-003 | 原授權／教學服務、C-NAV及C-UI-05 | #17／#19／#20回歸與A06–A11 |
| FR-010 | 無DB變更、原內部識別、BrandPolicy | Python資料／契約回歸、非HTML不插品牌 |
| FR-011／FR-012／SC-006 | C-GOOGLE-01–05 | G01–G03，三flow實測與外部待辦 |
| FR-013／SC-005 | 原稿審查及新草稿差異、quickstart證據格式 | 同學新增圖核對、教師與兩組人工及互審 |

SC-001至006皆有具體驗證群組，沒有以原型截圖或其他功能舊成績代替本輪正式測試。

## Complexity Tracking

無已知憲章例外。沒有新增框架、資料庫表、身分入口或Google權限。草稿保存是FR-003保留承諾的最小必要補強，與送答狀態機分離；若需要改#17授權協定或新增業務功能，須先回報差異，不於本輪默默擴大。


## 2026-11-28 使用者授權並行實作

前文「本輪只規劃／不實作／不commit」是plan當時的限制；使用者已確認上述分工並要求「先做可以做的」。現在先依parallel-work.md執行A段：品牌、共用樣式、首頁／教師／notes與學生加入頁的純呈現。已加入學生頁、草稿／pending與student-room／quiz-submission接線等#18後，Cloud實際操作及人工驗收保持待辦。每個可測增量依先前偏好commit，不自行push或合併。

## 交付映射補記（2026-11-28）

原基底a8c7b8f為規劃時快照；交付時fetch／API核對最新master 788772a，已是本分支祖先，無落後或需重複合併提交。草稿實際快照採不可變activity ID、display contract version與題目／item集合，API未新增來源欄位。014原key／payload仍由QuizSubmission管理。

使用者追加另一對話的教師逐次送答與單版本軟刪，屬原呈現計畫外已授權範圍；透過既有results_gateway與lecture_lifecycle接線，不新建身分或匯入系統。新軟刪表只用既有init_schema可重跑建立、歷史保留，見 parallel-integration.md；固定正式順位、勝組與result_version不重算。

同學已覆核新增圖的回報、最終需求覆蓋、測試與Google狀態見delivery-review.md，不把歷史「尚未實作」文字當當前進度。實際BFCache命中及Cloud復原未執行列為證據限制，不放寬安全設定來補測。
