# NOTES_V20A518_UI116.md — 第一百一十六輪（v518）

## 0. 接手交代

本輪係**覆核輪，零 code 改動**。工作副本 `~/workspace/linji-work518`（分支 `v518-ui116`）HEAD `19df899a`＝v517 main，`git status` 乾淨，`index.html` 5,648,399 字節、md5 `a543aa611a9c37a84569efb12352ff3b`，同常駐 clone main 逐字節相同。v517 兩行改動（L9564 `margin-top:32px`、L9565 `text-wrap:balance`）原位無變。

本輪做咗三件事，全部唔改 code：① 自我校正（`SELF_REVIEW518.md`）——覆核 v517 兩行改動零退化、浮空簇無退化、v517 終評跌 8 屏 triage；② 對抗式預判（`PREDICT518.md`）；③ 兩份跟進核實／評估——`VERIFY518.md`（核實 `SCENE_REDRAW_ASSESS517`）同 `JS_ASSESS518.md`（35c 摺位 JS 根治評估）。之後交 GPT（gpt-6.2-sol）三評。**本輪唯一 commit 係呢份 NOTES**，無內容 commit。

主檔上限 5,726,915 字節（v513 F0 重訂），現 5,648,399 字節，低上限 78,516 字節；零改動故不變。

## 1. 跟進核實（VERIFY518＋JS_ASSESS518 結論）

### 1.1 VERIFY518：`SCENE_REDRAW_ASSESS517` 數字大致屬實，兩處實質更正

核實對照 `gpt516/*.txt`（141 檔）＋`gpt516_split_first.json`／`gpt516_split_final.json`，逐檔讀過終評理由：

- 屬實：14 張首評真跌、終評 11 B／3 A、9 張浮空簇逐屏理由、2 張非浮空（09_board、board_detail_calc）、成類 12 張圖、重繪分級加總（全幅 5／中下段 4／局部 3）、5 張劇情底圖出現次數（grep 計數）、構圖百分比 spot-check（agency_ho 零地面、tvb_longmen 木門 42–78%／地面 78% 起、ad_central 會議枱 55–75%／地面只剩底部 8–10%）、「底部加地面修唔到」（3 張底部本身已有地面／枱面，問題係腳位帶 33–66% 內無地面）、`.loc-bg` 全幅底＋cover 無垂直裁切餘量。
- **更正①「9 張圖各只影響一屏、無共用」錯**：3 張圖共用——`agency_ho`（3 屏：v423_25_07／08／09）、`ad_adm`（2 屏：loc_ad_adm＋v423_25_02）、`cafe_cha`（2 屏：32_cafe_intel＋v423_25_04）。9 張圖共影響 13 屏，唔係 9 屏。浮空終評 B 嘅地點屏實為 **16 張**（9＋3＋4），唔係 12 張屏；**圖數 12 張本身無錯**（新增 4 屏共用已計入嘅 3 張圖，無新圖）。漏計嘅 4 張：v423_25_02_loc_who_crisis、v423_25_04_loc_commit_action、v423_25_07_ho_trust_low、v423_25_08_ho_trust_mid，終評全部 B、理由明寫浮空。另外 film_harbour、rec_wanchai 首評係 A、終評先跌返 B，唔係「首評跌屏」，ASSESS 無提及呢個反轉。
- **更正②附錄標籤錯**：`gpt516/*.txt` 標為「第二評」錯，實為**終評（fix2 後第三評）**——逐檔對上 `grades516_final`（141/141 一致），唔係 `grades516_second`。數字結論唔受影響，但標籤要改。另：終評總數 A55／B86 同首評總數撞數係巧合，中間有 31 屏首評↔終評翻轉。
- 小錯：§5.1「`scene_new/refs/` 現存 7 張」實為 6 張圖片＋1 份 `SOURCES.md`；「9 張地面線全部喺 72% 高度以下」措辭含糊，應寫明係「在畫面 72% 高度或以下（即更近底部）」；5 張劇情底圖 grep 計數含 `LOC_SHEET_BG` 一次在內，真正劇情場景指派係 film_harbour 3 次、cafe_cha 4 次、film_lion 2 次、rec_hk 1 次、ad_central 1 次，唔好直接讀成「劇情使用次數」。
- 建議判斷：**留原生階段＋2 張試點仍然合理**。數字修正後工作量不變（仍係 12 張圖，全幅仍係 5 張）；試點兩張（film_lion、tvb_harbour）本身各只影響一屏、無共用問題。補一句：試點若成功，推廣時要計埋共用屏——agency_ho、ad_adm、cafe_cha 三圖共 7 屏會一併受惠／一併要覆核；重繪 brief 仍須寫明「右中部腳位帶 33–66% 要有可讀地面橫線」。

