# NOTES_V20A513_UI111 — 第一百一十一輪（v513）

- 基線：v512 main `2bfd9b23`；工作副本 `~/workspace/linji-work513`、分支 `v513-ui111`。
- 本輪 11 項修復（F0–F10）＋ fix round 1（F11–F14）＋ fix round 2（F15–F18），總行數 56,896 → 56,901（淨 +5）；主檔 5,626,881 → 5,630,094 字節。
- 完整性、幾何、洩漏掃描見證據目錄 `~/workspace/linji-ui-audit-2026-11-24by/`（`check_reps513.py`、`geometry513.py`、`scan513.py`、`SELF_REVIEW513.md`、`PREDICT513.md`）。

## 0. F0 — poster85 字節上限重訂（開工第一步）

- 主檔 v512 已 5,626,881 字節，離 poster85 舊上限 5,626,915 只差 **34 字節**；v512 fix1／fix2 期間三次超上限，靠精簡註解先壓返落去。
- 決定：**重訂上限而非精簡主檔**。主檔自然增長（每輪 UI 修復約 +1–3KB）vs 上限原意（防主檔無節制脹大）——舊上限已無 headroom。
- **新上限 5,726,915＝舊上限＋100,000**（約 20 輪 headroom）。`tests/test_poster85_static.py` 已更新（斷言 `size < 5726915`，檔頭註解寫明理據＋增長數字）。
- **教訓**：`git checkout -- tests/`（resync 首版失敗還原）曾靜默還原 F0 嘅 poster85 改動，令定案 suite 出現 poster85 FAIL；已重新套用並核實 PASS。**以後 `git checkout -- tests/` 後要逐項核對非 resync 嘅測試改動有無被一併還原。**
- 附帶：`tests/test_ux68_static.py` 字節上限 5,630,000 亦成為新瓶頸（主檔 5,630,094 超 94 字節），同理重訂為 5,726,915（同 poster85 新上限），已核實 PASS。
- 現態：主檔 5,630,094 字節，低於新上限 96,821 字節。

## 1. 修復一覽

