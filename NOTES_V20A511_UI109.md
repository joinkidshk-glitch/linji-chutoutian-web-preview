# NOTES_V20A511_UI109 — 第一百零九輪（v511）

> 基線 v510（main `27534be6`，suite 438／11，GPT 定案 A57／B85／C0，計分 142）。本輪目標：v510 唯一真跌 `09b_board_filtered`＋留 B 2 屏（`10_gig_detail`、`dayres398_rest`）＋未改屏跌 14 屏有新真缺陷者。

## 1. 改動一覽（10 項，index.html）

| # | 屏／位置 | 改動 | 依據 |
|---|---|---|---|
| E1 | 09b_board_filtered | `#mask.board-tall392.gig-teaser` padding-bottom 4px→**10px**（頂 padding 維持 4px；還原 L9554「機率句同詳情掣離紙底留返呼吸位」原意，L9752 的 4px 後來覆蓋咗佢；第三卡標題＋標籤仍露出） | v510 真跌：通告卡「查看詳情」掣貼底邊，略擠迫。探針實測掣框離卡底只剩 5px |
| E2 | 10_gig_detail | `upd468` 同步延遲重跑——L24503 加 `setTimeout(upd468, 900)`＋`document.fonts.ready.then(upd468)`，與 align472 同一排程 | v510 留 B：詳情卡底收口令人以為已讀到底，畫面唯一續讀線索係捲動滑塊。探針證實 `hint468` 卡死 hidden（`upd468` 只在 120／600ms 跑，版面未定時量度令佢卡死，之後除咗捲動外無任何路徑重跑）——真缺陷，唔係 thumb 語義誤讀 |
| E3 | 08b／loc_film_cotton／loc_rec_hk 訓練 hint（L52097） | 「報名即佔用今日行程，報名後可在此練習」→「報名即佔用今日<span class="keep458">行程，</span>今日可<span class="keep458">開始練習</span>」。講明今日即上第一課（`doEnroll` 註解：enroll = first lesson，stat gains today），「行程，」入 keep458 保逗號唔落行首 | v510 定案：08b 行首逗號；loc_film_cotton／loc_rec_hk 報名今日定改日歧義 |
| E4 | 28_clothing_shop（L52077） | 「選購衣服」hint「查看款式及售價」→「查看款式及售價，不另計到訪」；**連測試一併更新**：`tests/test_costume265_static.py:165` 的 pinned add() 行同步改寫（註解加 v511 說明） | v510 定案：選購衣服到訪歧義（入店計 1 次出行指抵達時已扣，撳卡本身唔另扣） |
| E5 | 12_notebook_progress（L37016） | `progAllDone492` 分支 intro 加「；主線已全數完成，明細已摺疊，見下方「主線已完成」一欄。」（唔 hardcode 17／17） | v510 定案：intro 漏咗摺疊交代，玩家要讀到下方「主線已完成 17／17 幕」先知點查看 |
| E6 | 42_slot_overwrite／gap_slot_manage_overwrite_confirm（L9946） | `button.d:disabled` opacity 1→**.55**（背景 #76685D、白色字保留可讀；啟用態 #38271F／opacity 1 對比仍然分明） | v510 定案：停用掣睇落已可按。探針：L9946（高特異性 `#app #mask.slot486-on`）將 opacity 寫死 1，覆蓋咗 L9548／L9611 的 opacity.45 停用樣式 |
| E7 | v423_25_01 危機光暈（L9906 附近新增兩條規則） | prestart491／quota-locked478 態下 `.pin.has-story-tip` 取消 background／animation／box-shadow，`.dot` 取消 box-shadow；開始行程後光暈原樣恢復 | v510 定案：未開始態危機光暈（radial-gradient＋animation，L5947；`.dot` box-shadow，L2547）令地點睇落可點 |
| E8 | loc_ad_adm（L51565） | desc replace 鏈加 `.replace(/平面廣告/g, "<span class=\"keep452\">平面廣告</span>")`，沿 v506／v507 模式 | v510 定案：簡介「廣告」拆成「平面廣」／「告製作。」兩行 |
| E9 | rom_he_tail（L15798–15799） | face 符合 `^(約第[^，]+週，[^，]+)，(.+)$` 時，時間句同預覽句分兩個 keep452 span（「劇情時間：約第 39 週，秋天」＋「片場那邊有一場近鏡等著阿偉。」），行尾不再留逗號；其他格式行返舊寫法（fallback） | v510 定案：「秋天，」行尾＋右側半行空白。`storyFaceLine` 動態字串，text-wrap:balance 原排成 17／13／15 字三行 |
| E10 | 28 who-note 層級（L9461 後新增） | `#app #loc-sheet #loc-who::first-line{ font-weight:700!important;}`——首行「今日未有巧遇」再加粗一級，其餘行維持 600（唔改釘住的文本，`tests/test_text108_static.py:45`） | v510 定案：「今日未有巧遇」難掃（同下方通用提示行字重相近） |

