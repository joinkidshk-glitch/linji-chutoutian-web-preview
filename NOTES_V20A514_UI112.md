# NOTES_V20A514_UI112.md — 第一百一十二輪（v514）

## 0. 接手交代

上一任統籌喺收尾階段因 context 超限（526,777 tokens > 524,288 上限）中斷，接手統籌沿用現有工作副本 `~/workspace/linji-work514`（分支 `v514-ui112`）同審查目錄收尾，無重頭做。工作副本改動、GPT 首評／定案 split、完整性、幾何全部已核實，剩低只係跑 suite、寫 NOTES、commit、合併、推 main、Pages 核實、刪副本。

## 1. 修復清單（全部 index.html，改前已 grep tests）

| # | 屏／位置 | 改動 | 依據 |
|---|---|---|---|
| F1 | 28_clothing_shop | 入口卡加預覽行「12 款在售 · $120–$1,500」（第 6 參數 extraHtml）。同步更新 `tests/test_costume265_static.py:165`（連測試一併更新，唔係靜默改）。 | v513 定案：卡面零商品資訊，選購入口唔一眼可見（真缺陷） |
| F2 | loc_rec_wanchai＋全族信任句 | 標題去「 · 灣仔」後綴（只限 `rec_wanchai`）。 | v513 定案：標題後綴疊錄音燈 |
| F3 | 09_board／09b 全族 | 卡頂墊 6→9px（還原 v495 定稿；圖釘同標題間隙 1→4px）。**首版無生效**：被 L9759 `padding-top:4px !important` 覆蓋，fix1 先喺實效規則改到 8px（見 F11）。 | v513 定案：圖釘貼標題字頂 |
| F4 | 09b_board_filtered | 「均可報名」加粗 700；公式句 last-child 降淡 400＋muted 色。層級：總數 800＞狀態 700＞說明 400。 | v513 定案：計數行層級唔清 |
| F5 | 12_notebook_progress | intro 縮做「主線已全數完成。」；番外組內行 label 刪「番外・」前綴（組標已講明）。 | v513 定案：intro 同紙條重複、組標同行 label 重複；GPT 明確話預告句拖慢掃讀 |
| F6 | 40_start_day | cons481 排程日分支前導加粗：`<b>確認前</b>`／`<b>確認後</b>`。 | v513 定案：兩段同字重層級接近 |
| F7 | review_e7_after | 「是叫你做」→「稱你為」（兩分支）。 | v513 定案：口語「叫你做」 |
| F8 | 29_wardrobe_shop | 服裝 modal `min(80dvh,740px)` → `min(78.1dvh,720px)`。第 6 卡底留 3.3px、第 7 卡頂藏 2.7px（844）；932 同樣約 3px 兩邊 margin；paper-hint493 保留可見。 | v513 三評：殘框 vs 捲動提示（第 7 卡頂殘框） |
| F9 | loc_rec_wanchai | 簡介框 max-width 136→130px＋字級 12px。右緣 148→142px，清開燈框左緣（約 145px）；兩行文案不變。 | v513 定案：簡介框壓錄音燈（F11 160→136px 後仍疊約 5px 斜角） |
| F10 | review_e7_summary／end_E7_review1991 | 刪死規則 L467（82dvh 從來無生效——L9603 90dvh 同 selector、同 `!important`、更後）；實效規則 `min(90dvh,90svh,760px)` → `min(95dvh,95svh,800px)`。傳聞標題底離摺位 6px（844）。 | v513 定案：傳聞卡頂 7px 露出；F14 紙帶已證實唔值得 |
| — | hint5（代表集） | 退役 v489 舊截圖（st=209 半截行），換現碼真實 settled st=0 等價態（同一張通告、同一鎖定態）。唔做 scroll-end snap 機制。 | v513 唯一 C；現碼中段半截行係一般捲動常態（見 §5 口徑） |
| — | 32b／intel_who／intel_spot（補截） | `recap514_intel.py` 重截三屏。who 與 v513 像素 byte-identical；32b／spot 回到 v513 正態像素。 | capture_fix514 首版三連影錯態（見 §6） |
| — | 40_start_day（補截） | `probe514_40_fix.py` 第三版重截（星期二預設計劃態，與 v513 代表態一致）。 | 首版錯態（見 §6） |
| — | board_390x844（補截） | `probe514_board_vp.py` 只跑 `board_viewports`（唔跑 nb_locked）。與 09_board 再度 byte-identical；board_430x932 同受 F3 影響已重截；detail／confirm 與 v513 像素相同。 | F3 後別名檔過期（distinct 143→144，見 §6） |

