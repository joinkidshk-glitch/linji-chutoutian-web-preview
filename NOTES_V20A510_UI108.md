# NOTES_V20A510_UI108 — 第一百零八輪（v510）

> 基線 v509（main `fbbd6e37`，suite 438／11，GPT 定案 A55／B87／C0，計分 142）。本輪目標：v509 定案真跌 5 屏＋留 B 4 屏。

## 1. 改動一覽（8 項，index.html）

| # | 屏／位置 | 改動 | 依據 |
|---|---|---|---|
| 1 | 10_gig_detail／dayres398_rest（共用 upd493b） | 指示條去 track：`#mask .scroll-ind509` 背景透明、寬 5→6px、thumb 加深 rgba(107,83,64,.65)→.7；指示條顯示嗰陣，`hint493b` 隱藏＋`mi493b` 內 `.cn-scroll-hint468` 設 hidden（只限 day-res／casting-sheet-on modal） | v509 真跌：指示條壓內容區內側似分隔線；三重提示同場（指示條＋hint468＋外層報名提示） |
| 2 | dayres398_rest | 訓練片高 154→120px：`#mask.day-res.act-fx102.fx-train503 video{ height:120px!important;}`（`@media (max-height:700px)` 已有 128px 版，844 高唔適用） | v509 留 B：訓練插圖佔高，結算數值／課程通知／操作說明擠埋一屏 |
| 3 | dayres398_rest | 快進說明分層：`.ff-note508{ font-size:.8rem; line-height:1.5;}`＋padding-top 10→6px。**字句一字不改**（test 釘住，見 §2） | v509 留 B：快進掣下再列停止規則＋「已排定的行程照常進行」，操作說明密度高 |
| 4 | end_E7_review1991 | `.ending375-sheet{ padding-bottom:2px!important;}`（原 `padding:14px 16px`），sh 763→751，捲到底時首行與分隔線間距約 9px→約 21px。**唔再靠 capture backoff 試錯**（backoff 維持 26） | v509 留 B：捲到底時分隔線幾乎貼住「年終評核未達標」首行字頂；backoff 26→40→70→68→26 已到極限 |
| 5 | end_E3_boss／end_SS／end_E6_job／end_AK／end_SK／end_E4（共享 renderer） | L18447 replace 目標由 `"<br><span class='e375-sub488'>已償還 0 筆<br>別人欠你 0 筆</span>"` 改為 `"<br><span class='e375-sub488'>已償還 0 筆、別人欠你 0 筆</span>"`（次行兩行併一行，總行數 3→2；兩層寫法不變、資訊不變、「已償還」措辭不變；「、」唔會被其後 `.replace("筆 · ", "筆<br>")` 食走） | v509 留 B／真跌：零值「已償還 0 筆」略顯生硬。唔跟單輪理由刪次行（v508 教訓） |
| 6a | v423_25_09_ho_trust_60 | L35852「聽風聲」卡 hint：信任 ≥60 時加第三行 `<span class="ho460-line">內幕情報已開放</span>`（條件 `((S.npcs && S.npcs.agent)\|\|0) >= 60`；choiceHint 唔郁） | v509 真跌：已解鎖用途只喺下方便箋先見到，行動卡本身唔講 |
| 6b | v423_25_09_ho_trust_60 | L49993 已達 60 分支 `"\n\n"` 改 `"\n"`，同未達 60 分支寫法睇齊（項間空距收窄；「每項以句號收尾」不變；唔推翻 v507 空行裁決嘅理由係兩分支本屬同一類兩句一項） | v509 真跌：「引薦機會待何生派發。」同上一項空一整行，視覺脫離 |
| 7 | 05_map_studio | `#v-map:has(#map-confirm-plan433).map-polaroid{ filter:brightness(.72) saturate(.85);}`（`.map-polaroid` 含地圖圖＋pins＋地名籤；`#map-hint` 係兄弟節點唔受影響；頂欄唔郁） | v509 留 B：確認面板出現時地圖完整顯示無遮罩，模態感不清。判斷：確認面板係地圖自身底欄，唔係 modal——確認態壓暗地圖令聚焦確認 |
| 8 | （編號沿用 brief：上述 7 項計入第 1 項共用改動後實為 8 處落點；SELF_REVIEW510.md 列為 8 項——第 8 項即 05 壓暗） | — | — |

