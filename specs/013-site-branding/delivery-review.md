# Issue #15 交付檢核

2026-11-28，Asia/Taipei。基底為 fetch 及 GitHub API 雙重核對的最新 master `788772aa642feff15a6782a347ef915aa1eb4727`（PR26／#18）；本分支在交付前為 `d155ee5`，相對 master 落後0、領先14，已包含 master，無須重複 merge／cherry-pick。未整合尚未合併的 CSV 匯出分支，未操作其他聊天室工作目錄。

## 授權與互審來源

使用者要求統一最新 master 與 Issue15、補齊交付、上傳 PR，並明確表示「同學已覆核圖，判斷可以的話能直接合併」。記為新增草稿圖的同學複核已回報；姓名、獨立審查紀錄未提供，不補造 GitHub approve。這次 PR 可直接合併的授權來自本聊天室使用者，不冒稱有另一帳號的正式 PR review。新 OpenSpec 確認未回報，保持原狀。

## 交付內容與需求對應

| 來源 | 實作／不變量 | 證據 |
| --- | --- | --- |
| FR001／002、SC001 | branding context、site 底板、首頁「你是？」與兩入口，正式 HTML 統一品牌 | test_site_branding.py、正式頁版面、原人工01／N01–N10走訪 |
| FR003／009、SC003 | 一般 home、F5、隱藏恢復未送草稿；#17驗權後套用固定活動快照，不搬 pending | student-navigation-drafts、student-room 系列、受控草稿兩次各10案、人工N01–N05 |
| FR004／006、SC002 | 教師工作區／notes／學生頁共同風格與原堂活動返回；長表局部捲動 | 13頁×四寬度52組、結果入口與 workspace 回歸、人工N06–N08與前輪版面 |
| FR005 | 原半形數字1–999、「第 N 組」、加入欄位冒號與範例 | 數字組別、加入與權限回歸，前輪人工04、N05／N06 |
| FR007／008、SC004 | 必要覆寫／刪除／授權／恢復警示、焦點、原 aria 與 CSRF；Google 官方按鈕例外外觀 | 原18案、014六案、N04／N07／N08、2鍵盤＋2提示及完整回歸 |
| FR009／010、SC003 | 原字串、順位／勝組、版本、回填與台北分鐘時間保持；014未知先鎖原答案並確認 | Python／Node完整回歸、014六案、N04／N06／N08；來源實際寫回的既有證據不當本輪新寫入 |
| FR011／012、SC006 | P1 主Web／Sheets／Picker同專案只改品牌，外部／測試狀態不變 | google-branding.md：Console儲存重載、Codex實見登入名稱、人工N09／N10 |
| FR013／SC005 | 規格、三圖CLI PNG、分段提交、同學圖複核、教師兩組正常／異常人工 | diagram-review.md、本聊天室最新圖複核、manual-acceptance.md及014人工 |

另一對話的追加範圍另有使用者明確授權：教師逐次送答與組別摘要、單講義版本軟刪、預覽文字去前綴。它超出原013純呈現範圍，不能假裝原始規劃就有；詳 parallel-integration.md。單版本新表以既有 init_schema 可重跑初始化，保留原資料、授權與歷史。teacher submissions 僅教師可見、受理順序不是重新計算正式順位；公式提醒與覆寫同意仍保留。

## 本次合併前實跑

在013 worktree，`PYTHONPATH` 限定本分支 src；臨時測試 DB，未清空日常或驗收資料。

```text
python -m pytest tests -q
630 passed, 1 skipped, 98 subtests passed in 130.76s

node --test tests/*.test.cjs
114 passed, 0 failed, 0 skipped（481.81ms）
```

先前同一產品程式的受控 Chrome158 正式HTML52尺寸＋2鍵盤＋2提示、兩配置各10草稿案通過；其後僅文件修改，沒有為湊數重跑。使用者追加 N01–N10 全部通過，014 六案與原18案及補測亦分開記錄，不相加冒稱新的完整矩陣。根據新增驗收，無需額外刪除授權或對真 Sheets 再寫一次。

檢查134個相對 master 變更檔案：未發現 Google API key、GitHub token、refresh token、私鑰模式；無私有 client／token JSON 被追蹤。截圖使用合成資料。機敏掃描是模式檢查，不宣稱形式化安全證明。`git diff --check` 通過；未新增依賴或變更套件鎖檔。

## Analyze／Converge

1. 兩者皆依程序限定 `SPECIFY_FEATURE_DIRECTORY=specs/013-site-branding`、`SPECIFY_FEATURE_NO_PERSIST=1` 執行 prerequisites，未改根 feature 指標。不存在 extensions.yml，無前後 hook。
2. Analyze 唯讀核對13 FR、6 SC、15使用者情境及32原任務；需求覆蓋19／19（100%），無未映射原任務、無新增critical／high。兩項medium：文件仍稱草稿圖／真人未完成；追加單版本功能須明確說明範圍例外。先輸出結果，再由使用者交付授權進入文件修正，不在唯讀階段改檔。
3. Converge 核對程式、6項憲章及既有任務，無缺失核心功能；1項partial文件交付缺口，僅在tasks尾端追加Phase8 T033，未在converge改寫規格、計畫或程式。其後交付實作階段同步文件與本紀錄，完成T033。
4. 修正後再次只讀比對：共同品牌／導覽、草稿與014邊界、Google狀態及追加範圍都有對應，無剩餘需要補程式的missing／partial／contradicts／未授權unrequested事項。Converged；第二次不再寫空的Convergence區段。

## 憲章與限制

需求／雙組確認按原紀錄、不補新確認；三類圖與PNG在實作前產出並依差異重繪，最新同學圖複核以使用者回報留證。Google仍線上讀寫、沒有改成本地xlsx；動態辨識、RAW原文、回讀／恢復、機敏保護、AI測試＋真人、文件一致性皆依上述證據核對。

- Chrome允許BFCache測試未實際命中，停用與允許配置皆走合法恢復路徑且通過；同文件／記憶體恢復另有模組與生命週期測試。不把「允許」寫成「命中」。此為瀏覽器取證限制，未發現產品失敗，不以放寬no-store或安全規則取得綠燈。
- Windows略過的POSIX真跨時區案例未在本輪重跑Linux；#20原交付另有Linux證據，本輪無時間程式變更。
- Google品牌未切正式發布、未做資料存取驗證或故意還原名稱；目前Console顯示測試狀態無需品牌驗證。失敗復原策略已核對、未發生不冒認執行。
- 真人由使用者操作並回報，未取得每案截圖或完整封包；自動、真人與Google外部證據分開記錄。

以上限制如實列於PR，不作已執行的測試。合併前判定：無已知阻擋缺陷，使用者授權可直接合併；PR建立後仍須確認遠端head／base與檢查沒有變更或失敗。合併結果以GitHub最終狀態為準。