### 1.2 JS_ASSESS518：35c 摺位 JS 根治評估——前提更正，分兩票

評估對照常駐 clone main `19df899a`，參考 `PROBE35C_517.md`（摺位 731、框頂 725、JS shift 9.09px、mt32 繞過方案）。

- **前提更正**：`awd403FoldAndHint` 唔係「全 modal 共用機制」——佢只影響頒獎結果紙（開首守衛限 `.awd-result396`，全檔只 L39672 一處生成）。真正全 modal 共用嘅係同捆嘅 `fold408Align`＋`align403ScrollEdges`。兩者唔好混為一談，開票同測試範圍差好遠。
- 根因：虛線框 `p.psr-weak62` 嘅 border-box 頂比佢第一行文字頂高 7px（`padding-top:6px`＋`border:1px`，L827）。JS 只認文字行、唔認框邊，將文字頂對到摺位下 1px，框邊即永遠喺摺位上 6px 被切。v517 `margin-top:32px`（L9564）係繞過，唔係根治。
- 根治規模細：只改 `awd403FoldAndHint` 一個函數，約 **10–20 行**＋守衛條件（只認框頂離行頂 ≤ 約 12px 嘅近框，唔可以一路行到 `.paper-sheet`／`.np214-page`；clearance 改為 `fold − effectiveTop + 8`；迭代迴圈同步用 `effectiveTop`）。**值得喺網頁版做，但分兩票**：票 1 只改 `awd403FoldAndHint`（網頁版做，風險圍得住——只影響 35c 家族四屏）；票 2 `fold408Align` 同類盲點（留原生階段——佢經 `modal()` 影響全 app 所有 modal，106 處 `modal(` 呼叫，回歸成本高，唔值得為網頁版冒險）。`align403ScrollEdges` 唔應該一併改（候選已含 block 邊界）。
- 風險清單 R1–R7：框祖先認錯衝 64px cap、clearance＋32px 疊加（框頂離摺位 ~35px、首屏更空）、迭代迴圈新舊標準打架、定版後重跑跳變、改 `fold408Align` 擴散、唔郁 `align403ScrollEdges`、`.awd-next403` 提示元素有 awards 測試釘住。L9564 去留必須喺票內寫明（保留／收細／刪除），唔可以兩重修正靜默疊加。
- 驗收標準 A1–A7 已備（A1 摺位 731 下框頂邊完整喺摺位之下 ≥8px、cut 為空、兩個 viewport；A2 至少 3 個唔同賽果樣本，先將 L9564 還原做 0 再量，證明 JS 本身頂得住；A3 P1 底／P2 頂／底一致；A4 摺位唔郁、shift ≤64px cap、紙頂唔低過改前多 15px；A5 回歸抽查 09_board、board_detail_calc、27 日結、33 結局、08 地點面板；A6 三份 awards 靜態測試全過、suite 唔新增 FAIL；A7 L9564 去留寫明）。**開票前等用戶拍板。本輪唔改 JS。**

## 2. GPT 評級（gpt-6.2-sol，141 計分）

三評軌跡：**首評 A59／B82／C0 → 第二評 A77／B64／C0 → 終評 A76／B65／C0**。

|  | A | B | C | 對照 |
|---|---|---|---|---|
| 首評 | 59 | 82 | 0 | 對 v517 終評 A71／B70／C0 淨 −12；改動屏空集；未改屏升 10、跌 22 |
| 第二評 | 77 | 64 | 0 | 對首評 ＋18、對 v517 ＋6；未改屏升 21、跌 3（對首評；改動屏空集） |
| 終評 | 76 | 65 | 0 | 對第二評 −1、對首評 ＋17、對 v517 **＋5**；未改屏對第二評升 10、跌 11；對 v517 升 24、跌 19 |

