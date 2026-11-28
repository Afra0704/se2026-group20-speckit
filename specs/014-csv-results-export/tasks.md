# 014 教師匯出單場活動結果 CSV

依據 [規格](spec.md)、[計畫](plan.md)、[資料模型](data-model.md)、[下載契約](contracts/results-csv.md)及[驗收指南](quickstart.md)。

## 第一階段｜準備

- [x] T001 核對 #27 分支基底 `788772a` 與三張已審圖，依 `specs/014-csv-results-export/quickstart.md` 跑既有結果、課堂與回填基線，將版本、環境、命令和結果寫入 `specs/014-csv-results-export/validation.md`。

## 第二階段｜共同基礎

- [x] T002 依 `src/guided_notes/quiz/settlement.py`、`src/guided_notes/activities/teacher.py` 核對原活動的固定題目及正式結果，將有作答、無人作答及結算缺漏的測試資料組裝於 `tests/integration/test_classroom_results_csv.py`。資料限制為「依題目 ID、原順序與原小題 ID／標號形成題目結構」。
- [x] T003 在 `tests/contract/test_results_csv.py` 建立下載入口契約測試，覆蓋匿名、只有學生資格者（含偽造教師標頭）、非原教師、原教師，以及原教師在同一瀏覽器另有學生分頁時仍可下載。成功檢查附件、媒體類型、UTF-8 BOM 及 no-store。新增路由前證明新案例未通過。

## 第三階段｜US1 教師下載選定活動的正式結果（P1）

對應 FR-001、FR-007 與 SC-002 的歷史下載範圍。獨立驗收原教師選擇兩場同名已結算活動，核對附件活動 ID。關課、移除講義及重用課堂碼後仍可存取原場。

- [x] T004 [US1] 在 `tests/integration/test_classroom_results_csv.py` 補同名活動與目前／歷史選擇，驗證原教師關課、移除講義及同碼重用後仍下載原版本。
- [x] T005 [US1] 在 `src/guided_notes/quiz/results_csv.py` 組合既有 require_teacher、requested_activity 與 owned_classroom，核對活動原教師及 CLOSED 狀態，在同一唯讀快照擷取活動脈絡和正式結算。遵守「由授權關聯讀取，上下文不依靠前端或講義清單」及「校驗版本、活動、題目與結果的一致性，無新儲存」。
- [x] T006 [US1] 在 `src/guided_notes/quiz/results_csv.py` 建立固定欄位的基本單題輸出與安全序列化，再於 `src/guided_notes/quiz/activity_routes.py` 接上教師專用 GET 入口，依契約回傳單場 CSV 附件、安全檔名、UTF-8 BOM、CRLF 與 no-store。尚未涵蓋的資料形狀拒絕輸出，US2 補齊題組與空題。
- [x] T007 [P] [US1] 在 `tests/classroom-results-csv.test.cjs` 以兩場同名結果測 CSV 按鈕綁定活動 ID、只對 settled 啟用，且與原 #19 回填入口並存。
- [x] T008 [US1] 在 `src/guided_notes/static/classroom.js` 接入所選已結算場次的下載入口，使用保留原始回覆的 fetch，驗證 CSV 媒體類型，建立並釋放暫存 URL。跑 T003、T004、T007 驗收可下載的最小版本。

## 第四階段｜US2 教師核對答案、順位及空題（P1）

對應 FR-002～FR-005、SC-001～SC-003。獨立驗收解析單題、題組及無人作答的附件，逐列比對原結算及真實 Excel 開檔所需表示。

- [x] T009 [US2] 在 `tests/integration/test_classroom_results_csv.py` 測每組有效提交 × 小題、主動改答、原樣重送、無人作答題及整場無提交。先下載原活動作基準，再於受控來源修改、重新匯入新版、改變在線組別後分別下載原活動，核對同一結果版本的答案、小題、列順序、順位及勝組。另驗證缺漏、不一致或重複資料會拒絕整份。
- [x] T010 [P] [US2] 在 `tests/contract/test_results_csv.py` 用 CSV 讀取器核對 14 欄、中文、逗號、引號、長文、多行、前後空白、公式樣式文字、前導空白及 Cc／Cf，並測異常檔名不得進標頭。
- [x] T011 [US2] 在 `src/guided_notes/quiz/results_csv.py` 實作「按固定題目位置 → 舊順位 → 原小題順序投影」。套用「每題／組別一筆，取原已結算 group_id、group_name、rank 和 items。以結算 unit.winner_group_id 辨認勝組。」只有無人作答題可用空組別、答案與順位。已作答組別應含完整小題集，遇重複或缺漏、勝組不在該題組別、無勝組與結果欄位不一致時，整份拒絕。
- [x] T012 [US2] 在 `src/guided_notes/quiz/results_csv.py` 依 `specs/014-csv-results-export/contracts/results-csv.md` 使用標準 csv writer 產生固定 14 欄，保護可控文字並保留原值。重跑 CSV 契約與資料整合測試。

## 第五階段｜US3 未授權、未結算或下載失敗可辨識（P1）

對應 FR-006、FR-007、SC-004。獨立驗收直接失敗請求無附件，結算恢復後重驗權，切換活動後的晚回不觸發下載。

