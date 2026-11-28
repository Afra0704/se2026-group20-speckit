# 頁面盤點與導覽提案

2026-11-28；原始碼基底master a8c7b8f。以下為程式靜態盤點，不是本輪真人瀏覽結果。產品尚未改動。

## 正式流程與保留情境

| 頁面族 | 現有來源 | 本輪呈現與返回提案 |
| --- | --- | --- |
| 角色首頁 | templates/identity/home.html | 完整品牌／你是？／老師與學生兩入口；不自動OAuth |
| 教師登入 | templates/identity/login.html | Google登入、必要用途說明、就近錯誤、回首頁；移除學生捷徑 |
| 教師身分區塊／重連 | templates/identity/teacher.html、sheets_reconnect.html | 已登入身分與教師登出、切換、同帳號授權及原流程返回；必要授權差異保留 |
| 教師歡迎／我的課程 | templates/workspace/welcome.html、courses.html、base.html | 共用品牌與字級，保留兩層導覽與課程卡片；不把課程管理堆回登入頁 |
| 課程工作區 | templates/workspace/overview.html、lectures.html、classrooms.html、classroom.html | 上方課程名、左導覽、右內容；窄版移到上方且不遮主要操作；課堂內才呈現碼及活動控制 |
| 講義匯入與舊歷史 | templates/workspace/import.html、history_lecture.html；notes/templates/notes/import.html、worksheets.html、import_preview.html、course.html、catalog.html | 保留雙入口、單選分頁、名稱／版本、預覽及確認；正確返回原課程；歷史不因講義移除失效 |
| 學生加入與課堂 | templates/activities/student_join.html、student_room.html | 回首頁；統一冒號與數字範例；全文／題組／結果與終態；重新加入仍是明確有副作用操作 |
| 活動／結果 | static/classroom.js、student-room.js及activities相關模板 | 動態產生的文字、按鈕與卡片也納入，不能只改模板；保留原活動選取、原組與權限 |
| 回填表單／預覽／報告／恢復 | notes/templates/notes/export_form.html、export_context.html、export_preview.html、report.html、error.html、base.html | 同一品牌與返回原結果，保留原堂／版本、勝組、覆寫逐項確認、先回讀與恢復；長表格局部捲動 |
| 條件式舊活動模板 | templates/activities/teacher.html、student.html、results.html、classroom.html | plan先核對正式／測試模式可達性，對仍保留頁統一顯示；不順帶刪路由或舊模式。本輪不以批量替換題目／資料改名 |
| 非HTML回應 | 錯誤JSON／資料契約 | 保留原錯誤碼、欄位與權限，不插品牌HTML或更名內部識別 |

路徑均相對src/guided_notes/。站內風格來源：static/student-classroom.css的淺色背景、深綠操作、白卡片、清楚focus-visible。其他現有基礎為static/classroom.css、workspace.css、question-text.css，以及notes/base.html內嵌樣式。共用樣式與品牌呈現責任留plan比較，避免CSS順序改動把hidden、disabled、error、表格或長題目覆寫。

## 導覽規則與字詞表（提案）

- 首頁：品牌「超級有料的搶答系統」、問句「你是？」、入口「老師」「學生」。不加教學段落或額外標語。
- 教師登入：標題「老師登入」、按鈕沿用可辨識的Google登入語意；保留「登入身分與講義讀寫授權分開取得」的必要短句。
- 學生加入：標題「加入課堂」、欄位「課堂碼：」「組別：」、範例「例如：AB123」「例如：1」，按鈕「加入課堂」，返回「回首頁」。
- 教師導覽：歡迎→我的課程→課程總覽／講義管理／課堂管理→指定課堂；回填從結果開啟後返回「返回活動結果」。品牌連結與明確返回分開，不以品牌連結強制登出。
- 普通返回首頁不清資格、草稿或pending；本頁重新加入仍沿用#17警示／撤回／清除。已關堂仍保持終態，不能為導覽重讀內容。
- 刪除講義、覆寫、重新加入、授權失效、來源變動與未知結果等必要內容保留。#18未完行為不在本輪重做。
- 配色／尺寸／字詞為可審提案，不當成使用者已審核或OpenSpec新確認。

## Google名稱邊界

本輪使用者已要求規劃外部同意畫面名稱。站內名稱、Google品牌設定與Google實際呈現分開核對；不更改package、route、cookie、client_id、回呼、DB、授權scope或來源Sheet。詳google-branding.md。低保真為靜態設計樣本，不呼叫Google與產品端點。


## 2026-11-28 plan補記

使用者回報同學已確認原版面與三圖，姓名／獨立紀錄未提供。Google按鈕依本輪使用者更正屬既有官方外觀要求，不當新提案。正式程式的未送草稿尚未保存，普通home不隱性清除承諾需新增前端草稿adapter；設計與再次圖意核對見plan及contracts/student-navigation.md，不能只加連結就宣稱完成。
