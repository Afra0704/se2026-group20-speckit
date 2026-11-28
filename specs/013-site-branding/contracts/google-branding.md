# 013 Google Branding Change Contract

## C-GOOGLE-01 範圍與實況

本輪目標名稱為「超級有料的搶答系統」。名稱是Google Auth Platform的project-level品牌，而非OAuth client名稱或client_id。登入與Sheets依程式共用主Web client；Picker使用不同client_id，但project是否相同尚未讀取。管理者需在既有Cloud Console盤點，不要求貼憑證。

不得重建project／client、改回呼／origin／scope／Audience／發布狀態、取消在審驗證或刪token來實現改名。若Google要求額外變更，先列差異及另確認，不隱性擴張本輪。

## C-GOOGLE-02 人工紀錄格式

以下是格式示意，不是已盤點實際專案：

```yaml
project_alias: not_checked
flows: [] # login / sheets / picker；盤點後填
shared_project_confirmed: not_checked
before_name: not_checked
target_name: 超級有料的搶答系統
recorded_at: not_checked
operator: not_provided
audience_mode: not_checked
publishing_status: not_checked
branding_verification: not_checked
data_access_verification: not_checked
name_saved: not_checked
branding_published: not_checked
observations:
  login: not_checked
  sheets: not_checked
  picker: not_checked
unchanged_configuration:
  clients: not_checked
  callbacks_and_origins: not_checked
  scopes: not_checked
  audience_and_test_users: not_checked
  teacher_and_credential_binding: not_checked
outstanding_reason: 尚未執行Cloud盤點
rollback: not_executed
```

每個已辨識project一筆；同project的三flow可共用一筆設定變更，但實際畫面各自驗收。user-facing name之外的實際值可只寫「已核對未變更」，不保存secret、token、API key、私有JSON、含query的完整OAuth網址或未遮罩帳號截圖。

## C-GOOGLE-03 變更狀態（互相獨立，不能只用單一完成勾）

1. `inventoried`：已辨識專案及目前品牌／Audience／發布／驗證狀態。
2. `saved`：目標名稱已保存；可能仍是draft，不能當作公開生效。
3. `verification`：not_required／required／in_review／approved／rejected／not_checked，依實際狀態；不得自己猜Testing一律無任何門檻。
4. `publication`：原品牌／draft／published／not_checked；只在既有允許流程與已確認權限內操作，不自動把Testing變Production。
5. `observed`：login、sheets、picker各記實際名稱、日期、帳號同一性、成功／取消／錯帳號及返回原流程；沒有需要重新同意的畫面時記未觀察，不以登入成功當新名稱已可見。
6. `rolled_back`或`rollback_pending`：按變更前設定復原；如Google需再次核可／發布，記外部待辦，不保證立即顯示。

## C-GOOGLE-04 執行與重跑

- 先存原設定及核對不變項，再只改名稱；再次執行先讀現況，已是目標且已觀察就不重複改。
- 如正在審核且禁止編輯，保持既有服務並記待辦，不擅自取消審核。
- 如需公開網域、產品說明、隱私頁或新的發布設定，提出範圍與使用者現有部署條件，先釐清；不虛構localhost可作公開驗證網域。
- 失敗時保留原專案、client、Google主體與授權加密key，復原品牌名稱並重驗原登入／Sheet讀取／Picker。取消／拒絕時回原流程，不自動寫來源。

## C-GOOGLE-05 完成條件

FR-011／FR-012／SC-006分別核對設定、核可／發布與外部觀察。任何相關project或flow仍not_checked／in_review／未觀察新名稱，外部品牌驗收保持未完成；站內成果可先保留，但不能將整體Issue15結案為全部完成。

品牌驗證與資料權限驗證分開，名稱調整不等於新增scope或取得Sheets權限。Google按鈕沿原官方外觀，保留既有POST＋CSRF；本輪不切換GIS或新增One Tap。
