# Issue #27 最終整合交付

日期2026-11-28，Asia/Taipei。最新master為5992e8d；原作者itsusername15的PR #28提交e13a3cf，整合merge提交5288ecb保留原作者歷史。後續82a441a為審查／準備文件，產品程式不改。最終分支codex/integrate-pr28-csv；原根目錄15個未提交檔案、其他聊天室及013驗收庫保留。

## 審查與合併授權

使用者明確要求最終整合版發新PR、舊PR28連到新PR後關閉，並另確認「檢核通過就直接合併，再關閉Issue #27」。以此授權取代再次等待原作者批准新PR；不冒稱原作者已作新PR approve。三圖原始組員核對與雙組需求確認來源沿原diagram-review.md；Codex本次再次圖對碼，無設計變化，未為文件同步重畫PNG。

PR合併前須再次確認遠端master／head與已測試版本一致、無失敗或待跑檢查；如變更須停止合併並重新核對。新PR先建立，舊PR加正式技術審查／新連結並驗證後關閉；新PR合併成功才關閉Issue27。不以本文件預先宣稱GitHub已執行。

## 需求／實作／證據

| 來源 | 實作與證據 |
| --- | --- |
| FR001／SC004 | results_csv.authorized_activity兩次驗教師及原活動歸屬；偽造header不給學生權限；契約測試＋人工C05（第二教師實見COURSE_NOT_FOUND） |
| FR002／SC001 | 正式結算的最終有效答案與原順位，非教師逐次紀錄；原key重播不新增CSV列；自動原key／改答測試＋真人C01 |
| FR003／SC002 | 原活動每小題無人作答空列，不補在線未作答組；人工部分空題9資料列及全空6資料列C01／C02 |
| FR004 | 固定14欄、原題目／順位／小題順序、數字組名；CSV reader與C01／C02／C03 |
| FR005／SC003 | 標準csv、UTF-8 BOM／CRLF、公式保護只改輸出、原始檔Excel；自動safe-cell／檔名及C04 |
| FR006 | 只對有效CSV建立下載，綁活動與選取、防連按／晚回、錯誤可重試；Node下載矩陣＋C06／C07 |
| FR007／SC002 | 同一結算資料與原題目，不重讀來源；歷史關課／移除／同碼重用、恢復後重驗權；Python與C03 |
| FR008／SC005 | 無新schema／Google scope，保留#15品牌草稿、014確認、#17～#20；完整回歸＋C08與分列證據 |

## 自動及真人分開

原整合完整回歸：635 Python＋98子測試、117 Node通過，Windows POSIX略過1項。補兩種版型後CSV後端7項通過（2.36秒），包含純單題single與欄列移位moved：經實際匯入／保存／正式活動／送答／結算／CSV，原題目及小題序列、原文、順位與勝組吻合；來源被改後同一CSV逐byte不變且無額外Sheets呼叫。使用替代Sheets及暫存DB，不算真人來源操作。

使用者逐案C01–C08全部通過，明確資料為4題6格混合講義；沒有將補測版型寫成第二份真講義人工。Excel依使用者原文：Microsoft® Excel® 2019MSO (64 位組建2611版本 16.0.20625.20102)。多行由單次formdata測試輸入，經正式送答到Excel同格換行；不是直接改CSV，也不宣稱目前單行UI已支援多行編輯。

最終完整回歸結果記於validation.md；其後僅文件改動無需重跑。失敗與限制：POSIX真跨時區本輪Windows略過；受控封鎖／暫扣回覆不是自然斷網；沒有每案截圖／封包；其他Excel版本、另存再開及其他試算表不在本次實測保證。

## Analyze／Converge與憲章

以程序限定specs/014-csv-results-export、SPECIFY_FEATURE_NO_PERSIST=1跑前置檢查，未改根目錄feature設定；無extensions.yml及前後hooks。Analyze唯讀盤點8FR、5SC、21原任務，13／13需求覆蓋，無未映射任務或新增critical／high。資料來源、權限、圖先行與三圖CLI、線上Sheets不變、機敏資料、AI／人工及文件追溯六原則均有對應。

Converge核對目前程式無missing／contradicts或未授權unrequested；交付文件狀態partial一項，先報告後僅於tasks末端追加T022。後續交付實作階段同步文檔與任務，未在append-only階段改程式／重排任務；修正後再次核對無剩餘程式缺口，不寫空Convergence段落。機敏／衝突／diff格式檢查另於最終保存前執行，只回報狀態，不輸出憑證。

## 合併前最終結果

`python -m pytest tests -q`：637 passed、1 skipped、98 subtests passed（111.56秒）。`node --test tests/*.test.cjs`：117 passed，0failed／skip（377.06ms）。新增7項CSV後端專項通過。產品與原人工版相同，最後新增的是版型測試及交付文件，無需讓使用者重跑已通過8案。

掃描相對master變更的27個已追蹤檔案，無衝突marker、API key／GitHub token／refresh token／私鑰模式；新增本交付檔及真人記錄未保存憑證。diff格式通過，未新增套件／Google scope／schema。22項任務以證據完成，仍保留POSIX skip、非其他Excel版本與真人取證限制。
