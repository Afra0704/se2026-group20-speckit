# Google應用名稱：規劃盤點及外部驗收界線

2026-11-28。使用者已明確選擇修改 Google 同意畫面名稱；以下前段保留規劃時的盤點狀態，當前執行證據以文末紀錄為準。

## 已驗證文件事實

- [Manage OAuth App Branding](https://support.google.com/cloud/answer/15549049?hl=en)：品牌資訊位於Google Auth Platform的Branding頁；名稱與logo等為外部顯示資訊，非用戶端ID。該頁對Testing／Internal的驗證例外與名稱顯示又有個別描述，不能據此保證目前專案一定立即顯示新名字。
- [Submit for brand verification](https://developers.google.com/identity/verification/authentication-verification)：已發布品牌修改可先成Draft Branding；需要時須驗證及Publish branding才反映至Published Branding。已在驗證中時的變更另受限制。這是官方對相關情境的規則，不代表本專案已處於該狀態。

## 待plan／人工盤點

| 項目 | 目前狀態 | 原則 |
| --- | --- | --- |
| 原教師Web登入所屬專案 | 未讀取 | 僅記非機敏代稱與是否同專案，不上傳JSON |
| Sheets讀寫授權所屬專案 | 未讀取 | 與身分登入分開驗證，名稱更動不擴權 |
| Picker專用Web client所屬專案 | 未讀取 | 不假定與登入相同；必要專案逐一處理 |
| 各專案Audience／發布／驗證狀態 | 未讀取 | 設定保存、驗證與發布、外部畫面各自記錄 |
| 目標名稱 | 使用者已確認 | 超級有料的搶答系統 |
| 現有名稱、同意畫面實際呈現 | 待實測 | 不以歷史截圖代替當前狀態 |

## 執行規劃要求

1. 修改前記錄目前品牌設定、相關專案範圍與狀態，不記client secret／token／API key；不重建專案或下載替換憑證。
2. 只調整已確認的顯示名稱；支援信箱、網域、隱私政策、logo及公開發布狀態不順帶修改。
3. 若Google要求品牌驗證或發布才能顯示，記錄待辦與實際原因；未取得核可不冒認外部品牌完成，不為避開驗證新增scope或改Audience。
4. 若需要網域驗證、說明／隱私頁等新成果，先對齊與極簡角色首頁的範圍，不虛構網址或默默新增首頁教學；相關資料與Google專案權限需使用者／管理者實際提供或操作。
5. 驗收Web登入、Sheets重連及Picker，含取消、錯帳號、返回原活動，使用原教師與原資料；只保存設定與畫面證據，不保存憑證或完整OAuth網址。
6. 若名稱變更有問題，按變更前紀錄恢復原品牌名稱，保留原應用、授權及資料。不是以刪token／DB當復原。

本輪specify不執行上述Cloud操作。Google等待驗證或審核是外部待辦，須明確區分站內完成與整體Issue結案條件。


## 2026-11-28 plan研究補記

程式靜態盤點：config.py／google_login/flow_context.py中登入與Sheets共用主Web client配置；Picker改用專用配置，picker_service.py要求client_id不同，但程式未證明project不同。官方[SiwG最佳實務](https://developers.google.com/identity/siwg/best-practices)指出同project的OAuth clients共用品牌，因此管理者依project去重盤點與改名。

Google按鈕依使用者本輪更正屬既有官方外觀要求，不當新提案；沿用原POST／CSRF及OAuth流程，不為外觀改GIS。Cloud未實際讀取，原盤點表仍not_checked／未讀取；執行與完成條件見contracts/google-branding.md，不以研究取代設定或實測。

## 2026-11-28 實際設定與觀察

操作者：Codex，依使用者已授權的目標名稱操作。實際專案以 P1 代稱，不保存帳號、client ID、私有 JSON、token 或完整 OAuth query。

```yaml
project_alias: P1
flows: [login, sheets, picker]
shared_project_confirmed: true
distinct_picker_client_confirmed: true
before_name: Guided Notes
target_name: 超級有料的搶答系統
recorded_at: 2026-11-28 Asia/Taipei
operator: Codex
audience_mode: external
publishing_status: testing_unchanged
branding_verification: not_required_as_displayed_in_console
data_access_verification: not_checked
name_saved: true
branding_published: not_executed_testing_unchanged
observations:
  login: target_name_observed_before_google_account_entry
  sheets: target_name_and_cancel_return_user_reported_pass_N09
  picker: target_name_account_mismatch_and_cancel_return_user_reported_pass_N10
unchanged_configuration:
  clients: not_modified
  callbacks_and_origins: not_modified
  scopes: not_modified
  audience_and_test_users: not_modified
  teacher_and_credential_binding: not_modified
rollback: not_executed
```

已核對本機主 Web client 與 Picker client 的專案欄位相同、兩個 client 不同，且與 Console 當前專案相符；Sheets 沿既有主 Web client。只讀必要欄位，不將憑證值寫入文件。

Console Branding 原名稱為 Guided Notes，只改名稱，儲存後看到成功訊息，再重新載入確認仍為新名稱。Audience 顯示外部／測試、3 位測試使用者；Branding 頁明示目前測試狀態不需要品牌驗證。未切換正式發布、送出驗證、改測試使用者、支援信箱、網域或 logo；這不代表資料存取驗證已通過。

另以獨立瀏覽器工作階段從正式老師登入頁按 Google 登入；Google 輸入帳號頁實際顯示「繼續使用『超級有料的搶答系統』」。未輸入帳號或密碼、未完成授權、未改動既有教師 session；取證後關閉暫存分頁。這只能證明登入 flow 外部名稱，不能代替 Sheets／Picker 畫面、取消、錯帳號及返回驗收。

目前未遇到要求新公開網域／隱私頁或禁止編輯的情況，無須擴充範圍。若後續名稱異常，先對照 P1 與以上狀態；復原目標為原名稱 Guided Notes，只還原名稱，不刪 token、DB 或重建 client。實際復原與失敗注入未執行，不標通過。T026 三 flow 完整外部驗收及相關人工仍未完成，Issue #15 不結案。

後續真人更新：使用者完成本輪 N09／N10，明確回報 Sheets／Picker 兩項通過，外部名稱與取消／錯帳號／返回依各案記錄更新；先前 `not_checked_this_round` 已被取代。Google 登入名稱由 Codex 實見，其成功／取消基本行為另有前輪人工證據，但不冒稱本輪重新逐項驗證。Cloud 實際復原、失敗注入及驗證／發布狀態仍沿前述限制；不為測試改發布或撤銷授權。
