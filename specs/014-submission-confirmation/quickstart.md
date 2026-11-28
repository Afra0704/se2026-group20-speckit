# 014 測試與啟動

本輪來源codex/014-submission-confirmation；其功能整合進013-site-branding後，沿原ignored `D:/os_final/tmp/start-qa-013-branding.cmd`啟動即可，需先在原5000 CMD按Ctrl+C再重啟。該啟動器保留原013隔離DB／cookie與原Google設定，不會改日常DB。未整合前不要把舊013啟動器當014證據。

## 真人驗收（2026-11-28整合版已完成，詳manual-acceptance.md）

1. 老師建新活動並開始，學生填單題／題組A，提交後用既有一次性fetch包裝模擬真201回覆遺失。
2. 未知期間應顯示原A且唯讀，另一題仍可填。按鈕為確認送答結果，說明核對或補送原答案。
3. F5後已驗證原scope才能還原原A，不自動送；複製頁不能承接原頁未決操作。
4. 按確認送答結果；201後解除唯讀，按鈕變重新提交。
5. 改B重新提交，教師結束後應看到B與既有順位規則；原確認不新增受理。
6. A1衝突保留原A並鎖定、停止確認，只可向教師核對或明確重新加入；取消保留、確認只清本頁。

## 自動／受控瀏覽器重現

PowerShell在本功能repo根目錄設定PYTHONPATH=src，執行既有pytest tests及node --test tests/*.test.cjs。受控服務與Chrome與真人證據分開：

```cmd
"D:\os_final\.venv\Scripts\python.exe" specs\014-submission-confirmation\acceptance-tools\server.py
```

另一CMD執行：

```cmd
node specs\014-submission-confirmation\acceptance-tools\check.cjs
```

只綁127.0.0.1:5014，使用獨立Chrome profile、合成Google／recorded Sheets與系統temp DB。/_qa/accepted只在測試入口存在，不進產品factory；不要部署。工具輸出evidence/browser-check.json與pending-390.png；測後Ctrl+C只停止該5014服務。