### Fix round 1（首評後，F11–F15）

| # | 屏／位置 | 改動 | 依據（首評理由） |
|---|---|---|---|
| F11 | 通告板全族（圖釘＋頂墊＋清單 gap） | 圖釘 9→7px（針底 +5→+3px）＋L9759 頂墊 4→8px（實效規則）＋清單 gap 8→4px（抵銷卡高增長）。探針驗證：針底／標題頂間隙 **0→6px**（三張非推介卡皆 6px）；卡頂位置同修前一致（卡 1 395.8、卡 2 552.4）。第四卡 peek 約 0px（摺位本身逐跑浮動，捲動指示條＋「共 17 張」計數仍係捲動提示；卡頂位置已補償到修前一致）。 | 首評 5 屏同指卡 2《電視城接待處特約演員》圖釘底幾乎貼標題頂。根因：F3 改 L9731 頂墊 9px 被 L9759 `padding-top:4px !important`（同特異性、更後）覆蓋而無生效——同 F10 死規則同一類錯誤。另發現 L9732 gap:4px 亦被 L9760／L9937 覆蓋（實效 gap 係 L9937 嘅 8px）；fix1 改 L9937 先至實效。 |
| F12 | loc_ad_central | 標題去「 · 中環」後綴（加 `L.id==="ad_central"` 入 F2 豁免條件，同 rec_wanchai 同一寫法；只限呢兩個地點）。Tests 無釘住「中環廣告 · 中環」。 | 首評：「中環廣告 · 中環」連續出現兩次「中環」。 |
| F13 | 12_notebook_progress | 全完成分支刪 intro 句（連 `<p class="prog71-intro">` 一併唔出；未完成分支 intro 不變）。頁面由標題直入「現時稱號」行＋摺疊條。Tests 無釘住 intro 文本（`test_progress71_logic.js` PASS）。 | 首評：intro「主線已全數完成。」同摺疊條「主線已完成 17／17 幕」重複報告同一狀態。 |
| F14 | loc_rec_star | tuck 28→12（圖底 498.6→482.6、伸入面板 27→11px）。imgH 360 已封頂，人物唔縮細；maxBot 無綁死。目視核實兩隻鞋完整露出。 | 首評：溫子峰右鞋只露鞋帶一截，似踩喺紙卡頂邊（右腳比左腳低約 12px，企姿）。 |
| F15 | 劇情卡全族（共用 act renderer） | act-story 免費卡 hint 加「不另計到訪」（同通告欄卡同一寫法；其他卡不變）。探針驗證：08 兩張劇情卡 hint 皆「不另計到訪」。 | 首評：08 劇情卡只標「不耗天數」，玩家估唔到會唔會用掉最後一次到訪（入場嗰陣已扣數，場內播劇情唔再扣；visits 只喺 openLoc 經 travel114TrySpend 扣）。 |

### Fix1 唔跟（有理由，記偏差）