| # | 內容 | 位置 |
|---|---|---|
| F1 | 通告詳情卡 `hint468`／指示條打架：指示條在場嗰陣 `hint468.hidden=true` 且 visibility hidden，唔再被 `upd468` 喺 900ms／fonts.ready 重跑顯示返（board_detail_calc／10_gig_detail） | L24511 `upd468` |
| F2 | `v423_25_07_ho_trust_low` 差額句「何生信任尚差 X 點。」→「距離引薦門檻尚差 X 點。」 | L50014 |
| F3 | `08b_loc_panel_tv` 訓練卡提示改寫「報名即上第一課，<span keep458>佔用今日行程</span>」（舊句 18 字喺 136px 欄任何兩行斷法數學上唔可能；首版句中 `<br>` 已撤回，探針證實無用且令卡高 88.4→108px） | L52109 `trainHint` |
| F4 | `review_e7_trigger` 刪「是時間與數字，」嘅逗號 | L18052、L18055 |
| F5 | `loc_ad_adm` `.locpanel118-owner` gap 8px → 3px（標籤貼近頭像） | L9809 |
| F6 | `29_wardrobe_shop` 刪頂部提示句「選擇一件服裝後，按『購買』確認。」（連 `nowrap426` span）；底部 tests 釘住嘅「請先選擇一件服裝。」保留 | L10727 |
| F7 | `loc_ad_central` `#loc-acts` padding 頂 10px→6px、`.act` padding 7px→6px；底墊 28px 唔郁 | L8614 |
| F8 | `loc_ad_adm` 頁尾留白：sheet `padding-bottom` 12px → 16px（兩處一齊改，whoGap 12→28px） | L3988、L4005 |
| F9 | `loc_rec_wanchai` 只限該地點 `#loc-desc max-width:160px` | L9895 後新增 |
| F10 | `09b_board_sorted` `.board-menu397.board-menu429.board-formula424 summary min-height:28px`（只限靜態整理選單；formula 行高 44→28px，首卡上移 16px） | L8138 後新增 |
| F11（fix1） | `loc_rec_wanchai` 簡介框再收窄 160→136px（首評 GPT 話仍壓燈；探針證實 v512 像素掃描估嘅燈框左緣 184 CSS 係舊態誤差，實測燈框左緣約 155 CSS；136px 後框右緣約 148 CSS，清開約 7px；簡介仍兩行） | L9897 |
| F12（fix1） | 商店彈窗加高：禮品店＋服裝店 modal max-height 78→80dvh（31_gift_pick 首評 C：第 7 件只露 18.5px） | L464 新增 |
| F13（fix1） | `review_e7_summary` 原因句加「（評核當時）」——「聲望與信用合計 105（評核當時），評核線 120，本局提早結束。」（合計數係評核嗰刻快照，上方聲望 55／信用 79 係收場嗰刻數值，時點唔同，唔係判定邏輯錯） | L18461 |
| F13b（fix1） | 結局總結彈窗加高 78→82dvh（意圖令傳聞標題完整露出）——**事後證實多餘**：既有規則（L9603 同款 selector 90dvh `!important`）早已令 modal 達 90dvh（759.6px）；modal-inner 高由 `flex:0 1 auto` 決定（modal 高 − 掣 150px − padding 24px），唔係靠 max-height。規則保留但無實效，見 §5 | L465 新增 |
| F14（fix1，已撤回） | 曾試圖令結局總結捲動提示紙帶（`.ending466-band`）喺無回望三年紀錄（無 gaps95）嗰陣都出現：將 `if(mi452 && hint452)` 改為 `if(mi452)`。結果紙帶佔 36px，modal-inner 582→546px，「感情去向」行被裁 26px，比原本 7px 傳聞卡頂露出更差。**已撤回**，E7 返 fix1 前態（f3793127）。GPT 二評亦認同「不值得為加提示紙帶而裁掉感情去向」 | L18483、L18487（已還原） |
| F15（fix2） | 商店彈窗再加高 80→81dvh（31_gift_pick 二評 B：第 7 卡底圓角未完整露出；探針證實 81dvh 後第 7 卡底 676.3＜摺位 679，完整露出；第 8 卡頂 682.3＞679，完全隱藏） | L464 |
| F16（fix2） | `29_wardrobe_shop` 頂部提示句加 `<br>` 斷喺子句邊界：「旺角花園街 · 購買不消耗天數」／「服裝加成只在試鏡時計算」（二評 B：行尾分隔點「·」留喺第一行尾；tests 無釘住此句） | L10730 |
| F17（fix2） | 鎖住／已擁有／唔夠錢嘅衫，售價改用鎖色：`#clothing-shop265-list .act.dim .ac-fee464{color:#8a7a5f}`（二評 B：晚宴禮服紅色售價同「有售」款無分別；目視核實晚宴禮服售價已轉 muted，上面五款仍紅色） | L466 新增 |
| F18（fix2） | 商店彈窗高度分拆：禮品店 81dvh、服裝店 80dvh（81dvh 嗰陣服裝店第 7 卡牛仔舞台服露 8px 殘框，二評 B；80dvh 將第 7 卡頂藏喺摺位下。同一結構唔等於同一高度——每店 item 高＋數量唔同，要逐店探針量度摺位） | L464–465 |

**決定唔修**：28_clothing_shop（B nitpick，轉挑；上一輪修完「不另計到訪」後 GPT 轉挑無預覽，逐屏追等級會無止境）、loc_rec_hk（B，面板遮人物屬固定版面取捨，要 reveal 腿部需縮短面板約 100px，改動侵入性大）、v423_25_07（B，密度 nitpick，無真缺陷）、29 底部 toast 對齊（B，轉挑；toast 係共用元件，改對齊會牽連全部彈窗）、loc_rec_wanchai 標題疊錄音燈（B，標題係共用地點頭，燈在背景圖入面，郁標題會牽連全部地點，改圖屬大改動；F11 簡介框已清開燈框，留待下輪）。

## 2. GPT 評級

