# 014 實作計畫

2026-11-28；沿用Python3.13／Flask／Jinja／原生JS，無套件、DB、API及憑證變更。使用者已確認操作規則並回報同學核對，三圖將其落實為既有模組責任；不補造新PNG已逐張審查的紀錄。

## 選擇及圖對碼

- Component：student-room繼續建立欄位Map，QuizSubmission.attach統一鎖定／回填，#17只提供原操作scope，後端保持原冪等介面。
- Class：使用既有pending.body.items、fields Map與狀態局部變數；新增confirming僅控制呈現。原key／body／scope／conflict格式不改，已有未決資料可直接還原。
- Sequence：新提交先保存body再立即唯讀；未知按鈕改為確認送答結果，仍手動使用原key/body；201或已知首次拒絕後解除唯讀。429／5xx確認失敗與A1保留鎖定。後端查重與截止順序不改。

選readonly而非disabled：原文仍可選取、輔助技術可讀，原生FormData不因disabled漏掉題組欄位。活動階段disabled仍由student-room負責，readonly不能繞過階段或權限。更新欄位時依合法item_id從本scope原payload映射，忽略未知item，保持字串原文。

檔案：static/quiz-submission.js為核心；student-room只沿原fields掛點，無需改授權。新增tests/submission-confirmation.test.cjs；沿既有quiz-submission及student-room Node、Python契約／競態回歸。舊可編輯測試須依新規則調整，不能刪除key／payload／晚回及A1保護。

## 憲章及交付

I：依使用者回報記錄同學核對，OpenSpec新紀錄不補造。II：spec先產三類圖與CLI PNG；實作後圖對碼。III／IV：不改匯入回填或權限／機敏。V／VI：先寫失敗測試再實作，分自動、正式瀏覽器及真人待驗；analyze及converge留證，不冒認完成。#15分支獨立保留，最後可整合此修正。