## 1b. Fix round 1 改動（首評後）

| # | 屏／位置 | 改動 | 依據／結果 |
|---|---|---|---|
| F1 | upd493b（L30103–30127）重構 | ①外層 guard 由 `if(!opts.paperSheet &&!opts.boardTall)` 改為 `if(!opts.paperSheet)`；hint 改 `let hint493b = null`，只在 `!opts.boardTall` 時建立（ending／reconfirm 態 remove 後設 null）。②`hint493b.hidden =...` 改 `if(hint493b) hint493b.hidden =...`（兩處）。③指示條條件加 `\|\| maskEl.classList.contains("board-tall392")`（board 捲動區即 `#modal-inner` 本身，同 day-res 一樣）。④indicator 內加：計 `atEndInd509`，`if(scInd509!== mi493b) scInd509.classList.toggle("has-more493", overInd509 &&!atEndInd509)`（只補內層 `.notice_sheet_body`；日結板／通告欄嘅 `#modal-inner` 已由上行 toggle） | 首評真跌 09b_board_filtered：①底部淡色橫帶穿過返回掣下半，似被截開。②頂部「篩選後 11 張」只見三張完整通告，無續讀提示。結果：橫帶係 F3 嘅事；指示條擴至通告欄（boardTall 文字提示已退役，指示條係唯一訊號） |
| F2 | 通告詳情卡底漸隱 CSS | L3533 日結漸隱規則之後加 `#mask.casting-sheet-on .notice_sheet_body.has-more493{ -webkit-mask-image:linear-gradient(to bottom,#000 calc(100% - 20px),transparent 100%); mask-image:linear-gradient(to bottom,#000 calc(100% - 20px),transparent 100%);}` | 首評：10_gig_detail／board_detail_calc 摺位落喺完整行＋留白之後，睇落已到底。結果：fix round 2 證實淨負面，已刪（見 F7） |
| F3 | 通告欄橫帶 | 刪 L9799 成條 `#mask.board-tall392.modal::after` 規則（bottom:64px、高 10px 漸隱帶） | 首評真跌：橫帶正正落喺返回掣（725.7–769.7）下半。探針：像素分析 y753–761 全幅微亮（Δ≤11）；消去實驗（隱藏第 4 張卡／隱藏掣後橫帶仍在）排除卡同掣本身。另：v398／v399 早已裁決刪通告欄底漸隱（「通告欄底漸隱已刪（摺位乾切，底墊保留）」），L9799 係 v502 違規重加，今次還原裁決 |
| F4 | 訓練片外框貼圖 | L9918 改為 `#mask.day-res.act-fx102.fx-train503 video{ object-fit:contain!important; background:transparent!important; width:auto!important; max-width:100%!important; margin:0 auto!important;}` | 首評：訓練圖置於近乎全寬框內，左右灰底似網頁播放器補邊。根因：contain 係刻意設定（唔裁切），16:9 片（960×540）在 338×120（2.82:1）框內只佔 213px 闊，左右各 62px 灰底。GPT 建議外框貼近圖像，唔放大唔裁切。結果：video x89.1／w211.8／h120／margin 63.1px 置中 |
| F5 | 小插曲分層 | L3603 `.res-sec374` font-weight 800→400，加 `#mask.day-res.result-notes.res-sec374.gold{ font-weight:800;}`（只保留小標粗體） | 首評真跌：27_dayres_01「課堂小插曲」整段粗體深啡，壓過虛線下方較淡「今日安排」。根因：L3603 成個 div 粗體；標籤 `<span class="gold">` 嘅 800 係繼承（`.gold` 本身只設顏色）。結果：合成 DOM 驗 div 400／gold 800 |

## 1c. Fix round 2 改動（fix round 1 重評後）

