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

## 2026-11-28：整合 PR26／Issue18

使用者授權一次融入同學已完成的#18。從本分支6562581合入PR26 f300a0b，雙方基底master a8c7b8f；唯一文字衝突是shared-requirements兩份追加紀錄，完整保留。前述「保護三檔不變」只描述A段，已被本次授權的整合取代，不再作為當前狀態。

審查同學差異：後端只為已驗證題目回傳invalid_item_ids，仍用strip驗空、原字串保存；前端以題目／活動／組／operationScope及當次attempt防晚回清除新操作。未知結果保留原key與內容，A1衝突阻止新提交／重試，仍沿用#17重新加入。未發現阻止本機整合的程式問題，這不是GitHub正式approve或人工驗收。

本分支額外將student_room接入共用品牌底板，保持原DOM／CSRF／page protocol與兩個腳本順序；移除未保證草稿保存的一般首頁捷徑，明確重新加入與終態返回入口保持。普通首頁返回與新草稿adapter仍待審／實作，不代勾T017–T023。Google真設定不操作。

### 本機重新執行結果（非沿用同學回報）

- 完整Python：628 passed、1 skipped、98 subtests passed，112.61秒，退出碼0。Windows POSIX跨時區測試仍略過。
- 完整Node：95 passed，0 failed／skipped，退出碼0；包含欄位驗空、題組缺答、原文、未知結果、原樣重試、A1衝突、晚到201／409、新活動與#17分頁／重新加入回歸。
- 新增正式學生HTML整合測試：新品牌、唯一main、page protocol／CSRF、必要DOM及腳本先後；已包含於上述628，不重複加總。
- 隔離Chrome158.0.8127.37：13頁×四寬度共52組，2項鍵盤、2項正式學生送答介面檢查通過。實際走數字組號加入、正式受理端點；空白紅字可見、aria-invalid／describedby／首欄聚焦、按鈕仍為提交；成功後僅本題顯示答案已受理與重新提交，全域message不殘留受理文字。
- [學生正式頁390px](implementation-evidence/student-390.png)及layout-check.json已更新。本套使用合成Google、recorded Sheets、臨時DB，不是真Google或真人兩組驗收。首次Chrome與sandbox內服務無法互連，未視為產品失敗；將受控服務與瀏覽器置同一執行環境後完整重跑成功。

PR26的A1更新時序圖仍待同學複核；教師加兩組、受控回覆遺失的真人操作、真Google及本功能草稿返回尚未完成。Issue15、Issue18不關閉；本次只保存本機整合提交，不push或合併master。

### 本聊天室後續人工驗收

使用者已依3f55492逐項完成本次18案例並回報通過，含12一般及6受控異常；[逐案紀錄及限制](manual-acceptance.md)。此更新取代前述本輪人工完全未執行的歷史狀態；不將18案例擴張為全部規格矩陣、草稿返回、Google改名或圖審完成。原自動結果不重複計數，未修改產品程式，文件更新無需重跑全套。

## 014後續鎖定與確認整合

master已同步至788772a（含PR26交付）；本輪使用者接受未知鎖定／確認後改答並回報同學核對，因此將獨立014提交4b727db整合至本分支。原#18未知可編輯規則已加新版優先說明，舊21人工案例是舊規則歷史，不當成本次真人已驗收。

014獨立版完整Python621＋98子測試、Node104通過，1Windows POSIX skip；受控Chrome7組真模板／真受理與F5／新改答檢查通過。詳細命令、三圖及證據見specs/014-submission-confirmation/。#15普通草稿保存／home返回、Google品牌、其餘原任務未代勾。014人工仍待使用者操作。

品牌整合版另跑tests/integration/test_site_branding.py 7 passed（1.27秒）、完整Node104 passed（480.32毫秒），再以本分支來源啟動014隔離服務並重跑Chrome7組檢查通過；evidence/pending-390.png已更新為整合品牌頁。這是整合版的相關回歸，不冒認再次跑完整628 Python，也不把受控Chrome當真人。#15修改保留，無DB／Google設定變更。

後續使用者在875d0c9逐一完成014人工6案例並回報通過，包含429／503／A1三種子情境，詳specs/014-submission-confirmation/manual-acceptance.md。014人工不再待執行；#15的一般未送草稿返回與Google品牌仍未完成，原任務不代勾。本次只保存文件，不push或合併master。

## 本輪一般草稿實作

使用者再次指定implement，品質requirements.md16／16通過，無extensions hooks；程序限定feature為013、NO_PERSIST=1，不改根目錄指標。新增student-view-drafts.js，白名單context／items、512KiB UTF-8界限、記憶體與sessionStorage、合法scope延續／home意圖的未送文字fork、清除範圍及保存失敗阻止home。student-room在input／清DOM／pagehide前保存、原驗權及快照後復原；014唯讀pending不capture，不改原key／body／資格協定。

