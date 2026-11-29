# 016 Research

- Decision：使用quiz_settlements.results的最終有效答案。Rationale：教師teacher_submissions含歷次重送，不是有效候選。Alternative：掃歷程重算排名會改動既有結算語意。
- Decision：加法schema與生命週期trigger。Rationale：與既有bootstrap同交易，可重跑；建立／開始活動及關課必同時撤牆。Alternative：靠前端關閉留下競爭空窗。
- Decision：匿名快照剔除來源，以伺服器祕密雜湊依課堂／講評版本／題目固定匿名卡片順序，預覽與發布一致。Rationale：不讓順位或固定標籤對應組別，也不在發布時另洗牌造成預覽不同。Alternative：CSS隱藏仍洩露網路欄位；每次請求隨機洗牌無法保留預覽。
- Decision：state附牆、既有結果最終投影加閘門。Rationale：沿用原分頁token與generation，不設公開URL。Alternative：另設學生同步通道增加授權與競爭風險。
- Decision：學生牆與具名結果採5秒狀態租期。Rationale：fetch可能永不回覆，僅catch不足以撤下舊內容。

本機現有code已核對；無外部套件或未知技術，不需外部研究子代理。
