# NOTES_V20A509_UI107 — 第一百零七輪（v509）

> 基線 v508（main `6dc35199`，suite 438／11，GPT 定案 A47／B95／C0，計分 142）。本輪目標：v508 定案真跌 11 屏。

## 1. 改動一覽（10 項，index.html）

| # | 屏／位置 | 改動 | 依據 |
|---|---|---|---|
| 1 | 05_map_studio | 會場籤行高 14／14／13→13／13／12（籤高 45→42，籤底 285.4→281.6，離飛機頂 ~7px；三視口紅棉淨距 13.7–14.1）；錨點 aoff 維持 30 | v508 真跌：會場籤底緊貼飛機、籤身大半落跑道上 |
| 2 | 25_film_loc | `doneHead418` 按 `it.group` 映射（story→劇情／work→通告／train→訓練／rest→休息），摺疊列「已完成：劇情（1）▸／▾」 | v508 真跌：摺疊列只寫「已完成（1）」，唔講類別 |
| 3 | 38_confirm_choice | `body:has(#mask.on .reconfirm236)` 加 `#map-hint`、`#book389-handle`、`#v-map .map-me363` `visibility:hidden`（只限 reconfirm 態） | v508 真跌：遮罩下地圖左上空白膠囊籤＋底部兩個無字掣框仍可見 |
| 4 | dayres398_rest | 底漸隱：`#mask.day-res #modal-inner.has-more493` 底邊 20px mask 漸隱，`has-more493` 由 upd493b 同提示同一條件開關；690 頂帽試過反效果，已還原 720 帽 | v508 真跌：結算正文似已讀到底，正文邊緣無露出下一行亦無捲動位置 |
| 5 | rom_he_tail | 綠卡 template 刪 `<br>` 改空格；`.story-play.sp-next-step` 加 `text-wrap:balance`；動態字串本身唔改 | v508 真跌：綠卡三行，末行只剩「等著阿偉。」孤行 |
| 6 | end_E3_boss／end_SS／end_E6_job／end_SK／end_E4（共享 renderer） | 人情總帳零值措辭「已還清 0 筆」→「已償還 0 筆」（源字串＋renderer replace 目標同步）；兩層寫法不變；非零分支「你已還清的人情 N 筆」唔郁 | v508 真跌：零值明細似報告無發生嘅動作。教訓：唔刪次行（v508 證實） |
| 7 | end_ID | 傳聞「影藝獎最佳男主角提名可能會有你份」→「影藝獎最佳男主角提名，你可能都有份」；keep452 詞組 regex 加「你可能都有份」 | v508 真跌：傳聞語序偏書面 |
| 8 | end_E7_review1991 | `capture_expand509.py`：E7 捲到底後 backoff（見 §1b 演變 26→40→70→68→26） | v508 真跌：捲到底後只露出「評核線 120」一句，正文開頭似被截斷 |
| 9 | capture 腳本 | `capture_expand509.py` romance pattern 修正（commit 加「向她表明」，tail 改「暫不回答／向她表明」）；`capture_fix509.py` L75 stamina scrollIntoView 改用最短文字匹配版（同 `recap509_states.py`），加 `STAMINA_SCROLL_FIX` 印量度 | v508 交接：fix stamina 腳本 scrollIntoView 缺陷 |
| 10 | v423_25_03／paper_full_p1／gap_awards_midceremony | 無改動（偏差維持，見 §5） | v508 列為 GPT 誤讀／偏差／已裁決保留 |

## 1b. Fix round 改動（首評後）

