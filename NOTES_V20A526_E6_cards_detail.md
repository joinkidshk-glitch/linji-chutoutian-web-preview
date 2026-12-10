# NOTES_V20A526_E6 — 日常循環減負：地點卡牆＋通告詳情（E6a＋E6b）

分支 `v526-E6`（基線 `160cca13`，E1＋E2＋E3 已入，suite 454／11）。
主檔 `index.html` 5,774,142 字節（上限 5,826,915，餘 52,773；E6 淨 +81 行，58461→58542）。
證據：`~/workspace/linji-player-ui-v526-2026-12-10/qa526_E6/`（探針 `probe_e6.py`、截圖、`suite526_E6.txt`、基線對照 `suite526_E6_baseline.txt`、resync 失敗紀錄 `resync_failures.txt`）。

## 改咗乜

### E6a 地點卡牆（openLoc L52981、ux68OrganizeLocSheet L20714）
- **試鏡帶卡唔再 1990 年隱藏**：刪 `openLoc` 嘅 early skip，1990 年出未開放狀態列（單行 31px：「自費拍攝試鏡帶　1991 年開放」，組頭「未開放（1）」）。**⚠️ 推翻 v524 B 嘅刻意隱藏**（v524 註解話 1990 年收起、1991 年新卡出現本身係線索）——改之前未有家長拍板，落地前請 parent／統籌確認呢個取捨。
- **狀態只講一次**：early 態 choiceHint 改「1991 年開放。」（同 toast 同口徑）；used 態 choiceHint 還原「每季一次，付款前列明資格。」；停用態唔再喺 hint 追加同一句 offTxt；成本欄「本季已用」留做唯一狀態位。鎖行成本欄 `display:none`（分類照讀 `.cost` 文字，唔受影響）。
- **鎖行收做一行**：locked 卡加 `act-locked-row526`；`ux68ClassifyAct` 嘅 locked 判定加 `cost === "1991 年開放"`；鎖組 wrap 加 `ux68-locked-wrap526` 全寬（`grid-column:1 / -1`）。教訓：第一版鎖行 251px 高——鎖組無 class 只佔 grid 一格（~167px 闊）＋`.act-txt118` 底層 column flex，文字被迫逐字換行；修完實測 30.5px 單行。組 wrap418 早有同款全寬 class，鎖組缺 class 係舊疏漏。
- **訓練 hint**：已報名訓練刪「 · 可再練」尾巴 →「已報名 · {level} · 已練 {n} 次」（`openLoc` 訓練卡＋`doEnrollRun` 加練後即時更新兩處）。休息室 hint「減壓」唔郁（`tests/test_rest58_static.py` L49 釘住）。兩卡共用同一段 code、一式兩行，NOTES 記低理據。

### E6b 通告詳情（castingNoticeDetailHtml L24548、modal L31084）
- **發出人固定頁頭**：`modal()` 加 `opts.fixedHeadHtml`（仿 E1b `fixedBandHtml` 機制），div `.modal-fixed-head526` 插喺 `#modal-inner` 之前；`modal()` 開頭＋`closeModal()`（L31235）清走，唔殘留去下一個彈窗。新 helper `gigIssuerHeroHtml526(g)`（L24544）抽 hero markup；`castingNoticeDetailHtml(g, opts)` 加 `opts.noHero`（預設含 hero，向後兼容）；`openCastingNoticeDetail` 傳 hero 做 fixedHeadHtml＋body 唔含 hero。Caption 繼續隱藏（v428 已將名移到紙頭 `.cn-issuer-line428`，唔重複）。
  - **巨圖回歸教訓**：第一版固定頁頭無補 hero 尺寸規則——舊規則全部掛喺 `#modal-inner` 下面，英雄移出捲動區後唔再命中，固定頁頭 2397px 高、詳情頁只見巨圖。已修：固定頁頭加返同一套尺寸（128px／-20px 疊卡／圖 160px；短屏 118px／-18px／圖 148px；caption 隱藏）。修完實測：固定頁頭 110px、hero 128px、捲前後 hero top 同為 101px、捲動區 356px。
  - **基線觀察**：P1-07「發出人跟內容捲」喺基線重現唔到（捲到底前後 hero top 同為 99px——v428／v429 已 pin）。今次改做結構性固定頁頭，令 pinning 唔再靠偶然。
