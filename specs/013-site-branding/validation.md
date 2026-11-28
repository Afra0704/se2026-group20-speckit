# 013 Specify階段檢核

日期2026-11-28（Asia/Taipei），基底master a8c7b8f。

- 依已解析spec-template章節建立規格。sequential現有最高012，使用013-site-branding與功能專屬圖名。
- 分支codex/013-site-branding，工作目錄D:/os_final/tmp/013-site-branding。只更新此worktree的.specify/feature.json，根目錄D:/os_final指標保持原狀。
- 13 FR、6 SC、4故事／15驗收情境，品質檢核16／16；Google同意畫面名稱依使用者明確回覆納入。
- 三張PlantUML PNG成功且格式／CRC與壓縮資料檢核通過；12個靜態HTML（含目錄）、4張Chrome實際截圖。尺寸僅代表靜態原型，不代表產品驗收。
- Google官方文件本日查核，來源與本專案待查狀態分列google-branding.md。未登入Cloud或讀憑證內容。
- 前後.specify/extensions.yml均不存在，無before／after hooks。
- 本輪未建立plan／tasks、未修改src／產品測試／DB／Google設定、未commit／push。沒有新執行產品回歸；不借用其他功能舊測試當本輪成績。

下一步：組員核對三圖與版面；審查者姓名、日期、OpenSpec新確認未提供保持待辦。審核後才進plan，並盤點各Google專案與外部品牌驗證／發布狀態。


## 2026-11-28 Plan階段完成紀錄

- setup-plan以程序限定SPECIFY_FEATURE_DIRECTORY及SPECIFY_FEATURE_NO_PERSIST=1執行，解析正確013 spec／plan／feature目錄；實際Git分支codex/013-site-branding，未切根目錄分支。
- git fetch唯讀核對origin/master仍a8c7b8f，與本分支0／0，保留#16／#17／#19／#20及全部未提交013文件。Issue15與18本日唯讀核對，均open，未發訊息或更改GitHub狀態。
- 依技能Phase0由兩個唯讀研究分工核對模板／CSS／草稿與Google品牌；未讀私有JSON／token，不操作Cloud。官方Google來源已查核，引用見research。
- plan.md、research.md、data-model.md、contracts/三檔及quickstart.md已建立；13 FR／6 SC均有對應契約與正式驗證群組。無未替換計畫模板或NEEDS CLARIFICATION；Cloud實況not_checked與#18實際交接待辦保持，不填假結果。
- 使用者已回報同學確認原版面與三圖並允許進plan，記本日來源；姓名／獨立紀錄未提供，OpenSpec新確認未回報。Google按鈕依使用者更正列沿官方既有外觀，不作新提案或重新審圖理由。
- 新草稿保存是原FR-003普通導航保留承諾所需，三圖已同步並CLI重新渲染、格式檢核通過；新增圖意尚待同學核對。
- 已檢查設計文件相對連結、控制字元、PNG結構與git diff --check。CMD路徑已核對為實際反斜線，不含tab／八進位轉義字元。
- 前後extensions.yml不存在，無before／after plan hook；已完成Phase1後停止，未產生tasks、未修改src／產品測試／DB、未執行app／真授權、未commit／push。plan中的命令與人工表是後續指南，未執行仍未完成。

### 進入tasks前交接

1. 同學補核對本輪新增草稿保存與pending分離圖意（原稿確認不代表新差異已審）。
2. 與#18核對student-room.js修改區塊、CSS hook及合併順序，不能覆蓋對方工作。
3. tasks需列正式頁與兩組人工、正常home返回草稿實證、Cloud專案盤點及品牌saved／verified／published／observed分段任務。
4. Google實際project／Audience／發布／驗證與三flow觀察仍待管理者實際操作；不是要求在plan階段變更Cloud或提供憑證內容。


## 2026-11-28 A段實作前檢核
使用者已授權先做獨立部分。Tasks32項依US分組；A段T001–T016與B段、Google及最終驗收分開。唯讀analyze核對13FR／6SC、15驗收情境與六項憲章：需求任務覆蓋100%，未映射任務0、critical／high／medium／low新增問題0；A段不依賴未審草稿圖，B段保留前置。分析本身未寫檔，此段為其後獲授權實作的交付紀錄。
requirements.md品質檢核16／16，無未勾custom checklist。before／after tasks／analyze／implement hooks均無extensions.yml設定。原型與人工／Google驗收不代勾。
### 本輪保護檔案SHA256
- src/guided_notes/static/student-room.js: `a336e6fbec828ae08420b64af3b0870ddca9814336826e77dd2b82431e0fc434`
- src/guided_notes/static/quiz-submission.js: `3c155014ef13bad502e58f6da0d58402ad503b13b26d1e0357da58df9ea80ce5`
- src/guided_notes/templates/activities/student_room.html: `c61f2ecc24a3a492a9f85da88c3c234ad5ec7a34c9d96fe3bbfb1ed16094fad7`


