# NOTES_V20A512_UI110 — 第一百一十輪（v512）

- 基線：v511 main `048d4bfc`；工作副本 `~/workspace/linji-work512`、分支 `v512-ui110`。
- 本輪 8 項修復（F1–F8）＋ fix round 1（F8a／F8b／fix1b）＋ fix round 2（F8a2／F8b2），全部 in-place 行內改動，總行數 56,896 不變，唔使 resync（resync512 已於首版修復後跑過，見下）。

## 1. 修復一覽

| # | 內容 | 位置 |
|---|---|---|
| F1 | 09c 指示條到底收起（到底判斷由真捲動區 `scInd509` 計，容差 12px；唔可以用現成 `atEnd493b`，詳情卡嗰陣佢恆真） | `upd493b` L30132 起 |
| F2 | 09c 頂部殘字封縫：`#mask.board-tall392 .board-head392` top 44→42px（實效規則 L8761；h3 margin-bottom -2px 已還原回 2px） | L8761／L8687／L9689 |
| F3 | 41_settings「家庭友善內容」→「家庭友善模式」 | L21672、L430 註解 |
| F4 | 45c 相框貼合原圖（bust374 `width:fit-content`，img `width:auto`，唔放大唔裁切） | L5758 起 |
| F5 | v423_25_09 卡面「內幕情報已開放」→「可取得內幕情報」（便箋保留） | L35874–35875 |
| F6 | 12 intro 縮短一句，唔再兩次指向同一摺疊紙條 | L37029 |
| F7 | 25_training_loc「當日」→「到時」 | L26019 |
| F8 | 05／05b／44／40 cons 行補確認前規則：自由日「確認前仍可到訪；確認後，今日仍可到訪 N 次。」；排程日「確認後即鎖定本週安排，今日行程即時執行。」 | L29205 |
| F8a／F8b（fix1） | 自由日加「同一額度」；排程日補確認前（「鎖定本週」「行程」縮寫為慳字數）；兩句補 `<br>` 斷喺； | L29205 |
| F8a2／F8b2（fix2） | 自由日改用 GPT 建議句「確認前後均可到訪，共用今日餘下的 N 次。」（一行）；排程日補返「今日」（「確認後鎖定本週，今日行程即時執行。」） | L29205 |

## 2. GPT 評級

- 首評 **A66／B76／C0**，對 v511 A65／B77／C0 淨 +1。改動屏 22：真升 9（09_board、09b_board_filtered、09c、12、25、28、37、45c、v423_25_09）、真跌 4（loc_ad_adm、loc_ad_central、loc_rec_wanchai、09b_board_sorted——全部轉挑舊有佈局／文案，唔係本輪改動造成）；未改屏升 14、跌 18（重評波動）。
- Fix round 1（重評 05／05b／40／44）：全部留 B，0 升。GPT 話「同一額度」太抽象、欠明確指涉；40 話「行程即時執行」無指明係今日行程（刪「今日」嘅代價）；44 建議句即係 F8a2 採用嗰句。另發現兩句自然斷行拆散「2 次」／「執行」。
- Fix round 2（重評同一 4 屏）：05b B→A、40 B→A；05／44 留 B（文字已確認清楚，餘下理由轉挑到地圖壓暗＋確認掣突出／金點指向，唔修）。
- **定案 A68／B74／C0，對 v511 淨 +3。**改動屏 26：真升 11（首評 9＋fix2 2）、真跌 5（loc 三屏＋09b_board_sorted＋board_detail_calc——board_detail_calc 係 fix round 重截浮動入變動屏，首評嗰陣屬未改屏跌）；未改屏升 14、跌 17（波動）。計分分母 142。
- 41_settings 留 B：F3 修法獲 GPT 確認（「家庭友善模式」的名稱、說明和「已關閉」一眼可讀），餘下 B 原因係「尚未推出」列，屬裁決保留，唔修。

## 3. Suite

- 首輪 suite：TOTAL PASS 429 FAIL 20（11 項 pre-existing＋9 項新增，全部行號漂移／行數／字節上限）。
- `qa512/resync512.py`：第一次跑失敗——錨點沿用咗 resync511 嘅 v510 行號，但 OLD 係 v511 HEAD，錨點要用舊版 HEAD 行號（v511 插入點 +1 @9462、+2 @9908–9909、+7 @15801–15807；<9462 唔郁、9462–9908 間 +1、9908–15801 間 +3、≥15801 間 +10）。`git checkout -- tests/` 還原後修正全部 21 個錨點再跑：**RESYNC512 OK**。9 個 static test 逐個覆驗全部 PASS。
- 重跑全套 suite：**TOTAL PASS 438 FAIL 11**（11 項全部穩定 pre-existing）。
- Fix round 1／2 只改 L29205 一行（行數不變），唔使再 resync；定案態重跑全套 suite（見證據目錄 `suite512_final.txt`）。
- `qa296/derive296.json` suite 重跑會再生，commit 前 `git checkout --` 還原，唔入版。

## 4. 完整性＋幾何

