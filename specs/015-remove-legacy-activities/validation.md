# 015 實作驗證紀錄

2026-11-29 Asia/Taipei；worktree D:/os_final/tmp/015-remove-legacy-activities，分支codex/015-remove-legacy-activities，HEAD與本機origin/master均acad9ca0b6b4ec3baada071665836bde32945598。根目錄checkout未動。使用者已回報新版圖審；checklist 7/8，剩交付完成條件，使用者在解釋後再次要求implement，按既有授權繼續，checklist不改。

無extensions hooks。既有.gitignore涵蓋Python、Node、DB／token／QA；無Docker／eslint／prettier／terraform／npm發布設定需新增ignore。基線Python 637 passed、1 skipped、98 subtests passed（145.98s）；Node 117/117通過（本輪實跑）。不接真Google、不開日常資料庫。

新增測試修正前6 failed／3 passed；唯一模式、恢復限域、無情境回填與導覽修正後9 passed（2.37s）。第一次完整回歸揭露舊fixtures依賴及一處模式assignment殘留，進行正式測試移轉，不刪重要斷言。遠端master即時查詢遇網路getaddrinfo錯誤；本輪目前以已取得origin/master acad9ca為基底，不冒認遠端即時同步。

## 最終本輪自動回歸

- Python：`PYTHONPATH=<本worktree>/src; D:/os_final/.venv/Scripts/python.exe -m pytest tests -q --tb=short`，650 passed、1 skipped、98 subtests passed，135.00s，退出0。唯一skip沿原Windows不具POSIX環境測試，不冒認跨平台新增驗證。
- Node：`node --test tests/*.test.cjs`，115 passed、0 failed，506ms，退出0。
- 舊入口／混合資料／正式pending／原來源鎖／回填導覽重點矩陣：13 passed，3.69s；源碼無CLASSROOM_MODE、舊membership／state_routes引用、activity-sync或舊路由註冊。
- 舊來源鎖新測試先重現過期鎖將被替換／觸發FK，修正後有效／過期／阻塞三情境通過，資料未變；正式來源原保護／恢復回歸仍通過。
- notes保存頁殘留舊data-activity-form及JS /activities呼叫已移除，改回課程建立活動；抽出activity_state.py後才移除舊state_routes.py，正式全文投影保持。
- git diff --check先發現teacher_routes.py末尾多空行，已修正後重查。ignore核對tmp QA／logs、token.json、.env、instance DB均排除。無schema.sql變更、無新增maintenance／purge；既有classroom_migration安全機制保留。
- 本輪沒有pip／npm安裝、沒有真Google設定或資料庫操作；所有DB變化在自動測試臨時庫或獨立合成QA。

## 未完成／限制

- 正式瀏覽器／窄視窗／鍵盤T026：隔離端口5015連線逾時，兩種瀏覽器及一般本機啟動重試仍受阻，保持未完成；未動原5000服務或網路設定。
- T028／T029：教師兩組、真Google／兩份副本回填及恢復人工未執行。
- 遠端master即時查詢遇getaddrinfo錯誤；目前基底為本機已取得origin/master acad9ca，不冒認已同步遠端新提交。未push／合併／關Issue。
- 測試移轉完整對照見test-migration.md，歷史證據與退休測試來源保留history及Git。

## 基底與本機保存更新

第一次sandbox內查遠端DNS失敗；改用一般本機唯讀`git ls-remote origin refs/heads/master`成功，確認GitHub master仍acad9ca0b6b4ec3baada071665836bde32945598，與本次基底一致。程式及測試本機commit31d3903；沒有push或合併。新增activity_state.py在staged diff檢查發現末尾空行，已整理未推送的本機commit後重查，非功能改動，不冒稱原檢查一開始全綠。

analyze補檢無新增文件衝突；converge追加3項驗證待辦（T033–T035），詳delivery-review.md。完整功能測試未再因格式調整重複執行；650／115為最後功能版本結果，checklist交付條件仍未勾。

## 人工瀏覽器補驗（2026-11-29）

使用者於015隔離QA、程式31d3903及文件c9d9e3e加本機QA啟動修正逐案操作。A06-4回報通過：首頁／教師工作區／學生題目／回填報告窄視窗、表格局部捲動、Tab可見焦點與Enter一般導覽正常。這補足先前5015無法連線的部分，由使用者5000實測；未宣稱代理瀏覽器已連通。精確寬度、長文字及錯誤頁鍵盤尚無本案獨立證據，T026／T033保持未全部完成。真Google單題、題組及拒絕未同意覆寫等證據見manual-acceptance.md；授權續接／恢復仍待核對。

A06-6補驗通過：現有長題窄視窗完整換行、不遮操作；跨教師錯誤頁可讀且Tab／Enter返回正常。與A06-4合併完成T026／T033本輪一般版面與鍵盤檢查，先前未完成描述為歷史進度，以上述補驗為現況；精確viewport未提供。

## 交付前核對（2026-11-29）

最新master經git fetch核對仍acad9ca，程式未變。重跑legacy_retirement、formal_pending_scope、formal_only_startup、legacy_data_preservation、legacy_source_protection、notes_context_navigation及writeback_restart：**29 passed in 13.52s**，退出0。完整回歸仍採本功能最後程式版已執行的650 passed、1 skipped、98 subtests passed及Node115 passed；沒有虛報再跑完整套件。Windows既有POSIX skip不算跨平台通過。

人工A01–A06指定子案例已由使用者逐案完成，包含真Google正常讀寫、取消／重連／恢復完成；見manual-acceptance.md。精確viewport、兩份真來源是否不同版型未另取證；移位來源、部分成功／逾時／重啟、混合庫與來源鎖由自動測試支撐。先前未完成描述保留為歷史進度，以本節為最新狀態。T026／T028／T029及T033–T035已完成。
