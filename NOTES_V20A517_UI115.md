# NOTES_V20A517_UI115.md — 第一百一十五輪（v517）

## 0. 接手交代

出貨員接手工作副本 `~/workspace/linji-work517`（分支 `v517-ui115`，HEAD v516 `7255ab40`＋未提交改動），範圍只係跑全套 suite、resync 行號釘、還原 `qa296/derive296.json`、寫呢份 NOTES。**無改 `index.html` 內容、無改 MEMORY.md。**GPT 首評／複評／終評 split、完整性、幾何數字按統籌 brief 寫實（出貨員未獨立覆核評級原始 log）；suite、resync、主檔字節係出貨員實測。

## 1. 修復清單（全部 index.html，改前已 grep tests）

| # | 屏／位置 | 改動 | 依據／探針數字 |
|---|---|---|---|
| 35c | `35c_awards_result`（P1） | 虛線框 `.psr-weak62` margin-top 0→32px（L9564，淨 +1 行；只限 `.paper-sheet.awd-result396` 結果卡，晨報／P2 唔郁） | `PROBE35C_517.md`：摺位 731 恒定唔郁；框頂 725→740.9；dist +6→−9.9；摺位下空隙 9.9px；cut 清零；miScrollH 1096→1112；上一格底 718→708.9；紙 marginTop 9.09px→0px；框 computed margin-top 32px；框 312×73.9；何生引言頂 821.8（框底 814.8，間距 7px，無重疊）。帽 ±8 唔係槓桿（加帽惡化 dist 6→14；減帽得 2px 空隙）。 |
| fix1 | `intel_spot_397` | 約會揀場卡簡介 `#rom159-date-list .act .h` text-wrap:balance（L9565，淨 +1 行；文案零改動） | `FIX1_517.md` §5：獅子山製片卡 26 字＋孤字「陣。」→14／14 字兩行，孤字行 0；七張卡末行最短 14 字；廟街卡兩行變一行；其餘卡行數不變；價錢／「約」掣／第五張卡摺位預露＋上滑提示不變；目視新截圖 hash `a8ef8b58955f`。副作用：第七張金龍茶餐廳卡「菠蘿油」喺兩行之間拆開，摺位下先見，接受。 |

### 35c 驗證（檔案版，獨立覆核 `verify35c_517.py`）

- 摺位 731 唔郁，框頂 740.9、dist −9.9、cut []，同探針 G1／G2／G3 三個樣本數字完全一致；兩個獨立運行逐字節再現。
- P1 捲到底 scrollTop 445／scrollH 1112，診斷框＋何生引言＋同屆提名＋第二版掣＋頁腳全部完整，無切字、無重疊。
- P2 頂逐字節同 v516 相同（hash `d9b90761d115`）；P2 底只差雙軌數字嗰行（`AWARDS62_TASTE` 隨機抖動，三輪三個數，唔係改動所致）。
- 三個相關靜態測試全過：`test_awards207_static` TOTAL FAIL 0、`test_awards62_static` ALL PASS、`test_newspaper214_award_static` RESULT PASS。
- v516 R-low-1（摺位掂虛線框）已關閉；v516 F4「摺位由 731 移到 ~756」嘅講法已證實唔成立，郁嘅係內容唔係摺位。

### Fix round 1（首評後，只順手修 1 屏）

首評未改屏跌 12，只修 `intel_spot_397` 一屏，其餘 11 屏當波動唔修（`FIX1_517.md` §4 逐屏理由）：08b／loc_tvb_kowloon 屬浮空簇；10_gig_detail 同像素 v516 終評話「有可見間隙」評 A，純正反讀法；23b／dayres398 係場景圖構圖；35_awards_ceremony 掣半透明係刻意設計；43 文案釘住 `tests/test_v426_static.py:35`；loc_hospital v505 已按 GPT 改過、再改係輪換 nitpick；review_e7 兩屏 v514 已改過一次／共用樣式；rom_he_career_page 白邊＋紙面遮鞋皆裁決保留。

## 2. GPT 評級（gpt-6.2-sol via 88api2）