| # | 屏／位置 | 改動 | 依據／結果 |
|---|---|---|---|
| F6 | upd493b 指示條定位 | 先 `ind509.style.display = overInd509 ? "" : "none"`（先顯示先有 offsetParent；display:none 嗰陣 offsetParent 係 null），再以 offsetParent 為基準：`top = r509.top - pr509.top + 4`、`left = r509.right - pr509.left + 2`（原用 viewport 座標） | fix round 1 重評：09b_board_filtered 仍 B，GPT 話「右側未見捲動指示」。像素檢查證實重截圖入面完全無 thumb 像素——真缺陷，唔係誤讀。根因：指示條係 absolute，top／left 用 viewport 座標計，但佢嘅 offsetParent 係 `.modal`（position:relative，x=10、y=34.6），條被推咗去 modal 右緣 x=380 貼住金邊。gig 嗰個 offsetParent 係 #mask（0,0）所以之前啱。結果：board 指示條落返 x=370、y=50.6（捲動溝內），像素實見 thumb x370–375、y51–280（230px）；gig 保持 x=357、y=325、thumb 91px，無退化。教訓：指示條定位要逐 modal 類型核實 offsetParent（board／gig／dayres 三種唔同） |
| F7 | 刪詳情卡 fade（F2 還原） | 刪 `#mask.casting-sheet-on .notice_sheet_body.has-more493` CSS 規則＋JS toggle＋無用 `atEndInd509` const（日結板 fade L3533 保留） | fix round 1 重評：board_detail_calc 仍 B——fade 壓淡「預計播出 1990 年冬季」末行下半，似被擦去一截；10_gig_detail 仍 B——fade 喺 gig 幫唔到（GPT 仍話摺位睇落已到底）。F2 淨負面。結果：board_detail_calc 再評 A；gig sheet maskImage none，指示條仍在 357／325。教訓：fade 唔好壓喺文字上（v398／v399 已有前科） |

## 2. 探針量度（本輪）