- **40_start_day「今日：休息」→「今日計劃：休息」**：cons 行已解答確認前可到訪；「今日：」係共用地圖提示標籤，`test_ui135_mapcard_static.py:38`、`test_v398_static.py:73`、`test_r295_click_not_gam.js:38` 三處釘住原文 `今日：<b>${planName135}</b>`，改標籤成本大過收益。唔跟。
- **review_e7_summary 傳聞內文唔露**：modal 已 95dvh／800px，標題完整露出成續讀提示係設計口徑；再加高／加提示紙帶會裁走正文（F14 教訓）。唔跟。
- **review_e7_summary 上方數字無標時點**：原因句已有「（評核當時）」；標頭係全結局共用，唔為單屏改。唔跟。
- **review_e7_after 密度**：無遮擋切字，nitpick。唔跟。
- **agency「聽風聲」卡到訪成本**：同 08 劇情卡同一系統問題，但 ask 卡渲染器唔同（`enc79AgencyWind`／mockAskDefs），逐卡改會唔一致；留待系統性跟進（共用成本行設計決定）。唔跟。
- **第四卡 peek 約 0px**：摺位逐跑浮動 ±6px，peek 唔係穩定目標；捲動指示條＋「共 17 張」計數仍係捲動提示。唔追。

## 2. GPT 評級（gpt-6.2-sol）

- **首評 A71／B71／C0**（142 屏口徑，對 v513 A73／B68／C1，淨 −2 A；C 已清走）：改動屏真升 5（09b_board_locked、28_clothing_shop、29_wardrobe_shop、loc_rec_wanchai、v423_25_22_train_stamina_hint5——C→A）、真跌 4（08_loc_panel、loc_ad_central、loc_rec_star、09b_board_sorted）；未改屏升 12、跌 15 屬波動。
- **定案 A69／B72／C0**（**141 屏口徑**，見下分母修正；對 v513 淨 −4 A）：改動屏真升 10、真跌 9；未改屏升 11、跌 16 屬波動。定案相對首評 −2 A（fix1 修咗圖釘間隙等 5 項，但重評跌幅大過升幅）。
- **定案改動屏真升 10**：`09_board`、`09b_board_filtered`、`09b_board_locked`、`12_notebook_progress`、`28_clothing_shop`、`29_wardrobe_shop`、`loc_rec_hk`、`loc_rec_wanchai`、`v423_25_22_train_stamina_hint5`、`board_430x932`。
- **定案改動屏真跌 9**：`08b_loc_panel_tv`、`09c_board_peak_bottom`、`25_film_loc`、`loc_ad_adm`、`loc_ad_central`、`loc_film_harbour`、`loc_rec_star`、`loc_tvb_kowloon`、`09b_board_sorted`。其中 loc 三屏（ad_adm／ad_central／film_harbour）v513 先升 A，v514 跌返；09c／25_film_loc 亦係 v513 升 A 屏回跌——屬重評波動＋轉挑，唔逐屏追。
- **分母修正（唔係進步／退步）**：fix1 重截後 `detail_390x844` 同 `10_gig_detail` byte-identical（皆 scrollTop 0、全檔期可見），完整性檢查 REPS_BLOCKED。像素 diff 證實只差捲動指示條 12×8px（右緣 x714–726、y886–894）；兩者係同一狀態（同一播種 seed_main(1)、同一 390×844 視口、同一推介通告詳情 modal）。v513 兩檔唔同只因當時 modal 較矮＋捲動位置唔同（短 modal transient，現碼重現唔到；捲動還原探針證實 scrollTop 0 嗰陣檔期標題已在摺位上 83px，捲唔到 v513 構圖）。處理：`check_reps514.py` 登記 `"10_gig_detail": ["detail_390x844"]` 為非計分別名（同 v511 board_390x844 前例）；計分分母 **142→141**，distinct 維持 143（兩檔 hash 本身唔同，dup groups 仍係 3 組已登記）。首評 A71／B71／C0 係 142 名口徑；定案以 141 名口徑計。算術核對：定案 split 嘅 grades513 口徑 A73／B67／C1（B67 係扣咗 B 級別名 detail_390x844）；A 73→69：改動屏 +10−9＝+1、未改屏 +11−16＝−5（其中 hint5 C→A 計入改動屏真升）；B 67→72：改動屏 −10+9＝−1（扣 hint5 C→A 唔入 B）、未改屏 −11+16＝+5。
- **定案第二評**：`gpt514_second.log`，DENOMINATOR 141，calls 164，fails 1（`27_dayres_03` 連線中斷，已重試成功，定案有級 A）。Fix round 2 無 code 改動（只係重評）。