- `check_reps512.py`（定案態）：CANONICAL 146 MISSING 0／REGRESSION_USER 16 MISSING 0／DISTINCT 143／DUP_GROUPS 3（皆已登記，BAD_DUPS []）／STATE_ASSERT_FAILS []／REPS_WRITTEN 142。
- `scan512.py`：LEAKAGE_HITS 0；ORPHAN_BOTTOM_LINES 1 項——45d_sick_hospital 底欄「手帳」掣標籤，掃描誤報，唔修；PRESENT_CARD []。
- `geometry512.py --label after`：四組全部 paperTopRange 0、人物高差 0，ASSERT_OK。
- 37_encounter_choice 補截：capture_fix 段三次皆影錯態（舊播種用 star→loc 格式，rom176 要 loc→[keys]，key 係 'hiu' 唔係 'lin_xiaoqing'），改播種 `{cafe_cha:['hiu']}`＋先 `go_map` 再撳籤，核實 h3 含「巧遇」先影（`recap_37_512.py`）。
- 11c／11_suggest／11_suggest_cost_row 每輪重截後由 shots511／sidecars511 還原（hash 一致 a8378961ad3f）。

## 5. 流程教訓（本輪新增，§6 式記錄）

1. **改 CSS 前要 grep 全檔有無後來同特異性規則覆蓋**：F2 首版只改 L8686／L8687 無效（L8762／L9689 係後來同特異性 `!important` 規則，實際生效），首輪重截 09c byte-identical；改埋實效規則後探針證實 head392 頂 86.6、縫隙暗痕歸零。改完用探針讀 `getComputedStyle` 核實生效值。
2. **到底容差要按 canonical 到底態實測短缺定**：F1 首版容差 4px 無效（canonical 09c 到底態恆差 8px）；放寬至 12px 後探針證實收起。
3. **唔好為睇唔到嘅態加全域位移**：F2 margin-bottom -2px 已還原（flow 態縫隙後面只係紙面，-2px 冇可見效益，反而令全板 11 屏上移 2px）。
4. **byte-identical 唔等於修法無效**：判斷成效要三層——`getComputedStyle` 生效值、探針量度、像素掃描。
5. **390px 自然斷行會拆散數字＋單位／雙字詞**：fix1 兩句目測以為一行，實際斷行拆散「2 次」／「執行」；修法係句中 `<br>` 斷喺；子句邊界，修完必須目視核實。
6. **抽象名詞唔落地**：「同一額度」GPT 話欠明確指涉；「共用今日餘下的 N 次」直接講明共用對象，先至清楚。
7. **唔好為慳字數刪時間範圍詞**：fix1 排程日句刪「今日」即被 GPT 追問時間範圍；GPT 原話「不必硬守一行，先讓玩家一讀就明。」
8. **fix-round PROMPT 要寫實實際渲染**：初版寫「兩句皆一行」但實際兩行，GPT 三屏理由皆點出描述不符；fix2 已修正描述。
9. **唔好將定案 split 蓋過首評 split**：`gpt512_split_first.json` 曾被覆蓋，已按 PREDICT512.md §4 記錄重建（附重建註記，數字核對通過）。
10. **resync 錨點要用舊版 HEAD 行號**，唔係上輪 resync 嘅輸入行號；中途失敗要 `git checkout --` 還原測試檔再重跑。
11. **poster85 字節上限告急**：主檔 5,626,881 字節，離上限 5,626,915 只差 34 字節；fix1／fix2 期間三次超上限，靠精簡註解（刪「 UI110」後綴等）先至壓返落去。**下輪極可能要重訂上限**（見 `qa512/resync512.py` docstring 提醒）。
12. **capture_fix 唔跑 sec_dayres 全段**（保 86b 不被覆蓋）；37 補截要用 recap 腳本（正確播種格式）。

## 6. 偏差記錄（本輪新增）

- loc 三屏真跌（頁尾略擠／面板遮場景下半／簡介框壓錄音燈＋「休息室」卡文案）：舊有佈局／文案，轉挑，唔修。
- 09b_board_sorted（排序展開區過高＋「返回地點」下方大片空白）：結構性，唔修。
- 05（地圖壓暗＋確認掣突出）／44（金點／位置籤指向唔明）：fix2 後轉挑，唔修。
- 41「尚未推出」列：裁決保留，唔修。08 劇情卡「不耗天數」無講到訪代價：未改屏舊 nitpick，唔修。
- 其餘 v511 偏差維持（見 SELF_REVIEW512.md §2）。

## 7. 證據

`~/workspace/linji-ui-audit-2026-11-24by/`：SELF_REVIEW512.md、PREDICT512.md、gpt512_split.json（定案 A68／B74）、gpt512_split_first.json（首評 A66／B76，重建本）、gpt512／逐屏理由、suite512_final.txt、reps512_integrity.json、geometry512_after.json、gpt512_first.py、gpt512_second.py、capture_fix512.py、check_reps512.py、scan512.py、split512.py、geometry512.py、probe512_*.log、recap_37_512*.log。