| # | 屏／位置 | 改動 | 依據／結果 |
|---|---|---|---|
| 11 | dayres398_rest／10_gig_detail | 自繪 DOM 捲動位置指示 `.scroll-ind509`（track＋thumb，右緣內側 5px，由 upd493b 按捲動位置更新 thumb 幾何，冇溢出嗰陣隱藏；只限日結板＋通告詳情卡）。唔用原生捲動條：headless Chromium 用 overlay 捲動條，靜態截圖唔出 `::-webkit-scrollbar`（scrolltest 實測證實），首版原生 thin 條已撤回 | 首評：底漸隱無效（摺行唔貼底緣，漸隱落喺 33px 空白上）。結果：dayres398 指示條可見（thumb 265／track 414）；10_gig_detail 首版跟錯捲動區（見 12） |
| 12 | 10_gig_detail（指示條捲動區） | 指示條跟真捲動區量度：通告詳情卡真捲動區係內層 `.notice_sheet_body`（sh 1056／ch 317），唔係 `#modal-inner`（overflow:hidden，sh＝ch＝600）；日結板真捲動區就係 `#modal-inner`。動態提示（hint493b）維持跟 `#modal-inner`，唔同靜態 hint468 雙提示；內層捲動掛 scroll listener（`_ind509listened` 防重掛） | 探針：首版指示條喺 gig-detail display:none（over=false），因量度錯元素。結果：指示條可見（thumb ~92px／track 305px，約 30% 可見） |
| 13 | 27_dayres_coffee | `.map-me363` 隱藏由只限 reconfirm 態擴大到任何遮罩（`body:has(#mask.on) #v-map .map-me363`）；`#map-hint`／`#book389-handle` 保持只限 reconfirm | 首評真跌：咖啡屏遮罩下左上仍見半透明空白籤。結果：再評 A |
| 14 | 38_confirm_choice | 措辭 `今次與你互動的${nm483}，對你的好感度將會上升` → `${nm483}，對你的好感度將會上升`（fix round 2 再刪 `，`→`${nm483}對你的好感度將會上升`） | 首評：措辭似系統紀錄。定案再話逗號割裂句意（「林曉晴，」似呼喚）。結果：fix round 2 後再評 A |
| 15 | 402_43b_wait_hired | 正文開頭 `試鏡完畢，回去等消息——` → `回去等消息——` | 首評：標題同正文開頭重複。結果：再評 A |
| 16 | 43f_phone_fail_call | 落選卡去掉「來電內容：」，引號直接跟標題；另兩處「來電內容」（獲聘／人情獲聘）唔郁 | 首評：標籤多餘。結果：再評 A |
| 17 | 45c_sick_day2 | `醫生證明註明：` → `醫生證明上寫着：`（保留書面語；唔跟口語「病假紙」） | 首評：「註明」雙「明」拗口。結果：再評 A |
| 18 | end_CK | 傳聞 `要係真係拍成，話唔定…` → `真係拍得成嘅話，話唔定…`（已核實 keep452 regex 無「要係」／「拍成」保護項） | 首評：雙重條件拗口。結果：再評 A |
| 19 | 40_start_day | prestart／quota-locked 態收 has-board pin 金光：pin-img `filter:none !important; transform:none !important`，plab 歸返底色（border rgba(255,255,255,.2)／color cream／background rgba(26,20,16,.82)） | 首評：未開始態地點仍有醒目金邊。探針搵到真因：父層 saturate(0) 唔影響子元素自身 filter／border。結果：再評 A |
| 20 | end_E7_review1991 | backoff 演變：26（首輪）→40（fix round，GPT 話分隔線貼住首行字頂）→70（原因標題完整，但傳聞卡底「傳聞未經證實。」被截）→68（標題完整、傳聞仍截）→26（還原：原因首行＋傳聞卡全部可見，只係分隔線貼住首行字頂）。教訓：backoff 係頭尾取捨，唔係愈大愈好；26px 係內容完整嘅最大值 | 首評／定案：捲停位置問題。結果：還原 26px 後仍 B（分隔線間距 nit，見 §5 v510 跟進） |
| 21 | 10_gig_detail／board_detail_calc（fix round 2） | 指示條改放捲動區右緣外側 padding 溝（`left = right + 2`，原 `right - 9` 壓住內容） | 定案：指示條壓到「演技」欄綠勾、緊貼「簽約金」。結果：board_detail_calc 再評 A；10_gig_detail 仍 B（GPT 轉話指示條似分隔線＋提示重複，見 §5） |

## 2. 探針量度（本輪）