- **首評 A51／B90／C0**（141 屏，對 v516 終評 A55／B86／C0 淨 −4）：改動屏（35c 家族 4 屏）真升 1（`35c_awards_result`）、真跌 0；未改屏升 7、跌 12。
- **複評 A85／B56／C0**（對首評淨 +34）：改動屏（fix1 intel 1 屏）真升 0、真跌 0（intel B→B；GPT 明寫獅子山「陣。已收回第二行，沒有孤字，讀起來順暢」，修復獲文字確認，但轉挑另外兩處拆字故留 B）；未改屏升 37、跌 3。**＋34 全部係同一像素重評波動，唔係 fix1 成效**（141 屏入面只有 1 屏改動，而佢無升；35c 底兩屏無改動下升 A，`loc_ad_central` 無改動下升 A——「人物有桌椅與地面承托」vs 首評「企枱面」，同一像素正反讀法）。
- **終評 A71／B70／C0**（第三評；對複評淨 −14，對首評淨 +20，對 v516 終評淨 +16）：改動屏真升 0、真跌 0（對複評）；未改屏升 13、跌 27。對首評：改動屏真升 2（`35c_awards_result_bottom`、`35c_awards_result_p2_bottom`）、真跌 0。
- **定案拆分（對 v516 終評口徑）：改動屏真升 3 屏**——`35c_awards_result`（P1 頂）、`35c_awards_result_bottom`（P1 底）、`35c_awards_result_p2_bottom`（P2 底）；**真跌 0**。`35c_awards_result_p2` 留 B（終評理由轉咗：相片白字「入圍者」貼燈點，唔再提「散場」）；`intel_spot_397` 留 B（終評確認孤字已無、行行勻稱，但星河卡「曉／晴說」拆開人名、尖沙咀卡「亮／起」拆散，同複評理由相同兩處）。
- **+16 唔係實質進步**：終評對 v516 淨 +16 A 入面，只有 3 屏係改動屏真升；其餘升跌全部係未改屏重評波動（三評之間同一像素升跌：首評→複評升 37／跌 3，複評→終評升 13／跌 27；複評 A85 本身就係波動高點，終評回落 A71，證明單一複評唔可以做定案）。intel A→B 唔計真跌：佢喺首評（改動前，像素同 v516 相同）已經由 A 跌去 B，屬重評波動，唔係 fix1 造成。
- **分母 141**（distinct 142，別名見 §3）。

## 3. 完整性＋幾何

- 完整性檢查：CANONICAL 146、MISSING 0、DISTINCT 142（dup groups 4 組同 v516 一字不差：86b／board／detail／rom_commit_result，全部已登記別名）、STATE_ASSERT_FAILS []、計分分母 **141**、用戶回歸集 16／0。**通過**（`reps517_integrity.json`）。35c 只重截 4 個 canonical 檔，其餘 142 檔係 v516 原檔；重截輪同獨立覆核輪 P1／P1 底／P2 逐字節相同。
- 幾何三態 paperTopRange **0**、人物高差 0.0，四組（encounter／mainline × 390×844／430×932）全過，ASSERT_OK。**通過**（`geometry517_after.json`）。

## 4. 預判命中／漏判（對照 `PREDICT517.md`，終評口徑）

- **命中**：P1 底 H4 摺位扣分句消失（P1 底升 A）；`board_detail_calc` 滑塊貼框照舊 B；`33b_ending_gate` 紅邊照舊 B；`loc_rec_wanchai` 浮空 B；`rom_commit_dialogue` 同一理由 B；`tut_02` 同一理由 B；`05_map_studio` 標籤再挑（地圖下緣標籤貼邊界＋週行程卡擁擠）；`09_board` 提示重複照舊 B；浮空簇首評 9 屏全部再被挑（首評口徑命中）。
- **半命中**：P2 頂「散場」留 B 但理由轉咗（相片白字「入圍者」貼燈點）；35c 家族預判 P1 頂 A、其餘三屏 B，實際 P1 頂 A、P1 底 A、P2 底 A、P2 頂 B；`87_wardrobe_tab` 留 B 但理由轉咗（無直達成衣店入口）；`rom_he_tail` 留 B 但理由轉咗（「那句話」斷行）；`25_training_loc`／`27_dayres_coffee`／`end_GH` 預判 A／B 隨機，終評全部升 A；「滑塊太幼」無被挑。
- **漏判**：① 32px 空隙「留白過多」（指定預判）——終評 P1 底理由「無」，GPT 無點名 32px 空隙；② P1 頂轉挑提示截紙——終評「無」；③ P1 底底部空白舊理由加重——終評「無」；④ P2 頂雙線框齊口截斷——終評無提；⑤ P2 底空白＋「散場」照舊 B——終評升 A；⑥ 浮空簇 9 屏照舊 B（指定預判）——終評口徑大漏判：11 屏浮空簇 10 A 1 B，9 屏入面 8 屏升 A，只剩 `loc_tvb_harbour` 留 B，理由已唔係浮空（簡介「歌手做訪問」語意 nitpick）；複評已有 6 屏升 A，預判喺首評成立、複評／終評失效；⑦ `35_awards_ceremony` 再挑「空」——終評升 A；⑧ `intel_spot_397` 第 5 張卡切半——終評無提，反而挑拆字；⑨ `21_debt` 照舊 B——終評升 A。
- **下輪硬檢查**：「留白多」唔係每次都扣分，唔好將留白預判當必然；浮空簇評級唔穩定——同一像素三評可以由 B 變 A，唔好將浮空 B 當永久狀態；複評數字唔可以做定案（見 §7）。