- **折算收起精確算式**：`expRow424` 刪 `toFixed(2)`／`toFixed(1)` 算式行同 generic fallback 公式行；label 改「按獲聘機率折算（每拍攝日，估算）」，值留整數 `$Math.round(e424)`。`boardExpCalc397`／`board392ExpDaily` 函數保留（計法引擎＋`tests/test_v397_logic.js` 抽佢驗數學；公式／取整本身不動）。排序 chip「折算日酬」→「折算日酬（估算）」；板 menu `<summary>` 同口徑；公式行「折算日酬 ＝ 片酬 × 獲聘機率 ÷ 日數」不變（保 v396 pin）。實測：「按獲聘機率折算（每拍攝日，估算） $60」。
- **得 1 張／0 可報名補下一步**：新 helper `boardNextSteps526`（doScout 兩分支：layered＋細板），條件 `readyF392.length<=1 && shown.length>0`。內容：標題「下一步」＋「可報名通告唔多——去練啱嘅能力再嚟，或者到另一間機構睇通告欄。未達標通告收喺下面「未達標／長遠目標」，點開逐張睇差幾多。」（無 locked 嗰陣尾句改「換日再嚟，通告欄會再上新通告。」）＋去訓練掣（重用 `jumpToTrainForGig`＋`bestTrainJumpForGig` label，如「去練歌藝（差 16｜香江唱片）」；掣上 `_modalDismiss=null` 後跳轉，唔返通告欄）。0 張 shown 嘅 `.empty464` 分支留畀 E4，唔郁。
  - **用字修正**：初版寫「撳開逐張睇差幾多」，suite `test_terms57_static.py` 捉到——撳只准對白，UI 要用「點開」。已改「點開逐張睇差幾多」（L54577），terms57 重新 PASS。

## 測試釘更新
- **E6 文案釘（7 個斷言，5 檔）**：`test_v398_static.py`（精確值 pin→估算 label；`<button` 總數 111→112）、`test_v425_static.py`（折算行 exact markup→新 label）、`test_v396_static.py`（折算 pin 2→新 label；`<button` 111→112）、`test_v397_static.py`（`<button` 111→112）、`test_v524d_board.js`（折算 label）。全部 PASS。
- **行數 resync（9 檔，見 `qa526/resync526_E6.py`）**：E6 淨 +81 行令 9 個測試嘅釘行漂移——初版 suite 445／20（＋9 新 FAIL）。用 difflib 映射＋單次掃描 dict 查表重寫，內容逐字核實純漂移（resync 腳本可重跑，已註記檔案會跳過）：
  - `test_rom159_static.py`：6 釘（34195→34237、12315→12342、35121→35163、14745→14772、19975→20002、34976→35018）＋全佳行 34222→34264。
  - `test_rom176_static.py`：6 釘（10458→10485、19973→20000、50694→50738、51048→51092、52772→52816、52987→53031）；`line(19973)` 出現兩次，兩處一齊換。
  - `test_travel114_static.py`：COUNT 13 處＋FREE 44 處＋DEF 52937→52981＋WRAPPER 38269→38313；FREE 新值同 UNACCOUNTED 行（10716／10717／12318／19386…）逐一對上。
  - `test_text125_static.py`：ls[15230]→15257、ls[15387]→15414、ls[21855]→21885。
  - `test_tang152_static.py`：lines()[19838]→19865、lines()[20027]→20054。
  - `test_gift185_static.py`／`test_tang171_static.py`／`test_tang173_static.py`：總行數鏈 ＋v526 E6 +81（58461→58542）；tang171／173 另有 openLoc DEF 鏈 ＋44（52937→52981）＋`lines[52936]`→`lines[52980]`；tang173 L5356（`lines[5480]`）喺插入點之前，核實唔郁。
  - 漂移分佈（供核對）：CSS ＋27 @9934、ux68 ＋3 @20788、hero helper ＋7 @24508、fixedHead 接線 ＋2＋1、modal ＋1、closeModal ＋1、試鏡帶 ＋2、early skip ＋1、下一步盒 ＋21＋1＋1＋13；插入點之前嘅釘一律唔郁。
- `qa296/derive296.json`：suite 重跑後再生，已 `git checkout --` 還原，唔入版。