## 1b. Fix round 1 改動（首評後，A63／B79）

| # | 屏／位置 | 改動 | 依據／結果 |
|---|---|---|---|
| F1 | board header（L53131–53132，4 處） | 「預期日薪已計入獲聘機率」→「預期日薪已按獲聘機率折算」（同行改寫，行數不變；tests 無釘住） | 首評 09b 轉挑：header 方向含糊（「已計入」似日薪影響機率）。結果：09b 留 B，但 GPT 無再提 header——改寫生效，轉挑捲動指示「似成個面板嘅捲軸」（v510 定稿 thumb-only，唔跟） |
| F2 | 「查看通告欄」hint（L52065＋L52097，2 處） | 「可接通告清單」→「可接通告清單，不另計到訪」（同行改寫，行數不變；tests 無釘住；`doScout` 註明 FREE；同 E4 用字一致） | 首評 loc_rec_hk 轉挑：卡面只寫「不耗日」，玩家猜睇通告欄會唔會扣最後一次到訪。結果：loc_rec_hk B→A；但 loc_ad_central／loc_rec_star 轉挑「可接通告清單」本身生硬（見 fix round 2） |

## 1c. Fix round 2 改動（fix round 1 重評後，A63／B79）

| # | 屏／位置 | 改動 | 依據／結果 |
|---|---|---|---|
| F3 | 「查看通告欄」hint（L52065＋L52097，2 處） | 「可接通告清單，不另計到訪」→「查看可報名的通告，不另計到訪」（同行改寫，行數不變；tests 無釘住；「不另計到訪」保留） | fix round 1 重評 loc_ad_central：hint 易讀成「可接收一份通告清單」，建議改「查看可報名的通告」。結果：loc_ad_central／loc_rec_star／loc_rec_wanchai B→A；loc_rec_hk A→B（轉挑簡介斷行，keep452 定稿唔郁） |

## 2. 探針量度（本輪）

