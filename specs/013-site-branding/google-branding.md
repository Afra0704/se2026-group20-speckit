# Google應用名稱：規劃盤點及外部驗收界線

2026-11-28。使用者已明確選擇「本輪也規劃修改Google同意畫面名稱」。目前只讀Google官方文件，未讀取／變更Cloud專案、啟動授權或讀憑證內容。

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
