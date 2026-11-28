# Implementation Plan: 移除舊獨立活動模式

**Branch**: `codex/015-remove-legacy-activities` | **Date**: 2026-11-29（Asia/Taipei） | **Spec**: [spec.md](spec.md)

**Input**: Issue #21、憲章、共同需求、spec與legacy-inventory、已渲染三圖。最新master `acad9ca0b6b4ec3baada071665836bde32945598`，包含PR30／Issue27及PR29／Issue15。使用者本輪已回報同學核對三圖、允許plan；姓名與獨立紀錄未提供，無新OpenSpec確認可補填。

## Summary

正式產品只維護「課程→課堂→活動」。清除舊獨立入口、舊模式分支及專屬模板／JS；共用送答、結算、CSV、回填、Google教師與學生分頁流程保留。舊獨立資料經可重跑、可回滾的獨立維護命令清理；啟動不自動刪資料、不先恢復舊pending。

不是把整個repo或DB只剩最新一筆：保留所有正式課堂歷史、講義版本、教師／授權及共享來源。物理schema兼容殼如grants.membership_id與其FK空表保留，正式程式不使用它們運作舊產品。理由及替代見research R1–R7。

## Technical Context

**Language/Version**: 沿pyproject與鎖檔，Python >=3.13,<3.14、原生JS、Jinja／CSS。

**Primary Dependencies**: 現有Flask、Google官方client、cryptography；清理使用標準庫sqlite3／argparse／pathlib／hashlib，不新增框架、套件或Google scope。

**Storage**: 既有SQLite；獨立read-only盤點／backup連線與私有writer，不借用Flask request連線。清理不新增產品資料表，不修改正式活動ID、result_version或Google instance。

**Testing**: pytest、Node與正式瀏覽器；混合新舊臨時DB、WAL／busy／failpoint／trigger還原、備份對照、授權負矩陣與一師兩組真流程。舊資料fixture以固定schema建立，不為測試重開舊產品。

**Target Platform**: Windows本機教學／Google回呼127.0.0.1:5000，既有Linux可用的自動檢查保留；不改電腦時區或憑證。

**Project Type**: 既有web app加本機維護入口。

**Performance Goals**: 保留原一秒輪詢與既有加入／恢復目標；不建立新效能承諾。清理採維護時段、取得writer失敗有限重試即停止，不長期卡住服務。

**Constraints**: 不清空正式DB、不掃描其他庫、不在服務啟動自動purge、不寫Sheets、不永久放寬FK／不可變保護；未知結構與依賴fail closed。

**Scale/Scope**: 盤點中的舊路由、模式分支、模板、測試及明確指定一個DB。所有已有正式活動／結果、講義與授權保留。沒有未解技術選型；實測狀態不冒認完成。

## Constitution Check

| 原則 | 設計前／後核對 |
| --- | --- |
| I 雙組協調 | 舊獨立活動可刪來源為2026-11-29使用者新指示，更新Issue21原未決保留方式；正式共同功能不變，無新OpenSpec確認不補填 |
| II 三圖先行 | 三類puml／CLI PNG已產生並目視；使用者回報同學已核對。Component映射唯一產品與維護責任，Class映射資料分類，Sequence落實盤點／阻擋／備份／原子清理及正式歷史 |
| III 動態匯入回填 | 保留Sheets線上provider與原位置／原文／回讀；清理不呼叫Google。混合題組與另一版型回歸分列 |
| IV 機敏與權限 | 不新增HTTP purge或legacy fallback；保留teacher grants及Google資料；備份忽略／權限受控，輸出只數量／狀態 |
| V AI與人工 | 自動負矩陣、故障／重跑與一師兩組人工都列計畫；未做不勾，不能以刪測試數少當通過 |
| VI 一致性 | 移轉manifest、圖對碼、analyze／converge及PR前驗收是交付門檻，保留協作證據並標歷史 |

設計後核對仍符合；沒有以更新憲章降低保護或放寬未知資料清理的例外。

## Project Structure

### Documentation (this feature)

```text
specs/015-remove-legacy-activities/
  spec.md
  legacy-inventory.md
  diagram-review.md
  research.md
  plan.md
  data-model.md
  contracts/maintenance.md
  contracts/product-retirement.md
  quickstart.md
  checklists/requirements.md
  tasks.md                  # 下一階段產生，本輪不建立
```

### Source Code（目標配置，尚未實作）

```text
src/guided_notes/
  __init__.py, config.py, db.py       # 唯一模式、正式初始化／啟動前檢查
  maintenance/
    legacy_activities.py             # 新：不經factory的盤點／CLI
    legacy_inventory.py              # 新：schema／依賴分類、保留集合
    legacy_cleanup.py                # 新：backup／交易／刪除／驗證
  activities/
    teacher_routes.py                # 留/teacher及測試登入，移除舊建立／start／close
    teacher.py, submission_context.py # 留正式固定快照、轉正式scope
    classroom_*                      # 保留課堂／資格／初始化遷移
  quiz/repository.py, results_gateway.py, results_csv.py
  notes/export_context.py, routes.py # 移除非課堂投影，保留正式匯入／回填
  templates/, static/                # 舊檔移除須按引用；正式共用JS保留
```

候選移除：activities/student_routes.py、state_routes.py、membership.py，static/activity-sync.js，templates/activities/student.html、teacher.html；僅在正式呼叫已消除且測試移轉完成後刪。活動頁／classroom.js仍屬正式教師與fixtures，不按檔名整批刪。auth.py保留教師grant驗證，移除沒有正式需求的舊student grant／通用fallback，不能刪整表或清所有session。

