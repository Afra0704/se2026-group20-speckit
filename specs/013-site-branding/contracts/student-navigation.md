# 013 Student Navigation & Draft Contract

> 後續014規則優先：結果未知期間作答框顯示原pending答案並唯讀，確認原操作完成後才可改答；一般草稿adapter不能覆蓋未決原文。本文只規劃普通未送文字保存／home返回，尚未實作，不把014的同scope payload還原當成通用草稿完成。

2026-11-28實作補記：adapter及首頁導覽現已實作並進行正式頁驗證。原學生API不含import_id／import_version，因此以其已固定綁定講義版本的activity_id＋display_contract_version＋題目／item識別序列作snapshot比對，配合原後端驗權，不新增API欄位或猜測版本。正文「匯入版本核對」依此固定活動快照落實；不改原活動可變性或授權。新scope返回只fork未送文字，014的pending原文不納入capture。

## C-NAV-01 普通home與副作用操作

普通回首頁為同來源GET導覽，不呼叫教師logout、學生revoke、QuizSubmission.clearScope或清`classroom-tab:*`；原#17 cookie及原堂綁定保持。可用瀏覽器返回原URL，不能在角色首頁加第三個「恢復」主入口破壞兩入口規格。

原#17 pagehide仍可送presence leave，離開後在線人數減少是正常，不代表撤回資格。返回時仍要原服務驗權；不能為保持在線取消真正關頁的departure機制。

## C-NAV-02 最小adapter介面（設計，尚未實作）

- `capture(context, fields)`：輸入時／DOM清除前保存原字串，context必須包含原堂、組、活動、匯入版本及operation_scope；純輸入不建立提交key或請求。
- `restore(context, evidence)`：先完成#17原授權與活動快照確認。原文件或已確認scope延續可原位恢復；有home離開紀錄的back_forward可在原堂／原組／活動／版本一致時，把未送文字複製到目前文件自己的草稿scope。只填合法items原字串。不得改pending key、payload或自動送答。
- `clear(context, reason)`：只處理原本頁範圍，reason是明確rejoin成功、已確認closed／資格失效或活動變更策略；不遍歷刪全部sessionStorage。
- `canLeave(context)`：保存失敗時給出可留在原頁的明確提示，不默默導航後丟草稿；storage錯誤不讓整頁崩潰。

## C-NAV-03 復原判斷

| 情境 | 預期 |
| --- | --- |
| 同文件隱藏→顯示 | 保存於清DOM前；原授權及原活動有效後復原，不影響另一堂 |
| BFCache返回 | 使用原文件合法恢復，草稿保留；原key／pending由#17／QuizSubmission維持 |
| F5且#17確認原作用域延續 | 同scope還原文字、保留原pending，使用者手動重試 |
| 全新／複製文件 | 必須先取得自己的資格；不可接入原頁pending；草稿不能僅憑copy的storage或navigation type視為同頁 |
| 非BFCache的home→back_forward，新文件取得新scope | 原#17先重新驗證原堂／原組／活動／版本；比對本機home意圖後只fork未送文字到自己的新草稿scope，不搬pending。#17未確認延續的pending保持封存與未確認提示，不自動送或重新產生key；不得以復原草稿放寬pending驗權 |
| 缺少home意圖或原堂／組／版本不符 | 不套用封存草稿；依原權限顯示重加入／過期／活動變更，不能把其他組草稿當本組答案 |
| 原堂CLOSED／資格失效 | 清受保護內容及該頁草稿，保留已確認終態marker；F5不再讀題目／結果 |
| 新活動／新組／新版本 | 不自動套用舊草稿，不改舊正式答案與順位 |
| 明確重新加入取消 | 原資格、草稿、pending與畫面保留 |
| 明確重新加入成功 | 本頁草稿／pending／資格按#17規則清理，回空白加入頁，另一堂保持 |
| 儲存不可用／超出暫存容量 | 提示資料未可靠保存並允許留頁，不截斷、不偽造已保存 |

導航類型、頁面識別或本地marker都不是權限證明；home意圖＋back_forward只控制UI何時請求恢復，所有資料關聯仍依原後端授權與快照核對。此adapter不得修改#17的grant／handoff協定；若需要修改後端權限才能完成，先提出差異與新增核對，不直接放寬。

## C-NAV-04 正式瀏覽器證據

在真正產品頁測正常home→browser back（含控制BFCache不可用）、隱藏、F5、重連、複製後關原頁、兩堂並存、pending與草稿同時存在、storage寫入失敗。分別核對未送文字、原key／payload不變、不自動送、另一頁保持、關課禁讀與重新加入清理。

不得只以JSON還在storage或mock DOM通過就宣稱使用者草稿已復原；正常路徑需要實際顯示且可以繼續原活動操作。未通過不能勾FR-003／SC-003。原實機#17成績為基底證據，不代替本輪新home導覽的重驗。
