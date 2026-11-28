# 013 UI Presentation Contract

## C-UI-01 共用文件與品牌

- 新`branding.py`提供固定品牌、用途標題與字詞，註冊為所有模式可用的Jinja context；不可查授權／資料、不用request覆寫品牌。
- `site/base.html`提供head、title、styles、body、scripts blocks，不產生第二個main。workspace／notes／activities底板保有原body布局與main。
- title：必要頁面用途或課程識別＋「超級有料的搶答系統」；文字escaped；片段不新增doctype／title。
- 品牌替換只作用於產品識別，不替換來源題目、使用者課程名、歷史事實、package或API值。

## C-UI-02 頁面與模式

| 模式／頁面 | 行為 |
| --- | --- |
| Google＋CLASSROOM_MODE正式 | 角色首頁、教師登入／工作區、學生加入／課堂及全部notes |
| test_password測試模式 | 品牌context仍可用；保留測試專用教師入口，不對正式模式重新開放帳密 |
| 非CLASSROOM_MODE保留模板 | 統一可見品牌，不刪路由／變角色契約；不把其舊組名範例當正式數字組號規則 |
| results等片段 | 保留原容器掛點，不新增整頁導覽 |
| JSON／非HTML | 保留原碼／欄位／status，不注入品牌HTML |

正式HTML靜態清單及路由fixture要涵蓋inventory中的每一族，不以全檔Guided Notes字串grep結果作唯一驗收。

## C-UI-03 DOM及腳本相容

以下為最小保留集合，實作前依實際模板補完整manifest：

| 範圍 | 必須保留 |
| --- | --- |
| 唯一main | data-role、data-csrf、data-course-id、data-classroom-id、data-page-protocol的既有含義 |
| 學生加入 | join、join-group、join-group-error、message與code／group_name表單name |
| 學生課堂 | state、message、room-content、activity-title、questions、results、access-notice、closed-notice、recover、rejoin |
| 教師課堂 | selected-activity及其data值、create-activity、activities、catalogs、close-room、classroom-groups、results及現有dialog |
| 匯入 | import-flow、import-toggle／menu、link-import、preview-form、confirm-import及原flow／revision資料 |
| notes | 原preview_id、operation識別、逐格覆寫欄位、csrf、來源／版本／return_to及recover form action |

`quiz-submission.js`必須先於student-room／classroom；`student-view-drafts.js`載於student-room之前，不能改QuizSubmission全域API。module／defer與notes.static endpoint保持。條件querySelector要保留null guard，不把導覽片段插到main之前變成錯的query目標。

## C-UI-04 CSS與可及性

- site.css：reset、tokens、typography、ui-button／secondary／danger、ui-card、ui-field-error、ui-feedback、ui-connection-status、focus。
- 角色CSS：sidebar／banner／room／question layout；question-text保留white-space與overflow-wrap。
- 載入site→角色→功能；先刪舊CSS重複全域主題再接新樣式，不靠最後覆蓋硬編碼規則。
- `[hidden]{display:none!important}`、disabled不假裝可送、checkbox尺寸與label關聯不變；不得全域overflow-x:hidden遮住按鈕。
- 320／390／768／1366：完整品牌換行、grid/flex child可縮、長題目不中斷；表格有可鍵盤操作的自有捲動容器，頁面本身不溢出。
- focus-visible清楚，錯誤不只靠紅色；原role=status／alert與aria-live保持；#18負責各題error id及aria-describedby的行為與時序。
- Google登入按鈕沿官方外觀，不能被ui-button主題強制染成深綠；不改原POST＋CSRF。

## C-UI-05 導覽與業務不變量

首頁僅品牌、你是？、老師／學生入口。教師登入／學生加入回首頁，不互導角色。教師內breadcrumb與返回沿原課程／課堂／活動，notes返回原結果與選定activity保持；普通home不呼叫logout／revoke／clearScope。

既有批準覆寫、講義刪除、重新加入、未知回填、授權用途說明及來源重檢提示必須保留。單堂單活動、原全文／題組、順位／勝組、固定版本、#17分頁與#20分鐘時間不變。不得順便開放課程／課堂刪除。

## C-UI-06 #18檔案責任與交接

#15：branding／site底板／共用CSS、現有頁標題與導覽、student-view-drafts adapter及對student-room的生命週期class hook。

#18：QuizSubmission五類狀態、驗空、按鈕語意、原key／payload重試與accepted／failed回呼、每題提示位置。#15保留舊.student-field-error／.import-error與message掛點，提供.ui-*供#18後接。不先把全部訊息搬離原區域。

共享student-room.js按修改函式／區塊對照再合併，若#18已更新先從最新master核對，不丟棄任一分支。tasks含此交接核對，未獲對方回報不標已完成；不藉#15宣稱已修#18誤導按鈕文案。
