# 016 Data Model

discussion_states：classroom_id TEXT PRIMARY KEY REFERENCES classrooms(id)；version INTEGER NOT NULL CHECK(version>=0)；visible INTEGER NOT NULL CHECK(visible IN(0,1))；wall TEXT。visible=1必有wall，visible=0必為NULL。未建列視為version0關閉。

wall內部固定activity_id/result_version及public；public僅display_number、items(subitem_label,prompt_text)、cards(label,answers(subitem_label,answer_text))。不存來源組別。教師候選由已結算結果讀取，含group_id/name僅教師可見；草稿當頁保存。

發布要求expected_version非負整數、group_ids非空且為不重複整數陣列、所有候選皆屬單一題。publish/close成功各升版並增加classroom.state_version。stale操作409 DISCUSSION_STALE；新活動／關課／開始trigger升版並清wall。正式結算與提交不寫入。