- E7（backoff 26，scrollTop=155＝max 181−26）：`#modal` 高 759.6px（＝90vh 上限），底 828；`#modal-inner` ch 582、sh 763、底 664、padding-bottom 17.47px；sticky h3 底 116.4；第一組「本局結束原因」頂 79.9（標題藏喺 sticky 標題之下）；首行「年終評核未達標」頂約 125，與分隔線間距約 9px；傳聞「傳聞未經證實。」底 641，容器底 664；三掣在 `#modal-btns`（回顧手帳頂 672）。結論：首行間距要靠減短首行以下內容（sh −12）先可在捲到底時拉開，唔係靠頂部 padding。改後：sheet pb 2px、sh 731、st 123；原因標題頂 120.9（sticky 底 116.4，完全露出）、首行體文頂 ≥140.9（離分隔線 ≥24.5px，優於預計 21px）；傳聞卡底 648＜容器底 664。
- 10_gig_detail：`.notice_sheet_body` y321、高 312.7、ch 313、sh 1049；指示條 x357、y325、寬 5、高 304.7，thumb 高 91（約 30%）；`hint493b` 已隱藏；靜態 `.cn-scroll-hint468` 頂 643.7、底 678.7，喺 sheet 底（633.7）之下、sticky 於 `#modal-inner` 底；摺底末行「獲聘後 14 日內」底 628.2，sheet 底 633.7——摺位落在完整行之後，睇落已到底。
- dayres398_rest：`#modal-inner` y116、高 421.5、ch 422、sh 658、pb 28.78px；指示條 track y120–533.5，thumb 高 265（64%）；`hint493b` 可見，y541.5–568.5；摺底末行「新課程已開放」底 500.7，容器底 537.5，相差 37px——底漸隱（底邊 20px）落喺空白上，睇唔到。插圖係 VIDEO（`.act-fx102` trainA），唔係 `<img>`；快進規則係 `#modal-btns` 內 role:"note"、class `ff-note508` 嘅掣，文案 else 分支被 `tests/test_dayend189_logic.js:82` 釘住（「快進何時停止\n殺青／試鏡日結算後。\n快進期間跳過地圖操作。」），**唔可改寫**。
- 05_map_studio：確認掣 `#map-confirm-plan433`（button）y784.1–833.5，父容器 `#map-hint`（頂 650.2、底 845）；地圖圖 `hk_map_v10.jpg` y78.6–654.6；結構：`#v-map` ＞ `#map-bar`（頂欄）＋ `.map-wrap`（內含 `.map-polaroid`［地圖圖＋pins＋`.mn68` 地名籤＋會場籤］同 `#map-hint` 為兄弟節點）＋ `#book389-handle` 手帳掣。確認掣只在 `S.homeEditable`（本週行程未確認）時出現，撳落去 `enterHome(null, true)` 返手帳確認。
- v423_25_09_ho_trust_60：便箋父容器 `div.btnrow.loc-who-multi506` 頂 676、底 832；便箋文字 684–764，共 3 行＋一空行（80px）；「聽風聲」卡頂 387、底 495、高 108，hint 行「即時聽取今日消息；何生信任 +3–5」頂 418.8、底 458；`.ho460-line` 為 `display:block`。`enc79HoTrustLine()`（index.html L49993 前後）：未達 60 分支兩句用單 `\n` 分隔；已達 60 分支用 `\n\n`（空行）分隔——兩分支寫法不一致。改後：卡高 127.6（之前 108）、便箋 704–764＝60px 三行（之前 80px 四行位）、memo 文本 `\n` 無空行。注意：loc 面板實際渲染用 `choiceHint`（L51967 `const face = def.choiceHint || def.hint || ""`，經 `.replace(/。$/, "")` 去尾句號），hint 嘅 ho460-line spans 與 choiceHint 文本兩路徑皆已覆蓋。
- Board 橫帶（F3）：像素分析 y753–761 全幅微亮（Δ≤11）；消去實驗（隱藏第 4 張卡／隱藏掣後橫帶仍在）排除卡同掣本身；`#modal-inner` 底 716.7，帶應在捲動區底緣唔係掣列上。
- Board 無捲讀提示（F1）：捲動容器係 `#modal-inner`（top 44.6、bottom 716.7、sh 1937、ch 672、overflowY auto）；第 4 張卡頂 717，只差 0.3px 露唔出。測試限制：`tests/test_v434_static.py:14`、`tests/test_v436_static.py:18` 禁止文字提示「向上滑動查看其餘通告」／`board-scrollhint433`（v493 常駐提示退役）；`tests/test_v398_static.py:121`、`tests/test_v399_static.py:106` 禁止出現 `"#mask.board-tall392 #modal-inner{"` 字串；`tests/test_v437_static.py:12` 釘住 `#mask.board-tall392.gig-board-list{ padding-bottom:96px!important;}`。因此 board 只可用 DOM 指示條（無文字），唔可以加文字提示，亦唔可以加 `#mask.board-tall392 #modal-inner{` 規則。
- 訓練片灰底（F4）：L9918 `#mask.day-res.act-fx102.fx-train503 video{ object-fit:contain!important; background:#e9dfc8!important;}`——contain 係刻意設定（唔裁切），16:9 片（960×540，`assets/fx/fx_train_a.mp4?v=20a139`）在 338×120（2.82:1）框內只佔 213px 闊，左右各 62px 灰底。`.pin.pin-img` 嘅 contain（L2381）與此無關。L3560 嘅 `object-fit:cover` 被 L9918 蓋過。
- 小插曲全粗體（F5）：L3603 `#mask.day-res.result-notes.res-sec374{ font-weight:800;...}`——成個 div 粗體；標籤 `<span class="gold">課堂小插曲：</span>` 嘅 800 係繼承（`.gold` 本身只設顏色，L519）。renderer L22082 `formatResultNotes` 將含 `class="gold"` 嘅字串包成 res-sec374。
- 指示條定位 bug（F6）：`ind_all_probe.py`——board：indStyle left 368／top 48.64，offsetParent `.modal`（x=10、y=34.6），實落 x=380、y=85.3（modal 右緣）；gig：offsetParent `#mask`（0,0），實落 x=357、y=325（正確）；dayres 嗰次變體唔溢出（display:none，offsetParent null）。像素檢查：重截圖入面 board 指示條完全無 thumb 像素；gig thumb 實見 x714–724、y650–830（2x）。

## 3. 完整性（check_reps510，最終）

- CANONICAL 146 MISSING 0；REGRESSION_USER 16 MISSING 0；DISTINCT **143**（86b 今輪同 86c 唔同 hash，distinct 由 v509 嘅 142 回升 143）；DUP_GROUPS 3（皆已登記別名，BAD_DUPS []）；STATE_ASSERT_FAILS []；REPS_WRITTEN **142**（計分分母 142，同 v509）。
- distinct 142→143 係日結重截令 86b ≠ 86c（隨機結算文案），86b 仍係非計分探針，計分分母 142 不變——分母變化唔係進步或退步。
- 首次跑出 14 個 NO_SIDECAR，原因係 sidecars 未 copy，補 copy 後全過。
- 幾何：geometry510_after MAIN 390×844 paperTopRange 0、人物高差 0.0；ASSERT_OK。幾何檔已真實存在（`geometry510_after.json`）。
- 掃描：scan510 LEAKAGE_HITS 0；ORPHAN_BOTTOM_LINES 1 項已知假陽性（45d_sick_hospital「手帳」，同 v509）；PRESENT_CARD []。