- 09b：`.gt-more416` 底邊離卡底 **5px**（四張卡一致），卡 padding-bottom 4px。真貼底，確認修。
- 10_gig_detail：sheet_body sh 1049／ch 313；末行「獲聘後 14 日內」bottom 679.3，sheet 底 684.7，下一行「拍攝日數」top 688.7（僅 4px 在摺位之下）；指示條 x=357（捲動溝內），thumb 91px／track 304.7（約三成）；modal 未達 max-height（687.9 vs 742.72 上限），sheet 自身 maxH 312.719px 才是約束——注入 modal max-height +16px 後摺位完全不動（probe E 證實）；摺位由 `align472`（L24502）動態設定，刻意令底邊落喺完整一行之後，唔露下一行字頂（v472 UI71 原意）。
- 10 hint468：`.cn-scroll-hint468` 在 1500ms 時仍 `hidden:true, display:none, h:0`——`upd468` 只在 120／600ms 跑，版面未定時量度令佢卡死 hidden。F2 探針證實修法有效：即場將 hint 設為可見後，modal 向上長高（top 140.1→89.1，bottom 維持 828，底錨），inner 545.6→596.6，frame 431.6→482.6，sheet 維持 312.7 不變，hint 35px 完整可見（643.7–678.7），末行「獲聘後 14 日內」仍完整可見（610.1–628.3）。摺位與完成期限行不變。
- dayres398_rest：modal-inner sh＝ch＝443（**零溢出**），指示條 display:none，hint493 隱藏；末行 bottom 565.3，inner 底 577.3（12px 空隙）；紙面底緣完整可見（圓角，畫面底約 34px 暗底）。GPT「下方沒有露出紙卡底緣」屬誤讀。**記錄偏差，唔修。**
- 08b：訓練 hint 第二行以「，」開頭（行首逗號）。hint 來源 L52097 `trainHint`。
- 訓練機制：`doEnroll` 註解「costs a day — enroll = first lesson (stat gains today)」——報名即日上第一課。
- loc_ad_adm：desc「金鐘新晉創意社，承接電視短片及平面廣告製作。」（L10463）；「廣告」拆成「平面廣」／「告製作。」。
- 28：成本欄「不耗天數」「瀏覽不收費」；`openClothingShop265` 註解「入店計 1 次出行」指抵達時已扣。`#loc-who` 已是 600／14px（L9461）。
- 12：intro 在 L37016（`progAllDone492` 分支）；details `<summary>`「主線已完成 17／17 幕 ✓（按此展開）」top 357.1–401.1，detOpen false。
- 42／gap_slot：確認掣 `disabled:true`，bg #76685D、白字、opacity 1（L9946 寫死，覆蓋 L9548／L9611 的 opacity.45）。摘要 fs 12.8px、color rgb(67,48,28)。核對格 unchecked。
- 40／v423_25_01：`prestart491` 由 `todayHasSoftSchedule()` 切換（L29518）；prestart 態 pins opacity.65＋saturate(0)（L9904）、地名籤實色灰米去投影（L9592／L9901）。危機光暈：`.pin.has-story-tip` radial-gradient＋animation（L5947）、`.dot` box-shadow（L2547）。
- 11_suggest_row：探針三度未能重現正確態（suggestHidden 始終 true）；v510 截圖為準：壓力圖表卡內容全部可見，只係卡底邊被捲動區底緣裁走約 10px，固定掣列並無遮住圖表。**無穩健修法，記錄為輕微摺位瑕疵，唔修。**
- 25_film_loc：名牌同人物頭部有清晰空隙、無重疊；底部行動面板係標準 loc sheet。**nitpick，唔修。**
- userlabels4_430x707_user：探針 x<30 區域搵唔到任何 DOM 元素——灰線係地圖圖本身的紙邊線。**記錄偏差，唔修。**
- rom_he_tail：hint 結構 L15799，face「約第 39 週，秋天，片場那邊有一場近鏡等著阿偉」，text-wrap:balance 排成 17／13／15 字三行，第二行以「秋天，」收尾、右側留半行空白。

## 3. GPT 評級（gpt-6.2-sol 經 88api2）

- 首評：**A63／B79／C0**（對 v510 A57／B85／C0 淨 +6）。改動屏真升 12（08b、10、42、loc_ad_adm、loc_ad_central、loc_film_cotton、loc_rec_star、loc_rec_wanchai、v423_25_01、rom_he_tail、rom_be_tail、gap_slot）、真跌 2（09c 切字誤讀、loc_tvb_kowloon 自相矛盾 B）；未改屏升 10、跌 14（波動）。目標 13 屏升 A 8 屏，留 B 5 屏（09b、12、28、40、loc_rec_hk）全部轉挑新項。
- Fix round 1（F1＋F2）：**A63／B79／C0，淨 0**。loc_rec_hk B→A；09b_board_locked／09b_board_sorted／25_film_loc 升 A；loc_ad_central／loc_rec_star／loc_rec_wanchai／gap_slot 跌返 B；loc_tvb_kowloon 跌返 A；41_settings 跌 B（新 nitpick）。
- Fix round 2（F3）：**定案 A65／B77／C0，對 v510 淨 +8**。loc_ad_central／loc_rec_star／loc_rec_wanchai B→A；loc_rec_hk A→B（轉挑簡介斷行，keep452 定稿唔郁）。改動屏真升 14、真跌 2（09c 切字誤讀持續、41_settings 新 nitpick）；未改屏升 10、跌 14（波動）。兩輪 fix round 共 +2。
- 目標 13 屏定案：升 A 9 屏（08b、10、42、loc_ad_adm、loc_film_cotton、loc_rec_star、loc_rec_wanchai、v423_25_01、rom_he_tail）；留 B 4 屏（09b、12、28、40——全部轉挑／系統性／設計問題，唔再追；loc_rec_hk 係 fix round 2 轉挑）。
- 兩輪 fix round 後停：餘下留 B 皆係轉挑／誤讀／隨機變體／系統性設計，唔再開 fix round 3。

## 4. 完整性＋幾何

