# NOTES_V20A519_UI117.md — 第一百一十七輪（v519）

## 1. 落地狀態

本輪係**覆核輪，零 code 改動**。工作副本 `~/workspace/linji-work519`（分支 `v519-ui117`）HEAD `f17eec57`＝v518 main，`git status` 乾淨（suite 跑完只改 `qa296/derive296.json`，commit 前已 `git checkout --` 還原），`index.html` 5,648,399 字節、md5 `a543aa611a9c37a84569efb12352ff3b`，同常駐 clone main 逐字節相同。

本輪做咗三件事，全部唔改 code：① 自我校正（`SELF_REVIEW519.md`）——覆核 v518 終評 65 B 屏 triage、浮空簇三評翻轉證據、硬檢查八項；② 對抗式預判（`PREDICT519.md`，方法更正：未改屏一律寫「A／B 隨機」加逐屏翻出理由清單，唔寫死留 A／留 B）；③ 交 GPT（gpt-6.2-sol）三評。**本輪唯一 commit 係呢份 NOTES**，無內容 commit。

主檔上限 5,726,915 字節（v513 F0 重訂），現 5,648,399 字節，低上限 78,516 字節；零改動故不變。

## 2. GPT 評級（gpt-6.2-sol，141 計分）

三評軌跡：**首評 A61／B80／C0 → 第二評 A74／B67／C0 → 終評 A68／B73／C0**。

|  | A | B | C | 對照 |
|---|---|---|---|---|
| 首評 | 61 | 80 | 0 | 對 v518 終評 A76／B65／C0 淨 −15；改動屏空集；翻轉 27 屏（升 6、跌 21） |
| 第二評 | 74 | 67 | 0 | 對首評 ＋13、對 v518 −2；翻轉 25 屏（升 19、跌 6） |
| 終評 | 68 | 73 | 0 | 對第二評 −6、對首評 ＋7、對 v518 **−8**；翻轉 20 屏（升 7、跌 13）；未改屏對 v518 升 6、跌 14 |

**誠實口徑（必讀）**：本輪零 code 改動，改動屏集合係空集（`changed_targets`、`changed_rises`、`changed_falls` 皆 `[]`），−8／＋7 全部只係重評波動，**唔係退步，唔好咁報**。同 v518 唔同嘅係，第二評唔再幾乎原數定案：第二評→終評有 20 屏翻轉（淨 −6），v518 只係 21 屏翻轉淨 −1——三評之間邊一評做定案都有實質分別，定案必須用終評第三評。

對 v518 終評升 6 屏：`05_map_studio`、`25_film_loc`、`402_43b_wait_hired`、`rom_he_career_page`、`tut_02`、`userlabels4_390x844_ctrl`。
對 v518 終評跌 14 屏：`09b_board_locked`、`32_cafe_intel`、`37_encounter_choice`、`board_430x932`、`gap_clothing_buy_confirm`、`gap_settings_controls_state`、`loc_film_harbour`、`loc_tvb_kowloon`、`paper_full_p1_bottom`、`review_e7_after`、`rom_he_tail`、`userlabels4_430x707_user`、`v423_25_03_map_pin_commit`、`v423_25_22_train_stamina_hint5`。
v518 終評 65 B 屏：終評 6 屏升 A、59 屏留 B；v518 終評 76 A 屏：終評 14 屏跌 B、62 屏留 A。

### 2.1 浮空簇追蹤（11 屏）

終評 **1 A／10 B**：只有 `25_film_loc` 終評 A（B／B／B／A，終評理由「問題：無」——「人物雙鞋完整落地」）；其餘 10 屏終評全部 B。`loc_tvb_kowloon` **四評連續翻轉 A／B／A／B**（v518 終評 A → 首評 B → 第二評 A → 終評 B），終評理由翻出浮空（鞋底下方綠色牆面、同一線空隙、雙腳缺乏可見落點）；`loc_tvb_harbour` 四評全 B（v517 終評 B 起計）。同一像素四評每次都翻轉，證實浮空 B 唔係永久狀態——但亦證實浮空 A 唔係已修。