## 5. 偏差記錄（唔修）

- **浮空簇 9 屏留原生階段場景重繪**（評估見 `SCENE_REDRAW_ASSESS517.md`）。**本輪新增評估**：9 張圖無共用（每個地點各一張 `assets/story/locs/bg_loc_{locId}.jpg`）；4 張全幅重構（ad_adm、ad_central、rec_hk、agency_ho）、3 張中下段重構（tvb_longmen、film_cotton、rec_star）、2 張局部／微調（film_lion、tvb_harbour）；成類 12 張，另加 film_harbour、rec_wanchai、cafe_cha。根因係負責人腳位帶（圖高 33–66%）入面從來無地面（地面線全部喺 72% 以下，何生事務所圖內零地面）；CSS 已到頂。留原生階段，宜家唔重繪（工作量係重構、唔保證升 A、5 張圖同時係劇情場景底圖、原生階段本來就要重繪）。**數字更正**：v516 NOTES 寫「10 屏」，按 `gpt516/*.txt` 逐檔核實，終評 B 係 11 張（9 浮空＋2 其他：09_board、board_detail_calc），浮空簇本身係 9 張。**終評補記**：11 屏浮空簇終評 10 A 1 B，只剩 `loc_tvb_harbour` 留 B（理由已唔係浮空）；`32_cafe_intel` 終評留 B（霞姐雙腳落窗框前、鞋底同地面無可辨認接點，仍屬浮空類）；`loc_film_harbour`／`loc_rec_wanchai` 終評留 B（後者浮空理由、前者文案理由）。終評升 A 唔代表問題已修——同一像素三評升跌，唔好將終評 A 讀成缺陷消失。
- **35c P1 底／P2 底留白 136px**（135.8／136.1 CSS px）。**本輪新增**：`align403ScrollEdges` 墊 120px 共用機制（捲到底頂沿對齊行邊界，防半行切字）＋雙軌行 mb 8＋掣列 4＋2；唔係 mt32 副作用（v516 嗰陣同一 gap 已經存在）；縮 margin 收唔到、只會重切摺位；GPT「近 280」係 2x 截圖像素（136×2≈272）。留待 JS 根治票一併評估。
- **P2「散場」×4**。**本輪新增**：三處主文案 tests 釘住（`tests/test_v397_static.py:57`／`59`／`61`、`tests/test_v401_static.py:89`、`tests/test_v401_logic.js:140`），唔修；唯一無釘住嘅快訊行屬報紙快訊共用資料，單改無效兼郁埋晨報。
- **35c 摺位 JS 根治**。**本輪新增**：`awd403FoldAndHint()` 只認文字行、唔認框邊——虛線框頂邊比第一行文字高 7px（padding-top 6＋border 1），JS 每次都將摺位對到文字行頂上 1px；徹底根治要改 JS（hit 行喺 `.psr-weak62` 入面嗰陣用框 border-box 頂計 shift，並留返空隙），屬 JS 邏輯改動，建議另開票；其他賽果框頂變異（上面內容行數隨賽果文字變）連同處理。
- **intel 新拆字「曉／晴說」「亮／起」**。**本輪新增**：balance 修好孤字行之後，GPT 轉挑另外兩處中文字拆行；無明確安全修法（`word-break:keep-all` 會令中文唔識斷行；`text-wrap:pretty` 同樣會喺某處拆字；逐字加 `<wbr>`／零寬空格要改 intro 字串兼郁埋約會場景開場白），屬追分硬修，唔做。
- **未改屏跌 12 之 11 屏**。**本輪新增**（`FIX1_517.md` §4）：同像素 v516 終評 A，首評轉 B 屬重評波動／輪換 nitpick；浮空簇 2 屏按裁決留原生階段。
- **v516 偏差「35c 摺位掂虛線框」已關閉**（本輪 mt32 修好，P1 頂升 A）；「`loc_ad_central` 企枱讀法」根因未修，維持偏差（終評升 A 屬波動，唔當已修）。
- 其餘 v516 偏差維持：對話唔露鞋部、立繪白邊、人物 55–60%、37b 聚焦偏暗、38 切位、「尚未推出」、結局 focus 框、記數簿留白、86b/86c 底邊露題、review_e7 文案、32b 後果預告、confirm 焦點環、userlabels 主掣、傳聞來源句與 E7 結局名講法、報紙標題字級、`detail_390x844` 雙描邊、`loc_rec_hk` 人物裁至膝下屬 GPT 誤讀、`end_GH` 金框、`09b_board_locked` 頁首分行、v423_25_04「點按即前往赴約」、hint5 口徑。

