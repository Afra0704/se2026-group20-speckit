# 014 驗收指南

準備隔離測試資料庫、可用的 Google 教師登入測試設定、測試講義副本、一位教師、至少兩組學生及 Windows Excel。使用單題與至少兩小題的題組，另用不同題數或欄列配置的講義作回歸。

## 自動驗證

開工前的基線（T001），從專案根目錄執行既有測試：

```powershell
$env:PYTHONPATH = Join-Path (Get-Location) 'src'
uv run --locked --python 3.13 python -m pytest tests/contract/test_classroom_results.py tests/integration/test_classroom_history_009.py tests/integration/test_result_writeback_entry.py tests/integration/test_export_context_history.py -q
node --test tests/result-writeback-entry.test.cjs
```

實作和測試任務完成後，在專案根目錄執行：

```powershell
$env:PYTHONPATH = Join-Path (Get-Location) 'src'
uv run --locked --python 3.13 python -m pytest tests/contract/test_results_csv.py tests/integration/test_classroom_results_csv.py -q
node --test tests/classroom-results-csv.test.cjs
uv run --locked --python 3.13 python -m pytest tests -q
$nodeTests = Get-ChildItem tests/*.test.cjs | ForEach-Object FullName
node --test $nodeTests
```

## 真人及受控驗收

教師在課堂的「講義活動」清單開啟某場結果，再按結果面板中的「下載 CSV」。完整欄位、空題規則及安全前綴見 [下載契約](contracts/results-csv.md)。Excel 驗收請開啟原始下載檔。

1. 兩組學生各用正式課堂作答，安排一次同組改答及一次對原操作的受控重試。有意留下無人作答的單題和題組。結束結算後由教師逐欄比對畫面、CSV、順位及勝組，另測整場無作答。
2. 建立同名活動、切換目前／歷史結果。核對下載的活動 ID；測關課、講義移除和課堂碼重用後的原歷史。核對 #19 回填入口、台北時間與學生可見範圍。
3. 匯出含中文、逗號、引號、換行與前後空白的答案，用 Excel 開啟原始檔並檢查欄位及安全文字表示；以解析器核對原始表示及長答案。用無副作用的公式樣式測試文字分類。
4. 用受控案例測未登入、學生、其他教師、錯誤 ID、狀態未就緒及晚到回應，確認無附件、錯誤可辨識。以受控恢復案例驗證最終重新授權。
5. 記錄版本、日期、執行者、情境、預期、實際結果及 Excel 版本。自動、受控及真人證據分開，未測如實記錄。

## 最新master＋PR28的本機隔離啟動

本次工作目錄 `D:/os_final/tmp/integrate-pr28-csv`，來源master5992e8d及PR28e13a3cf。先在舊5000服務CMD按Ctrl+C，於同CMD執行：

```cmd
call D:\os_final\tmp\start-qa-pr28-csv.cmd
```

開 http://127.0.0.1:5000/ ，原Google教師登入並以兩個獨立瀏覽器工作階段加入測試課堂。使用專用QA DB／cookie；首次只讀SQLite backup從原013隔離QA保留資料，教師需重新登入、學生需重新加入，舊DB及授權加密key不改。重啟不再複製或重建資料。CSV不需要Picker設定或新Google授權。

CMD中的原Picker環境變數若需雲端匯入可沿用，不要求貼出。驗收依 manual-acceptance.md 的8案逐項記錄，準備步驟不算案例通過。此helper為本機ignored工具，不提交憑證；其他機器按上方既有環境／套件及正式Flask步驟啟動。
