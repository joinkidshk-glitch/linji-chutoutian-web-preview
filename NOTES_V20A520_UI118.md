# NOTES_V20A520_UI118.md — 第一百一十八輪（v520）

## 1. 落地狀態

本輪係**覆核輪，零 code 改動**。工作副本 `~/workspace/linji-work520`（分支 `v520-ui118`）HEAD `3e91bd26`＝v519 main，`git status` 乾淨（suite 跑完只改 `qa296/derive296.json`，commit 前已 `git checkout --` 還原），`index.html` 5,648,399 字節、md5 `a543aa611a9c37a84569efb12352ff3b`，同常駐 clone main 逐字節相同。

本輪做咗三件事，全部唔改 code：① 自我校正（`SELF_REVIEW520.md`）——覆核 v519 終評 73 B 屏 triage、浮空簇四評翻轉證據、硬檢查八項、幾何真實重跑；② 對抗式預判（`PREDICT520.md`，方法更正：未改屏一律寫「A／B 隨機」加逐屏翻出理由清單，唔寫死留 A／留 B）；③ 交 GPT（gpt-6.2-sol）三評。**本輪唯一 commit 係呢份 NOTES**，無內容 commit。

主檔上限 5,726,915 字節（v513 F0 重訂），現 5,648,399 字節，低上限 78,516 字節；零改動故不變。

## 2. GPT 評級（gpt-6.2-sol，141 計分）

三評軌跡：**首評 A57／B84／C0 → 第二評 A55／B86／C0 → 終評 A55／B86／C0**。

|  | A | B | C | 對照 |
|---|---|---|---|---|
| 首評 | 57 | 84 | 0 | 對 v519 終評 A68／B73／C0 淨 −11；改動屏空集；翻轉 17 屏（升 3、跌 14） |
| 第二評 | 55 | 86 | 0 | 對首評 −2、對 v519 −13；翻轉 4 屏（升 1、跌 3） |
| 終評 | 55 | 86 | 0 | 對第二評 **0**、對首評 −2、對 v519 **−13**；翻轉 4 屏（升 2、跌 2）；未改屏對 v519 升 1、跌 14 |

**誠實口徑（必讀）**：本輪零 code 改動，改動屏集合係空集（`changed_targets`、`changed_rises`、`changed_falls` 皆 `[]`），−13 全部只係重評波動，**唔係退步，唔好咁報**。第二評→終評總數不變（55→55）但有 2 升 2 跌互換，證實複評數字唔可以做定案；定案必須用終評第三評。

對 v519 終評升 1 屏：`v423_25_03_map_pin_commit`（終評理由「無」，密度理由消失）。
對 v519 終評跌 14 屏：`02_slot_clean`、`05_map_studio`、`09b_board_sorted`、`28_clothing_shop`、`37b_encounter_choice_hiu`、`39_shoot_schedule`、`402_43b_wait_hired`、`87_wardrobe_tab`、`board_detail_calc`、`detail_430x932`、`gap_travel_quota_exhausted`、`review_e7_trigger`、`rom_commit_dialogue`、`tut_02`。
v519 終評 73 B 屏：終評 1 屏升 A、72 屏留 B；v519 終評 68 A 屏：終評 14 屏跌 B、54 屏留 A。

三評翻轉：7 屏三評內至少翻轉一次（`02_slot_clean`、`37b_encounter_choice_hiu`、`39_shoot_schedule`、`gap_clothing_buy_confirm`、`25_film_loc`、`32b_intel_detail`、`review_e7_after`）；翻轉**兩次**只得 1 屏：`02_slot_clean`（B→A→B）；其餘 134 屏三評等級完全一致。

### 2.1 浮空簇追蹤（11 屏）

終評 **1 A／10 B**：唯一 A 係 `25_film_loc`（v519 終評 A → 首評 B → 第二評 B → 終評 A，再次翻返 A）；其餘 10 屏終評全部 B。`loc_tvb_kowloon` 本輪首／複／終全 B，四連 B 無翻轉（v519 終評 A → 本輪三評全 B）。同一像素多評反覆翻轉，證實浮空 B 唔係永久狀態——但亦證實浮空 A 唔係已修。

### 2.2 35c 簇追蹤（4 屏）