- `check_reps511.py`：CANONICAL 146 MISSING 0、REGRESSION_USER 16 MISSING 0、DISTINCT_SCREENS 143、DUP_GROUPS 3（皆已登記別名：86b＝86c 同 hash；board_390x844≠09_board 今輪唔同 hash；confirm_390x844＝43；rom_commit_result＝rom_he_tail）、BAD_DUPS []、STATE_ASSERT_FAILS []、REPS_WRITTEN 142。計分分母 142 不變。
- `geometry511.py --label after`：`geometry511_after.json`——encounter／mainline × 430×932／390×844 四組，paperTopRange 0、charHeightRanges 0.0、modes 三態齊全、error None。三態幾何 0px 維持。
- 13 受影響屏全部重截且 hash 變動；rom_he_tail＝rom_commit_result byte-identical（已登記別名）。
- 還原 4 檔（v510 像素＋sidecar）：`11c_notebook_plan_filled`／`11_suggest_row`／`11_suggest_cost_row`／`rom_he_career_page`——呢 4 屏唔受本輪改動影響，但 capture_fix511 重截嗰陣狀態唔啱（見 §6）；還原後完整性回復 143 distinct。**還原唔係進步／退步，只係恢復未受影響屏嘅正確像素。**

## 5. Suite

- `run_suite.sh`：**TOTAL PASS 438 FAIL 11**（`suite511_final.txt`）。11 項穩定 pre-existing：slot50 logic/static、wrap38 logic/static、flash51、soft_tip_111、start53、weave43、weave44、weave49、wf5_87。
- 首跑 430／19：8 項新增 FAIL 全屬行號釘漂移（我方改動淨 +10 行：E10 +1、E7 +2、E9 +7；其餘同行改寫）。已用 `qa511/resync511.py`（difflib 映射，內容逐字核實純漂移）重寫釘行：rom159（6 釘＋全佳）、rom176（6 釘）、tang152（2 釘）、text125（3 釘）、travel114（FREE 46＋COUNT 13＋DEF＋WRAPPER）、gift185／tang171／tang173（總行數鏈＋v511 +10，== 56884→56894；openLoc DEF；tang173 L5356）。重跑後 438／11。**教訓：resync 腳本唔可重跑（第二次會雙重移位）；中途失敗要 `git checkout --` 還原測試檔再重跑一次。**
- `qa296/derive296.json` suite 重跑會再生，commit 前已 `git checkout --` 還原，不入版。
- E4 連測試一併更新：`tests/test_costume265_static.py:165`（服裝店 hint pinned add() 行）。

## 6. 擷取流程教訓（本輪新發現，供下輪參考）

- **手帳 plan 頁 edit 態唔可以靠外部 ev 重現**：`renderNotebook` 係 IIFE 內函數，頁面 global 搵唔到（`renderNotebook is not defined`），外部 ev 嘅 `try{renderNotebook()}catch{}` 靜默跳過；`planDraft` 一經設定就唔再由 `S.weekPlan` 同步；`#nb-quick`（行程工具／全日訓練）只在 `homeEditable=true` 先顯示。結果：`sec_notebook` 嘅 11c／11_suggest／11_suggest_cost_row 重截全部凍結喺 view 態（同 11_notebook_plan 同一張圖）。v510 嗰三檔係正確 edit 態，今輪還原 v510 像素。**下輪若要重截呢三屏，須經真實 UI 操作入 edit 態（撳日格→行程工具→全日訓練），唔可以靠 ev 設定 state。**
- **sec_loc 連開多店後 who-note 變短式**：`sec_loc` 連開 tvb→film_lion→date_harbour（date_harbour 今輪 `open_loc_sheet` 回 False）→clothing_shop 之後，`#loc-who` innerText 只剩「今日未有巧遇」（h 20，單行）；新鮮開店（`recap_28_511.py`）who-note 完整三行（h 60）。A/B 探針證實 E10 `::first-line` 規則唔係成因（開／關規則兩張圖 byte-identical，三行齊全）。28 已用新鮮流程重截，正確入鏡。**下輪重截 loc 屏若 who-note 變短，須用新鮮開店流程，唔好假設 sec_loc 連開態等同玩家首次到訪態。**（其餘 loc 屏 who-note 短式同 v510 一致，屬正常 sec_loc 態，唔係問題。）
- **rom_he_career_page 須跑完整 romance_tail**：只跑 tail loop（唔跑前面 commit 段）會令 career page 影到 commit dialogue（同 `rom_commit_dialogue` byte-identical，觸發 BAD_DUPS＋assert fail）。已改用 `capture_expand511.py romance` 跑完整流程，rom_he_tail／rom_commit_result 正確，career page 還原 v510 像素（唔受 E9 影響）。
- **geometry511.py 預設 label 係 "before"**：須加 `--label after` 先出 `geometry511_after.json`（證據檔名要求）；量度本身係 post-fix，label 只係檔名。
- **capture_fix511.py 舊版係 v510 stale 模板**：已重寫為本輪 13 屏針對性流程（board／loc／notebook／menu_slots 全 section＋40 頭段＋v423 crisis＋rom tail＋dsf-1 兩屏）；唔跑 sec_dayres 全段（保 86b）。
- **`gpt511_second.py` PROMPT 須人手重寫**：sed 生成版沿用 v510 內容（第一百零八輪、A55／B87／C0、v510 改動清單），已重寫為 v511（第一百零九輪、A57／B85／C0、E1–E10＋F1–F3）；`split511.py` 比較基線由 v509 改為 v510（`gpt510_split.json`＋`shots510`）；`NOTES` 入面 v510 改動誤標「v511：」者已改返「v510：」。

