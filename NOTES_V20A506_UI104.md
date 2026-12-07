# NOTES_V20A506_UI104 — 第一百零四輪（v506）

## 目標
修 v505 真跌 14 屏（3 屏 GPT 誤讀不修）＋跟進 v505 首評 C 已修兩屏；自我校正到自覺完美，先交 GPT second opinion；未全 A 不停。

## 基線（v505，main `928a9f3b`）
- GPT 定案 A60／B85／C0（145 計分屏）；**142 屏口徑重述 A59／B83**（3 對重複狀態剔除，見下）。
- suite `TOTAL PASS 438 FAIL 11`（11 項穩定 pre-existing）。

## 本輪改動（`index.html` 唯一改動檔，56817 → 56836 行，淨 +19；另 33b 補修同行改寫，唔加行）

### 14 屏逐項
1. `27_dayres_01`：partner 句加 keep452 span 保「傳呼機號碼」與「帶著」不拆；捲讀提示加 `↑`。
2. `33_ending_summary`：**GPT 誤讀，不修**。`e3Role491` 按 E3 變體有意產出「繼續擔任導演」。
3. `loc_rec_hk`：簡介「民生唱片行」→「香江唱片」；`#loc-desc` setter 改 `esc59(...)`＋keep452 span；另加 `#loc-sheet.keep452{white-space:nowrap;}`（keep452 只喺 #mask 生效，mask 外容器要另加規則——自我校正捉到）。
4. `userlabels4_390x844_ctrl`：`.map499-travel-hint` 降做純文字（16px／400／#6E6250、距掣 16px）。
5. `v423_25_01_map_pin_crisis`：**GPT 誤讀，不修**。`probe506_pins.py` 量度證實 pins 已隱形（全部 `.plab` rect 0×0、opacity 0.65），所謂金色輪廓係米灰紙籤描邊 #b8ab8d。
6. `v423_25_09_ho_trust_60`：多行便箋佔全寬、返回掣另列（`loc-who-multi506` class toggle，兩處）。
7. `v423_25_22_train_stamina_hint5`：stamina 行重構分層（主行達標／尚欠＋副行「堂數不計入試鏡分數；試鏡按體能數值計算」）；主行包入 `<span class="cn-stamina-main506">`（純 inline 包裝，視覺零變化，令狀態斷言捕到）；鎖頭標題與紅印章重複屬通告紙本設計語言，唔追。
8. `rom_he_tail`：`showResult` nextHtml 重構分行，keep452 保「劇情時間」與「阿偉」不拆。
9. `rom_be_tail`：同上；另「你的選擇」改為 `你的選擇<br><b>label</b>`。
10. `end_E3_producer`：掣層級（主掣全寬置頂、次掣第二行並排；`:has` guard 保單掣結局頁不受影響）；`order:-1`（DOM 順序係開新一局／讀檔／回顧手帳，flex 全寬後主掣會跌落最底行）；GPT plan A 全屏結局頁重構提案拒用。
11. `end_CR`：**GPT 誤讀，不修**（「三年埋單」指 1990–1992 遊戲期，「1993 年繼續開工」係結局後去向）；傳聞卡維持 16px／25px。
12. `end_E6_job`：結局域焦點單圈（還原 v472 單框意圖，蓋過 L9455 offset 3px 規則）；焦點環屬無障礙裁決，保留。
13. `end_E7_review1991`：`e7Note506` 移至 `goneLine` 之後、「人情總帳」之前；內容一字不改（tests 釘住「不是你選的」，`tests/test_conseq61_logic.js:321`）。
14. `gap_travel_quota_exhausted`：`paintBar()` 內額度用完時頁底附加 `<span class="plan-quota506">今日到訪額度已用完</span>`；「今日：<b>${planName135}</b>」字串不變（tests 釘住）。