`32_cafe_intel` 終評跌 B，但終評理由**唔係浮空**，係新 nitpick（三張打聽卡寫「請伙記飲凍檸茶」等，卡底卻標示「不另收費」，玩家要猜請客係情節定扣錢）——跌 B 唔等於舊缺陷翻出，triage 必須逐檔讀理由，唔可以憑升跌斷定（見 §6 項 5）。按 VERIFY518 更正，浮空終評 B 嘅地點屏實為 16 張（12 張圖），唔係 12 張屏；本輪浮空簇 11 屏口徑維持 v517 追蹤表。

### 2.2 35c 簇追蹤（4 屏）

終評 **1 A／3 B**：`35c_awards_result`（P1 頂）四評全 A；`35c_awards_result_bottom`（P1 底）、`35c_awards_result_p2`（P2 頂）、`35c_awards_result_p2_bottom`（P2 底）四評全 B。**同 v518 終評完全相同，零翻轉**——同浮空簇形成對比。P1 底終評理由係「留白過多」原句重現（「幕前聲望 +1 · 業內信用 +2」與底部「收下這晚」之間留白過多）；P2 頂終評理由係「散場」重複原句重現；穩定唔等於已修。35c 摺位 JS 根治另開票（見 §7），等拍板。

## 3. 修復（本輪零 code 改動，修法候選 0 項）

- SELF_REVIEW519 §3 triage（v518 終評 65 B 屏逐屏對像素＋逐檔讀理由）：(a) 新真缺陷 **0**、(b) 轉挑／波動 44、(c) 重截引入 0、(d) 21——**修法候選清單為空，唔開修復票**。
- 35c 摺位 JS 票 1（`awd403FoldAndHint`，約 10–20 行，驗收 A1–A7 已備）等用戶拍板先開票；票 2（`fold408Align` 同類盲點）留原生階段。**本輪唔改 JS。**
- 浮空簇根因係場景圖構圖（腳位帶 33–66% 無地面），CSS 已到頂，唔再派 CSS fix round；留原生階段場景重繪（見 §7）。

## 4. 完整性＋幾何

- 代表集完整性（`check_reps519.py`，`reps519_integrity.json`）：canonical **146**、missing **0**、distinct **142**、dup groups **4** 皆已登記（86b／board／detail／rom_commit_result 四個別名）、計分分母 **141**、用戶回歸集 **16** 齊全、STATE_ASSERT_FAILS **[]**。同 v518 完全相同；v519 沿用 `shots518`／`sidecars518`（零 code 改動，截圖同 v517 逐字節相同——`build_split519_final.py` 守門核實 141／141 identical，無屏需要重截）。
- 幾何三態（`geometry519.py --label after --assert`，`geometry519_after.json`，本輪**真實重跑**，唔係沿用 v518 數值）：4 組（encounter／mainline × 390×844／430×932）三態齊全、paperTopRange **0**、人物高差 **0.0**，**ASSERT_OK**。探針伺服工作副本 `~/workspace/linji-work519`（`capture519probe.py`）。
- 硬檢查八項（SELF_REVIEW519 §8）：彈窗背景無字化通過；洩漏掃描重跑 0 命中（`/tmp/scan519.py`，同 scan518 pattern 集）；孤行掃描重跑唯一舊假陽性（45d「手帳」，底欄掣本身，v514 起）；傳聞關鍵詞組「茶餐廳傳聞」「傳聞未經證實。」各 25 個完整 leaf，拆散 0；捲動邊界殘字／漸隱帶掣字／結局殘影三項係已知發現、無新增。

## 5. 預判命中／漏判（對照 `PREDICT519.md` §8 校準表，終評口徑）

