# 014 圖表審查

2026-11-28（台北時間），基底 788772a。PlantUML CLI 1.2025.4 三圖渲染成功，退出碼 0，三份 PNG 簽章核對通過。

```powershell
$jar = Join-Path $env:TEMP 'se2026-plantuml-1.2025.4.jar'
$uml = Get-ChildItem diagrams/014-csv-results-export-*.puml | ForEach-Object FullName
& java '-Djava.awt.headless=true' -jar $jar -charset UTF-8 -failfast2 -tpng $uml
```

- [組件圖](../../diagrams/014-csv-results-export-component.png)
- [類別圖](../../diagrams/014-csv-results-export-class.png)
- [時序圖](../../diagrams/014-csv-results-export-sequence.png)

2026-11-28，使用者回報雙組確認欄位、空列、文字安全及教師授權範圍，組員已審三圖。個別姓名與外部紀錄未提供。

## 實作對照

組件圖對應 `classroom.js` 教師結果面板、`quiz/activity_routes.py` 下載入口及 `quiz/results_csv.py` 的授權、結算讀取與 CSV 投影。類別圖對應同一原活動讀取快照中的題目、各組有效提交、結算版本及無人作答小題列。時序圖對應兩次教師驗權及交易外恢復，失敗不產生附件。未發現需重繪的時序差異，組員實作複核仍待完成。

## 最新整合版交付複核

Codex以使用者要求審查PR的授權再次核對三圖與5992e8d＋e13a3cf整合程式：固定活動／唯讀結算、兩次驗權及交易外恢復、完整小題／有效組別／安全CSV、教師前端世代防晚回均吻合。整合只解文件／測試衝突並補測，原CSV產品設計沒有變化，不重繪PNG。原始組員三圖確認沿前述使用者回報，不補姓名；使用者另明確允許新PR檢核後直接合併，不當作原作者的GitHub approve。