終評 **1 A／3 B**：`35c_awards_result`（P1 頂）四評全 A；`35c_awards_result_bottom`（P1 底）、`35c_awards_result_p2`（P2 頂）、`35c_awards_result_p2_bottom`（P2 底）四評全 B。**同 v519 終評完全相同，零翻轉**——同浮空簇形成對比。P1 底終評理由係「留白過多」原句重現（無再提「近 280 像素」，實測 136px）；P2 頂終評理由係「散場」重複原句重現。穩定唔等於已修。35c 摺位 JS 根治另開票（見 §7），等拍板。

## 3. 修復（本輪零 code 改動，修法候選 0 項）

- SELF_REVIEW520 §3 triage（v519 終評 73 B 屏逐屏對像素＋逐檔讀理由）：(a) 新真缺陷 **0**、(b) 轉挑／波動 53、(c) 重截引入 0、(d) 21→**20**（浮空簇類 19＋intel_spot_397 拆字已裁決保留 1）——**修法候選清單為空，唔開修復票**。73＝0＋53＋0＋20。
- 邊界個案：`32_cafe_intel`（新跌 B，請客 vs「不另收費」）——sidecar 證實面板首行已寫「請客打聽，不另收費。」，收費狀態已有交代，只係文案可更直白嘅 nitpick，唔係 (a)；`rom_he_tail`（新跌 B，暗幕空白圓角框＋兩圓點似未載入）——原圖證實係暗化後嘅對白分頁圓點（●○）同底層面板輪廓，面具設計本身就係背景半透可見，唔係未載入。
- 35c 摺位 JS 票 1（`awd403FoldAndHint`，約 10–20 行，驗收 A1–A7 已備）等用戶拍板先開票；票 2（`fold408Align` 同類盲點）留原生階段。**本輪唔改 JS。**
- 浮空簇根因係場景圖構圖（腳位帶 33–66% 無地面），CSS 已到頂，唔再派 CSS fix round；留原生階段場景重繪（見 §7）。

## 4. 完整性＋幾何

- 代表集完整性（`check_reps520.py`，`reps520_integrity.json`，本輪真實重跑）：canonical **146**、missing **0**、distinct **142**、dup groups **4** 皆已登記（86b／board／detail／rom_commit_result 四個別名）、計分分母 **141**、用戶回歸集 **16** 齊全、STATE_ASSERT_FAILS **[]**。同 v519 完全相同；本輪沿用 `shots518`／`sidecars518`（零 code 改動，截圖同 v519 逐字節相同——`check_reps520.py` 守門核實 141／141 distinct hash，無屏需要重截）。
- 幾何三態（`geometry520.py --label after --assert`，`geometry520_after.json`，本輪**真實重跑**，唔係沿用 v519 數值）：4 組（encounter／mainline × 390×844／430×932）三態齊全、paperTopRange **0**、人物高差 **0.0**，**ASSERT_OK**。探針伺服工作副本 `~/workspace/linji-work520`（`capture520probe.py`）；本地 CONNECT 中繼 18081 開工前確認聽緊（pid 7378）。
- 硬檢查八項（SELF_REVIEW520 §8）：彈窗背景無字化通過；洩漏掃描重跑 0 命中（`/tmp/scan520.py`，同 scan519 pattern 集）；孤行掃描重跑唯一舊假陽性（45d「手帳」，底欄掣本身，v514 起）；傳聞關鍵詞組「茶餐廳傳聞」「傳聞未經證實。」各 25 個完整 leaf，拆散 0（註：初版探測器將「金龍茶餐廳」地名誤計為拆散，已修正為只計目標詞組真碎片）；捲動邊界殘字／漸隱帶掣字／結局殘影三項係已知發現、無新增；35c P2 底「近 280 像素空白」經 sidecar y 座標實測係 **136px**，同 P1 底完全相同——GPT 數字係目測高估，**GPT 數字聲稱要 sidecar 量度先信**。

## 5. 預判命中／漏判（對照 `PREDICT520.md` §10 校準表，終評口徑）

8 項之中 **6 命中、1 半命中、1 漏判**：

