# 013 Quickstart — 實作後驗證指南

**目前A段已實作；以下完整功能／真Google／人工案例仍按各項實際狀態待驗。** 不使用舊的PR24／#19／#20啟動器當作013驗收來源；它們指向不同worktree。原型也不等於正式網站。

## 目前A段本機啟動

先停止自己舊的5000測試服務，在CMD執行：

```cmd
call D:\os_final\tmp\start-qa-013-branding.cmd
```

此本機helper已準備及--check通過，指向013程式與獨立QA庫／cookie，保留原DB及憑證。不在repo中提交機敏設定。開http://127.0.0.1:5000/看新首頁，教師登入後核對工作區與講義頁；已加入學生課堂頁／草稿／pending等#18之後，Google同意畫面名稱未改。尚未由使用者實際人工驗收。

受控正式HTML尺寸重現方式另見[acceptance-tools/README.md](acceptance-tools/README.md)，它不是上述真Google人工環境。

## 1. 版本與環境

工作目錄`D:/os_final/tmp/013-site-branding`，分支codex/013-site-branding，當前基底master a8c7b8f。Python3.13用既有`D:/os_final/.venv/Scripts/python.exe`，不必為樣式升版套件。

```cmd
cd /d D:\os_final\tmp\013-site-branding
git status --short --branch
git log -1 --oneline
set "PYTHONPATH=D:\os_final\tmp\013-site-branding\src"
```

實作前核對最新master和#18已合併內容，保留本輪文件；不要checkout覆蓋別的聊天室。013的SPECIFY_FEATURE_DIRECTORY需限定到本目錄，必要時設SPECIFY_FEATURE_NO_PERSIST=1，不覆蓋根目錄feature指標。

## 2. 自動驗證（正式程式實作後才執行）

```cmd
"D:\os_final\.venv\Scripts\python.exe" -m pytest tests -q
node --test tests/*.test.cjs
```

預期全通過；依環境記錄真正skip，不以固定舊測試數量當成功標準。原identity-ui測試對「我是老師／我是學生」的舊文案斷言須依新規格改成實際角色連結與可操作語意，不能刪掉POST／CSRF／權限檢查來消綠燈。

新增驗證應使用正式渲染HTML和真瀏覽器，涵蓋所有頁族、唯一main／DOM掛點、title escaping、Google及test_password fixture、動態結果／錯誤、CSS載入與hidden／disabled。草稿正常home→返回（BFCache及非BFCache）、複製、兩堂與pending分離須有行為斷言，不只檢查原始碼字串。

## 3. 隔離人工環境（先完成本機設定）

- 使用新013專用QA路徑／cookie與獨立測試DB。可從既有隔離QA用SQLite一致性backup複製以保留測試教師與講義，來源只讀、不複製成日常DB、不直接用檔案copy處理運行中的DB。
- 此新環境只在implement階段準備，plan未建立或修改任何DB；不得用007「清空開發DB」規則刪除現在資料。
- 沿用既有Google Web／Picker client及token加密key，不下載替換。先在同CMD設定原本的GUIDED_NOTES_SECRET_KEY、GUIDED_NOTES_GOOGLE_WEB_CLIENT_SECRETS、GUIDED_NOTES_GOOGLE_TOKEN_KEY_FILE等本機環境變數；Picker沿既有API key／app id，憑證不貼聊天室。
- 設定GUIDED_NOTES_CLASSROOM_MODE=1、GUIDED_NOTES_DATABASE到新QA庫、PUBLIC_ORIGIN與原回呼為http://127.0.0.1:5000及/auth/google/callback、HTTPS=0。013專用cookie須以測試啟動設定覆寫SESSION_COOKIE_NAME，避免與其他QA共用；現有config不讀取任意COOKIE環境變數，不發明不存在的設定項。專用啟動helper留implement建立且放ignored tmp。
- 若要用原Cloud回呼5000，先停止自己舊QA服務；不要改client回呼或任意殺掉其他聊天室進程。

完成上述設定後，正式應用的基本啟動命令為：

```cmd
cd /d D:\os_final\tmp\013-site-branding
set "PYTHONPATH=D:\os_final\tmp\013-site-branding\src"
"D:\os_final\.venv\Scripts\python.exe" -m flask --app guided_notes:create_app run --host 127.0.0.1 --port 5000
```

使用013專用cookie的人工驗收應透過後續專用helper啟動；此基本命令不會自動完成cookie隔離。若設定不齊，先修設定，不以空白DB重設Google資料解決。

## 4. 人工案例與預期（教師＋兩組學生）

