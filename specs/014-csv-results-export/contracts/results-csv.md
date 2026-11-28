# 教師 CSV 下載契約

## HTTP

`GET /activities/<activity_id>/results.csv`。正式課堂教師登入、原課程／課堂歸屬與活動固定 ID 為授權來源。原教師即使同一瀏覽器另外開了學生分頁，仍可下載。只有學生資格、匿名或非原教師的請求，即使加上 X-Activity-Role 也會被拒絕。僅 CLOSED 且 settled、資料一致時回 200；先搭配既有權限及狀態驗證，已授權的 pending 才可嘗試原結算恢復，回讀須重新驗權。

| 狀況 | 結果 |
|---|---|
| 未登入或無權 | 沿用 require_teacher／owned_classroom 的 401、403 或不揭露的 404 |
| 活動不存在或不在正式課堂模式 | 404 ACTIVITY_NOT_FOUND |
| PREPARING 或 LIVE | 409 ACTIVITY_NOT_ENDED |
| 仍待結算 | 409 RESULT_NOT_READY，可稍後再試 |
| 結算不可用 | 409 RESULT_UNAVAILABLE |
| 結算內容不完整或不一致 | 422 RESULT_INVALID |
| 暫時忙碌 | 503 TEMPORARILY_UNAVAILABLE |

失敗沿用 JSON error，無 attachment。成功為 `text/csv; charset=utf-8`、`Cache-Control: no-store`、`Content-Disposition: attachment` 並附 .csv 檔名。使用固定文字加安全活動識別構成檔名，識別需保留足以區分原活動，任意路徑、CR/LF 或檔案保留字元不得進標頭。回應內容為 UTF-8 BOM、逗號分隔及 CRLF 列尾。CSV writer 處理欄位引號、原分隔符與多行資料。

## 欄位與列

```text
課程名稱,課堂名稱,活動名稱,活動識別,結果版本,題號,題目識別,小題標號,小題識別,組別,答案,搶答順位,是否勝組,作答狀態
```

依原題目、順位、原小題順序。組別沿用 group_label。原勝組為「是」，其他為「否」，作答狀態為「已作答」。沒人作答的題目每個小題一列，組別／答案／順位留空、是否勝組為「否」、狀態是「無人作答」。單題小題標號可空白，小題識別仍保留。

對使用者可控文字，起始為 Unicode 控制或格式字元（Cc／Cf）時加 ASCII 單引號。略過前導 Unicode 空白及 Cc／Cf 後，若首字元是半形或全形的等號、加號、減號或 @，也加單引號。偵測以外不修剪、不正規化。前綴只在輸出表示，不改原值。驗收原始下載檔與實際 Excel 版本，另存再開或其他試算表不能由此驗收推定。

## 教師面板

按鈕與原 #19 回填入口並列，只在所選結果 settled 時啟用。請求綁活動與畫面，下載中停用重複點擊。成功回覆須為 CSV 並仍屬目前選取及最新嘗試，才建立下載，之後釋放暫存 URL。錯誤就地提示，保留原結果供重試；切換後舊回應不得下載或更新新畫面。