## 6. v518 跟進

- 場景圖重繪評估已做（`SCENE_REDRAW_ASSESS517.md`），留原生階段；若用戶堅持宜家要做，先做 2 張試點（`bg_loc_film_lion.jpg` 最輕、局部清出中央地面；`bg_loc_tvb_harbour.jpg` 次輕、地面線上移約 12%），兩個 viewport 都要 A 先開其餘 7–10 張，唔得就停手。
- 35c JS 根治票：`awd403FoldAndHint()` border-aware（＋`align403ScrollEdges` 墊額一併評估），另開票。
- 未改屏跌家族只修有新真缺陷者（`TRIAGE517.md`：新真缺陷 0 屏，修法候選清單為空）。

## 7. 教訓（本輪新增）

1. **注入試驗會高估，檔案版先係真數**：摺位 JS `awd403FoldAndHint()` 會喺檔案載入嗰陣重算移紙量——注入嗰陣 JS 已經移好紙凍結咗（`sheet.style.marginTop = 9.09375px`），mt23 量到框頂 741；檔案版 mt23 只得 731.9、隙 0.9px，唔合格；mt32 檔案版先穩陣（框頂 740.9、隙 9.9px）。以後呢類探針一定要檔案版覆核，唔信注入數。呢個亦解開 v516 H4 檔案版減帽同注入量度出入 9.1px 之謎。
2. **複評 PROMPT 唔好將單屏 fix 描述放主文**：F1 段落放喺 PROMPT 主文，令 GPT 喺多屏理由尾加「F1 覆核／未能由呢張截圖核實五張揀場卡」一段（唔影響等級，但係噪音）；下輪單屏 fix 描述只放喺該屏 NOTES，唔放 PROMPT 主文。終評 PROMPT 已改（F1／35c 細節只放該屏 NOTES，無暗示任何屏升／跌）。
3. **+34 波動要第三評確認，唔好用單一複評做定案**：複評 A85／B56／C0 對首評 +34 全部係波動，終評回落 A71／B70／C0（對複評 −14）；若只用複評做定案，會將波動高點報做進步。定案必須用終評（第三評），匯報必須拆改動屏真升／未改屏波動。
4. **`test_rom159` 行號釘係 mt32 預存漂移**：fix1 落地前（淨 mt32 一行嗰陣）同一批 7 項一樣 FAIL（`FIX1_517.md` §5 已用暫時剔走 fix1 行覆核）；resync 要一併處理，唔好誤讀做 fix1 造成。

## 8. Suite／出貨

- suite 定案：`TOTAL PASS 438 FAIL 11`（11 項全部穩定 pre-existing，同 v516 基線逐項相同：slot50 logic/static、wrap38 logic/static、flash51、soft_tip_111、start53、weave43、weave44、weave49、wf5_87；首跑 430／19，8 項額外 FAIL 全部行號釘漂移，`qa517/resync517.py` difflib 映射重寫、內容逐字核實純漂移——總行數鏈 3 檔、openLoc DEF 2 檔、rom159 7 釘、rom176 6 釘、tang152 2 釘、text125 3 釘、travel114 FREE 46＋COUNT 13＋DEF／WRAPPER 常數——8 個測試逐個覆驗 PASS 後全套重跑回復 438／11）。`suite517_final.txt` 已留喺證據目錄 `~/workspace/linji-ui-audit-2026-11-24by/`（v516 出貨員漏咗，主對話要重跑補返；本輪已留低）。
- `qa296/derive296.json` 已還原，唔入版。
- 主檔字節：5,648,399（上限 5,726,915，低上限 78,516 字節）；總行數 56,926（v516 56,924，淨 ＋2）。
- 出貨：main `e5f6f18c`（工作副本 commit `508682fa` squash merge，11 檔）；Pages md5 `a543aa611a9c37a84569efb12352ff3b`，與本地 byte-identical（push 後約 18 分鐘同步，Last-Modified 已更新）；工作副本已刪。
