# 015 正式產品與舊入口退場契約

## 正式入口

`/`、`/teacher`、`/teacher/login`、`/student`、`/student/classrooms/<id>`、workspace及雙入口講義匯入保持。教師Google登入，學生課堂碼／數字組別；test_password只在明確TESTING可用，沒有獨立活動factory。

不再以CLASSROOM_MODE或GUIDED_NOTES_CLASSROOM_MODE切產品；舊環境變數未設／0／1均不開放舊流程。正式預設DB維持目前classroom-007.sqlite3，不用改檔名表示已升級。舊DB結構不能安全初始化時停止，不自動新建教師、搬授權或刪庫。

## 退場路由

下列獨立能力不再註冊成功操作，預期404，不重定向或重放POST：

- POST /activities
- POST /activities/<id>/start、/close
- POST /activity-memberships
- POST /activities/<id>/result-access
- GET /activities/<id>/state

清單依legacy-inventory.md與實作前路由manifest再核對；不是刪所有/activities路徑。錯誤回應不洩漏舊資料；一般HTML404可回首頁，API保持JSON，不假回成功或觸發OAuth。

## 保留共用路由與授權

POST /activities/<id>/submissions、GET /activities/<id>/results、GET /activities/<id>/results.csv保持；它們必須先依classroom_activities核對正式活動，再套原教師或本頁學生資格。舊獨立ID回ACTIVITY_NOT_FOUND，不進legacy fallback，即使其key曾經受理也不能利用冪等重播讀舊內容。

正式建立／開始／結束只走 `/teacher/classrooms/<room>/activities`及原start／finish。先知錯誤classroom或錯ID不繞過CSRF、teacher ownership或學生page token。CSV仍教師專用，歷史結果／回填仍綁原堂／版本，不接受舊membership_proof代換。

## 共用程式與schema

classroom.js仍被正式教師workspace引用，保留；可移除其已無正式模板引用的舊頁適配區塊，但需保留CSV／結果／回填與現有DOM hooks。quiz-submission、student-entry／room／drafts、identity／workspace／import-flow、time_views保留。teacher.py保留store_activity、驗證與固定快照共用部分。

grants仍供Google教師登入、auth_browsers引用；不整表刪。兼容欄位／空表只為讀取既有庫，不發行舊學生grant或獨立活動。舊cookie／session舊student索引不再被正式驗權讀取，不對所有sessionStorage做clear；清理舊cookie不得刪正式#17 page／pending／草稿資料。

## 啟動與測試契約

啟動順序為：明確配置／schema檢查→偵測遺留獨立資料，必要時停止提示清理→原正式初始化與恢復。不能在偵測前執行recover_pending或修改舊結算。維護入口可在app無法啟動時唯讀盤點，不會載入真Google憑證。

測試移轉manifest逐項記原測試／斷言→正式課堂fixture或退場拒絕；可刪純舊UI成功斷言，不能刪原文、UUID／冪等、截止、權限、結算、交易、回讀恢復與敏感可見範圍測試。新測試分別驗舊設定不復活產品、路由負矩陣、共用正式正矩陣、DB混合清理／故障／重跑及teacher grants保留。

## 歷史證據與成品界線（2026-11-29）

歷史SpecKit、測試／驗收紀錄及Git／PR保留並標歷史，不提供可啟用的舊登入、舊模式或獨立產品入口。有效測試改走正式課堂或舊入口拒絕；純舊成功測試保留歷史證據，不再註冊舊路由供執行。正式共享結構所需空表／欄位不構成保留舊產品的許可。