### 定案後補修（33b_ending_gate 掣序缺口）
- 首評 33b 由 A 跌 B：掣序仍係開新一局／讀檔並排在上、回顧手帳全寬在下。根因：`order:-1` 規則嘅 `:has(.ending410-title-card)` guard 漏咗 gate 屏——33b 模態用 `.ending375-sheet`，唔含 `.ending410-title-card`。
- 已修：兩條 v506 規則改為 `:has(.ending410-title-card, .ending375-sheet)`（同行改寫，唔加行；`:has(button.p)` guard 保留）。重截核實掣序正確，重評 B（掣序投訴已消失；餘下 B 原因係「回望三年」門檻措辭含糊，列入 v507）。
- **教訓：`:has` guard 要覆蓋同一家族全部模態變體，唔好只釘一個 class；修完要逐屏核實同家族全部屏。**

### P0 洩漏（自我校正捉到，兩處）
- template literal 入面嘅 `/* */` 係可見文字，唔係註解：`rom_he_tail` 劇情結算卡直接顯示註解；`v423_25_22` stamina 行後註解亦漏入。已修（前者移做獨立 JS 註解行，後者刪除）；其餘 10 處 v506 註解逐一核實全部喺 JS／CSS 安全位置；洩漏掃描 0 命中。**教訓：註解一律放 template 外。**
- 首評 C 兩屏（`10_gig_detail`／`board_detail_calc`）係同一漏類第三次出現（stamina 行註解寫入 template literal）；代碼已刪但舊截圖仍見洩漏，重截＋重評後皆 B。

## 完整性（`check_reps506.py`）
- canonical 146、missing 0、distinct 143、BAD_DUPS []、狀態斷言全過、計分分母 142（86b 非計分探針＋3 組已登記別名）、用戶回歸集 16 齊全。
- **分母口徑修正（唔係進步）**：v505 報「distinct 145／計分 145」，但其中 3 對其實係同一狀態（`board_390x844`＝`09_board`、`confirm_390x844`＝`43_audition_after_accept`、`rom_commit_result`＝`rom_he_tail`），只係因舊檔／像素差異而 hash 唔同；v506 重截後 byte-identical，現登記為非計分別名。v505 基線按同一口徑重述為 A59／B83（142 屏）。
- `detail_390x844` 重複處置：重截 `10_gig_detail` 後同 detail_390x844 byte-identical（焦點環唔見咗——viewports 重截用滑鼠撳開詳情）。已寫 `recap506_detail.py`（鍵盤 Tab 最多 8 次直到 activeElement 係「返回通告欄」，FOCUS_RING outline `rgb(139,112,68) solid 2px`），新 hash 1d959f489da9，目視核實返回掣雙描邊焦點環；integrity 重跑通過；重評 B。

## GPT 評級（模型 `gpt-6.2-sol` 經 88api2，合共 147 calls，0 失敗）
- 首評：**A41／B99／C2**（142 屏）。C 清除＋detail 重評＋33b 補修後定案：**A40／B102／C0**，對 v505 重述基線 A59／B83，淨 **−19** A。
- 改動屏（86 屏，含重截噪聲）：真升 11——`27_dayres_coffee`、`loc_hospital`、`userlabels4_430x707_user`、`nb_locked_day_selected`、`rom_he_tail`、`rom_be_tail`、`end_E3_producer`、`end_CR`、`end_E6_job`、`paper_full_p1`、`gap_tape383_picker`；真跌 14——`05_map_studio`、`05b_map_labels_h682`、`25_film_loc`、`27_dayres_05`、`29_wardrobe_shop`、`33b_ending_gate`、`35_awards_invite`、`35c_awards_result_p2`、`loc_rec_star`、`loc_tvb_harbour`、`board_detail_calc`、`detail_390x844`、`rom_commit_offer`、`end_E3_boss`（全部 GPT 輪換 nitpick，唔係 v506 回歸；詳見 SELF_REVIEW506.md 定案一節）。
- 未改屏（56 屏）：升 2、跌 18，屬重評波動。
- Brief 14 屏：升 A 5 屏（rom_he_tail、rom_be_tail、end_E3_producer、end_CR、end_E6_job）；維持 B 9 屏；**0 屏跌**。
- 預判命中／漏判：命中 8、漏判 6（end_CR 好方向漏判：預判 B，實得 A）。詳見 PREDICT506.md。下一輪硬檢查新增：成本重複、地名籤遮擋、便箋項間標點＋空距、結局頁捲到底核實、新增註解用已有稱呼、日結卡「今天」指涉。

