# 013 受控正式HTML版面驗證

這是測試工具，**不是正式啟動器**。只使用TESTING=true、既有合成Google fixture、recorded Sheets與新臨時DB，僅綁127.0.0.1:5015；測試登入捷徑只註冊在此測試程式，不註冊到產品app。沒有真Google或來源寫入，不驗收實際外部品牌名稱。

在repo根目錄的兩個CMD執行（Python須已安裝專題與pytest依賴）：

```cmd
set "PYTHONPATH=%cd%\src"
python specs\013-site-branding\acceptance-tools\layout-server.py
```

另一CMD：

```cmd
node specs\013-site-branding\acceptance-tools\check-layout.cjs
```

本機可將python改成D:\os_final\.venv\Scripts\python.exe。需要支援原生WebSocket的現有Node及Chrome；Chrome路徑不同時只設定BRANDING_CHROME為執行檔位置。腳本不共用原Chrome profile／cookies，所有啟動均windowsHide。

BRANDING_QA_DIR可指向專用測試資料夾，兩CMD需相同；預設repo/tmp/branding-layout。metadata寫於該目錄；合成client與DB置於系統temp，遵守產品不接受repo內憑證的安全檢查。server保留合成DB，終止用Ctrl+C，只停止此5015測試服務，不影響5000。不要部署fixture或把它當真正教師登入方式。

輸出implementation-evidence/layout-check.json與五張正式HTML截圖；13頁×320／390／768／1366，以及首頁Tab／Enter、帳號區塊鍵盤展開、學生空白答案紅字／聚焦與成功本題提示。學生以正式分頁協定加入臨時課堂並送答，只寫合成DB。錯誤頁明確fetch Accept:text/html取得產品HTML表示再顯示，JSON錯誤契約不改；它不是模擬產品自動把JSON變HTML。全矩陣是受控自動證據，不是組員人工驗收或真正OAuth成功紀錄。

草稿工具另用5016：先執行draft-server.py，再執行node check-drafts.cjs（路徑均在此目錄）。預設以Chrome停用BackForwardCache驗證普通home→history back；設DRAFT_BFCACHE=1可測允許快取情況，紀錄是否真的觀察到persisted，不能只因未加停用旗標就冒認BFCache命中。每次完整案例會關閉第一堂，重跑前重啟draft-server建立新的暫存資料。

測試包含真分頁API、window.open複製sessionStorage、F5、兩堂、容量失敗與014 pending並存。/_qa/close只存在TESTING fixture，仍要求原CSRF，內部呼叫原教師關課API；不要部署。所有資料都是合成與暫存，5000真人測試不受影響。
