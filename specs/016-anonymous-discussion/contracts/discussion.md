# 016 講評契約

教師全部require_teacher＋owned_classroom，POST沿用CSRF：

- GET /teacher/classrooms/<id>/discussion → {version,visible,wall}，wall是public或null。
- GET /teacher/classrooms/<id>/discussion/candidates?activity_id=... → {version,activity_id,result_version,questions:[{question_id,display_number,items:[{subitem_label,prompt_text}],groups:[{group_id,group_name,items:[{subitem_label,answer_text}]}]}]}。課堂開放且無未結束活動，來源同堂CLOSED settled且有完整題目。
- POST /teacher/classrooms/<id>/discussion，{expected_version,activity_id,question_id,group_ids} → 最新狀態；同題選至少一組，不得重複，題組全部小題保留。
- POST /teacher/classrooms/<id>/discussion/close，{expected_version} → 最新關閉狀態。

學生沿既有分頁授權讀/classrooms/<id>/state，加discussion:{version,visible,wall}。public不含來源activity/result/question/item/group/submission識別、順位、時間或勝組。

講評中學生/activities/<id>/results返回{status:'discussion',results:[]}，同堂/classrooms/<id>/results返回{status:'discussion',activities:[]}。關閉恢復原投影，教師不受影響；關課沿既有禁讀。

錯誤：401/403原授權；400 INVALID_REQUEST或DISCUSSION_SELECTION_INVALID；409 DISCUSSION_STALE、ACTIVITY_IN_PROGRESS、CLASSROOM_CLOSED、ACTIVITY_NOT_ENDED、RESULT_NOT_READY、DISPLAY_CONTENT_MISMATCH。無人作答groups空不能發布。所有回應no-store。