**誠實口徑（必讀）**：本輪零 code 改動，改動屏集合係空集，＋5／＋17 全部只係重評波動，**唔係進步，唔好咁報**。同 v517 唔同嘅係，第二評幾乎原數定案（只回落 1），唔似 v517 複評 A85 → 終評 A71 大回落——但呢個只係話今輪三評之間穩定啲，唔係話畫面好咗。

### 2.1 浮空簇追蹤（11 屏：9 屏＋08b／loc_tvb_kowloon）

終評 **1 A／10 B**：只有 `loc_tvb_kowloon` 終評 A（v517 A → 首評 B → 第二評 B → 終評 A）；`25_film_loc` 同 `loc_ad_central` 第二評升 A 後終評翻返 B；其餘 8 屏三評全 B，`loc_tvb_harbour` 四評全 B（v517 終評 B 起計）。同一像素三評反覆翻轉，證實浮空 B 唔係永久狀態——但亦證實唔係已修：終評 B 嘅 10 屏入面，`loc_tvb_harbour` 終評理由翻出浮空（鞋底映在玻璃窗框前、同底部地磚無接點），`32_cafe_intel`／`loc_film_harbour` 反而終評升 A（見 §4）。按 VERIFY518 更正，浮空終評 B 嘅地點屏實為 16 張（12 張圖），唔係 12 張屏；本輪浮空簇 11 屏口徑維持 v517 追蹤表，16 屏全數見 VERIFY518 §5。

### 2.2 35c 簇追蹤（4 屏）

終評 **1 A／3 B**：`35c_awards_result`（P1 頂）三評全 A；`35c_awards_result_bottom`（P1 底）、`35c_awards_result_p2`（P2 頂）、`35c_awards_result_p2_bottom`（P2 底）三評全 B。P1 底／P2 底 v517 終評係 A，本輪三評齊跌 B，純波動——像素零變動（SELF_REVIEW518 實測摺位 731、框頂 740.9、dist −9.9、cut []，同 v517 逐項一致）。P1 底終評理由正正係「雙軌行同收尾掣之間留白過多」，即 PREDICT518 項 2 預判過嘅翻出風險成真；P2 頂終評理由翻出「散場」重複（見 §4 項 3）。35c 摺位 JS 根治另開票（見 §1.2、§6），等拍板。

## 3. 完整性＋幾何

- 代表集完整性（`check_reps518.py`，`reps518_integrity.json`）：canonical **146**、missing **0**、distinct **142**、dup groups **4** 皆已登記（86b／board／detail／rom_commit_result 四個別名）、計分分母 **141**、用戶回歸集 **16** 齊全、STATE_ASSERT_FAILS **[]**。同 v517 完全相同；`shots518`／`sidecars518` 係 `shots517`／`sidecars517` 嘅 hardlink 副本（同一 build、同一 HEAD，唔係舊圖冒充新狀態——本輪無任何樣式改動，無屏需要重截）。
- 幾何三態（`geometry518.py --label after --assert`，`geometry518_after.json`）：4 組（encounter／mainline × 390×844／430×932）三態齊全、paperTopRange **0**、人物高差 **0.0**，**ASSERT_OK**。
- 35c 獨立覆核（`verify35c_518.py`，檔案版實測）：摺位 731、框頂 740.9、dist −9.9、摺位下空隙 9.9px、cut []、miScrollH 1112、sheetMT 0px、上一格底 708.9；P1 頂／P2 頂同 v517 canonical 逐字節相同；P1 底／P2 底只差雙軌數字行一帶（y 1216–1242，3,076px，TASTE 抖動隨機噪音，SELF_REVIEW517 §3 已記錄）。**v517 兩行改動零退化。**
- 副 viewport（`probe518_viewports.py`）：430×707／430×640 地名籤 17 個、溢出 0、橫向溢出無、確認掣底距 10px。
- 洩漏掃描（`scan518.py`，`leakage518.json`）：LEAKAGE_HITS **0**。ORPHAN 1 項（`orphan518.json`）：45d「手帳」屬掃描誤報——底欄「手帳」掣本身（x330／y788／52×44），v514 起舊有假陽性，唔係新嘢。
- 傳聞關鍵詞組「茶餐廳傳聞」「傳聞未經證實。」喺全部結局／E7 sidecar 入面均為完整 leaf，無拆散。

## 4. 預判命中／漏判（對照 `PREDICT518.md`，終評口徑）