- 會場籤：390×844 籤底 285.4→281.6，離飛機頂 ~7px；紅棉淨距 14.1；430×707／430×932 淨距 13.8／13.7。錨點手術無效：aoff 30→25→20 落點完全一樣（styleTop 183.24、rect top 240.8）——`deCollideLabels363` 強制同紅棉籤 14px 間距，籤頂釘喺紅棉底＋14；aoff 0 更反落 249（底 291），推撞鏈超調（斜率約 −0.4；v507 嘅 16px 嘗試斜率 −2.86）。aoff 30 恰好落喺 14px 閾值，唔觸發推撞，係最乾淨值，故還原 30。教訓：地圖籤位由 deCollide363 嘅 14px 規則釘死，錨點 aoff 喺閾值內改動無效，唔好再試錨點手術；有效槓桿只有籤身尺寸。
- 日結 690 頂帽反效果：690 帽令捲動區頂緣下移 30px（modal 垂直置中，底緣唔郁），摺行由完整可見變成行匿埋（top 544，捲動區底 538），可見內容末尾留 33px 空隙，更似已讀到底。高度調校靠隨機結算文案斷行，唔可靠；已還原 720 帽，改用內容無關嘅底漸隱＋指示條。
- 底漸隱失效原因：dayres398 摺行係「今日安排」段，末行同底緣隔 33px 空白，漸隱落喺空白上睇唔到（探針：FADE_TOP hasMore=true、mask-image 生效，但目視漸隱喺空白上）。故加自繪指示條（內容無關訊號）。
- 原生捲動條唔現形：scrolltest 測試頁證實 headless Chromium（chromium_headless_shell）用 overlay 捲動條，`::-webkit-scrollbar` 喺靜態截圖完全唔出（右緣全係底色）。以後捲動位置指示一律用 DOM 元素，唔好靠原生捲動條。
- 指示條量度（dayres）：track 高 414，thumb 高 265（＝414×422／658，可見比例），thumb 頂 0（scrollTop=0），x 355（捲動區右緣 364 內側 9px；fix round 2 改放外側，gig-detail x 346→357）。
- 指示條量度（gig-detail）：`.notice_sheet_body` sh 1056／ch 317（真捲動區）；`#modal-inner` sh＝ch＝600 overflow:hidden（唔捲）。指示條 track 高 305，thumb ~92px（約 30% 可見）。
- 40_start_day prestart：pins opacity .65＋filter saturate(0) 已生效，但 has-board pin-img 金暈（L997 drop-shadow）＋plab 金邊（L1001）係子元素自身 filter／border，唔受父層影響；修後 imgFilter none、imgTransform none、plabBorder 返底色。plabColor 量度 transparent 屬量度目標問題（首個 has-board .plab），截圖核實籤可讀。
- E7 backoff 量度：sticky 標題底緣 124；backoff 26 時原因組頂 80（標題全隱、原因首行可見、傳聞可見）；backoff 40 時組頂 94（「本局結束原因」標題頂緣被切、只剩底邊一線）；backoff 68 時組頂 122（標題完整、傳聞尾段被截）；backoff 70 時上一行字腳仍露 2–3px。70px 係理論邊界值，但量度與字形有數 px 誤差。
- 38：探針「過一日」掣 top 789.1、「金鐘創意」籤 bottom 658.4，重疊 0，相隔 ~131px（v423_25_03 誤讀證據，沿用）。
- rom 綠卡：17／13／15 字，末行無孤行（`text-wrap:balance` 跨 `<br>` 無效，刪 `<br>` 先有效）。
- 43f 第一版短錨點教訓：heredoc 經 JSON 傳遞會食一層反斜槓，`\\"` 變 `\"`，Python 字串入面 `class=\"keep452\"` 變 `class="keep452"`，同檔案嘅 `\"` 對唔上，assert 失敗——改用唔含轉義引號嘅短錨點先成功。JSON＋heredoc＋Python 三層轉義要小心。

## 3. 完整性（check_reps509，最終）

