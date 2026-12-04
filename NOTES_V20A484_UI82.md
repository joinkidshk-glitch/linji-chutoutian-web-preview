# NOTES_V20A484_UI82 — UI 第八十二輪

## 成績
- GPT 固定 146 屏：A22／B124／C0（v483 A21／B125，淨 +1）。改動屏 88：真升 10、真跌 6；未改屏升 6、跌 9（重評波動，不計進步／退步）。
- 改動屏真升：05b_map_labels_h682、11_suggest_cost_row、27_dayres_05、38_confirm_choice、86b_rest_dayend_after_cancel、loc_tvb_kowloon、userlabels4_430x707_user、v423_25_21_train_stamina_hint3、rom_commit_offer、end_CR。
- 改動屏真跌 6：loc_ad_central、loc_rec_wanchai、v423_25_22_train_stamina_hint5、end_E6_job、gap_clothing_buy_confirm、gap_tape383_picker。逐屏核實：E6 傳聞缺「如果」屬真文案問題，已修並複評（原批評消失，餘 nitpick）；其餘 5 屏屬轉挑 nitpick／既有設計（地點面板遮場景、確認背景壓暗、試鏡帶資格措辭），無本輪引入缺陷。
- 分母紀律：CANONICAL 146 MISSING 0；REGRESSION_USER 16 MISSING 0；幾何硬斷言 paperTopRange 0、人物高差 0px。
- Suite：438 PASS／11 FAIL（穩定 pre-existing 11 項）；行號釘漂移 resync（qa484/resync484.py，逐釘內容核實）；qa296/derive296.json 已還原不入版。

## 本輪修復
- 結局簇：modal 內容區 flex 收高、尾段同掣間距收緊；三掣 padding-inline 18px；E1／E6 反事實加「如果冇」；SK／GH／CR／E4 傳聞講明提名（假設語氣）；E5／E6 去「而家」疊字。
- 日結：活動名去掉尾隨（週X），星期只在日期行出現一次。
- 手帳：唯讀狀態句 order 回日期行下；日格 hint 分隔點 ::before 跟段走；資料卡單欄帳目（能力只留數字、壓力保留比例條）；註腳講明聲望與人氣分別。
- 試鏡等消息：強調段只粗等候句、行距 1.65、機率句保留「成數受表現／壓力／信用影響」原句。
- 週結算／破產：明細標籤左、金額右對齊；記欠說明拆短句。
- 情報／地點：茶座次數文案「今日茶座共用剩 N 次」；#loc-acts scroll-snap 對齊卡頂。
- 地圖：手帳籤 bottom 12px；會場籤字色加深至 #35271F（v155 測試期望同步更新）。

## GPT 屏簇方案取捨
- notebook「底部加前往地圖掣」不採納（一畫面一粒返回地圖既定規則，頂部吊牌為恆常出口）。
- dayend「卡頭合併一行」不採納（86c 為 A 屏，合併會波及；只做星期去重）。
- ending_b「按實際提名狀態加句」不採納（rec 無提名狀態欄位，防虛構；改傳聞假設句）。

## 預判命中／漏判（詳見 PREDICT484.md）
- 命中：結局轉挑蔓延（FK／TK／AK 提名／如果）、結局收高後尾段空白、情報捲動頂卡殘字。
- 漏判：手帳改挑「已過」標籤對比；日結 27／86b 升 A；地圖 40 改挑開局流程歧義。

## 下輪優先
- 全部反事實傳聞（FK／TK／AK／CK／ID／SS／E0／E7）統一加「如果」明示條件。
- 結局尾段至操作掣空白再收（modal 場景最小高）。
- 402 等候句只粗「三日左右」時段、段尾孤字「告。」防孤行。
- 情報捲動頂卡殘字（snap 觸發條件／頂部遮罩收口）；「（每月一次）」防拆行。
- 手帳「已過」標籤對比；資料卡註腳下緣收尾空間。