| 預判項 | 終評結果 | 命中／漏判 |
|---|---|---|
| 1 35c P1 頂留 A | A／A／A | **命中** |
| 2 35c P1 底留 A（翻出風險中） | B／B／B，終評理由「雙軌行同收尾掣之間留白過多」 | **漏判**——翻出風險成真；「留白多」唔係每次都扣分，但今輪翻出 |
| 3 35c P2 頂留 B，理由三選一 | B／B／B，終評理由翻出 (b)「散場」重複 | **命中**（B 本身＋理由 (b)） |
| 4 35c P2 底留 A（翻出風險中） | B／B／B | **漏判** |
| 5 35c 家族：P1 頂 A、P1 底 A、P2 頂 B、P2 底 A | 實際 A／B／B／B | **漏判**（P1 底、P2 底齊跌 B） |
| 6 浮空簇 9 屏：唔齊 A 唔齊 B，理由隨機翻出 | 終評 1 A／10 B（11 屏口徑）；25_film_loc、loc_ad_central 第二評升 A 後終評翻返 B | **命中** |
| 7 loc_tvb_harbour 最有可能留 B | B／B／B，四評全 B；終評理由翻出浮空 | **命中** |
| 8 跌 8 家族 A／B 隨機（逐屏） | 02／05b／28／42／detail／review_e7_after／review_e7_trigger 終評全部升 A；intel 留 B | **命中**（隨機預判：7 升 1 留，證實隨機；逐屏邊個升邊個留無得硬估） |
| 9 intel_spot_397 留 B（拆字理由） | B／B／B，終評理由原句：星河「曉／晴說」拆人名 | **命中** |
| 10 09_board 提示重複照舊 B | B／B／B，同一理由 | **命中** |
| 11 board_detail_calc／detail_430x932 讀法輪換 | 兩屏終評皆升 A（board_detail_calc B→A→A；detail A／A／A），終評理由皆「無」——v516「有可見空隙」讀法贏 | **命中** |
| 12 review_e7_trigger 三空白框翻出 | 終評升 A（B→A→A），理由「無」 | **漏判** |
| 13 33b／87／rom_commit_dialogue／rom_he_tail／tut_02 照舊 B | 33b、tut_02 留 B（同一理由）；87、rom_commit_dialogue、rom_he_tail 終評升 A | **混合**：33b、tut_02 命中；其餘三屏漏判 |
| 14 地圖／揭曉／hint5／end_GH 輪換區 | 35_awards_ceremony 留 A、end_GH 留 A、25_training_loc 留 A、27_dayres_coffee 留 A、05_map_studio 留 B——命中；21_debt 跌 B（預判留 A 為主）、hint5 升 A（預判可能挑其中一項）——漏判 | **混合** |
| 15 本輪零改動：任何升跌皆波動（方法預判） | 改動屏空集（changed_rises／changed_falls 皆 []），所有升跌皆未改屏波動 | **命中** |

附帶：`32_cafe_intel`（預判留 B）終評升 A、`loc_film_harbour`（預判留 B）終評升 A——兩屏漏判；`loc_rec_wanchai` 留 B 命中。`21_debt` 終評跌 B 理由係新 nitpick（人情債內容要到畫面約四成以下先開始、「去還」掣同「未到期」債卡同樣醒目），唔係新真缺陷。

**預判校準結論**：命中 8 項（1、3、6、7、8、9、10、11、15 計 9 項，連 13／14 部分命中），漏判集中喺「留 A」預判（項 2、4、5）同「照舊 B」預判（項 12、13 部分、14 部分）——同一像素三評可以由 A 變 B、由 B 變 A，**留 A 同留 B 預判本身都唔穩陣**；「隨機」預判（項 6、8）反而最準。下輪預判：對未改屏唔好寫死留 A／留 B，寫「A／B 隨機」加翻出理由清單；「留白多」預判要註明唔係必然（今輪 P1 底翻出、但 P2 底翻出理由唔係留白，係「散場」重複——留白翻出唔係逐屏同步）。

## 5. 偏差記錄（唔修）

維持 v517 全部偏差，本輪無新增、無刪除：