測試新增contract/test_legacy_retirement.py、integration/test_legacy_cleanup.py與test_legacy_cleanup_failures.py；既有unit／integration／Node按移轉manifest保留其重要斷言。實際拆檔可在tasks細化，不另造產品factory／登入／活動系統。

**Structure Decision**: 分開維護入口與產品啟動，避免為了清理舊庫先初始化／結算。清理三個小責任檔可獨立測schema、交易與CLI；不用大型遷移框架或重建整個DB。

## Phase 0 — Research decisions

研究已完成，詳research：唯一模式（R1）、獨立維護入口（R2）、依課堂關聯分類（R3）、backup與writer重驗（R4）、受控trigger處理（R5）、回填／共享資料保留（R6）、schema兼容與測試移轉（R7）。SQLite官方語意已核對；沒有用研究結果當本機清理已驗證。

## Phase 1 — Design & Contracts

### 模組責任與三圖映射

- Component中的Entry／Workspace／Access／Activity／History沿用原服務；只移除模式選擇及獨立入口。Classify→legacy_inventory，Cleanup→legacy_cleanup／CLI。維護者不是新HTTP管理角色。
- Class中的活動保留依classroom_activities，不是activities不存在的classroom_id欄；共享教師grants／notes／正式歷史為P。Scope是CLI結果，不建影子課程或第二份結算。
- Sequence中只讀盤點→阻擋或備份→交易重驗→刪D→恢復trigger／驗P→commit；遇錯誤rollback；正式業務與其權限始終分開，清理沒有Sheets寫入箭頭。

### 清理協議

執行前停止服務。dry-run用read-only URI，不存在／未知schema不開新檔。apply必填新backup；用SQLite backup並驗完整性，writer取得BEGIN IMMEDIATE後重算及比對備份內容與schema；來源變動／busy停止。只處理已知閉包，先子後根；停用相關服務後，舊專屬回填無論completed／未完成／unknown／blocks_source均可直接丟棄，先刪其operation專屬lease；跨正式／共享根或歸屬不明拒絕，不以source_id整批刪鎖。兩個白名單DELETE trigger在同交易內暫移並原樣還原，UPDATE與FK維持；所有保留驗證成功才SQL COMMIT。沒有全部legacy可不檢查的force模式。

不能drop所有grants／activities；教師grant與auth_instance內容不變。只有舊獨立DB可清其活動，但不因清理自動遷入Google身分或使用舊token。無法辨認的庫提供明確失敗，不清空換庫。詳細順序與錯誤見contracts及data-model。

### 正式啟動與舊網址

移除CLASSROOM_MODE條件成功分支，舊環境變數不生效；正式預設庫維持原路徑。啟動前檢查先於recover_pending；有L則退出並提示先盤點／清理，初始化不能復活舊活動。保留當前classroom_migration的資料保護，除非針對現行格式證明不再需要，不順便刪其歷史安全檢查。

舊專屬路徑404，不轉送POST或借用課堂碼。共用/activities/<id>/submissions／results／results.csv保持，透過requested_activity的正式JOIN與原角色資格處理；舊ID拒絕，包括重試及回填context，不能先回舊operation內容才驗權。

### 文件與測試移轉

先建立原路由／template引用及測試斷言manifest，再補正式／負向測試，移轉fixtures後才刪舊檔。過往002／003歷史規格與人工證據不整批刪；當前README／啟動與契約只指正式版本。測試數可隨去重變動，但必要斷言覆蓋不可掉。notes CLI若不提供獨立活動仍可作診斷使用，不把全域舊授權當新版教師授權。

### 資料與機敏保護

backup屬敏感應用副本，保存在不受Web服務的私有／ignored路徑，確認與來源不同且不覆寫；不輸出原文、token或完整snapshot。保留內容摘要只在記憶體比較，報告同／異與數量。未知trigger、額外FK及文字鏈不能靠關外鍵繞過。

## 驗證策略與執行順序

1. 範圍／模式／路由／資料及測試manifest；用最新正式流程確立基線，不引用前637／117數字冒稱本輪已跑。
2. 先寫退場負矩陣與正式成功／資料隔離；依序簡化模式與scope，避免同時大改結算算法。
3. 臨時庫建立L、F、P與可丟棄的completed／未完成／unknown／專屬lease及跨正式阻擋notes依賴；先測預覽無寫入、backup、source-changed、busy、trigger失敗／中途刪除／commit前回滾，再實作CLI。
4. 移轉舊fixture及斷言，測舊變數0／1／未設、純舊／混合／已清理／無活動／未知schema、多輪清理及正常初始化不復活。
5. 完整pytest／Node、正式瀏覽器與教師兩組人工：Google登入、兩入口匯入、兩版型、全文／題組／順位、未知確認、跨堂／F5／重入、CSV／原堂回填及恢復；清理實際驗證僅隔離副本，記差異／錯誤／重驗。
6. 圖對碼與必要重繪、analyze／converge、互審、機敏與版本核對，再依使用者指示commit／PR。plan本輪不執行上述測試或刪除。

## Complexity Tracking

沒有憲章違規需豁免；保留空schema兼容殼是為既有教師授權／FK可讀性，非保留舊產品。資料清理與runtime拆開、回填歸屬不明或與正式交疊時阻擋、測試移轉manifest為風險所需，不新增第二套身分或活動。

## 最新邊界（2026-11-29）

依spec本日澄清執行：保留歷史開發證據、移除舊產品可達路徑，不為舊開發作業新增恢復入口。服務／背景作業全部停止後，僅按已驗證舊operation歸屬清除專屬lease，再刪完整回填鏈與舊活動；同來源正式lease保留。歷史成功測試不再啟動舊模式，有效斷言轉正式／退場測試。三圖隨本次規則更新並須重新CLI渲染，變更部分組員再次複核待回報。