- CANONICAL 146 MISSING 0；REGRESSION_USER 16 MISSING 0；DISTINCT 142；DUP_GROUPS 4（皆已登記別名，BAD_DUPS []）；STATE_ASSERT_FAILS []；REPS_WRITTEN 142（計分分母 142，同 v508）。
- distinct 143→142（fix round 日結重截令 86b_rest_dayend_after_cancel 同 86c_rest_dayend_ended 撞 hash db26f7703d02；86b 已登記為 86c 別名（非計分探針），BAD_DUPS []，計分分母 142 不變——分母無變，唔係進步或退步）。
- 過程中攔截到嘅重複：rom_he_tail／rom_commit_result 首輪唔相同（卡面一致，只係暗底背景人物可見度唔同——背景場景動畫幀差異），fix romance 組重截一次後兩檔 hash 一致，distinct 回復 143（其後 86b／86c 相撞，distinct 再落 142，見上）。另：VM 重啟中斷首輪截圖鏈（/tmp 清空，log 丟失），已由 resume 腳本補截；capture509_viewports.py 七屏原不在派工清單，check_reps 攔截 MISSING 8 後補跑。
- 幾何：geometry509_after MAIN 390×844／430×932 paperTopRange 0、人物高差 0.0；ENC 同樣 0／0.0；ASSERT_OK。geometry509_before 亦 0／0.0（本輪無改幾何）。幾何檔已真實存在（`geometry509_after.json`／`geometry509_before.json`）。
- 掃描：scan509 LEAKAGE_HITS 0；ORPHAN_BOTTOM_LINES 1 項已知假陽性（45d_sick_hospital「手帳」，同 v508）；PRESENT_CARD []。

## 4. 順序教訓（v509 新）

- 原生捲動條唔好用：headless 靜態截圖唔出 `::-webkit-scrollbar`（scrolltest 證實）。捲動位置指示一律用 DOM 元素。
- 通告詳情卡真捲動區係內層 `.notice_sheet_body`，唔係 `#modal-inner`（overflow:hidden）。量度捲動前先確認邊個元素真係捲（sh＞ch＋overflow-y:auto），唔好假設 `#modal-inner` 就係捲動區。
- 指示條唔好放捲動區右緣內側：內容會伸到捲動區右緣（綠勾／簽約金），指示條會壓住佢哋。放右緣外側 padding 溝（right＋2）。
- E7 backoff 係頭尾取捨：內容 763px／視口 582px，原因標題＋傳聞尾段無法同框；backoff 愈大顧頭唔顧尾。26px 係內容完整嘅最大值，唔好為咗標題完整而截走傳聞。
- prestart 降權要逐層收：父層 `saturate(0)` 唔影響子元素自身嘅 `filter:drop-shadow` 金光暈＋`border-color` 金邊。
- 遮罩下空框係全系統問題：唔係 reconfirm 專屬，故事遮罩（咖啡屏）同一問題；`.map-me363` 要任何遮罩下都隱藏。
- 日結重截會令 86b 同 86c 撞 hash（隨機結算文案）：已登記別名，計分分母唔變，唔使追返 distinct。
- 長時間任務用 nohup＋log 檔放證據目錄（唔放 /tmp，VM 重啟會清空）。

## 5. GPT 評級（gpt-6.2-sol 經 88api2；142 屏；首評 142 calls 0 fail 0 截斷；fix round 16 calls；fix round 2 4 calls）