| 預判項 | 終評結果 | 命中／漏判 |
|---|---|---|
| 1 35c 家族四屏各自 A／B 隨機 | A／B／B／B，同 v519 終評逐屏相同；P1 底留白原句重現、P2 頂「散場」原句重現、P2 底留白＋散場雙項齊出 | **命中** |
| 2 浮空簇 11 屏唔押齊 A／齊 B | 終評 10 B 1 A；`25_film_loc` 終評翻返 A，`loc_tvb_kowloon` 本輪三評全 B | **命中** |
| 3 首評跌 14 屏第二評會唔會翻返 | 第二評只翻返 1 屏（`02_slot_clean`）、終評只翻返 2 屏（`25_film_loc`、`32b_intel_detail`），且 `02_slot_clean` 終評又翻返 B；第二評總 A 數反跌 57→55，同 v518（＋18）、v519（＋13）先例相反 | **漏判**：「約一半翻返 A」唔成立 |
| 4 終評 B 73 屏逐屏翻出清單 | 終評升 A 1 屏（`v423_25_03_map_pin_commit`，理由「無」，密度理由消失，符合清單）、留 B 72 屏 | **命中**（框架；72 留 B 屏只核實總數，未逐屏對理由） |
| 5 終評 A 68 屏逐屏翻出清單（含「清單外新理由」一格） | 終評跌 B 14 屏，12 屏理由同清單一致；2 屏清單外新理由——`02_slot_clean`（留白偏多）、`87_wardrobe_tab`（價格移位），同首評階段已標記嘅兩屏相同，終評無新增；§6.3 預留一格用得著 | **半命中** |
| 6 09_board／33b_ending_gate 終評口徑最穩留 B | 兩屏終評 B，理由原句三評重現；本輪 09_board 首／複／終全 B（v519 係首／複 A→終先跌 B），過程比上輪穩 | **命中** |
| 7 intel_spot_397 終評口徑留 B 機會較高 | 終評 B，拆字原句三評重現；轉挑項未出現 | **命中** |
| 8 本輪零改動：任何升跌皆波動（方法預判） | 改動屏集合空集；終評對 v519 升 1 跌 14、對第二評升 2 跌 2，全部未改屏波動；第二評→終評 A 數不變（55→55）但有互換，證實複評唔可以做定案 | **命中** |

**預判校準結論**：比例／總數預判以後唔寫具體數字，只寫方向＋唔押數；§6.3「清單外新理由」一格保留；「最穩留 B」繼續只寫終評口徑＋註明過程唔穩。

## 6. 教訓（本輪新增，必讀）

1. **審查目錄有個無編號嘅 `shots/` 舊殘留集，唔可以用做評級源**。首評員按任務即停條件停低：`shots/`（268 檔，2026-12-03，geometry480 年代）同 `shots518/` 只有 5／141 屏逐字節相同，像素差 0.15%–100%，仲有 2 屏視口對調（87_wardrobe_tab 390×844→780×1688）。`gpt519_reps.json` 明確引用 `shots518/...` 路徑，先至確認正確源。**評級源必須係 `shots518/`（v519 已驗證集，225 檔，2026-12-08 13:36）**；以後每輪開工先斷言評級源路徑（`gpt519_reps.json`／`gpt520_reps.json`），唔好憑目錄名估。證據檔 `gpt520_baseline_check.md`（136 屏名單連像素差）。
2. **「首評跌屏第二評約一半翻返」係錯嘅先例推斷**。v518 首→複評 ＋18、v519 ＋13，今輪首→複評反跌 57→55，只翻返 1／14 屏。兩輪先例唔等於規律——**比例／總數預判以後唔寫具體數字，只寫方向＋唔押數**（見 §5 校準結論）。
3. **GPT 數字聲稱要 sidecar 量度先信**。35c P2 底「近 280 像素空白」實測 136px，同 P1 底完全相同；P1 底終評亦無再提「近 280 像素」。目測數字唔可以直接寫入 NOTES／預判，要經 sidecar y 座標實測。
4. **覆核輪幾何要真實重跑，唔好沿用數值**：`geometry520.py --label after --assert` 已真實重跑（伺服 work520），結果 ASSERT_OK——**幾何檔要真實存在，唔好只喺 NOTES 寫名**（v519 教訓延續）。
5. **終評驅動要放持久化路徑，唔好放 `/tmp`**。終評中途 runtime 重啟殺死第一個驅動（做到第 17 屏），改用持久化驅動 `run_final520.sh`（放 audit 目錄）續跑先完成；期間 `12_notebook_progress` 有一次 transient「Remote end closed connection without response」，該 call 未完成、未計入 fails，141 屏全部乾淨完成，無重複計數。
6. **第二評→終評總數不變唔等於無翻轉**：55→55 但有 2 升 2 跌互換——總數相同唔可以當穩定證據，匯報要拆翻轉數。

## 7. v521 跟進