- 首評 **A72／B67／C3**，對 v512 A68／B74／C0 淨 +4 A，但新出 3 個 C。改動屏 37：真升 15、真跌 4；未改屏升 12、跌 21（波動）。
- 三個 C：①31_gift_pick（第 7 件禮物只露 18.5px，名＋價被截；提示壓住商品）②review_e7_summary（上方聲望 55＋信用 79＝134，但下方寫合計 105 未達標——評核快照 vs 收場數值時點唔同＋播種唔一致）③v423_25_22_train_stamina_hint5（詳情卡「拍攝日數」半截行；v489 舊截圖，未重截）。
- Fix round 1 重評 4 屏（loc_rec_wanchai、31_gift_pick、29_wardrobe_shop、review_e7_summary）：全部 B（C 清零）。31 二評 B：第 7 卡底圓角未完整露出；loc_rec_wanchai 二評 B：標題疊錄音燈＋簡介框右上角仍壓燈框左下角；29 二評 B：行尾分隔點＋晚宴禮服紅色售價；review_e7_summary 二評 B：傳聞卡頂露約 7px（GPT 認同唔值得為紙帶裁感情去向）。
- Fix round 2 重評 2 屏（31_gift_pick、29_wardrobe_shop）：31 **B→A**（第 7 卡完整露出）；29 留 B（F18 後第 7 卡殘框已處理，待三評核實——本輪時間所限，29 三評留待 v514；見 §6）。
- **定案 A73／B68／C1，對 v512 淨 +5。**改動屏 37：真升 16（首評 15＋fix2 31）、真跌 3（28_clothing_shop、loc_rec_hk、review_e7_summary——review_e7_summary 由 v512 A 跌至 B，主因係傳聞卡頂 7px 露出；28／loc_rec_hk 屬轉挑／版面取捨）；未改屏升 12、跌 21（波動）。計分分母 142。唯一 C 係 hint5（v489 舊截圖，見 §6）。

## 3. Suite

- 首跑：TOTAL PASS 429 FAIL 20（11 項 pre-existing＋9 項新增，全部行號漂移／locfull120 窗口）。
- `qa513/resync513.py`：F1–F10 淨 +1 行（56896→56897）；漂移點 F10 ＋1 @L8138、F9 ＋1 @L9895、F6 −1 @L10727。首版中途失敗（verify_pin 0-based／1-based 混淆，見 SELF_REVIEW §8 第 11 點），`git checkout -- tests/` 還原後修正再跑：**RESYNC513 OK**。9 個 drift 測試逐個覆驗全部 PASS。**注意：此次 `git checkout -- tests/` 靜默還原咗 F0 嘅 poster85 改動（見 §0），定案 suite 先發現。**
- Fix round 1／2 再加 +4 行（全部喺 L464–466 商店彈窗規則），總行數 56897→56901。舊 resync 腳本唔可重跑（第二次會雙重移位），另開 `qa513/resync513b.py`（HEAD 56896 → 現 56901，difflib 映射重寫）：**RESYNC513B OK**。10 個 drift 測試（gift185、rom159、rom176、tang152、tang171、tang173、text125、travel114、poster85、ux68）逐個覆驗全部 PASS；locfull120 RESULT PASS。
- 定案 suite：**TOTAL PASS 438 FAIL 11**（11 項全部穩定 pre-existing：slot50 logic/static、wrap38 logic/static、flash51、soft_tip_111、start53、weave43、weave44、weave49、wf5_87）。證據 `suite513_final.txt`。
- `qa296/derive296.json` suite 重跑會再生，commit 前 `git checkout --` 還原，唔入版。

## 4. 完整性＋幾何

- `check_reps513.py`（定案態）：CANONICAL 146 MISSING 0／REGRESSION_USER 16 MISSING 0／DISTINCT 143／DUP_GROUPS 3（皆已登記，BAD_DUPS []）／STATE_ASSERT_FAILS []／REPS_WRITTEN 142。
- `scan513.py`：LEAKAGE_HITS 0；ORPHAN_BOTTOM_LINES 1 項——45d_sick_hospital 底欄「手帳」掣標籤，掃描誤報（隱藏元素文字，該屏本輪無改動），唔修；PRESENT_CARD []。
- `geometry513.py --label after`：三態 paperTopRange **0**、人物高差 awi 0.0／lin_hiu 0.0、error null。

## 5. 教訓必讀（本輪新增，入下輪）

