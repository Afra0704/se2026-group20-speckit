# 013 Phase 0 Research

日期2026-11-28。依speckit-plan研究分工進行兩項唯讀盤點：模板／CSS／草稿及Google品牌。未讀私有憑證、未建立app、未改DB或Cloud。以下區分程式事實、官方規則、設計選擇與實測待辦。

## R1 共用品牌與文件骨架

**Decision**: 純branding.py提供不可變品牌／固定字詞／標題規則，無條件Jinja context；site/base只共用head／style／block。角色底板維持原main與script。

**Rationale**: __init__.py在google模式才注入google_session，但品牌不應依驗權才能取得；workspace/base與notes/base布局不同，強合會破壞DOM契約。context不呼叫safe_status或新增身分讀取。

**Alternatives considered**: 每頁硬寫易漏改；全域字串替換會改歷史／題目；巨大共用模板或SPA需改所有角色流程，超出呈現範圍。

## R2 CSS抽取與官方登入按鈕

**Decision**: site.css集中tokens／reset／controls／focus／status，從舊CSS刪除重複全域規則，各頁保留layout；Google登入採官方HTML／核准素材Light或Neutral樣式，原POST+CSRF不變。

**Rationale**: 靜態事實：學生classroom→question-text→student-classroom，工作區workspace→question-text，notes為內嵌全域CSS；部分button nowrap／main限寬會覆蓋新樣式。單純最後加CSS有不可預期衝突。依使用者本輪更正，Google登入按鈕本來即須遵循官方外觀；低保真深綠只是示意，不將遵循官方樣式當作新設計決策或重審理由。

**Alternatives considered**: 最後一個override檔會留雙套真實規則；Bootstrap／Tailwind或改GIS登入增加不必要依賴／驗證變動。官方允許HTML、核准素材及合規自訂，不需為品牌換登入協定。[Google Branding Guidelines](https://developers.google.com/identity/branding-guidelines)（本日查核）。

## R3 DOM與正式路由範圍

**Decision**: 保留所有id、單一main、data-role/course-id/classroom-id/csrf/page-protocol、表單action／name與原module/defer順序，API不新增品牌欄位。

**Rationale**: 既有JS直接querySelector(main)及固定id；notes Blueprint始終註冊，不能只改workspace。google＋CLASSROOM_MODE為正式主流程；activities/classroom為測試帳密分支，teacher/student為非CLASSROOM_MODE；results為片段，不另造完整HTML。保留分支統一顯示而不刪舊模式。

**Alternatives considered**: 全改DOM再重寫JS會觸及#17／#18／#19，非必要。只換頁首會漏動態結果／錯誤。

## R4 普通導覽與未送草稿

**Decision**: 與#17既有授權／handoff並行的未送草稿保存adapter。記憶體及有界sessionStorage保留原文與來源識別；同文件或原scope延續可復原；home→back_forward的新文件在原堂／組／活動／版本重新驗權後只複製未送文字到自己的新草稿scope，不搬pending；不改QuizSubmission或授權協定，不恢復其他分頁pending。

**Rationale**: student-room.js的pagehide→suspend→clear與隱藏事件會清DOM，QuizSubmission只存已送pending。單純加home連結不滿足FR-003。保留草稿與取得資格是不同責任，複製／返回不可靠導航類型當授權。無法驗證時封存並保留警示，不自動送；正常導航如未能滿足保存／恢復必須記失敗，不能把資料遺失合理化。

**Alternatives considered**: 全頁SPA切換偏離架構；另開首頁仍可能因visibilitychange失草稿且改導覽預期；保存token或放寬pending handoff違反安全邊界。把返回當重新加入會清空資料，與需求相反。

**待實測**: 真瀏覽器BFCache／非BFCache返回、F5、隱藏、離線、複製原頁即關、儲存不可用。這是待驗證設計而非聲稱已正確保存。

## R5 Google品牌按project盤點

**Decision**: 先管理者列login／sheets／picker所屬project；同project去重品牌變更，不同project各記一筆。

**Rationale**: 程式config.py／flow_context.client_for顯示登入與Sheets用GOOGLE_WEB_CLIENT_SECRETS，Picker用GOOGLE_PICKER_CLIENT_SECRETS；picker_service要求client_id不同，未證明project不同。官方說同Cloud project內OAuth clients共用品牌。[Google SiwG best practices](https://developers.google.com/identity/siwg/best-practices)。

**Alternatives considered**: 按三種流程各改一次可能重複；假定專用client是不同project會錯判；為改名重建project會破壞既有授權。未讀實際JSON，實際專案仍not_checked。

## R6 外部狀態、復原與本輪完成界線

**Decision**: inventory、saved draft、verification／publication、observed分階段，逐flow記錄；失敗復原原品牌資料，既有client、scope、資料歸屬保持。

**Rationale**: [Google官方驗證說明](https://developers.google.com/identity/verification/authentication-verification)區分Draft與Published；名稱更動可能需驗證及發布。[Manage OAuth App Branding](https://support.google.com/cloud/answer/15549049?hl=en)對不同Audience／Testing有例外，不能直接保證目前專案免審或馬上顯示。未操作Cloud，外部狀態不是已驗證本專案事實。

**Alternatives considered**: 只改站內冒認外部完成不可驗收；取消驗證、改Audience或加scope以避審超出授權；刪token／換DB不是品牌復原。需網域、隱私或說明頁時先另核對範圍。

## R7 與#18共用檔案及驗證

**Decision**: #15只擁有共用樣式、頁面／導覽與未送草稿adapter；#18保有五類送答狀態、驗空與每題提示。兩者以DOM／CSS契約合作，tasks前核對責任；先不重寫QuizSubmission。

**Rationale**: Issue18仍open，已明列狀態與student-room.js責任；現況錯誤文案／sent按鈕問題未修，不能把整體換外觀宣稱已完成Issue18。教師#19返回、#20時間及#17權限均使用原服務。

**Alternatives considered**: 同時全改student-room／QuizSubmission容易覆蓋對方工作；本輪僅提供不相容新class而刪舊hook也會破壞重試。

## 結論與資訊狀態

技術選型已落定，不新增套件。尚待Cloudproject／發布／驗證實況、#18檔案責任核對、新增草稿細節的同學複核及正式瀏覽器／真Google驗收，均列可執行後續工作，不假填姓名／審查結果或Google設定值。官方規則、程式靜態事實與本專案實測三者分開。


## 2026-11-28 使用者授權並行實作

前文「本輪只規劃／不實作／不commit」是plan當時的限制；使用者已確認上述分工並要求「先做可以做的」。現在先依parallel-work.md執行A段：品牌、共用樣式、首頁／教師／notes與學生加入頁的純呈現。已加入學生頁、草稿／pending與student-room／quiz-submission接線等#18後，Cloud實際操作及人工驗收保持待辦。每個可測增量依先前偏好commit，不自行push或合併。