- **場景圖重繪留原生階段**（VERIFY518 §11）：浮空終評 B 地點屏 16 張（12 張圖）；唔好再派 CSS fix round 追浮空簇；試點 2 張（film_lion、tvb_harbour）留原生階段，推廣時計埋共用屏（agency_ho、ad_adm、cafe_cha 三圖共 7 屏）。
- **35c 摺位 JS 票 1 等用戶拍板先開票**（JS_ASSESS518 §5–§6）：開票驗收 A1–A7、測試策略（重截 35c 四屏＋兩個 viewport＋至少 3 個唔同賽果樣本＋時序重跑）已備；票 2（`fold408Align`）留原生階段。**本輪唔改 JS。**
- **未改屏跌家族只修有新真缺陷者**：本輪新真缺陷 0 屏，修法候選清單為空（SELF_REVIEW520 §3）。下輪同樣標準：逐屏對像素＋逐檔讀理由，分 (a) 新真缺陷／(b) 轉挑／波動／(c) 重截引入，只限 (a) 開票。
- **預判方法**：未改屏唔寫死留 A／留 B，一律寫「A／B 隨機」加逐屏翻出理由清單；「最穩留 B」要註明只係終評口徑；比例／總數預判唔寫具體數字；複評數字唔可以做定案，定案必須用終評第三評，匯報拆翻轉次數。
- **評級源斷言**：每輪開工先斷言評級源路徑（`gpt520_reps.json` 守門核實 141 屏路徑全部含 `shots518/`），唔好用無編號 `shots/` 舊殘留集。
- 季節鏈放寬未做（NOTES 舊項，維持）。
- 覆核輪已連續三輪（v518、v519、v520）零 code 改動、淨波動（＋5、−8、−13）；若 v521 仍無修法候選，覆核輪本身嘅價值（量度波動 vs 等原生階段）留待統籌／用戶決定，本輪唔作決定。

## 8. 出貨資料補完

- Suite（工作副本 `~/workspace/linji-work520`，`qa131/run_suite.sh`，輸出 `~/workspace/linji-ui-audit-2026-11-24by/suite520_final.txt`，證據檔已留低）：**TOTAL PASS 438 FAIL 11**。11 項 FAIL 同 v519 基線逐項相同（`diff` FAIL 清單一致）：test_slot50_logic.js、test_wrap38_logic.js、test_flash51_static.py、test_slot50_static.py、test_soft_tip_111_restore.py、test_start53_static.py、test_weave43_static.py、test_weave44_static.py、test_weave49_static.py、test_wf5_87_static.py、test_wrap38_static.py——全部穩定 pre-existing，無新增 FAIL。本輪 index.html 零改動，首跑即 438／11，無行號釘漂移，無需 resync。
- `qa296/derive296.json` suite 重跑會再生，commit 前已 `git checkout --` 還原，唔入版。
- 本輪唯一 commit：`NOTES_V20A520_UI118.md`（`git add NOTES_V20A520_UI118.md` 明確加新檔，無用 `git add -u`），message：`v520 UI118: review round, zero code changes; GPT A55/B86/C0 (141 scored)`。
- 常駐 clone：`git fetch <副本路徑> v520-ui118` → `git merge --squash FETCH_HEAD` → commit（同上 message）→ `GIT_SSH_COMMAND` 經 gh_tunnel 推 main（唔寫 `.git/config`、不開 PR）。
- Pages 核實：index.html 零改動，md5 應仍為 `a543aa611a9c37a84569efb12352ff3b`；curl Pages `index.html` 核實 byte-identical。
- 工作副本 `~/workspace/linji-work520`（clone 式副本）出貨後 `rm -rf` 刪除；刪前確認 NOTES 已入 main 且 suite 檔已留低。
- GPT 終評：**A55／B86／C0**（141 計分；首評 A57／B84／C0、第二評 A55／B86／C0）。誠實口徑：零 code 改動，−13 全部只係重評波動，唔係退步。
- 完整性：canonical 146、missing 0、distinct 142、dup groups 4 已登記、計分分母 141、用戶回歸集 16 齊全、STATE_ASSERT_FAILS []；幾何三態 paperTopRange 0、人物高差 0、ASSERT_OK（本輪真實重跑）；洩漏掃描 0；35c 摺位理由原句重現（P1 底留白、P2 頂「散場」）。
- 出貨資料（main hash、Pages md5）見出貨回報。