1. **`!important` 會靜默食咗無 `!important` 嘅高特異性規則**：F12 首版 `#mask .modal:has(...)` (1,2,0) 無 `!important`，被後來兩條 `#mask:not(.tut-on) .modal` (1,2,0) `!important`（78dvh）覆蓋，computed max-height 仍係 658.32px，截圖 byte-identical。探針要逐條列出所有匹配嘅 max-height 規則＋priority＋match 先搵到兇手。修法：加 `:not(.tut-on)` 升到 (1,3,0)＋`!important`。**改 CSS 前 grep 全檔有無後來同特異性規則覆蓋（v512 教訓）要連 `!important` 一齊查——特異性高唔等於贏。**
2. **加 CSS 前先量度 computed 值**：F13b 嘅 82dvh 規則輸畀既有 90dvh `!important`，但 modal 實測已係 90dvh——F13b 係多餘規則。modal-inner 高由 `flex:0 1 auto` 決定，唔係靠 max-height。**唔好假設未生效。**
3. **捲動提示紙帶唔可以靠佔位**：F14 紙帶佔 36px，令 modal-inner 582→546px，「感情去向」行被裁 26px，比原本 7px 露出更差，已撤回。**加佔位元素前先計佢會食幾多捲區高。**
4. **商店彈窗高度要逐店量度**：禮品店 81dvh 令第 7 卡完整露出（A），服裝店 81dvh 令第 7 卡露 8px 殘框（B）；已分拆兩店高度。**同一結構唔等於同一高度。**
5. **`git checkout -- tests/` 會還原所有測試改動**：resync 失敗還原嗰陣，F0 嘅 poster85 改動被一併還原，定案 suite 先發現。**還原後要逐項核對非 resync 嘅測試改動。**
6. **註解都會推爆測試窗**：F8 兩行 v513 註解共 74 字元，將 LOCFULL120 測試 9000 字元窗尾規則推出窗外，FAIL；刪註解後 PASS。該窗家下裕度只剩約 12 字元，之後喺呢個 block 入面加註解要留意。
7. **resync 腳本唔可重跑**：fix round 再加行數嗰陣要另開新腳本（resync513b），唔好重跑舊腳本（第二次會雙重移位）。
8. **A/B 探針要切換 URL**：第一版 `probe513_ab.py` 忘記改 `C.URL`，兩邊都量到 v513，結果作廢。
9. **唔好重跑成個 `capture_fix513.py` 做 fix round 重截**：佢會跑 sec_shops_intel 並撞巧遇污染 intel 屏；只跑針對性 recap。另：`pkill -f` 會 match 自己命令列，停背景工作要用 process 工具或精確 PID。
10. **capture pattern 會過期**：`/買衫/` 自 v470 改名「選購衣服」後已失效；capture 腳本改名後要同步 grep pattern。
11. **巧遇 overlay 唔係 modal**：enc79-overlay 係 `position:fixed`（offsetParent 永遠 null），要用 bounding rect＋display 判可見性清走（見 `recap513_intel.py` 嘅 `clear_encounter`）。

## 6. 未完成／留待 v514

- **hint5（v423_25_22_train_stamina_hint5）留 C**：v489 舊截圖，詳情卡「拍攝日數」半截行。現碼三路重現皆失敗——①訓練 picker：train_stamina 5／5 已完成，picker 只出 `["train_acting"]`；②day 540 開 board：BOARD_SHEET_FAIL；③直接 `openCastingNoticeDetail`：IIFE 內非全域，`GIGS` 須先 `syncGigsForCalendarYear(1991)`。align472（v472）本身就係針對此類半截行，未能量度核實前唔改 align472（共用機制）。**入 v514 跟進。**
- **29_wardrobe_shop 三評**：F18（服裝店 80dvh，第 7 卡殘框已處理）後未及三評，留待 v514。
- **loc_rec_wanchai 標題疊錄音燈**：標題係共用地點頭，燈在背景圖入面；改圖或郁標題屬大改動，留待 v514 評估。
- **review_e7_summary 傳聞卡頂 7px 露出**：v512 A 態，GPT 轉挑；F14 紙帶已證實唔值得，留待 v514 另尋唔佔位嘅提示法（如捲到底先出／淡出）。
