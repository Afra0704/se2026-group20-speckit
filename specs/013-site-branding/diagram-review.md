# 013 圖表與低保真審查紀錄

日期2026-11-28。來源Issue15與本對話；基底master a8c7b8f。三類圖均為規格階段提案，非已實作元件或新DB表。

- [Component](../../diagrams/013-site-branding-component.puml)：各頁共用呈現、既有授權／教學服務及獨立Google品牌管理界線。
- [Class](../../diagrams/013-site-branding-class.puml)：品牌、頁面原情境、原訊息及外部變更紀錄，明示不遷移教學資料。
- [Sequence](../../diagrams/013-site-branding-sequence.puml)：角色入口、正常返回、原回填與Google品牌待驗證／生效分支。

## 低保真入口

[mockups/index.html](mockups/index.html)為純靜態原型目錄，可開各頁；沒有OAuth或產品端點、資料保存、送答、刪除或回填功能。首頁與角色頁文字／外觀只是可審提案，非產品已完成。

## 待組員核對

- [x] 入口問句「你是？」、老師／學生兩入口與角色頁回首頁。（依2026-11-28使用者回報原稿確認）
- [x] 教師工作區、講義、課堂、學生題組及回填／錯誤樣式方向。（依2026-11-28使用者回報原稿確認）
- [x] 長品牌／長文字與窄版導覽，必要安全文案不刪除。（依2026-11-28使用者回報原稿確認）
- [x] 三圖原授權／資料／版本責任不變，Google品牌變更獨立驗收。（依2026-11-28使用者回報原稿確認）

審查者姓名、日期與結果尚未提供；OpenSpec本輪新確認尚未回報。使用者只已確認產品名稱、簡潔方向及Google名稱納入，不能據此代填審圖通過。CLI結果於實際執行後補記。


## 實際渲染與靜態版面核對

2026-11-28，Java24／PlantUML1.2026.10實際指令：

```powershell
& 'C:/Program Files/Java/jdk-24/bin/java.exe' '-Djava.awt.headless=true' -jar D:/os_final/tmp/tools/plantuml-1.2026.10.jar -charset UTF-8 -failfast2 -tpng diagrams/013-site-branding-component.puml diagrams/013-site-branding-class.puml diagrams/013-site-branding-sequence.puml
```

首次元件標籤換行及時序箭頭語法失敗，修正後三檔退出碼0，PNG簽章、所有chunk CRC、IEND與影像壓縮資料解壓均通過。未修改產品程式。

獨立headless Chrome158.0.8127.37開本機靜態原型：首頁／登入390×844、工作區1366×900、回填390×844無整頁水平溢出，尺寸與截圖見mockups/layout-check.json。Codex已目視首頁、工作區及Component PNG，不當作組員審查。320／768、鍵盤及正式產品流程完整驗證留plan/tasks。

- [首頁窄版](mockups/home-mobile.png)
- [登入窄版](mockups/teacher-mobile.png)
- [工作區桌面](mockups/workspace-desktop.png)
- [回填窄版](mockups/export-mobile.png)


## 2026-11-28 原稿確認與plan設計差異

使用者先回覆「同學已確認」，本輪明確要求依此進plan；記錄原版面與三圖已由同學確認。審查者姓名、實際審查時刻與獨立紀錄未提供，不補填；前文「尚未確認」是當時狀態。OpenSpec本輪新確認未回報，保持原狀。

使用者本輪另更正Google登入按鈕本來就須遵循官方外觀：列為沿用既有要求，不當新提案或額外審圖理由；低保真深綠不作Google按鈕正式規格。

plan靜態盤點發現未送草稿只存在input，pagehide／visibility清DOM會丟字；為達成FR-003新增只管理未送文字的前端草稿adapter與快照核對。三圖加入此概念及普通home→返回流程，不改後端授權或pending協定。此新增圖意須同學再核對；不把原稿確認擴張為新細節已審。

- [ ] 新草稿保留／返回的圖意與同頁新scope只fork未送文字、絕不搬pending的邊界再次核對。
- [ ] #18共享student-room與訊息class責任、合併順序尚待實際交接。


### Plan新增三圖重渲染

2026-11-28，在原檔追加未送草稿前端adapter、DraftCheckpoint概念及home→返回前先核對原授權／快照的分支。同頁返回取得新scope時僅fork未送文字，不搬pending；原授權仍由後端驗證。沿用本頁既有Java24／PlantUML1.2026.10 CLI，三檔重渲染退出碼0；PNG簽章、chunk CRC、IEND及壓縮資料解壓核對通過。此為plan設計一致性檢查，尚無產品實作可比對。新增草稿部分的同學複核仍待回報。


## A段程式對照（2026-11-28）

Brand→各頁對應branding.py、site/base與site.css；教師workspace保留原唯一main／data／JS順序，notes底板與表格保持原表單及回填服務。Class的BrandPolicy／PageContext／UiMessage為呈現資料，沒有DB遷移。Sequence入口維持原POST／CSRF與角色返回。Google按鈕以官方完整素材維持原外觀。

未送草稿adapter／DraftCheckpoint與已加入學生頁的home導覽屬B段，未實作；Cloud品牌變更屬管理者後續操作，未執行。三圖是整體目標藍圖，不把圖中的待做元件當本輪已交付。A段未改圖意，無需為樣式收合重畫授權流程；新增草稿圖複核及最終全功能程式圖對照仍依T017／T030待辦。

2026-11-28後續：使用者授權直接整合PR26 f300a0b。#18共享檔案及品牌樣式已在parallel-work.md核對，不再等待其先合入master。學生題目頁接共同品牌底板，沿用#18每題提示與#17資格／終態；此為當時整合紀錄，後續草稿實作狀態如下。

## 本輪程式／圖對照

student-view-drafts.js 對應 Class 的草稿 adapter／checkpoint；student-room.js 在原資格核對成功及活動題目快照確定後恢復一般文字，對應 Sequence 的驗權後還原。API 沒有直接提供講義版本欄位，實際以不可變活動 ID、顯示契約版本與題目／作答項目集合識別快照，不新增公開來源欄位。圖已同步此映射；三類 .puml 以本頁既有 Java／PlantUML CLI 重繪成功，Component 無概念差異，Class／Sequence PNG 更新。

014 的未知送答確認維持原模組邊界；唯讀 pending 不被草稿 capture，原 UUID／body 不搬至新 scope。使用者「同學已核對」的 014 紀錄僅適用 014，不當作本功能新增草稿圖已獨立複核；T017／T030 仍待此部分回報，不補姓名或日期。

另一對話的單版本刪除／教師送答明細是使用者追加範圍，另記 parallel-integration.md，未在此偽造事前三圖審查；本次保留共用模板與表格版型，不變更本功能的授權或草稿圖意。

## 最終同學覆核回報（2026-11-28）

使用者要求統一最新master、補交付及PR時明確回報「同學已覆核圖」，記為目前013草稿新增圖意亦已複核。前述未回報為歷史，不再是當前阻擋。姓名、獨立紀錄未提供，不補造其他帳號的GitHub approve或OpenSpec確認。

與目前程式再次核對三圖：共用品牌／角色底板、原服務與草稿adapter、驗權及固定活動快照後恢復、普通home與副作用分開、pending不搬移、Google設定與外部觀察分開均一致。本次僅同步交付狀態，沒有圖意或程式差異，不為紀錄改動重繪PNG。