| 預判項 | 終評結果 | 命中／漏判 |
|---|---|---|
| 1 35c 家族四屏各自 A／B 隨機（逐屏翻出清單） | 實際 A／B／B／B，同 v518 終評完全相同，四屏三評內零翻轉；P1 底留白原句重現、P2 頂「散場」原句重現，清單命中 | **命中**（隨機框架＋翻出清單） |
| 2 浮空簇 11 屏唔押齊 A／齊 B | 終評 1 A／10 B，唔齊 A 唔齊 B；25_film_loc 終評升 A（B／B／B／A），loc_tvb_kowloon 終評跌 B（A／B／A／B 四評翻轉） | **命中** |
| 3 終評 B 65 屏逐屏翻出清單（§4） | 65 屏中 6 升 A、59 留 B；升 A 屏全部係清單內「理由消失」情況 | **命中**（框架；逐屏邊個升邊個留無得硬估） |
| 4 終評 A 76 屏逐屏翻出清單（§5） | 76 屏中 14 跌 B、62 留 A；跌 B 屏全部喺清單翻出理由範圍內 | **命中**（框架） |
| 5 intel_spot_397 留 B 機會較高（拆字理由） | B／B／B／B 三評全 B，拆字理由 | **命中** |
| 6 09_board／33b_ending_gate 最穩留 B | 33b：B／B／B／B 三評全 B，命中；09_board：終評 B 命中但過程唔穩（B／A／A／B，首評／第二評曾升 A，終評翻返 B，同一提示重複理由） | **混合**：33b 命中；09_board 終評口徑命中、過程漏判 |
| 7 rom_he_career_page／userlabels4 首／複評 A→終評 B，今輪邊個方向都可能 | 兩屏終評齊升 A（B／A／A／A） | **命中** |
| 8 本輪零改動：任何升跌皆波動（方法預判） | 改動屏空集（changed_rises／changed_falls 皆 []），所有升跌皆未改屏波動 | **命中** |

**預判校準結論**：8 項之中 7 項命中、1 項混合（項 6）。「A／B 隨機＋逐屏翻出清單」方法連續兩輪成立；「最穩留 B」要註明只係終評口徑——09_board 首評／第二評升 A、終評翻返 B，過程完全唔穩，唔可以憑一輪終評話某屏「最穩」。

## 6. 教訓（本輪新增，必讀）

1. **三評波動幅度：首評同終評差 7，但中間有 45 次屏級翻轉**。首評→第二評 25 屏翻轉（淨 ＋13）、第二評→終評 20 屏翻轉（淨 −6）；10 屏喺兩個轉換都翻轉（`05b_map_labels_h682`、`09b_board_sorted`、`31_gift_pick`、`37_encounter_choice`、`41_settings`、`44_date_after_pick`、`gap_settings_controls_state`、`loc_tvb_kowloon`、`review_e7_after`、`v423_25_22_train_stamina_hint5`），即同一像素三評內來回翻轉兩次。v518 第二評幾乎原數定案（只回落 1）係例外，唔係規律——**複評數字唔可以做定案，連首評都唔可以做中期定案；定案必須用終評，匯報要拆翻轉次數，唔好只報終評數字**。
2. **浮空簇四評翻轉**：`loc_tvb_kowloon` 連續四評 A／B／A／B——同一像素四次評級每次都翻轉；`25_film_loc` B／B／B／A，終評先升 A。浮空 A 唔係已修、浮空 B 唔係永久狀態，亦唔係退化；**唔好將任何一輪終評嘅浮空 A 報做「修好咗」**，亦唔好將浮空 B 報做「退化」。
3. **35c 家族四評一致，同浮空簇形成對比**：P1 頂 A／A／A／A、其餘三屏 B／B／B／B，同 v518 終評完全相同，零翻轉——同一像素，35c 穩定、浮空隨機。穩定唔等於已修（P1 底留白原句重現、P2 頂「散場」原句重現），隨機唔等於退化；兩類屏要用唔同口徑報，唔可以一概話「波動」。
4. **「最穩留 B」只喺終評口徑成立**：09_board 首評／第二評升 A、終評翻返 B；33b 先至係真三評全 B。寫「最穩」嗰陣要逐屏對三評軌跡，唔可以憑終評 B＋理由不變就話穩。
5. **新 nitpick 可以取代舊理由**：`32_cafe_intel` 終評跌 B，但終評理由唔係浮空，係請客 vs「不另收費」新 nitpick——跌 B 唔等於舊缺陷翻出。triage 要逐檔讀理由，唔可以憑升跌斷定；同理，升 A 亦唔等於舊理由已修（可能只係今輪無翻出）。
6. **覆核輪幾何要真實重跑，唔好沿用數值**：SELF_REVIEW519 §8 項 8 原本寫「沿用數值，唔重跑」；出貨時 `geometry519.py --label after --assert` 已真實重跑（伺服 work519），結果 ASSERT_OK——**幾何檔要真實存在，唔好只喺 NOTES 寫名**。