## 驗收（Playwright 實駕，390×844）
- **探針 `qa526_E6/probe_e6.py`：32／32 PASS**（最終輪 2026-12-10 06:54–06:58 HKT，`after/probe_e6_results.json`）。S1（agency 1990：鎖行 31px、組頭「未開放（1）」）、S2（film 訓練／休息室卡）、T1（1991 試鏡帶全卡：「付款後即拍攝，取得試鏡資格」／「收費 $1,100」）、B1（9 張板無下一步盒）、B2（hero 喺固定頁頭、折算「估算 $60」、精確算式已無）、B3（捲到底 hero top 101 不變）、G1（rec_star 板：下一步盒＋「去練歌藝（差 16｜香江唱片）」掣，撳掣去到香江唱片訓練 sheet）、I1（tvb_longmen 沈卓衡／film_lion 羅勁威／rec_hk 伍兆昌詳情 hero 喺固定頁頭＋紙頭名）。
- **全套 suite：454／11**（`qa526_E6/suite526_E6.txt`），FAIL 集合同基線 `suite526_E6_baseline.txt` 逐項相同（11 項穩定 pre-existing：slot50_logic／wrap38_logic／flash51／slot50_static／soft_tip_111_restore／start53／weave43／44／49／wf5_87／wrap38_static）。零新增 FAIL。
- **目視截圖**（`qa526_E6/after/`）：`S1_agency_1990.png`（鎖行單行、無裁切）、`T1_agency_1991.png`（1991 全卡）、`B2_detail_top.png`／`B3_detail_bottom.png`（固定頁頭＋捲動後不變）、`G1_board_recstar_clean.png`（下一步盒＋未達標摺疊，乾淨板面）、`S2_film_sheet.png`／`S3_tv_sheet.png`、`I1_detail_*.png`。**注意**：`after/G1_board_recstar.png` 同 `G1_after_train.png` 影到嘅係 enc79 巧遇 overlay（鍾楚凝，天星音樂入場隨機觸發，正常遊戲行為）——乾淨板面見 `G1_board_recstar_clean.png`。

## 探針教訓（driver 問題，唔係 game 問題）
- 日流 modal 鏈（晨報→拍攝排程→何生來電→昨日結算→確認加速→拍攝中→街頭偶遇→本週加速摘要→週計劃器）中間有無 modal 嘅空隙，`clear_story` 會提早返；`goto_loc` 改為重試直到 sheet 真有可見卡。另加通用 story fallback（非日流 modal 撳第一粒掣）＋`留待下週` pick（拍攝排程無空日變體）。
- G1 訓練掣初版 FAIL 係出行額度：`TRAVEL114_DAILY_CAP = 2`，`goto_loc` 重試燒晒兩次，`openLoc(rec_hk)` 按既有規則拒絕（toast「今日到訪次數已用完，明日再去。」）。探針側重置當日計數（同 day surgery 同類）後驗到導航；玩家視角：掣本身做啱嘢（去地圖＋嘗試入場），額度閘係既有系統規則＋有清晰 toast，合理。
- rec_star 板有 2 張唔係 1 張：`gig_1990_rec_114`（秋）經既有 v20a88 提早窗上板。探針「恰好 1 張」期望錯咗，改驗 `gig_1990_rec_106` 在板＋下一步盒觸發條件（ready≤1）。
- enc79 overlay 係獨立 fixed 層（`#enc79-overlay`，z-index 1200），唔係 `#mask.story-play-on`；`offsetParent` 對 fixed 元素係 null，唔可以用嚟判可見——探針 `dismiss_enc79` 改用 rect＋computed display 判，撳「確定選擇」確認（撳「取消」會彈返去選項造成死 loop）。`play_story_to_end` 見到板 modal 會即返，唔會處理 overlay。

## 未覆蓋／待確認
- **v524 B 隱藏被推翻**（見上）：請 parent／統籌確認試鏡帶 1990 年出未開放列係咪接受。
- 11 間機構詳情只 live 開過 3 間（tvb_longmen／film_lion／rec_hk）；其餘 8 間只經 node 對照表＋資產檢查（`check_issuers_node.js`，11 間 name／org／role／src 齊、webp 齊）。何生 fallback 經通告欄觸發唔到（gig locs 恰好等於 map 11 鍵），只可經 soft-bridge 等非 map loc 通告觸發。
- 430×932／390×682 關鍵屏未做；E4（0 張 shown 空態）唔喺呢票範圍。
- Hero 捲動缺陷喺基線重現唔到（見上），今次以結構性固定頁頭處理。