## 7. 偏差記錄（本輪新增＋維持）

- 新增：`dayres398_rest`（零溢出誤讀）、`11_suggest_row`（輕微摺位瑕疵，無穩健修法）、`25_film_loc`（nitpick）、`userlabels4_430x707_user`（地圖紙邊線）、`40_start_day`（三重信號齊全，只修同家族光暈）。
- 維持：86c／27_dayres_05「本週限制」句（logic-test 釘住）；v423_25_03 誤讀；paper_full_p1；gap_awards（兩輪 GPT 互相矛盾）；05 確認面板；E3／AK「已償還」；v423_25_09 便箋；43f 另兩處「來電內容」；`27_dayres_01`「今日安排唔喺同一視野」（隨機結算文案長短所致）；`10_gig_detail` thumb 語義（GPT 將 thumb 置頂讀成無續讀訊號屬誤讀）；12 intro 冗餘／28 卡面可點性／40 確認掣語義（首評轉挑，系統性／設計問題，唔追）；09c 切字（誤讀）；loc_tvb_kowloon（首評自相矛盾 B，fix round 1 已升返 A）；41_settings「家庭友善內容」（fix round 1 新 nitpick，唔追）；loc_rec_hk 簡介斷行（fix round 2 轉挑，keep452 定稿唔郁）。

## 8. 預判命中／漏判

- 命中：10_gig_detail（hint 現身升 A）、28（hint＋首行加粗確認有效，轉挑卡面可點性）、12（摺疊交代確認有效，轉挑 intro 冗餘）、v423_25_01（光暈收起升 A）、rom_he_tail（分行升 A）、loc_rec_hk（F2 升 A，fix round 2 轉挑斷行）、loc_ad_central／loc_rec_star／loc_rec_wanchai（F3 升 A）。
- 漏判：09b 轉挑 header 文案方向含糊（F1 已修，轉挑指示條）；loc_rec_hk 轉挑「查看通告欄」到訪歧義（F2 已修，轉挑 hint 生硬→F3）；09c 切字誤讀；loc_tvb_kowloon 自相矛盾 B；41_settings 新 nitpick。
- 教訓：GPT 會喺修好一項後轉挑同一元素嘅下一項（header→指示條；hint 加 visit 澄清→hint 本身生硬；訓練 hint 加今日開始→hint 同成本重複）。Fix round 預判要留「轉挑」一項，唔好假設修好即升 A。

## 9. 證據

- 審計目錄 `~/workspace/linji-ui-audit-2026-11-24by/`：`SELF_REVIEW511.md`、`PREDICT511.md`、`gpt511_split.json`、`gpt511_split_first.json`、`gpt511/` 逐屏理由、`suite511_final.txt`、`reps511_integrity.json`、`geometry511_after.json`、`geometry511_before.json`、`gpt511_reps.json`、`changed511.json`。
- 探針：`probe511_targets.py`／`probe511_followup.py`／`probe511_nb11d.py`／`probe511_gig_e.py`／`probe511_hint468.py`／`probe511_hint468b.py`／`probe511_nb_diag.py`／`probe511_nb_diag510.py`／`probe511_render_nb.py`／`probe511_who28.py`／`probe511_who28_cmp.py`／`probe511_who28_ab.py`／`probe511_who28_secloc.py`（log 同名）。
- 擷取：`capture_fix511.py`／`capture_fix511_f1.py`／`capture_expand511.py`／`recap_notebook511.py`／`recap_loc511.py`／`recap_28_511.py`（log 同名）。
- Resync：`qa511/resync511.py`（工作副本內，入版）。