| ID | 操作與資料 | 預期／證據 |
| --- | --- | --- |
| A01 | 未登入首頁，滑鼠及Tab／Enter走兩入口再回首頁 | 完整品牌＋你是？＋兩入口，無額外教學／互導；GET不啟動授權 |
| A02 | 教師Google成功、取消、失敗／重試、切換及登出 | 官方按鈕外觀與原POST＋CSRF；原教師歸屬及錯誤保持，沒有學生捷徑 |
| A03 | 我的課程、長課程名、總覽、講義與課堂管理 | 新品牌／原分層布局與返回；不出現課堂／課程刪除功能 |
| A04 | 雲端選檔及貼連結、選分頁、自訂／沿用名稱、預覽及確認 | 原課程／版本與全文不變，只有原需授權時才啟動 |
| A05 | 無效組號、錯課堂碼、連線失敗 | 標籤／範例一致，原輸入與必要錯誤可見；組號仍1–999及第N組 |
| A06 | 同瀏覽器兩堂、原生複製、關原頁／最後頁、教師登入登出 | #17原堂原組／在線去重與5秒目標不變，記實際延遲與瀏覽器 |
| A07 | 未送草稿，隱藏、home→back、F5、BFCache／非BFCache、storage失敗 | 有效原堂原組原活動文字不靜默遺失，容量失敗可留頁；不放寬pending作用域或複製頁繼承 |
| A08 | 草稿與pending同時存在；重新加入先取消再確認，切活動、關課F5 | 原key／payload保持、不自動送；取消保留、確認只清本頁；終態不重讀保護資料 |
| A09 | 兩獨立瀏覽器／兩組單題與題組先後提交，教師結束 | 全文／階段、順位／勝組及原字串不變；提示外觀清楚，不冒認#18新狀態已實作 |
| A10 | 原活動／關課歷史進回填預覽、覆寫拒絕／同意、回讀及恢復 | #19原堂／版本／返回與#20台北分鐘保持；真寫入只用副本且先明確確認 |
| A11 | 授權失效／取消、來源變動、權限不足、未知／部分失敗 | 必要警示及接續不被刪，受控故障與自然／真Google證據分開 |
| A12 | 所有頁族320／390／768／1366、長題目／長英文／特殊符號 | 品牌與操作不截斷，頁面無橫向溢出，表格自身可捲動；錯誤不僅顏色 |
| A13 | 全鍵盤走入口／側欄／表單／確認取消／局部捲動／復原 | 可辨識焦點與正確label／aria，沒有不可達操作或巢狀main |
| G01 | 管理者盤點主Web與Picker實際project／Audience／發布／驗證 | 依project去重，記原值與未變設定；未讀即not_checked |
| G02 | 只改目標名稱，核對保存／驗證／發布，再測三種flow | 每階段與每flow實際呈現留證；等待外部即未完成，不換client／scope |
| G03 | 變更失敗／在審禁止編輯／需要新網域／隱私頁 | 按契約停止擴張，保留原設定／資料；復原狀態及外部待辦如實記錄 |

A10若本輪只驗預覽，實際寫回分支仍待做或引用有明確版本且有效的回歸證據，不泛稱整段新執行。Google不可只用mock聲稱品牌已生效。

## 5. 證據與完成條件

每項記執行者／版本／日期／頁面／資料代稱／預期／實際／失敗及重驗；不同瀏覽器尺寸與外部flow分開。正式截圖先遮機敏資料，不上傳OAuth query或私有JSON。靜態mockups的四張舊截圖只作方向證據。

站內可完成與Google外部待審分開報告，SC-006未過不將整體Issue15全部結案。必須另跑analyze／converge、核對新圖與程式，再開PR互審。所有本輪未執行的測試與人工案例維持未完成，沒有預填通過數字。

## 2026-11-28 當前啟動與補驗

前述 A 段未實作說明為歷史。現在沿用本分支（已合入 master 788772a 的 #18、014 及一般草稿），不要切回根目錄 a8c7b8f。先在舊 5000 視窗按 Ctrl+C，再於 CMD 執行：

```cmd
call D:\os_final\tmp\start-qa-013-branding.cmd
```

重啟是為載入本次後端路由與新軟刪表，沿用同一專用 QA DB 及原授權，不重建資料。瀏覽器開 http://127.0.0.1:5000/ 。

本次優先補驗 A07／A08（一般未送文字的隱藏、F5、回首頁再返回、與 pending 同時存在），然後按 parallel-integration.md 的三項檢查教師送答清單、指定版本刪除與預覽標示。T023 尚未執行的兩堂兩組與實際 BFCache 證據保持待辦。Google 名稱已保存且登入頁已觀察；再補 Sheets／Picker 的新名稱、取消／錯帳號與返回。不要為了看到授權畫面刪 token 或擴大權限。