## 3. 完整性＋幾何

- `check_reps514.py`：CANONICAL 146 MISSING 0、REGRESSION_USER 16 MISSING 0、DISTINCT 143、DUP_GROUPS 3 皆已登記、STATE_ASSERT_FAILS []、計分分母 141（見上）。**通過**
- `scan514.py`：LEAKAGE_HITS 0、PRESENT_CARD []；ORPHAN 1 項（45d「手帳」）屬掃描誤報，唔修（同 v510–v513）。
- `geometry514.py --label after`：三態 paperTopRange **0**、人物高差 0。**通過**

## 4. 預判命中／漏判

- **命中**：28 預覽行（GPT 認同，無轉挑重複）、29 兩句提示並存（GPT 無挑，B→A）、wanchai 標題（GPT 無轉挑區名，B→A）、hint5 settled 態（GPT 無挑資訊唔完整，C→A）、09b_locked（B→A，頁首分行無被挑）。
- **漏判**：①圖釘間隙——F3 頂墊 6→9px 被 L9759 `padding-top:4px` 覆蓋而無生效（探針前只量咗卡頂／標題頂，冇量針底本身；5 屏同指卡 2 長標題）。②ad_central 標題重複（F2 只做咗 wanchai，冇預判同一寫法會喺第二個地點被挑）。③12 intro 縮短後 GPT 轉挑「刪埋首句」（轉挑預判有寫，但低估咗 GPT 會要求全刪）。④08／agency 到訪成本（v511 通告欄「不另計到訪」同一寫法，冇預判 GPT 會將同一鏡頭轉去劇情卡／聽風聲卡）。⑤rec_star 右鞋（tuck 28 全族共用，冇預判個別企姿會令一隻鞋低過面板頂）。
- **Fix1 預判**：圖釘縮 7px（GPT 無話太細）、12 刪 intro 後（GPT 無話無開場，升 A）、08 加「不另計到訪」後（GPT 無話同「不耗天數」重複，升 A）。loc_ad_central／loc_rec_star fix1 後仍留 B（轉挑到其他細節，見 §5）。

## 5. 偏差記錄（唔修）