## 4. 順序教訓（v510 新）

- 指示條定位要逐 modal 類型核實 offsetParent：board（`.modal`，position:relative）／gig（`#mask`）／dayres 三種 offsetParent 唔同；viewport 座標設 absolute 元素只在 offsetParent 係 (0,0) 嗰陣先啱。修法：先顯示（先有 offsetParent）再減去 offsetParent rect。
- fade 唔好壓喺文字上：詳情卡 fade 喺 gig 幫唔到、喺 calc 洗走末行，淨負面。v398／v399 通告欄底漸隱已刪係同一前科。
- 指示條擴至新 modal 類型嗰陣，要檢查 CSS 顯示規則：`.scroll-ind509` 預設 `display:none`，只在 day-res／casting-sheet-on 顯示；board 要加 `#mask.board-tall392 .scroll-ind509{ display:block; }`，否則 JS 起咗個 div 都係隱藏。
- 捲動容器要逐屏確認：board 捲動區係 `#modal-inner` 本身（sh 1937／ch 672）；詳情卡真捲動區係內層 `.notice_sheet_body`（sh 1049／ch 313），唔係 `#modal-inner`（overflow:hidden）。
- GPT 會喺修好一項後轉挑下一項（09b：橫帶＋無提示 → 指示條睇唔到 → 卡掣貼底邊；27_dayres_01：粗體＋灰底 → 今日安排唔喺同一視野）。fix round 預判要留「轉挑」一項；轉挑到共享組件間距／敘事順序嗰陣，唔好再追。
- 日結家族 A／B 隨機波動：同一屏唔同變體（隨機結算文案長短）可以 A↔B（dayres398_rest fix round 1 升 A、fix round 2 跌返 B；27_dayres_01 反向）。唔當實質升跌，唔追。
- `hint493b` 喺 ending／reconfirm 態會被 remove，upd493b 內引用要判空。
- `.map-stage{ position:relative}`，filter `.map-polaroid` 唔會移位地名籤；loc 面板 `.h` 實際用 `choiceHint`（L51967），唔係 `hint`。

## 5. GPT 評級（gpt-6.2-sol 經 88api2；142 屏）

