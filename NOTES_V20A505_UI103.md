# NOTES_V20A505_UI103 — 第一百零三輪 UI（v505）

基線：v504（main `53f705ed`；suite 438／11；GPT 定案 A49／B96／C0，145 個計分不同畫面）。
本輪：GPT 定案 **A60／B85／C0**，淨 **+11**（改動屏真升 15、真跌 14；未改屏升 16、跌 6 屬波動）。首評 A60／B83／C2，兩張 C 已清零。

## 一、本輪 8 項程式改動（`index.html`，未改數值／價格／機制／結局門檻／頒獎贏線／經濟數字）

1. `05_map_studio`：週界底欄確認後果句改為「確認後，今日仍可到訪 N 次。」（讀頂欄同一剩餘次數）。已核實真實行為：自由日確認後返地圖繼續探索、額度不變；排程日即時執行。
2. `45d_sick_hospital`：身體檢查卡加第三行「只計病倒風險，實際壓力不變。」（生效中與未買兩態；toast 同步）；第二行歷經兩版，最終為「判定病倒風險時，按當前壓力減 10 點計算」（首評話「減」字易讀成真扣→改「按低…計算」→再評話讀唔順，採 GPT 建議寫法＋下一行雙重講明）；額度用完態三句併入同一張狀態卡（新 class `lp118-merged505`，首行「今日到訪額度已用完。」加粗）。
3. `86_rest_dayend`：快進說明分行，歷經五版輪換，最終按語言硬規則收口（非對白介面文案須香港書面語）：「未排定的自由日：開始前停下，待你編排。／殺青／試鏡日：當日結算後停下。」（schedule 分支）；CSS `#mask.day-res.modal-note202` 上距 16px→6px。補記：else 分支／catch fallback（「殺青／試鏡日結算後。」）初版改寫後 suite 出額外 FAIL（`test_dayend189_logic` a 釘住該原文），已還原 v504 原句；86 截圖顯示 schedule 分支，不受影響。
4. `86c_rest_dayend_ended`：**還原**——初版按 GPT 刪走週結態提示行（`dayEndNextLine202(ended)` 回空字串），suite 乾淨重跑出 2 項額外 FAIL（`test_dayend189_logic` a、`test_dayend202_logic` b/d），證實該句係 logic-test 釘住嘅 v504 定稿「本週限制：目前不能繼續安排行程。」（(b) 釘原文、(d) 釘 `dayend-next447` 元素在位）；且刪除前提所稱「現在可編排下週行程」一句 v504 根本唔存在。已還原 v504 原句，兩屏（86c／27_dayres_05，同一週結 modal）重截＋補評皆 A（見 §二／§三）。非週結態「今日安排」行保留。
5. `v423_25_07_ho_trust_low`：`enc79HoTrustLine()` 刪首句「試鏡門檻：須達到列明要求。」；試鏡帶副文（有存款態 `choiceHint`）最終版為「付款後即拍攝，取得試鏡資格」（無標點；初版逗號、第二版句號皆落行首，兩次重截核實後再改）。
6. `detail_390x844`：續讀提示改卡內槽位（`.cn-scroll-hint468`，`margin:10px 0 6px; padding:8px 0 8px`）；報名成本句（`.cost-note476`）與底部掣列拉開（`padding:6px 4px 10px`）。
7. `end_FK`：結局頁掣列 `#mask:has(.ending375-sheet) #modal-btns` 的 `margin-top` 改為 0（傳聞卡至掣列間距 27px，方案 B 規格 20–28px；底部留白 46px 維持——46px 係結局 modal 通用 chrome，全部結局屏一致，單改 FK 會破壞一致性，屬已記錄偏差）。
8. `end_E2`（傳聞排版器 `rumor504Layout()`）：① `breakCost504` 行尾「話唔定」懲罰 +120→+8000；②末行寬比門檻 0.45→0.35；③詞組表加「就有你份喇」＋「做演員」（排版器 `phrases504` 與結局 HTML `keep452` 正則同步）。傳聞原文、關鍵詞組、標點禁則不變。方案 B 的 E2 預期行段有錯（拆「影藝獎」違反自訂規則），已拒用。
9. `v423_25_21`／`v423_25_22`（通告詳情，首評 C 跟進）：鎖定態 CTA：缺口分支最終版「去練演技，開放後報名」；已報名分支還原為「去訓練／手帳 · 入手帳排課，開放後報名」（`test_r295_click_not_gam` 釘住「去訓練／手帳 · 入手帳排課」字串在位，初版縮寫令測試 FAIL，已還原＋保留「開放後報名」後綴；訓練確實幫到未開放試鏡，缺口由 `bestTrainJumpForGig` 計出）；要求格「還差 15」加 `nowrap426` 不拆行；「動作底子」行加 `cn-stamina-row505` 下距 10px。
10. E6 剪報資產（`content/news_images_v82.json`）：首張剪報舞獅相片頂部白色空招牌（208×45px）改以樓宇外牆延續（PIL：上方外牆條帶向下覆蓋，2px 羽化；webp q85；JSON 只換 E6 一值，其餘 key byte-identical）。相片像素問題，非 DOM 遮罩。