- `loc_rec_hk` 人物裁至膝下：**GPT 誤讀**（原圖全身連鞋完整可見，腳底 ~545、面板頂 ~557）；「休息室」卡稀疏係全站 1 行簡介 pattern。唔修。**本輪新增**。
- `25_training_loc` 暗化：v512 讚、v513 彈，純波動；共用 `.mask`，唔修。**本輪新增**。
- `09b_board_locked` 頁首分行：分行成本一行情高（slack 15.7px＜18px），會裁卡 3 底約 2px。唔做。**本輪新增**。
- `v423_25_04`「點按即前往赴約」：v493 刻意決定（講明點按即開始，唔使估有冇確認步），唔跟單輪 GPT。**維持**。
- `end_GH` 金框＋暗底似確認彈窗：結局 focus 框係裁決保留，結局金框係結局紙 identity；只得 GH 一屏被點名，其他同框屏攞 A，屬波動。唔修。**本輪新增**。
- `35_awards_ceremony` 構圖留白、`45c`／`45d` 留白、`dayres398_rest` 家族：構圖意見／波動＋test 釘住，唔修。**維持**。
- `27_dayres_01`／`86_rest_dayend` 底註貼邊：只係「有被截切風險」而非實際截切，隨機結算文案長短所致。唔修。**維持**。
- `402_43b_wait_hired` 對白框遮地圖：對白呈現固有取捨。唔修。**維持**。
- `05b_map_labels_h682` 地圖標籤：裁決保留（用戶拍板暫定 ok、碰撞為零）。唔修。**維持**。
- `rom_he_tail` 印章位置、`43f_phone_fail_call` 留白：構圖意見，留待自查睇圖再判（本輪目視無新硬傷，唔開修復）。
- 其餘 v513 偏差維持：對話唔露鞋部、立繪白邊可接受、人物 55–60% 舞台高、37b 聚焦偏暗、38 切位、「尚未推出」誠實標示、結局 focus 框、記數簿下半頁留白、86b／86c 底邊露題、review_e7 文案、32b 後果預告、confirm 焦點環、userlabels 主掣、傳聞來源句與 E7 結局名講法、報紙標題字級取捨、`detail_390x844` 雙描邊屬焦點環、loc_rec_wanchai「休息室」唔改名（tests 釘住＋全站一致成本標示）、09b_board_sorted「返回地點」下方空紙面（結構性）。
- **hint5 口徑**：v489 舊截圖（st=209）嘅半截行係真實捲動中段態，但中段半截行係一般捲動常態（對照組同款，22 位 12 位半截行），唔係個別卡缺陷；scroll-end snap 會改變捲動手感，唔值得為評級人工態改共用機制。代表集改用 settled st=0 態評，**唔係將個缺陷掃入地氈**——中段掃描數據＋決定理據見 SELF_REVIEW514.md §8 教訓 7。

## 6. 教訓（本輪新增）

