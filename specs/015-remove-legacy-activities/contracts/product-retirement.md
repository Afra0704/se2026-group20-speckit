# 015 產品入口與回填契約

## 正式入口
保留 /、/teacher、/teacher/login、/student、/student/classrooms/<id>、workspace與雙入口講義匯入。教師Google、學生課堂碼／數字組別；test_password只供明確TESTING正式fixtures。舊CLASSROOM_MODE／GUIDED_NOTES_CLASSROOM_MODE未設／0／1皆不能復活舊產品。預設正式DB路徑不變，不搬檔／清資料。

## 舊專屬路由
移除成功註冊：POST /activities、POST /activities/<id>/start及/close、POST /activity-memberships、POST /activities/<id>/result-access、GET /activities/<id>/state。沿框架與既有CSRF／權限回應，不要求統一404／JSON；不得2xx成功、轉呼正式操作或回舊資料。舊連結與模板不可在產品導覽出現。

## 共用操作
POST /activities/<id>/submissions、GET /activities/<id>/results及/results.csv保留，先JOIN classroom_activities及驗原角色／page scope，舊ID不能先經冪等重播讀舊內容。正式建立／開始／結束維持teacher/classrooms路由。所有CSV、notes預覽／operation／recovery同樣先驗正式關聯與教師歸屬，不重建舊membership資格。

## 回填入口
- 正常入口：原課堂→原活動結果→回填；沿現有POST /teacher/notes/export-previews帶activity_id及CSRF。
- GET /teacher/notes/export-previews無activity_id不呈現獨立清單／輸入ID頁，回我的課程；帶有效正式activity_id可呈現該活動情境以保留OAuth及錯誤續接，不自行選最近活動；無效／越權ID沿既有錯誤。
- 保留POST /teacher/notes/export-previews、GET /export-previews/<preview_id>、POST其confirm、GET /operations/<operation_id>及POST其recovery-preview，皆在notes前綴下；保留覆寫同意、寫後回讀、未知恢復及合法正式歷史深連結。
- notes/base.html移除獨立回填及舊登入／舊導覽；回原活動／我的課程。同步notes/routes.py錯誤return_to、OAuth續接、預覽／報告的返回連結，不能指向已移除endpoint或遺失原活動。

## 啟動、資料與測試
舊資料存在不阻止正式啟動，也不觸發清理。quiz settlement恢復僅F且JOIN先於LIMIT；舊作業／鎖保留。正式來源被鎖時沿原保護拒絕該次寫入，不改鎖。新舊同庫、授權隔離、舊ID重播、超過16筆舊pending、正式歷史深連結及返回都須驗證。有效測試移轉而非另建獨立產品factory。舊browser索引不得成為資格；普通回首頁不清正式draft／pending。