跟進 v504 首評 C 已修兩屏（`rom_commit_offer`、`v423_25_02_loc_who_crisis` 定案 B）：本輪只做硬檢查，不改動。在場卡掃描通過，無逐字直排回歸。

## 二、GPT 定案對照 v504（145 個計分不同畫面）

- 改動屏真升 15：`05_map_studio`、`05b_map_labels_h682`、`16_memory`、`25_film_loc`、`27_dayres_05`、`29_wardrobe_shop`、`45_sick_card`、`45d_sick_hospital`、`86c_rest_dayend_ended`、`loc_tvb_harbour`、`detail_390x844`、`end_FK`、`end_E4`、`end_E2`、`gap_awards_midceremony`（本輪直接改動屏升 A：05、16_memory、45d、86c、detail、end_FK、end_E2）。
- 改動屏真跌 14：`27_dayres_01`、`33_ending_summary`、`loc_rec_hk`、`userlabels4_390x844_ctrl`、`v423_25_01_map_pin_crisis`、`v423_25_09_ho_trust_60`、`v423_25_22_train_stamina_hint5`、`rom_he_tail`、`rom_be_tail`、`end_E3_producer`、`end_CR`、`end_E6_job`、`end_E7_review1991`、`gap_travel_quota_exhausted`。
- 未改屏升 16：`01_title`、`04_opening_story`、`08b_loc_panel_tv`、`11_notebook_plan`、`15_awards_tab`、`17_ledger`、`35_awards_invite`、`35c_awards_result_p2`、`37b_encounter_choice_hiu`、`loc_film_cotton`、`loc_film_harbour`、`loc_rec_star`、`09b_board_sorted`、`board_390x844`、`rom_commit_offer`、`gap_settings_controls_state`。
- 未改屏跌 6：`09b_board_filtered`、`13_works_wall`、`25_training_loc`、`26_date_loc`、`27_dayres_coffee`、`intel_spot_397`。
- 日結 modal 家族（27_dayres_01／coffee、dayres398）同一 modal 隨機結算文案（味道句長短、數值）令同一屏喺 A／B 之間波動——唔當實質退步。

## 三、量度與完整性

- 傳聞 probe（`probe505_targets.py`，EXIT:0）：20 個結局傳聞 `split=[]`、`punct=[]` 全過。E2 實測行段：「如果你嗰陣冇轉做幕後，繼續／做演員，話唔定影藝獎最佳男配角提名／就有你份喇。」（行長 16／17／5 字；末行寬比 0.366 ≥ 0.35）。其餘 19 個傳聞行段與 v504 完全相同。
- FK 間距：傳聞卡底→首掣頂 27px（達標）；掣底→modal 底 46px（通用 chrome，見 §一第 7 點偏差）。
- 代表集完整性（`check_reps505.py`，REPS:0）：canonical 146、missing 0、distinct 145（146 檔，1 組已登記別名 86b＝86c，不計分）、狀態斷言全過、計分分母 145（86b 非計分探針）、用戶回歸集 16 齊全。
- 完整性檢查器修正：`check_reps505.py` 別名豁免方向——dup 元組係（canonical 順序先者，後者），86b 別名排喺 86c 之前，舊式只驗 `d[1]` 令已登記別名永遠唔獲豁免；改為組內任一成員已登記即豁免，未登記重複照樣攔截。
- 幾何（`geometry505.py`）：MAIN 390×844 及 430×932，`paperTopRange 0`，人物高差 0.0。
- 掃描（`scan505.py`，EXIT:0）：洩漏 0；`PRESENT_CARD []`（在場卡硬檢查通過）；孤行 1 項——`45d_sick_hospital` 單字「手帳」y≈788，核實為誤報（地圖底欄「手帳」掣被地點面板遮住，sidecar `hit:false`，截圖完全不可見），不修。
- Suite：見 `suite505_final.txt`，乾淨單次重跑尾行 **TOTAL PASS 438 FAIL 11**（與 v504 基線相同，11 項全屬穩定 pre-existing：slot50 logic／static、wrap38 logic／static、flash51、soft_tip_111、start53、weave43、weave44、weave49、wf5_87；檔案 ASCII 無 NUL）。第一次執行誤跑無參數＋並發寫同一檔致損毀（見下），第二次正確執行出 424／25（12 項額外全屬行數漂移／內容包守衛／CTA 字串釘，已逐項覆驗＋`qa505/resync505.py` resync，12 項逐項覆驗全過）；其後還原 86c／86-else 分支兩處（logic-test 釘住原文）再乾淨重跑，得 438／11。`qa296/derive296.json` 重跑會再生，commit 前已還原不入版。

