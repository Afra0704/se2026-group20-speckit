# 013 Data Model — 呈現投影與本頁草稿

日期2026-11-28。本輪不新增SQLite表、不遷移既有資料；下列是純呈現資料或同分頁暫存契約。未寫任何產品實作。

## BrandPolicy

| 欄位 | 規則 |
| --- | --- |
| product_name | 固定完整字串「超級有料的搶答系統」，不接受請求參數覆寫 |
| page_title | 固定頁面用途＋品牌；必要課程識別以escaped純文字組合 |
| labels | home_question=你是？、teacher_entry=老師、student_entry=學生、code_label=課堂碼：、group_label=組別：；數字規則不由此重定義 |
| visual_tokens | 原型淺背景／深綠一般操作／白卡片／錯誤及焦點，Google登入按鈕沿官方規範 |

在factory建立後供Jinja純呈現使用，不查DB／身分／Google、不寫cookie／session；不向JSON業務契約插入新欄位。

## PageContext

- 原角色、page_kind、course_id／classroom_id／activity_id（可無）、原教師提供的title及既有safe return位置。
- 原服務先驗權，模板只呈現已可見資料；品牌與breadcrumb都不授權。
- 各頁仍只有一個main，原data-role/course-id/classroom-id/csrf/page-protocol不變。
- 不把任意request.next當返回位置；#19 query選定活動與既有Google return_to規則沿用。

## UiMessage（原訊息的呈現，不是新狀態機）

message owner、原error code、可見text、scope（page／connection／question／operation）、既有復原／確認action。#18控制題目操作狀態及ARIA；#15只提供class／layout，保留現有message掛點。文字以escaped／textContent呈現，不用innerHTML加入答案或錯誤。

## DraftCheckpoint（新增前端暫存，對應FR-003）

實作對應：create/capture只白名單保存context.room／group／activity／scope／snapshot、id/value items、origin、saved_at及home，不序列化呼叫端其他欄位。原API不公開import識別，固定活動已綁定原講義版本，snapshot採活動ID＋display_contract_version＋題目／item序列；不新增後端欄位。512KiB按UTF-8計算全部本分頁draft前綴的記錄，不截斷或刪其他scope。純記憶體失敗副本支援同文件恢復；canLeave反映未可靠保存項目。

| 欄位 | 規則 |
| --- | --- |
| schema_version | 1；未知版本不當有效草稿，不讓整頁失敗 |
| classroom_id／group_id | 原服務授權取得的原堂及組別，不以可重用課堂碼綁定 |
| activity_id／import_id／import_version | 原活動快照；返回比對全部識別，不將舊草稿填到新活動 |
| operation_scope | #17當前文件的邏輯作用域，非token、不可拿來驗權 |
| items | 原question_id／item_id→原answer_text；保留空白、換行與特殊符號，不trim、不自動提交 |
| local_state | editing／saved／retained_unverified／restored／cleared；只是本機草稿狀態 |
| home_navigation_intent | 只在明確home連結前記錄原頁／原快照，用於UI復原意圖，不作授權；一般新頁不自動恢復 |
| origin_document／saved_at | 供本頁生命週期與診斷，不作順位、授權、伺服器時間或Google設定 |

### 身分與安全

1. 以classroom_id＋group_id＋activity_id＋import_version＋operation_scope分隔；items只含該快照合法題目／作答項。單頁不同活動與不同scope不互覆。
2. 與`classroom-tab:*`、`quiz-submission:*`分開，建議專用`student-view-draft:v1:*`前綴。草稿內不得存page_token、resume_id、Google／教師憑證、CSRF或其他組答案；不使用localStorage跨分頁共用。
3. pagehide／visibilitychange清DOM前及輸入時保存；同文件的記憶體可支援visibility／BFCache，sessionStorage只輔助原頁可驗證復原。原資格／scope的確認由#17完成，導航類型不是授權證明。
4. 同一份文件暫存總量採512KiB上限作容量保護，不作新的答案長度驗證、不截斷原文。超限／配額不足時保留現有記憶體並阻止靜默離開，提示使用者可留在原頁；不得默默丟棄其他scope或改pending。
5. 未能驗證作用域／原活動時保留為retained_unverified，不渲染到另一組、不啟動重送；同文件／合法scope延續可還原；有home意圖的back_forward，在重新驗證原堂原組與原快照後可將未送文字fork到自己的新草稿scope，不搬移任何pending或授權。存放本機不代表能越權讀取後端。
6. 明確重新加入成功、伺服器CLOSED、原資格失效時，移除相應本頁／原堂草稿及當前顯示。CLOSED終態marker保留#17規則；其他課堂／分頁不清。
7. 題目／活動改變只移除或封存該活動草稿，原正式答案、結果快照及其他分頁pending不動。瀏覽器清儲存／關閉分頁的資料生命週期如實說明，不保證跨裝置復原。

### 狀態轉移

editing→saved（input／離開前）；saved→restored（原授權及scope／快照驗證成功）；saved→retained_unverified（缺證據或原活動不符）；restored→editing（再輸入）；當前scope→cleared（明確重新加入成功／已確認關課或資格失效）。

這些轉移不可更動QuizSubmission的pending Map、原key／payload／sent狀態，不把草稿視為已受理。保存失敗須顯式處理，不將純提示當資料保存成功。普通home→返回、無BFCache與複製頁差異為實作驗證門檻，未做前不標完成。

## ExternalBrandRecord（人工文件）

每個已辨識Cloud project一筆，以非機敏alias去重，欄位為原／新名稱、涵蓋flows、操作者／日期、Audience、發布／品牌驗證狀態、設定保存、驗證／發布及各flow實際觀察。未知值用not_checked，不填假project或驗證結果。格式見[Google契約](contracts/google-branding.md)。

外部紀錄是變更／證據文件，不影響產品身分或資料表。含個人信箱／專案真實識別的原始截圖先放受控本機，對外僅提交必要遮罩或摘要，不含OAuth query或憑證。

## 明確不變的實體

TeacherContext、教師issuer／sub、原Google credential binding／revision、courses／classrooms／groups／memberships／tab grants、lecture版本、question／item識別、submission序列、result_version、export operation／readback及全部原時間。無schema或範例資料重建，也不清DB。