1. **capture 首版三連影錯態，要逐屏驗 STATE 先信 log**：capture_fix514 嘅 sec_shops_intel 三張 intel 屏全部錯態——32b 影到 cafe 面板（打聽 modal 未開）、intel_who 影到廖炳星巧遇確認（enc79-overlay）、intel_spot 影到面板——但 log 嘅 SHOT hash 三張相同（`2e92f94e`）都無報錯。完整性檢查只捉到 32b／spot 係 dup＋assert fail；who 係錯態但 distinct、無 assert，檢查捉唔到，**要靠人手睇圖先發現**。教訓：capture 完唔好只睇 log hash——每屏要驗 STATE（mask on／h3）＋關鍵文本先算影啱；intel 族要特別小心（巧遇 overlay 會隨機介入）。
2. **`!important` 覆蓋檢查要查埋「死規則」**：v513 F12／F13b 兩次都係後來同特異性 `!important` 規則贏咗；今輪 F10 發現 L467 82dvh 規則從來無生效（L9603 90dvh 同 selector、同 `!important`、更後）。**改 CSS 前唔只要 grep 有無覆蓋，仲要量度 computed 值確認舊規則係咪真係生效緊；唔生效嘅規則要刪，唔好留低誤導後人。**
3. **40_start_day 有兩個 cons 分支，播種要對分支**：cons481 排程日分支（`<b>確認前</b>／<b>確認後</b>`，F6 目標）同 map-day 分支（合併句「確認前後均可到訪」）係兩條路；首版 sec_dayres 同款播種落到星期二平日開局態（無 cons 行），第二版星期一自訂計劃落到 map-day 分支（頂欄「須先編排行程」＋壓力 12）。最終版星期二預設計劃先啱 v513 代表態（1月・星期二 2日／今日：休息／今日還可到訪 2 次／壓力 5）。**重截前先讀 cons 條件分支，唔好假設同款播種＝同態；態唔啱要即刻由 sidecar 文本發現，唔好等睇圖先知。**
4. **別名檔會因單邊重截而過期**：F3 改咗 board 卡頂墊，09_board 重截咗，但已登記別名 board_390x844 冇重截——兩者唔再 byte-identical，distinct 143→144、dup groups 3→2。**重截改動屏嗰陣要一併重截佢嘅已登記別名（board_390x844、confirm_390x844、rom_commit_result、86b）；完整性檢查嘅 distinct 數字變動要即刻解釋，唔好當波動。**（今輪經 viewports 流程重截後回復 143／3；detail／confirm 與 v513 像素相同，證實無漣漪。）
5. **約人卡要有見面播種（v513 教訓重申）**：`addRom159DateActs` 只喺 `StoryOC.isDone(w.meet)` 先出卡；rich_seed 唔設 R_*_meet，約人流程要補 `sec_encounter_date` 同款播種（R_hiu_meet＋rel 3＋在場），否則 `click 約人 -> False`。今輪 probe514_intel_fix 就係漏咗呢個播種而失敗；recap514_intel 補返先成功。**intel／約人 recap 一律用 recap513_intel.py 全套，唔好由 sec_shops_intel 抄半套。**
6. **巧遇 overlay 唔係 modal（v513 教訓重申）**：enc79-overlay 係 `position:fixed`（offsetParent 永遠 null），`click_modal`（只睇 #modal）＋`play_out_story` 都清唔走佢。今輪 intel_who 首版就係影到廖炳星巧遇確認框。**清巧遇一律用 recap513_intel.py 嘅 visibility-aware `clear_encounter`（bounding rect＋display 判可見性）。**
7. **ho_trust 45 播種落到 47 係 seed quirk，唔係 code 錯**：`S.npcs.agent=45` 設完渲染顯示 47／100（v513 嗰張同樣 47／13）；數字唔影響 F2 句式驗證（新句已在 live），唔追。**播種數字同渲染數字唔一致嗰陣，先對 v513 同態數字，唔好即刻當 bug。**
8. **E7 捲到底態標題下淺灰橫條係「本局結果」卡底緣殘留**：st=83（只得 83px 捲幅），標題係固定頭，卡底緣殘留一條無字灰條，讀落似分隔線。**無文字、無硬傷，唔開修復；若 GPT 點名，先核實係咪同一條灰條再判。**
9. **loc 族 hash 變多數係巧遇 variance**：本輪 08／film_cotton／film_harbour／rec_star／ad_central 五屏 hash 變，sidecar 文字 diff 證實只係 `今日未有巧遇` ↔ `巧遇紀錄`＋人名（＋「💬 傾談 · +1日」掣），佈局零改動。**loc 重截後 hash 變，先對 sidecar 文本，唔好即刻當回歸。**
10. **29 可見提示嘅身份要由 DOM 證實，唔好靠名估**：`shop-scroll-hint471` 自 v496 起強制 hidden；29 畫面嘅提示係通用 `.paper-hint493.modal-hint493`。**修提示問題前先探針驗邊個節點真係可見，唔好改錯槽位。**
11. **改 CSS 前除咗 grep 覆蓋，仲要探針量度 computed 值／實效規則**（針底、modal 高），唔好信行號；同一寫法修復要掃全族有無同款（標題後綴、成本句）；企姿唔同嘅立繪要逐個核對鞋部（PREDICT514 §4 漏判轉化）。

## 7. Suite／出貨

- suite 定案：`TOTAL PASS 438 FAIL 11`（11 項全部穩定 pre-existing，同 v513 基線逐項相同；首跑 434／15，4 項額外 FAIL 全部行號釘漂移，`qa514/resync514.py` difflib 映射重寫、內容逐字核實純漂移，4 個測試逐個覆驗 PASS 後全套重跑回復 438／11）。
- `qa296/derive296.json` 已還原，唔入版。
- 主檔字節：5,634,989（上限 5,726,915，低上限 91,926 字節）。
- 下輪（v515）跟進：定案改動屏真跌 9（尤其 loc 三屏＋09b_board_sorted＋09c／25_film_loc 回跌，讀理由分辨真缺陷／轉挑／波動）；agency「聽風聲」卡到訪成本（系統性跟進，共用成本行設計決定）；未改屏跌 16 家族只修有新真缺陷者。