- [x] T013 [P] [US3] 在 `tests/contract/test_results_csv.py` 補 PREPARING、LIVE、pending、unavailable、無效活動、資料不一致及忙碌。確認拒絕不含附件，且無權時不觸發恢復。
- [x] T014 [P] [US3] 在 `tests/integration/test_classroom_results_csv.py` 用受控案例核對 pending 恢復發生於唯讀交易外，恢復後權限改變時下載被拒。
- [x] T015 [P] [US3] 在 `tests/classroom-results-csv.test.cjs` 補連按、非 CSV 成功回覆、網路或 JSON 錯誤、重試、晚到回覆及暫存 URL 釋放。
- [x] T016 [US3] 在 `src/guided_notes/quiz/results_csv.py` 完成狀態錯誤與既有 try_pending 整合，只在已授權且 pending 時恢復，最終唯讀快照重新驗權。依 `src/guided_notes/quiz/activity_routes.py` 契約保證未準備好及異常錯誤無附件。
- [x] T017 [US3] 在 `src/guided_notes/static/classroom.js` 以「畫面選取活動 ID、頁面世代及嘗試，防止晚回及連按」，加上下載中、失敗重試及選擇失效保護。完成後重跑 HTTP、整合與教師面板測試。

## 第六階段｜整體回歸與交付

- [x] T018 [P] 在 `README.md` 與 `specs/014-csv-results-export/quickstart.md` 補實際下載入口、固定 14 欄、有效作答與空題、Excel 原始檔的安全表示及限制。
- [x] T019 依 `specs/014-csv-results-export/quickstart.md` 執行完整 Python／Node 回歸與一位教師、至少兩組學生、Excel 開檔驗收，核對 #17～#20 與兩份測試講義的流程。將版本、日期、執行者、預期與實際寫入 `specs/014-csv-results-export/validation.md`。
- [x] T020 [P] 對照 `diagrams/014-csv-results-export-component.puml`、`diagrams/014-csv-results-export-class.puml` 與 `diagrams/014-csv-results-export-sequence.puml` 和實作，必要時重繪並取得組員複核，在 `specs/014-csv-results-export/diagram-review.md` 記錄圖、程式與驗收證據。
- [x] T021 在 `specs/014-csv-results-export/validation.md` 彙整 Analyze、Converge 及組員互審，追溯 FR-001～FR-008、SC-001～SC-005。保留未驗收項目，準備關聯 #27 的交付摘要。

## 依賴與執行順序

`Analyze → T001 → T002 → T003 → US1 → US2 → US3 → (T018 → T019)／T020 → T021`。US1 先提供可下載的最小路徑，其附件使用已授權的正式結果及契約表頭。US2 擴充列規則與 Excel 文字安全，US3 完成可恢復失敗及前端競態。US1 成功路徑自始仍須拒絕未授權及不合法狀態。

- US1 的教師面板測試 T007 可與後端 T004～T006 並行，T008 等下載契約和路由備妥。
- US2 的 T009 與 T010 可並行，T011 和 T012 依序修改同一個服務。
- US3 的 T013、T014、T015 可並行，測試備妥後可分開實作後端與前端，再跑整合。
- 整體驗收 T019 使用已定稿的驗收步驟，可與圖表對照 T020 並行。

## 實作策略

先驗收 US1 的教師授權與正確場次，作為本機 MVP。再逐列驗收 US2 和各類失敗的 US3。完成全部故事、真人驗收與互審後才交付。

## 2026-11-28 整合版驗收進度

最新master5992e8d＋PR28e13a3cf已整合於5288ecb，最新文件82a441a；635 Python＋98子測試、117 Node通過，Windows POSIX 1 skip。C01–C08人工8／8與Excel原始檔已驗收，版本與逐案限制見manual-acceptance.md。T019保留未勾：本輪混合講義含單題／題組，但未另測第二份純單題或移位講義CSV；T020原作者最新整合版複核未回報，T021最終收斂交付未執行。不能因部分工作完成就代勾整項，也不重做已通過8案。

## 第七階段｜Convergence

- [x] T022 依 Constitution VI／SC-005（partial）同步最終版型回歸、8案真人與Excel版本、三圖程式對照及需求覆蓋，記錄使用者授權的新PR取代舊PR28／直接合併與Issue27結案順序；補齊交付文件並保留證據限制，不將另一版型自動驗證寫成人工通過。

## 最終交付狀態

使用者明確要求發新整合PR取代舊PR28，並確認檢核通過直接合併後關Issue27。原「兩份講義未補回歸」已由single／moved兩種版型的完整匯入至CSV自動流程補足，人工仍只宣稱混合講義8／8。T019採完整回歸＋真人／Excel＋其他版型自動證據，不冒認兩份真來源均人工操作。T020原三圖組員審查沿原回報，Codex已核對整合後圖對碼，產品設計未變、無需重畫；不冒稱原作者批准新PR。

T021／T022的最終需求／憲章／analyze／converge、證據與限制已列delivery-review.md，637 Python＋98子測試與117 Node通過，1 Windows POSIX skip。沒有程式補做缺口，外部PR／關閉結果以GitHub實際驗證為準。歷史進度段落保留，不再當現在狀態。