- 首評：A48／B94／C0（對 v508 定案 A47／B95／C0 淨 +1）。改動屏（hash 唔同）75，真升 10、真跌 10；未改屏升 8、跌 7（波動）。見 `gpt509_split_first.json`。
- 首評改動屏真升 10：08b_loc_panel_tv、25_film_loc、loc_film_cotton、v423_25_01_map_pin_crisis、rom_he_tail、end_SK、end_SS、end_ID、end_E6_job、gap_slot_manage_overwrite_confirm。
- 首評改動屏真跌 10：10_gig_detail、27_dayres_05、27_dayres_coffee、402_43b_wait_hired、40_start_day、43f_phone_fail_call、45c_sick_day2、v423_25_09_ho_trust_60、end_CK、end_AK。
- 定案（fix round 1 後）：**A53／B89／C0**（對 v508 淨 +6）。改動屏真升 12、真跌 6；未改屏升 7、跌 7（波動）。
- 定案（fix round 2 後）：**A55／B87／C0**（對 v508 淨 +8；對首評淨 +7）。改動屏真升 13、真跌 5；未改屏升 7、跌 7（波動）。見 `gpt509_split.json`（定案）。
- 定案改動屏真升 13：08b_loc_panel_tv、25_film_loc、27_dayres_01、38_confirm_choice、42_slot_overwrite、loc_film_cotton、v423_25_01_map_pin_crisis、rom_he_tail、end_SK、end_SS、end_ID、end_E6_job、gap_slot_manage_overwrite_confirm。
- 定案改動屏真跌 5：10_gig_detail、27_dayres_05、86c_rest_dayend_ended、v423_25_09_ho_trust_60、end_AK。
- 11 個目標屏結果：升 A 6 屏（25、rom、SK、SS、ID、E6_job）；留 B 5 屏（05、38、dayres398、E3_boss、E7）。其中 38 經 fix round 2 升 A（最終 7 屏升 A）。v423_25_03、paper_full_p1、gap_awards_midceremony 留 B 屬預期（偏差／已裁決保留）。
- 偏差記錄（唔跟／唔追）：
  - v423_25_03：GPT 誤讀（掣同籤相隔 131px，重疊 0），唔修。
  - paper_full_p1：探針證實提示正確、矩形係正常 modal 背景，屬偏差，唔修。
  - gap_awards_midceremony：兩輪 GPT 互相矛盾，保留補交代版（清晰優先於精簡），唔跟單輪理由改。
  - 05_map_studio 週行程確認面板：GPT 轉挑面板模態感不清——面板係地圖畫面自身底欄，唔係 modal，地圖就係主內容，唔加遮罩；屬 GPT 誤讀，唔修。
  - 05_map_studio 錨點：手術證實無效，還原 30；跑道重疊屬地圖幾何約束，唔追完美。
  - end_E3_boss／end_AK「已償還 0 筆」：同一字句五屏共享，SS／E6_job／SK 升 A、E3／AK 跌／留 B，屬重評波動＋GPT 誤讀（AK 分唔清「已償還」定「已還清」）；唔逐屏改寫。
  - 27_dayres_05「本週限制」句：logic-test 釘住 v504 定稿，已裁決偏差，唔跟移除。
  - v423_25_09_ho_trust_60：(a)「聽風聲」卡唔講內幕情報用途——便箋本身已寫明「可從「聽風聲」取得」，資訊喺同一屏，唔改卡描述；(b)「引薦機會待何生派發。」同上一項空一行——v507 UI105 裁決「每項以句號收尾，項間空行分隔」，同 GPT 訴求直接衝突，唔改。
  - 43f 另兩處「來電內容」（獲聘／人情獲聘）：未被點名，嗰兩張卡訊息較多，標籤有區分作用；跨系統一致性記低，唔喺本輪擴大。
- v510 跟進（定案理由，唔喺本輪）：
  - 10_gig_detail：指示條改放溝後，GPT 轉話指示條似分隔線＋提示重複。考慮指示條再收窄／減淡，或接受為標準捲動條視覺。
  - end_E7_review1991：backoff 26 還原後，GPT 返去話分隔線貼住首行字頂。頭尾取捨已到極限（內容 763px／視口 582px）；要根治需改 code 層佈局（例如縮短 sticky 標題高度／減少內容間距），唔係 capture nudge。
  - dayres398_rest：GPT 話訓練插圖佔高＋提示＋指示條略重複＋快進規則密度高。插圖高度同快進規則密度屬設計取捨；提示＋指示條重複問題可考慮日結板唔出文字提示（只留指示條＋漸隱），但要評估玩家會否唔識捲。
  - 27_dayres_05／86c_rest_dayend_ended：日結家族隨機文案波動（「本週限制」句已釘住；86c 時間表述 nitpick），唔追。
- 預判命中／漏判：見 PREDICT509.md §4。

## 6. Suite

- `suite509_final.txt`：**TOTAL PASS 438 FAIL 11**（同 v508 基線 438／11）。11 項皆穩定 pre-existing：slot50 logic／static、wrap38 logic／static、flash51、soft_tip_111、start53、weave43、weave44、weave49、wf5_87。
- 首跑 430／19：新跌 8 項（gift185、rom159、rom176、tang152、tang171、tang173、text125、travel114）皆行號釘漂移（index.html 淨 +31 行），由 `qa509/resync509.py` 按 difflib 映射重寫、內容逐字核實純漂移；重跑後回復 438／11。`qa296/derive296.json` suite 重跑會再生，commit 前已 `git checkout --` 還原，唔入版。
