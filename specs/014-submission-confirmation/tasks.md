# 014 任務

- [x] T001 建立spec與三類PlantUML／PNG，記錄使用者規則確認及本輪與#15界線。
- [x] T002 依三圖建立plan，核對既有scope／payload及readonly語意，不另造後端確認API。
- [x] T003 在tests/submission-confirmation.test.cjs先驗送出中／未知唯讀、題組、同scope回填、其他scope隔離、確認同key/body、成功後新key/B、已知拒絕及A1。
- [x] T004 在quiz-submission.js實作readonly、原payload還原及確認送答結果文案；保留#17與所有晚回保護。
- [x] T005 更新既有測試中與新規則衝突的編輯預期，保留冪等／原文／清除／資格測試，執行完整Node與Python回歸。
- [x] T006 正式Flask學生頁的受控真瀏覽器測試：真201後丟失、欄位唯讀及原文、F5及原scope、確認／解鎖、新改答與原順位；不得當真人證據。
- [x] T007 更新#18／#15相依文件的版本優先規則、CLI與圖對碼／analyze／converge、測試與啟動指南，保存可測commit。
- [x] T008 使用者操作單題／題組、F5、確認後改答及明確重新加入，回報人工結果；新PNG獨立審查如有回報再記錄，不補造。2026-11-28整合版本875d0c9人工6／6通過，詳manual-acceptance.md；沒有冒認新PNG獨立審查或其他功能完成。

依賴T001→T002→analyze→T003→T004→T005→T006→T007→T008。不覆蓋#15工作，不因Issue18已關閉而省略本次驗證。
