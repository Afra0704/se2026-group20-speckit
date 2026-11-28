# 015 三圖與範圍變更紀錄

2026-11-29（Asia/Taipei），基底acad9ca。使用者已回報同學覆核上一版「丟棄舊開發資料」三圖；其後使用者改為保留所有資料、只退場舊介面，並指示調整。姓名與獨立審查紀錄未提供，新OpenSpec確認未回報。

## 本次三圖
- Component：唯一正式教師／學生與活動結果回填；移除Cleanup／Classify元件，舊資料全留。
- Class：正式活動關聯／原回填情境與Shared資料，舊記錄只留存，不轉資格。
- Sequence：活動結果→預覽／確認／回讀／報告或恢復；舊入口無成功操作，無情境回填首頁退回我的課程。啟動恢復限定正式活動，舊鎖保留，來源受保護則拒絕該次寫入。

本次圖意變更已由使用者於2026-11-29在本聊天室回報「同學已覆核」；僅記此回報，不補造姓名、獨立審查紀錄或GitHub approve。先前版本覆核與圖檔仍保留history/before-interface-only-2026-11-29供追溯。無015程式可對碼，不代表功能測試通過。

## CLI
在本worktree以以下命令重產同目錄PNG，實際結果記於本次工具輸出：

```powershell
& 'C:/Program Files/Java/jdk-24/bin/java.exe' '-Djava.awt.headless=true' -jar D:/os_final/tmp/tools/plantuml-1.2026.10.jar -charset UTF-8 -failfast2 -tpng diagrams/015-remove-legacy-activities-component.puml diagrams/015-remove-legacy-activities-class.puml diagrams/015-remove-legacy-activities-sequence.puml
```

首次重產發現Component文字換行語法錯誤，已修正為PlantUML換行語法後重跑；不把失敗產物當通過。完成後核對三PNG結構；正式產品與人工驗收未執行。

重跑CLI退出0，三份PNG簽章／chunk CRC／IEND／影像資料解壓檢查通過；Codex逐張目視未見截字／遮擋。這是圖檔檢查，非組員圖意複核或產品測試。

## implement後對碼（2026-11-29）

Component：factory／config唯一正式產品；classroom_routes保留活動，notes/routes及classroom.js實現原活動回填；maintenance不存在。Class：requested_activity以classroom_activities JOIN，get_activity_reference／export_context重驗原教師及版本；grants／notes原表不變。Sequence：POST原activity_id／CSRF、正式驗權、原confirm／report／recovery不變；_claim_lease遇舊owner即拒絕，不覆寫過期舊鎖；recover_pending先JOIN再LIMIT。

共用state_view抽出至activities/activity_state.py是模組配置細節，沒有改三圖責任或互動；notes catalog額外發現舊handoff已移除，符合已審退場邊界。本輪三圖無需改意／重畫，沿先前CLI成功PNG。使用者先前回報的新版圖意覆核仍有效；程式對碼由Codex執行，不冒認同學已審本輪程式。自動已跑，真人及完整視覺待驗。