- **浮空簇 16 屏（12 張圖）留原生階段場景重繪**：根因係場景圖構圖（腳位帶 33–66% 無地面），CSS 已到頂；唔好再派 CSS fix round 追浮空簇。按 VERIFY518 更正，屏數由 12 改為 **16**（圖數 12 張不變）；共用圖 agency_ho／ad_adm／cafe_cha 重繪時一併覆核其餘共用屏。試點 2 張（film_lion、tvb_harbour）留原生階段。
- **35c P1 底／P2 底留白 136px**：`align403ScrollEdges` 墊 120px 全 modal 共用機制＋雙軌行 mb 8＋掣列，唔係 mt32 副作用；縮 margin 只會令摺位再切框。留待 JS 根治票一併評估（JS_ASSESS518 §2 項 7：L9564 去留票內寫明）。
- **P2「散場」×4 釘住測試**：三處主文案 tests 釘住（`tests/test_v397_static.py:57`／`59`／`61`、`tests/test_v401_static.py:89`、`tests/test_v401_logic.js:140`），唔修；唯一無釘住嘅快訊行屬報紙快訊共用資料，單改無效兼郁埋晨報。
- **35c 摺位 JS 根治另開票（等拍板）**：票 1 `awd403FoldAndHint`（網頁版做，約 10–20 行，驗收 A1–A7）；票 2 `fold408Align` 同類盲點留原生階段。**本輪唔改 JS。**
- **intel 新拆字「曉／晴說」「亮／起」**：v517 fix1 已知副作用，已裁決——無明確安全修法（`word-break:keep-all` 會令中文唔識斷行；`text-wrap:pretty` 同樣會喺某處拆字；逐字加 `<wbr>` 要改 intro 字串兼郁埋約會場景開場白），屬追分硬修，唔做。tests 無釘住「曉晴說」原文，但 intro 字串同約會場景開場白共用。
- 其餘 v517 偏差照舊：09_board 提示＋滑塊重複（二擇一設計抉擇，剩餘張數有用）；board_detail_calc／detail_430x932 滑塊貼框（同像素兩輪相反讀法，本輪 v516 讀法贏，證明無共識缺陷，唔跟單輪讀法）；review_e7_trigger 背景三空白框（暗化手帳格，唔係未載入 UI；遮罩刻意保留背景輪廓）；05b 地圖籤密度（用戶拍板保留 15 個地點名）；review_e7_after「芬姐」重複（債權記錄生成句式）；02_slot_clean 讀檔卡份量、28_clothing_shop 可點按提示、42_slot_overwrite 停用掣對比——全部係終評 nitpick 層級，無一屏令玩家行錯、睇唔明或者做唔到下一步，為咗呢類 nitpick 而改會犧牲清晰度／一致性／共用資料，屬為指標犧牲體驗，唔算合理，唔修。
- 45d「手帳」孤行掃描命中：底欄掣本身，v514 起舊有假陽性。

## 6. v519 跟進

- **場景圖重繪評估已做、留原生階段**（VERIFY518 §11）：唔好再派 CSS fix round 追浮空簇；試點 2 張（film_lion、tvb_harbour）留原生階段，推廣時計埋共用屏（agency_ho、ad_adm、cafe_cha 三圖共 7 屏）。
- **35c 摺位 JS 票 1 等用戶拍板先開票**（JS_ASSESS518 §5–§6）：開票驗收 A1–A7、測試策略（重截 35c 四屏＋兩個 viewport＋至少 3 個唔同賽果樣本＋時序重跑）已備；票 2（`fold408Align`）留原生階段。
- **未改屏跌家族只修有新真缺陷者**：本輪 v517 終評跌 8 屏 triage 完成，新真缺陷 0 屏，修法候選清單為空（SELF_REVIEW518 §3、§7）。下輪同樣標準：逐屏對像素＋逐檔讀理由，分 (a) 新真缺陷／(b) 轉挑／波動／(c) 重截引入，只限 (a) 開票。
- **預判方法**：未改屏唔寫死留 A／留 B，寫「A／B 隨機」加翻出理由清單（見 §4 結論）；複評數字唔可以做定案，定案必須用終評第三評。
- 季節鏈放寬未做（NOTES 舊項，維持）。

## 7. 教訓（本輪新增）