## 四、預判命中／漏判（見 `PREDICT505.md`）

- 命中：#4（86c 提示與掣重複——GPT 兩輪皆指重複，**但刪除後被 logic-test 釘住而還原**；預判方向命中、修法前提有誤，見 §一第 4 點）、#9（結局簇輪換）、#11（21／22 頂部半截——取景捲上 46px 後欄名完整入鏡）。
- 漏判：#8（E2 末行短尾——GPT 實際挑「做演員」跨行）；#5（ho 底欄密——GPT 挑副文資格未命名）；#6（detail 雙描邊——升 A，無被挑）。
- 下輪校準：快進說明句唔好再為 GPT 改寫（最終版按語言硬規則收口）；日結 modal 家族 A／B 波動唔當退步；21／22 取景以「需求欄名完整＋底緣無半截字」為準。

## 五、偏差記錄

- E2 末行 5 字（「就有你份喇」實為 5 字）：低於 DP 舊門檻 6，但末行係完整口語短句，寬比 0.366 ≥ 新門檻 0.35；`np<6` 罰則仍在但被 +8000「話唔定」罰則蓋過。判為可接受。
- FK 底部留白 46px：結局 modal 通用 chrome，全部結局屏一致，單改 FK 會破壞一致性。
- 21／22 取景取捨：捲上 46px 後「角色與要求」標題＋需求欄名完整入鏡，檔期行整行留待滑動後先出現（底緣無半截字）。
- 16_memory 剪報標題與相片之間約 3px 紙面為標題正常下距。
- `v423_25_22` 定案 B：GPT 轉挑標題／印章重複（「試鏡報名未開放」兩處）＋體能說明密度——標題＋印章係通告紙本設計語言，唔追。
- `86_rest_dayend` 定案 B：GPT 轉挑底邊留白——實測最後一行至卡底邊約 22px 正常內距，屬輪換，唔追。
- 不修（輪換／裁決保留）：`v423_25_09_ho_trust_60`、`rom_he_tail`／`rom_be_tail`、結局簇 E3／CR／E6／E7、`33_ending_summary`（GPT 誤讀）、`loc_rec_hk`、`v423_25_01_map_pin_crisis`、`userlabels4_390x844_ctrl`、`gap_travel_quota_exhausted`（詳見 `SELF_REVIEW505.md` §六）。

## 六、證據目錄

`~/workspace/linji-ui-audit-2026-11-24by/`：`SELF_REVIEW505.md`、`PREDICT505.md`、`gpt505_split.json`、`gpt505/`（145 屏逐屏理由）、`gpt505_reps.json`、`reps505_integrity.json`、`geometry505_before.json`／`geometry505_after.json`、`suite505_final.txt`、`probe505_targets.log`／`.json`、`scan505.log`、`check_reps505*.log`、`capture505*.log`、`recap505_states.py`、`recap505_ho.py`、`recap505_memory.py`、`probe505_band.py`、`gpt505_second.py`＋`gpt505_regrade86c.py`（共 199 次 GPT 調用、0 失敗、0 截斷：首評 145＋再評 17＋12＋8＋7＋7＋補評 86c／27_dayres_05 2 次＋86c 重跑 1 次）。