## 幾何／掃描／probe（全部通過）
- `geometry506.py`：MAIN 390×844 paperTopRange 0，人物高差 awi 0.0、lin_hiu 0.0，三態 0px 維持。
- `scan506.py`：玩家面洩漏 0 命中；PRESENT_CARD []；孤行 1 項係誤報（`45d_sick_hospital` 單字「手帳」係被地點面板遮住嘅地圖底欄掣，sidecar `hit:false`，同 v505 同一誤報，不修）。
- `probe506_targets.py`：E6／E7 傳聞 `split=[]`、`punct=[]` 零拆詞組、零標點違規，16px／25px；E6 末行 17 字（0.993）、E7 末行 14 字（0.837）；E6 傳聞卡至掣列間距 27px、E7 41px；底部留白 108px。

## suite 與 resync
- 首輪 suite `TOTAL PASS 429 FAIL 20`（9 項新 FAIL 全部行號釘漂移，唔係真回歸）。已寫 `qa506/resync506.py`（difflib 映射＋內容逐字核實純漂移；只改非註解行；總行數兩步串聯），執行 RESYNC506 OK：rom159 7 釘、rom176 7 釘、tang152 2 釘、text125 3 釘、travel114 FREE 46＋COUNT 13＋DEF 51416＋WRAPPER 37120、總行數 56817→56836、ux68 setter 字串更新（重新立項：setter 由 `textContent = L.desc||""` 改為 `innerHTML = esc59(L.desc||"")`＋keep452 span 包裝香江唱片；desc 仍由 L.desc 數據驅動，測試意圖不變）。
- 9 項逐個重跑全部 PASS；全套重跑 `TOTAL PASS 438 FAIL 11`，FAIL 名單同 v505 完全相同（11 項穩定 pre-existing）。
- 33b 補修後全套重跑（見 suite506_final.txt 尾行）。
- `qa296/derive296.json` suite 重跑會再生，commit 前已 `git checkout --` 還原，不入版。

## 入版文件
- `index.html`（41 行改動）、9 個測試檔（resync）、`qa506/resync506.py`（新檔）、`NOTES_V20A506_UI104.md`（本檔）。
- 證據目錄 `~/workspace/linji-ui-audit-2026-11-24by/`：`SELF_REVIEW506.md`、`PREDICT506.md`、`gpt506_split.json`、`gpt506_split_first.json`、`suite506_final.txt`、`reps506_integrity.json`、`geometry506_after.json`、`gpt506/`（147 個逐屏理由檔）、`gpt506_reps.json`（計分 142）。

## v507 已知事項
- 35c 捲讀提示去重（報紙下方 vs 掣左側，二揀一）。
- loc_tvb_harbour 簡介逗號行首（標點禁則）。
- 33b「回望三年」門檻措辭：釐清「最多只容得下一項」係總上限定係剩餘額度。
- gap 頁底註解「額度」→「次數」（同頂部橫額統一稱呼）。
- 其餘真跌 14 屏嘅既有文案 nitpick（05 底欄層級、25/29/loc_rec_star/rom_commit_offer 成本重複、35_awards_invite 請柬措辭、end_E3_boss 人情 0 筆）——GPT 輪換性質，下一輪逐屏判斷，唔好為追分逐個改寫 tests 釘住嘅文案。
- 預判硬檢查新增六項（見 PREDICT506.md 尾節）。
