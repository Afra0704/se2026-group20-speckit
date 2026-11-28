# 015 交付檢核（尚待人工，不可合併結案）

2026-11-29 Asia/Taipei。程式commit **31d3903**，基底master acad9ca；已以唯讀GitHub refs核對遠端仍acad9ca。無push／PR／合併／關Issue。根目錄checkout未切換或覆寫。實作使用現有Python3.13及Flask／SQLite／原生JS，無新增依賴。

## 修改與資料邊界
唯一正式課程／課堂入口；舊登入產品、獨立活動路由／頁面／同步器及講義保存頁的舊建立handoff退場。notes獨立回填清單無情境GET回我的課程，正式預覽／confirm／report／recovery與OAuth續接仍用原活動。state_view抽至activity_state.py保留全文投影。

舊資料全留，無maintenance／purge／schema刪除。混合庫舊答案／資格／結算／notes作業與鎖及teacher grants逐內容不變；正式結算先JOIN再LIMIT，舊ID不自動發布。過期舊lease也不被新版操作覆寫；同來源受保護時拒絕相關寫入，不假報完成。此限制已寫入操作文件，不提供舊恢復產品。

## 自動與文件檢核
- Python650 passed、1 skipped、98 subtests passed；Node115 passed。環境、red/green及移轉對照見validation.md／test-migration.md。
- analyze：20 FR／SC、32原任務全部有對應；I1依賴及I2返回位置已修正，未發現新增文件衝突。正式與舊資料界線／三圖一致。
- converge：34需求／驗收情境、7設計決策、6憲章原則及32任務；3項partial驗證缺口，追加T033–T035，不宣稱converged。T026及T028／T029原任務保持未完成。
- 三圖先前CLI及目視通過、使用者回報新版同學圖審；本輪Codex對碼完成，沒有冒認同學程式review。
- 原來源／grants／Google資料、無模式後門及原堂權限有自動負矩陣；完整真人證據未完成。
- git diff／staged whitespace曾發現兩處末尾空行，已修正，本機程式commit未推送時整理格式；無功能改動需重跑全套。機敏pattern只輸出狀態，未發現真key／token／private key；QA／DB／logs／本機client全部ignored，不納Git。

## 需求對應
| 需求 | 證據 | 狀態 |
| --- | --- | --- |
| FR-001–FR-003／SC-001 | legacy_retirement、formal_only_startup、正式登入／課堂回歸 | 自動通過，A01待人工 |
| FR-004／FR-013 | notes_context_navigation、result-writeback-entry、export_context_history及Google notes tests | 自動通過，真Google及A04–A05待驗 |
| FR-005–FR-007／SC-002 | legacy_data_preservation、bootstrap、old_contents及notes／auth保留 | 自動通過，A02／A06待人工 |
| FR-008–FR-009／SC-003 | formal_pending_scope、legacy_source_protection／重啟／init-db | 自動通過，A06待人工 |
| FR-010–FR-011／SC-004 | cutoff、quiz replay／settlement、student-room／draft／tab／正式notes回歸 | 自動通過，教師兩組A03–A06待驗 |
| FR-012／SC-005 | removal-manifest、test-migration、舊程式引用零命中、無第二factory | 已核對 |
| FR-014／SC-006 | diagram-review、manual-acceptance、analyze／converge本紀錄 | 紀錄已補，完整視覺／真人／最終交付待辦 |

## 憲章與剩餘關卡
I：使用者範圍澄清與既有共同教學規則不變，新OpenSpec確認不補填。II：三圖設計先行、圖審回報及對碼有證據。III：單題／題組／移位由替代端回歸，兩份真副本仍待本輪人工。IV：教師與學生角色、舊資格／越權及機敏保護已測。V：教師兩組及真Google尚未執行，不把舊人工結果移作本輪。VI：文件、任務、分析與收斂已記；完成T033–T035及組員程式互審前不宣稱完整交付、不關Issue21。

未完成的完整瀏覽器T026，以及T028／T029人工，由Convergence T033–T035追蹤；測試端5015被瀏覽器逾時阻擋，未改防火牆／Proxy或原5000服務，合成測試服務及臨時Chrome分頁已關。
