# NOTES_V20A455_UI54 — UI 第五十四輪

基線：v454 main `79c9ae7d`（Pages SHA-256 與本地一致，親查）。固定分母 138 屏（舊 105＋新增 33），基線核對 CANONICAL 138 MISSING 0、REGRESSION_USER 6 MISSING 0，用戶回歸硬斷言全過。GPT 方案見審計目錄 GPT_PLAN455.md，self-review 見 SELF_REVIEW455.md，預判見 PREDICT455.md。

## 本輪修復

### 1. 旁白粵語口語洩漏（逐句重寫書面語，非逐詞換）

掃描：欄位掃描（synopsis／playerOffer／setting／title／label／notes／actTitle／actHint／hint／desc）＋ system beats ＋ sidecar 可見文字。修復：TRAIN_EVENTS_35（日結「課堂小插曲」八條＋fallback）、SET_CHOICES_35 六組、COMMIT48 六位女角（synopsis／playerOffer／system beats／result system／notes；已知句「冇跟／佢企喺」在林曉晴首段）、R_hiu_ending 旁白（base＋兩覆寫）、內嵌通告 synopsis 12 條、芬姐兩節點、WF3 五節點、R_so_meet gate、約會結果旁白＋選項 label（146 項）、romance pack 間接旁白、危機 notes、地點 desc（成衣檔／屋企／醫院）、醫院行動說明＋體檢確認框＋FAQ、撞期框、試鏡結果／何生來電旁白、情報站茶話池、家庭債 season 旁白、債權標題／toast、病倒日結旁白、人脈提示、events 訓練結果句。引號內原話與對白保留廣東話（全檔引號序列核實前後一致，僅 Choi synopsis 描述性引號一併書面語化）；阿偉括號內心獨白按灰色地帶裁決保留。

覆掃：synopsis／playerOffer／title／actTitle／actHint／hint／desc／system beats 命中 0；notes 殘留全在引號原話；label 殘留為引述式選項與既有按鈕名（睇手帳總結／睇進度／約佢出街，測試釘住，列跟進）。攻略引文核對：逐字引用命中 0（「嗰晚係你頂嗰？」兩處引用 NPC 對白原句，本輪保留），無需攻略同步。

r296 表情推導計數因旁白重寫分類移位已 resync（lin_hiu think 2、so think 3、tsui think 3、yip think 4、tsui sad 0——原 sad 句為系統旁白，書面語版分類轉 think；資產保留）。

### 2. 報紙 p1／p2

- p1：paper-on 作用域收下掣置中（覆寫 inline flex-end），mask dim .48→.74。量度：掣中心 194.8（視口中心 195）、高 56.9px。GPT 重評確認背景退居次要、動線自然；掣不疊紙底邊（守 v216）。
- p2：switchrow 去重複 border-top（pagefoot 已有線），margin-top 18px；頁尾線至掣頂約 26px。`.np214-short p`／`.np214-dek` keep-all：「鄰近涼茶舖」同列不拆。正文 keep-all 試驗令兩端對齊拉闊字距，GPT 點名犧牲閱讀節奏，已退回原排版。
- 共用部件逐消費頁覆核：晨報＋頒獎結果卡（35c）重截目視無退步。

### 3. 37b 頂部場景標籤

按 GPT 方案改左上角紙籤：left 12px、top 8px、width max-content、max-width 60%、字級 .8rem（12.8px）、字重 600、底 rgba(237,227,201,.92)、字色 #493B2B。量度：寬 113px（視口 29%）、對比 8.45:1。人物位置與鞋部裁切不動。

### 4. 評級後修復

- 08_loc_panel 首輪 C（名牌壓標題末字、立繪遮巧遇紀錄尾、提示「巧遇」拆行）→ has-owner 標題預留 164→206px、.enc446 容許折行、.story-pending384 keep-all → 重評 A。
- 措辭採納：rom_commit「沒有一同前往」；events「導師稱讚阿偉演得投入」；醫院 FAQ 書面語化。

## GPT 評級

最終 A4／B134／C0（舊 105：A3／B102；新增 33：A1／B32）。A 屏：08_loc_panel（本輪修復 C→A）、32b_intel_detail、board_390x844、end_E2（後三者未改屏重評波動，不當進步）。改動屏全 B。首輪 A3／B133／C1＋1 屏連線失敗（37_encounter_choice 補評 B）。

預判命中：日結／commit 旁白、paper p1 並排（dim 加強後點名消失）、p2 貼線＋拆詞、37b 標籤。漏判：08_loc_panel 遮擋（下輪清單加地點面板名牌／立繪遮擋）、86 日結日期指向、醫院成本標示。

## Suite

439 PASS／10 FAIL（穩定 pre-existing 十項：flash51、slot50、soft_tip_111、start53、weave43_static、weave44、weave49、wf5_87、wrap38_static、wrap38_logic）。錨點漂移逐個 difflib 核實純漂移後 resync（行數 54930→54932，CSS 淨 +2 行）；意圖性文字改動同步測試錨點（醫院有何用途、這一步需要一日、殺青那日才結算、人脈提示、茶話線等）；qa296/derive296.json 已還原不入版。

## 守住項目

對話全寬貼底紙面無白邊、「第 n／m 句」分工、ho_trust_60 可讀、對話不露出鞋部（用戶拍板）、對白次操作紙籤對比、資產 404 零缺檔、對白 keep-all、設定開關狀態標示。只改 UI／呈現層及文案：未改玩法／數值／結局條件／頒獎贏線 0.875／SAVE key／softRev／產品 ?v=；source 年份未手改。

## 未修跟進

- 按鈕名粵語層（睇手帳總結／睇進度／約佢出街）：測試與 driver 釘住，需專票同步改名＋錨點。
- 報紙「樂壇／片場」索引欄被 GPT 讀成關鍵詞清單（v454 索引行設計，改版面需另票）。
- 醫院「門檻寬容 10 點」術語與卡寬留白（GPT B 理由，設計層跟進）。
- 對話頂部時地資訊重複（主線橫欄＋首句旁白，GPT B 理由，屬既有呈現設計）。