- 首評：**A53／B89／C0**（對 v509 定案 A55／B87／C0 淨 −2）。改動屏（hash 唔同）39，真升 9、真跌 3；未改屏升 6、跌 14（波動）。見 `gpt510_split_first.json`。
- 首評改動屏真升 9：05_map_studio、27_dayres_05、86c_rest_dayend_ended、v423_25_09_ho_trust_60、end_AK、end_E3_boss、end_E4、end_E7_review1991、review_e7_summary。
- 首評改動屏真跌 3：09b_board_filtered、27_dayres_01、board_detail_calc。
- 定案（fix round 1 後）：**A55／B87／C0**（對 v509 淨 0）。fix round 1 重評 14 屏：dayres398_rest B→A、86_rest_dayend B→A；09b／27_dayres_01／board_detail_calc／10_gig_detail 留 B。
- 定案（fix round 2 後）：**A57／B85／C0**（對 v509 淨 **+2**；對首評淨 +4）。改動屏真升 11、真跌 1；未改屏升 6、跌 14（波動）。見 `gpt510_split.json`（定案）。fix round 2 重評 15 屏，calls 總計 171（142＋14＋15），0 fail，0 trunc。
- 定案改動屏真升 11：05_map_studio、09c_board_peak_bottom、27_dayres_05、86_rest_dayend、86c_rest_dayend_ended、v423_25_09_ho_trust_60、end_AK、end_E3_boss、end_E4、end_E7_review1991、review_e7_summary。
- 定案改動屏真跌 1：09b_board_filtered。
- 未改屏升 6：01_title、02b_newgame_after、36_after_reload、loc_tvb_kowloon、review_e7_trigger、review_e7_after。未改屏跌 14：08b_loc_panel_tv、11_suggest_row、12_notebook_progress、25_film_loc、28_clothing_shop、40_start_day、42_slot_overwrite、loc_ad_adm、loc_film_cotton、loc_rec_hk、userlabels4_430x707_user、v423_25_01_map_pin_crisis、rom_he_tail、gap_slot_manage_overwrite_confirm——皆屬波動。
- 9 個目標屏結果：升 A 7 屏（05、27_dayres_05、86c、v423_25_09、end_AK、end_E3_boss、end_E7）；留 B 2 屏（10_gig_detail、dayres398_rest）。另：board_detail_calc fix round 2 升 A；09b_board_filtered 首評跌、兩輪 fix round 後仍 B（轉挑卡掣間距）。
- 偏差記錄（唔跟／唔追）：
  - 27_dayres_05／86c「本週限制」句：logic-test 釘住 v504 定稿，唔郁；日結隨機波動唔追。
  - v423_25_03：GPT 誤讀（掣同籤相隔 131px，重疊 0），唔修。
  - paper_full_p1：探針證實提示正確、矩形係正常 modal 背景，屬偏差，唔修。
  - gap_awards_midceremony：兩輪 GPT 互相矛盾，保留補交代版，唔跟。
  - end_E3_boss「已償還 0 筆」：以合併一行處理，唔刪次行；五屏共享，唔逐屏各改。end_AK 屬 GPT 誤讀（理由自相矛盾）。
  - 10_gig_detail：fade 已證實幫唔到；指示條 thumb 91px／佔 track 約三成，喺捲動條語義上已經係標準「頂部、仲有內容」訊號。GPT 將 thumb 置頂讀成「無續讀訊號」，屬誤讀標準捲動條語義，唔為佢再改。
  - 27_dayres_01「今日安排唔喺同一視野」：隨機結算文案長短所致；敘事順序（昨日結算→今日安排→行動）正確，指示條已提示有餘下內容，地圖亦有今日安排。唔為旋轉 nitpick 重組 modal。fix round 2 變體已升 A，證實屬變體波動。
  - 09b_board_filtered 卡掣貼底邊：GPT 轉挑新項（指示條＋返回掣兩項舊投訴已確認解決）。「查看詳情」掣貼近卡底邊係共享卡組件設計，無遮擋無切字，唔為佢改共享組件。
  - dayres398_rest fix round 2 跌返 B：GPT 誤讀——紙面底緣其實完整可見（圓角底邊＋下方暗底），呢變體根本唔溢出、唔需要指示條；「快進說明區文字較密」一句 test 釘住唔可改寫。屬隨機變體波動，唔追。
- 預判命中／漏判：見 PREDICT510.md §4–§6。Fix round 1 預判命中 2（dayres398、86_rest_dayend 升 A）、漏判 4（根因：指示條定位 bug、fade 淨負面、GPT 轉挑）；fix round 2 預判命中 2（board_detail_calc、27_dayres_01 升 A）、漏判 1（09b 轉挑卡掣間距；dayres398 誤讀＋變體波動）。
- 兩輪 fix round 後停：餘下三個留 B（09b、10_gig_detail、dayres398_rest）皆係轉挑／誤讀／隨機變體，唔再開 fix round 3。

## 6. Suite

- `suite510_final.txt`：**TOTAL PASS 438 FAIL 11**（同 v509 基線 438／11）。11 項皆穩定 pre-existing：slot50 logic／static、wrap38 logic／static、flash51、soft_tip_111、start53、weave43、weave44、weave49、wf5_87。
- 首跑 428／21：新跌 10 項——其中 2 項係真回歸（v434／v436）：F1 註解入面寫咗被禁字串「向上滑動查看其餘通告」（兩 test 釘住該字串唔可以出現），已改寫註解（「釘住該句退役」），逐個覆驗通過；其餘 8 項（gift185、rom159、rom176、tang152、tang171、tang173、text125、travel114）皆行號釘漂移（index.html 淨 +10 行），由 `qa510/resync510.py` 按 difflib 映射重寫、內容逐字核實純漂移；重跑後回復 438／11。resync 途中 `lines[5506]` 計數斷言寫錯（3，實際 8 處）令腳本中途停，已獨立補做 L5356 一步（其餘 8 檔已寫入，唔重跑全腳本——重跑會雙重映射）。`qa296/derive296.json` suite 重跑會再生，commit 前已 `git checkout --` 還原，唔入版。
- v434／v436 教訓：註解入面都唔可以寫被禁字串——test 係全文比對，註解一樣中招。寫註解提及被禁概念嗰陣要用代稱（「該句」），唔好引原文。