1. **複評 PROMPT 單屏 fix 描述唔放主文已執行**：本輪三評 PROMPT 無將單屏 fix 描述放入主文（v517 教訓嘅跟進），三評軌跡首評 A59 → 第二評 A77 → 終評 A76，第二評幾乎原數定案，只回落 1——唔似 v517 複評 A85 → 終評 A71 大回落。唔可以斷定係 PROMPT 改動嘅功勞（零改動輪本身三評都係量度同一像素，波動結構唔同），但「複評唔可以做定案」仍然成立：定案必須用終評。
2. **浮空評級三評翻轉**：`25_film_loc`、`loc_ad_central` 第二評升 A 後終評翻返 B；`loc_tvb_kowloon` 首評 B → 第二評 B → 終評 A；浮空簇 11 屏終評 1 A／10 B，對 v517 終評 8 A／3 B（11 屏口徑）幾乎成個簇翻轉——同一像素、零改動。浮空 B 唔係永久狀態，浮空 A 亦唔係已修；**唔好將任何一輪終評嘅浮空 A 報做「修好咗」**，亦唔好將浮空 B 報做「退化」。
3. **VERIFY 更正共用圖**：評估話「每張圖只影響一屏」嗰陣，要跨全代表集計，唔可以只喺 14 張範圍內計——3 張圖共用（agency_ho 3 屏、ad_adm 2 屏、cafe_cha 2 屏），浮空終評 B 地點屏由 12 張屏更正為 16 張。重繪工作量估算要以「圖 × 共用屏」計，唔係以圖數計。
4. **附錄標籤要對返 split json**：`gpt516/*.txt` 標為「第二評」錯，實為終評——寫附錄嗰陣要逐檔對 `grades*_final`／`grades*_second`，唔好憑檔名／印象標籤。終評總數同首評撞數（A55／B86）係巧合，中間有 31 屏翻轉，總數相同唔等於無變動。
5. **35c 底檔留白翻出唔同步**：P1 底終評理由翻出留白過多，P2 底終評理由係「散場」重複——同一類舊理由唔會逐屏同步翻出，預判要逐屏寫翻出清單，唔好寫「家族一齊翻出」。

## 8. Suite／出貨

- Suite（工作副本 `~/workspace/linji-work518`，`qa131/run_suite.sh`，輸出 `~/workspace/linji-ui-audit-2026-11-24by/suite518_final.txt`，證據檔已留低）：**TOTAL PASS 438 FAIL 11**。11 項 FAIL 同 v517 基線逐項相同（`diff` FAIL 清單一致）：test_slot50_logic.js、test_wrap38_logic.js、test_flash51_static.py、test_slot50_static.py、test_soft_tip_111_restore.py、test_start53_static.py、test_weave43_static.py、test_weave44_static.py、test_weave49_static.py、test_wf5_87_static.py、test_wrap38_static.py——全部穩定 pre-existing，無新增 FAIL。本輪 index.html 零改動，理論上唔應有行號釘漂移，結果亦證實無漂移。
- `qa296/derive296.json` suite 重跑會再生，commit 前已 `git checkout --` 還原，唔入版。
- 本輪唯一 commit：`NOTES_V20A518_UI116.md`（`git add NOTES_V20A518_UI116.md` 明確加新檔，無用 `git add -u`），message：`v518 UI116: review round, zero code changes; scene-redraw verify + 35c fold JS assess; GPT A76/B65/C0 (141 scored)`。
- 常駐 clone：`git fetch <副本路徑> v518-ui116` → `git merge --squash FETCH_HEAD` → commit（同上 message）→ `GIT_SSH_COMMAND` 經 gh_tunnel 推 main（唔寫 `.git/config`、唔開 PR）。
- Pages 核實：index.html 零改動，md5 應仍為 `a543aa611a9c37a84569efb12352ff3b`；curl Pages `index.html` 核實 byte-identical。
- 工作副本 `~/workspace/linji-work518`（clone 式副本）出貨後 `rm -rf` 刪除；刪前確認 NOTES 已入 main 且 suite 檔已留低。
- GPT 終評：**A76／B65／C0**（141 計分；首評 A59／B82／C0、第二評 A77／B64／C0）。誠實口徑：零 code 改動，＋5／＋17 全部只係重評波動，唔係進步。
- 完整性：canonical 146、missing 0、distinct 142、dup groups 4 已登記、計分分母 141、用戶回歸集 16 齊全、STATE_ASSERT_FAILS []；幾何三態 paperTopRange 0、人物高差 0、ASSERT_OK；洩漏掃描 0；35c 摺位 731／框頂 740.9／dist −9.9／cut []。
- 出貨資料（main hash、Pages md5）見出貨回報。