新增8項草稿模組測試先8失敗，實作後完整Node112通過；正式HTML7項通過（1.45秒）。Chrome158停用BFCache模式，正式Flask／原tab API／暫存DB與合成Google／Sheets，10組草稿案例通過，見implementation-evidence/drafts-cache-disabled.json。回首頁後pagehide會再保存曾清掉home標記，已修正並加測；測試工具補新文件載入等待、Window回傳值不序列化及新增分頁導覽等待。教師關課fixture曾漏CSRF遭403，補帶原CSRF後通過，未放寬產品安全。

學生API未直接含import ID／版本，以固定活動及題目快照維持原版本關聯；圖／模型／契約已同步此實作映射，CLI重繪另記。尚不將BFCache實際命中、使用者人工或Google外部呈現記為完成。

## 2026-11-28 本輪整合與外部品牌現況

一般草稿可測增量已提交 `266cfa3`。Chrome 158.0.8127.37 再以允許 BFCache 配置完整執行 10 案例通過，證據為 implementation-evidence/drafts-cache-enabled.json；兩種配置的 `bfcacheActuallyObserved` 均為 false。可證明實際非 BFCache 返回、F5、複製、兩堂、容量失敗、pending 隔離與關課清除，不冒稱實際 BFCache 命中或真人通過。

另一對話 15 檔修改已整合，來源 root master a8c7b8f，根目錄原稿未變。完整 Python 修正公式提醒後 629 passed、98 subtests passed、1 Windows POSIX skip（138.81 秒）；新增可重跑資料相容測試後，相關刪除／預覽／結算 26 passed（11.52 秒）；完整 Node 114 passed。後者不是額外完整 Python 630 項的執行證據，不相加。詳 parallel-integration.md。

正式 HTML 受控 Chrome 再跑 13 頁×四寬度，共 52 組，2 鍵盤與2學生提示通過；教師歷史逐次送答表實際載入，表格局部捲動。更新 layout-check.json、講義／回填／學生截圖；Codex 已目視講義長名稱與刪除版本按鈕截圖。僅使用合成／暫存資料，5015／5016 測試服務於取證後停止，不停止使用者的 5000 服務。

真 Cloud 專案 P1 名稱已只改為「超級有料的搶答系統」，儲存後重載核對；Audience 仍外部／測試，未改 client／scope／發布／測試使用者。獨立瀏覽器從老師登入入口到 Google 輸入帳號頁，已實見新名稱，沒有輸入帳密或授權。Sheets／Picker 外部名稱、取消／錯帳號及返回仍待驗收；見 google-branding.md，不把名稱保存當三 flow 全部完成。

requirements checklist 16／16 狀態不變；未改 reviewer checklist。after_implement 檢查無 .specify/extensions.yml，無後置 hook 可執行。T017 新草稿圖同學複核、T023／T029 剩餘真人、T026／T027 真 Google、T030 最終互審與交付仍保留未完成；不 push、開 PR、合併 master 或關 Issue #15。

## 整合新版10案人工完成

使用者於 `ca33c48` 依本聊天室逐項執行追加10案，全部回報通過；詳 manual-acceptance.md 的 N01–N10。涵蓋 F5／home／隱藏草稿、pending 分離、兩堂及重入／關課、兩組逐次送答、單版本移除、文字／公式預覽及 Sheets／Picker 名稱、取消、錯帳號與返回。雲端選檔初因同 CMD 缺 API key 未通過；安全診斷定位後由使用者補入並重啟，後續兩個 Google 案例另明確回報通過。沒有保存金鑰或改產品憑證規則。

本段更新「剩餘10案真人尚未執行」的歷史狀態，不擴張為全部規格矩陣完成；實際 BFCache 命中、新草稿圖獨立複核與最後交付仍需分開處理。這次只補文件，本輪無新產品程式修改，不重跑已通過全套。未 push 或關 Issue。

## 最新master與合併前檢核

使用者後續明確回報同學已覆核圖並要求開PR、判斷可行直接合併。fetch／API核對最新master為788772a，本分支已完整包含，沒有落後或衝突。以本分支重新執行完整回歸：630 passed、1 skipped、98 subtests passed（130.76秒）；Node114 passed、0failed（481.81ms）。這是新一次完整結果，取代先前629＋相關26的最終總數，但不刪歷史紀錄。未改產品程式、真授權、雲端來源或根目錄未提交修改。

同學新增草稿圖複核不再待回報；姓名與獨立紀錄仍未提供。需求覆蓋19／19、analyze兩個文件狀態／範圍問題已修正；converge追加T033後完成，再只讀核對無核心程式缺口，詳delivery-review.md。33任務交付工作已完成，各種未實際執行的取證限制仍明列，不把它們變成通過案例。遠端PR／合併結果另以GitHub狀態為準。