### A段基礎與入口／教師接線

新增6項正式HTML測試先重現5失敗／1既有JSON通過；接入後6通過（1.14秒），角色入口／Google登入原Node5項通過。舊首頁測試只更新新角色文案，保留CSRF／登入／權限斷言；相關Python19項通過（1.59秒）。T006依計畫在角色模板接線後驗證，不將尚未接模板時的不完整輸出當可測增量。

已完成branding.py無副作用context、site/base與共同style、首頁／登入／學生加入純呈現、教師workspace及notes底板／表格局部捲動。Google按鈕使用官方完整PNG，保留原POST＋CSRF，不為外觀改OAuth。CSS為尚未遷移的受保護學生模板保留classroom.css→site.css相容import，待#18整合再核對移除，不覆寫共享學生JS。

保護三檔SHA256均與實作前相同。Google名稱與真登入／授權、人工驗收、學生已加入頁／草稿／pending整合尚未執行；本輪不冒認全站品牌已完成。完整回歸與正式瀏覽器檢查另補實際結果。


## 2026-11-28 A段實作與自動驗證完成

第一個可測增量已提交f5c144a，保留規格／計畫／任務／分析與完整來源。A段T001–T016已完成；013人工環境準備T028完成，但完整真人／真Google／B段仍未完成。後續提交另保存版面精簡及證據。

### 實際結果

- 新增tests/integration/test_site_branding.py 6項正式HTML／CSRF／DOM／escaped課程名／JSON隔離測試：先5失敗1通過，再6通過。
- 完整Python首次624通過、1舊首頁文字斷言失敗、1Windows POSIX skip、98子測試通過；按已確認的新角色字詞更新該斷言，保留原安全／登入檢查。
- 修正後完整Python625 passed、1 skipped、98 subtests passed，117.26秒；Node完整90 passed，0 failed／skip。沒有把Windows skip當Linux真測試。
- 在完整回歸後，帳號區塊改用原生details／summary收合、刪除講義套用danger外觀；原data-identity、login-status、兩組POST／CSRF表單及必要授權狀態仍保留。針對此微調的相關Python40 passed（3.48秒）、身份Node5 passed；不是再跑全套或把重疊數目相加。
- Chrome158.0.8127.37，正式Flask模板／真HTTP、合成Google／recorded Sheets與暫存DB：12頁×320／390／768／1366共48組，無整頁水平溢出、唯一main及原hidden正確、表格自行捲動。另2項鍵盤：首頁Tab焦點順序及Enter進學生入口、Google帳號區塊可用Enter展開。未聲稱已完成全站人工鍵盤驗收。
- HTML錯誤頁以明確Accept:text/html取得真錯誤模板後顯示核對；原JSON錯誤契約保持，沒有為截圖改產品的內容協商。前期測試誤把JSON當HTML，已修正測試請求／表示方式。
- 瀏覽器工具初版將合成憑證放repo下遭原安全檢查拒絕，已改系統temp；未放寬產品禁止repo內憑證的規則。鍵盤工具補足原生Enter事件與前景焦點後通過，不用程式click冒稱鍵盤。

### 可重現工具與證據

acceptance-tools/layout-server.py與check-layout.cjs僅供受控驗證，測試登入捷徑只存在fixture入口，不進產品factory。README記錄兩CMD指令、固定127.0.0.1:5015、合成憑證與DB位置。implementation-evidence/layout-check.json記正式頁尺寸、標題、來源指紋及截圖。四張圖為合成資料，非真教師／講義授權成功畫面。

- [首頁](implementation-evidence/home-390.png)
- [老師登入](implementation-evidence/login-390.png)
- [工作區與長課程名](implementation-evidence/lectures-1366.png)
- [回填預覽](implementation-evidence/export-390.png)

T028已建立本機ignored tmp/start-qa-013-branding.cmd，來源013 worktree、專用cookie guided_notes_qa_013、專用DB tmp/qa-013-branding/qa-013-branding.sqlite3；首次只以SQLite一致性backup從先前隔離QA17複製，不改來源與日常DB。QA session key獨立，沿用原Google client／加密key，--check只核對路徑與隔離DB初始化並通過，未啟動5000、真Google流程或故障注入。

### 範圍與待辦

三個共享學生檔案SHA256仍等同實作前；未新增student-view-drafts.js、未改pending／重新加入或#18狀態機。已加入學生頁仍待B段統一品牌／導覽；其CSS由既有classroom相容import取得共用樣式，後續整合再清理重複載入。Cloud專案盤點、名稱改動／驗證／發布與真Google觀察尚未執行。人工A01–A13／G01–G03與全功能converge／互審保留未完成，不關Issue15、不push或合併。原有「本輪只規劃」及尚未實作文字是前一階段歷史，以此段當前進度為準。