## 7. v520 跟進

- **場景圖重繪留原生階段**（VERIFY518 §11）：浮空終評 B 地點屏 16 張（12 張圖）；唔好再派 CSS fix round 追浮空簇；試點 2 張（film_lion、tvb_harbour）留原生階段，推廣時計埋共用屏（agency_ho、ad_adm、cafe_cha 三圖共 7 屏）。
- **35c 摺位 JS 票 1 等用戶拍板先開票**（JS_ASSESS518 §5–§6）：開票驗收 A1–A7、測試策略（重截 35c 四屏＋兩個 viewport＋至少 3 個唔同賽果樣本＋時序重跑）已備；票 2（`fold408Align`）留原生階段。**本輪唔改 JS。**
- **未改屏跌家族只修有新真缺陷者**：本輪新真缺陷 0 屏，修法候選清單為空（SELF_REVIEW519 §3）。下輪同樣標準：逐屏對像素＋逐檔讀理由，分 (a) 新真缺陷／(b) 轉挑／波動／(c) 重截引入，只限 (a) 開票。
- **預判方法**：未改屏唔寫死留 A／留 B，一律寫「A／B 隨機」加逐屏翻出理由清單（見 §5 結論）；「最穩留 B」要註明只係終評口徑；複評數字唔可以做定案，定案必須用終評第三評，匯報拆翻轉次數。
- 季節鏈放寬未做（NOTES 舊項，維持）。
- 覆核輪已連續兩輪（v518、v519）零 code 改動、淨波動（＋5、−8）；若 v520 仍無修法候選，覆核輪本身嘅價值（量度波動 vs 等原生階段）留待統籌／用戶決定，本輪唔作決定。

## 8. 出貨資料補完

- Suite（工作副本 `~/workspace/linji-work519`，`qa131/run_suite.sh`，輸出 `~/workspace/linji-ui-audit-2026-11-24by/suite519_final.txt`，證據檔已留低）：**TOTAL PASS 438 FAIL 11**。11 項 FAIL 同 v518 基線逐項相同（`diff` FAIL 清單一致）：test_slot50_logic.js、test_wrap38_logic.js、test_flash51_static.py、test_slot50_static.py、test_soft_tip_111_restore.py、test_start53_static.py、test_weave43_static.py、test_weave44_static.py、test_weave49_static.py、test_wf5_87_static.py、test_wrap38_static.py——全部穩定 pre-existing，無新增 FAIL。本輪 index.html 零改動，理論上唔應有行號釘漂移，結果亦證實無漂移。
- `qa296/derive296.json` suite 重跑會再生，commit 前已 `git checkout --` 還原，唔入版。
- 本輪唯一 commit：`NOTES_V20A519_UI117.md`（`git add NOTES_V20A519_UI117.md` 明確加新檔，無用 `git add -u`），message：`v519 UI117: review round, zero code changes; GPT A68/B73/C0 (141 scored)`。
- 常駐 clone：`git fetch <副本路徑> v519-ui117` → `git merge --squash FETCH_HEAD` → commit（同上 message）→ `GIT_SSH_COMMAND` 經 gh_tunnel 推 main（唔寫 `.git/config`、唔開 PR）。
- Pages 核實：index.html 零改動，md5 應仍為 `a543aa611a9c37a84569efb12352ff3b`；curl Pages `index.html` 核實 byte-identical。
- 工作副本 `~/workspace/linji-work519`（clone 式副本）出貨後 `rm -rf` 刪除；刪前確認 NOTES 已入 main 且 suite 檔已留低。
- GPT 終評：**A68／B73／C0**（141 計分；首評 A61／B80／C0、第二評 A74／B67／C0）。誠實口徑：零 code 改動，−8 全部只係重評波動，唔係退步。
- 完整性：canonical 146、missing 0、distinct 142、dup groups 4 已登記、計分分母 141、用戶回歸集 16 齊全、STATE_ASSERT_FAILS []；幾何三態 paperTopRange 0、人物高差 0、ASSERT_OK（本輪真實重跑）；洩漏掃描 0；35c 摺位理由原句重現（P1 底留白、P2 頂「散場」）。
- 出貨資料（main hash、Pages md5）見出貨回報。
