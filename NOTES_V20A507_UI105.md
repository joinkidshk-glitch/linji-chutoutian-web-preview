# v507 UI105（第一百零五輪）

- 基線：v506 main `732137c2`（suite 438／11；GPT 定案 A40／B102／C0，142 個計分不同畫面）
- 工作副本：`~/workspace/linji-work507`，分支 `v507-ui105`
- 證據目錄：`~/workspace/linji-ui-audit-2026-11-24by/`（`SELF_REVIEW507.md`、`PREDICT507.md`、`gpt507_split.json`、`gpt507_split_first.json`、`suite507_final.txt`、`reps507_integrity.json`、`geometry507_after.json`）

## 一、改動（index.html 56836 → 56838 行，淨 +2）

| # | 屏 | 改動 | 行 |
|---|---|---|---|
| 1 | 05_map_studio／05b_map_labels_h682 | `paintBar()` 確認句＋其後行程兩 span：`color:#3a2c1c` → `color:#6E6250!important;font-weight:400`（只改呢兩 span，地圖佈局／標籤唔郁） | L29174 |
| 2 | 25_film_loc／loc_rec_star／rom_commit_offer | 訓練 hint「報名即佔用 1 日；報名後可在此練習」→「報名即佔用，報名後可在此練習」（數字由成本欄「耗時 1 日」交代；保留 v502「報名時即佔用」原意） | L52051 |
| 3 | 25／29 who note | 「巧遇出現時間因日期及時段而異；有巧遇的地點會在地圖上標亮。」→「巧遇時間不定；有巧遇的地點會在地圖上標亮。」＋渲染改 `innerHTML`（先 `esc446`，`\n`→`<br>`，「地圖上標亮」包 keep452 span）——**自查修正**：原稱「23 字一行」有誤，容器闊 ~210 CSS px，22 字實為兩行（「巧遇時間不定；有巧遇的地點會在」／「地圖上標亮。」），但「地圖上標亮」詞組完整唔拆（v506 係「地」收尾拆開），佔位由三行減至兩行；目標係詞組不拆＋縮減佔位，兩者皆達 | L51551／L51577 |
| 4 | loc_rec_star | desc「銅鑼灣潮流廠牌，MV 與宣傳活動。」→「銅鑼灣潮流廠牌，主理 MV 與宣傳活動。」 | L10448 |
| 5 | loc_tvb_harbour | loc-desc setter 加 `.replace(/錄音室，/g, '<span class="keep452">錄音室，</span>')`（資料唔郁） | L51519 |
| 6 | 33b_ending_gate | `end95BuildGaps` 負標籤句加「合共」：「天王與巨星兩個稱號合共最多只容許一項負面紀錄」（唔改門檻；toast 變體唔郁） | L17596 |
| 7 | end_E3_boss | `favorLine` 兩項皆 0 且無絕響時合併一行「沒有未了人情（已還清 0 筆，別人欠你 0 筆）」，保留數字，唔加假資訊；其餘情況原句不變——自查修訂：初版「目前沒有未了人情…」成行留「筆）」孤行，刪「目前」兩字後成行（無測試釘住此句） | L18385–18387 |
| 8 | rom_commit_offer | `act-commit460` 成本行加「· 不扣到訪次數」；`pres105-tag`「背景在場」→「在場」 | L51643／L48815 |
| 9 | gap 頁底 | `plan-quota506`「今日到訪額度已用完」→「到訪次數已用完」（行首已有「今日：」） | L29107 |
| 10 | 27_dayres_01 | `train35_partner` 句刪「今天」 | L52437 |
| 11 | v423_25_09_ho_trust_60 | `enc79HoTrustLine()`：尚差分支兩行尾加「。」；達 60 分支首行尾加「。」、兩項之間改 `\n\n` 空行、兩變體尾加「。」 | L49956–49957 |
| 12 | userlabels4_390x844_ctrl | 會場籤錨點維持 `[86,24,30]`；改籤身收窄 10px（padding 3px→0、行高 16／15／14→14／14／13，籤高 55→45px，底緣 308→298，飛機完整露出）——見 §二 | L9009／L9882–9884 |
| 13 | 35c_awards_result_p2 | `awd403FoldAndHint` 的 upd：當 `.paper-hint493` 存在時隱藏 `awd-next403`（元素保留） | L29831 |
| 14 | board_detail_calc／detail_390x844 | `hint468` 文字→「向上滑動查看檔期、劇組安排與報名說明」 | L24478 |
| 15 | 35_awards_invite | 門檻段 `.psr-gate62` 降做附註（新增 `#mask.psr-sheet.awd-sheet.psr-gate62{ font-size:.78rem; color:#7d6c4e;}`）；字句唔郁 | L8826（新行） |
| 16 | 33b_ending_gate（renderer 正規化） | 結局總結 renderer（L18436）加一重 replace：舊存檔 `gaps95` 經第一重 replace 後再對齊新句「天王與巨星兩個稱號合共最多只容許一項負面紀錄」，同 `end95BuildGaps` 新寫法一致；原因：33b 畫面顯示嘅係儲存嘅 `gaps95`，唔係即時 `end95BuildGaps` 輸出，淨改 #6 唔會喺玩家面出現（自查發現）；唔改門檻；無測試釘住此行（ladder95／gig229／v401／p361／v398 覆驗全過） | L18436 |
| 17 | board_detail_calc／detail_390x844／detail_430x932／v423_25_22（hint468 修訂，首評後 fix round） | `hint468`「向上滑動查看檔期、劇組安排與報名說明」→「向上滑動查看劇組安排與報名說明」：刪「檔期、」——檔期已在提示上方列出（完成期限／拍攝日數），列入提示會令玩家以為漏看另一段檔期（首評 `detail_430x932` 即中）；無測試釘住 | L24478 |
| 18 | 27_dayres_coffee（首評後 fix round） | 大排檔旁白「阿叔說今天的蜆很新鮮」→「阿叔說蜆很新鮮」（刪「今天的」，日結卡係昨日回顧，「今天」易誤讀）；開首「收工後，阿偉在大排檔…」→「阿偉在大排檔…」（副題已寫「夜晚收工後」，重複）；對白「今日啲蜆新鮮」係角色對白（廣東話），唔郁；無測試釘住 | L31801 |
| — | 測試 | `tests/test_text108_static.py:44／47` 重新立項：釘住保留關鍵句「有巧遇的地點會在地圖上標亮」（`in html` 及 `count == 1`），附 v507 註解 | — |

編輯過程教訓：首版編輯腳本在寫檔前死於 HoTrust 行號斷言（favorLine 插行令 HoTrust 兩行由 L49954／49955 移到 L49955／49956，1-based），因寫檔在全部斷言之後，`index.html` 與測試檔完全未改；修正行號（0-based 49954／49955）重跑，全部寫入。另捉到一個真語法錯：loc-desc setter 新加 replace 尾多咗個雙引號（沿用舊行尾 `");`，應為 `');`），`node --check` 捉到，已修；三個 `<script>` block 全部 `node --check` 通過。**凡改寫行尾標點／引號，必須逐 block `node --check`，唔可以只靠 grep。**

## 二、會場籤調查：16px 錨點改動證實錯誤，改籤身收窄（本輪最重要發現）

**起點**：v506 GPT 指會場籤底緣壓住飛機尾頂約 7.5px。原計劃錨點 `[86,24,30]` → `[86,24,16]`（上移 14px，預期底緣離飛機頂約 6.5px，頂緣離紅棉籤約 1px）。**呢個前提係錯的。**

**實測推翻**（`probe507_venue*.py`，完整複製 `capture507.py` sec_map 的 userlabels4 擷取路徑，390×844／430×707／430×932；三個 run 穩定一致）：
- v506（aoff=30）：會場籤 top 253、bottom 308，topStyle 189.266px；紅棉籤 top 218.2、bottom 238.8。
- v507 16px 版（aoff=16）：會場籤 top **293**、bottom **348**，topStyle 229.328px——靜態上移 14px，實際渲染**下移 40px**，方向完全相反；截圖顯示飛機幾乎成隻被遮，只剩機尾尖露出少許（v506 只係蓋住機尾尖 7.5px）。
- 根因：落點唔係由靜態錨點直接決定，而係由 `clampMapLabels397()`（GAP=8）＋`deCollideLabels363()`（pair pass 強制 14px 淨距，鏈式推撞「九龍→海港→紅棉→會場」，最多 6 輪）主導；靜態上移令會場籤同紅棉籤重疊加劇，推撞鏈將佢向下推得更遠（斜率約 −2.86 top-px／+1 aoff）。v506 落點 top 253 恰好係紅棉 bottom 238.8＋14＝252.8。
- 實驗 A（紅棉錨點 14→4，上移 10px）：紅棉落點完全唔郁（仍 218.2–238.8），會場落點亦唔郁（仍 253–308）——鏈式佈局對錨點微調不敏感，錨點唔係修法。
- 5 項會場測試（ui108／ui128a1／v155／v397／v398）釘住 `calc(24% + 30px)`，16px 版令佢哋全 FAIL；還原 30px 後已恢復 PASS（覆驗確認）。

**定案修法（籤身收窄，行數中性）**：錨點維持 30，紅棉錨點維持 14；只改會場籤自身 CSS（L9009 padding `3px 8px`→`0px 8px`；L9882–9884 行高 16／15／14→14／14／13）：籤高 55→45px，落點頂 253 釘死不變，底緣 308→**298**。驗證：ctrl probe 會場籤 rect top 253、bottom 298、h 45；crop 截圖（`probe507_venue_v2_crop.png`）顯示飛機成隻完整露出，尾翼尖離籤底約 4px；紅棉籤位置不變，兩籤間距 14.2px 不變；其他地名籤唔受影響（規則全部 `.md97-venue99` 限定）。

**教訓**：地圖標籤落點由推撞鏈決定，唔好憑靜態錨點直覺改位；改錨點前必須 probe 實測落點，方向反咗即停。單改會場錨點永遠修唔到（只要同紅棉水平重疊，deCollide 會將會場頂釘喺紅棉底＋14，55px 籤底 ≥307.8，飛機頂 ~300 重疊避無可避）；v506 的 7.5px 已經係舊幾何下嘅最佳值。

## 三、診斷修正：end_E7_review1991（v506 漏判，唔加底 padding）

v506 截圖傳聞卡被掣蓋住，初判為結局頁 `#modal-inner` padding-bottom 只有 4px（L5766）。Probe 實測（`probe507_endpad.py`，工作副本基線）證明：捲到底時 `#modal-inner` 底緣 y664 ＝ `#modal-btns` 頂 y664（無重疊）；傳聞卡尾行「傳聞未經證實。」y598–618，掣列上方留 46px；modal 底 y828，掣列高 150px；`mi.scrollHeight 731`、`clientHeight 582`、`scrollTop` 最大值 149；v506 sidecar 顯示當時 `scrollTop 0`（未捲到底），傳聞尾行 y747 `hit:false` 係因為未捲入可見區，唔係掣遮住。**因此不改 CSS padding**（加 150px 反會令捲到底時留大段空紙）。v507 做法已寫入腳本：`probe507_targets.py` 的 `ending_state()` 等 modal 標題出現後先捲，捲後核實 `scrollTop` 企穩（被重設就再捲，最多 3 次），先量度；`capture507.py` 的 33b 加 `GATE33B_SCROLL` 企穩核實。**自查追加（2026-12-07）**：上述兩處只覆蓋 probe／33b；`end_E7_review1991` 係由 `capture_expand507.py` 的 `ending_cells` 擷取，嗰度只做 `scrollTop=0`，未捲到底——v507 主 capture 的 E7 截圖仍只見傳聞卡標題、卡身喺摺底（同 v506 一模一樣）。已喺 `ending_cells` 加 E7 專屬捲到底（`scrollTop=scrollHeight`，核實企穩近 max，最多 3 次，印 `END_SCROLL_E7`；其餘結局格維持 scrollTop=0 原態），重截核實：`END_SCROLL_E7 {st:115, max:115}` 一次企穩；新截圖傳聞卡全文完整可見（引言＋「傳聞未經證實。」），三掣完整無遮擋；favorLine 亦因 #7「目前」修訂同步成行。

## 四、腳本改動（由 506 版 sed 改名＋五處功能修改）

1. `recap507_states.py` `stamina()`：檔期行量度迴圈——對 `.notice_sheet_body` 量度「檔期」行相對捲動底緣；橫跨底緣（半截）就捲上（`scrollTop` 減 `contBottom - dqTop + 2`）令佢整行跌出底緣（完全隱藏），最多 3 次，每次印 `STAMINA_DQ` 量度。
2. `capture_fix507.py` `stamina_detail()`：同一量度迴圈；舊寫法捲 `#modal-inner`（唔係捲動容器）已修正為 `scrollIntoView`＋對 `.notice_sheet_body` 量度。
3. `capture_v422_507.py` v423_25_22：手帳計劃頁底緣守衛 `PLAN_EDGE_JS`——有行橫跨捲動底緣就捲到整行入鏡，最多 3 次，印 `PLAN_EDGE_21／22`。
4. `probe507_targets.py` `ending_state()`：等 modal 標題（`h3`＋文字 >100 字）出現後先捲，捲後核實 `scrollTop` 企穩（被重設就再捲，最多 3 次），印 `END_SCROLL`，先量度傳聞卡。
5. `capture507.py` 33b：`scrollIntoView` 後加 `GATE33B_SCROLL` 企穩核實，先截 `33b_ending_gate`。
6. `capture_expand507.py` `ending_cells`：E7 專屬捲到底——`scrollTop=scrollHeight`，核實企穩近 max（最多 3 次，印 `END_SCROLL_E7`），先截 `end_E7_review1991`；其餘結局格維持 `scrollTop=0` 原態（自查追加：主 capture 的 E7 仍只見傳聞卡標題，卡身喺摺底）。

## 五、Resync（qa507/resync507.py，difflib 單次掃描映射，逐行核實純漂移）

- 插入點：新 L8825（CSS）＋舊 L18385–18386 兩行→新三行（favorLine），淨 +2；其餘全部同行改寫。
- 覆蓋：rom159（6×`line_has`＋`idx_lines[33134]`）、rom176（6×`line()`）、tang152（`lines()[19647]`／`[19772]`）、text125（`ls[15352]`→`[15353]`、`ls[15494]`→`[15495]`、`ls[21584]`→`[21586]`；單項 FAIL 已定位為三釘漂移）、travel114（FREE 46＋COUNT 13，DEF 51416→51418，WRAPPER 37120→37122）、gift185／tang171／tang173（`== 56836`→`== 56838`，鏈追加 `＋v507 +2`）、tang171／tang173（openLoc DEF `lines[51415]`→`[51417]`）、tang173（`lines[5499]` 喺第一插入點之前，無漂移，核實即可）。
- `test_ux68_static.py` 覆驗 ALL PASS（loc-desc setter 再加一個 `.replace` 唔影響）。
- 5 項會場測試（ui108／ui128a1／v155／v397／v398）喺錨點還原 30px 後恢復 PASS。

## 六、Suite

`TOTAL PASS 438 FAIL 11`（449 檔；`suite507_final.txt`）。11 項 FAIL 同 v506 基線逐項相同，全部係穩定 pre-existing：slot50 logic/static、wrap38 logic/static、flash51、soft_tip_111、start53、weave43、weave44、weave49、wf5_87。額外 13 項（8 項行號漂移＋5 項會場籤）經 resync＋錨點還原後全部恢復 PASS。

## 七、Capture／完整性／幾何／掃描

- 主 capture `capture507.py` 全 sections：`CAPTURE_J DONE`，169 SHOTs，170 檔，0 SECTION_FAIL／PAGEERR。補截鏈 9 腳本順序跑全部 exit 0（train35、viewports、expand、fix、gap、priority、user、v422、recap_states）；fix 腳本初版唔帶參數只跑咗 `nb` 組，之後逐組補跑（stamina／encounter／intel／romance／wardrobe／dayend／e1）。
- 完整性初檢失敗後修復：`check_reps507.py` 首次 `REPS_BLOCKED`（MISSING 1 `26_date_loc`、DISTINCT 137、BAD_DUPS 4 對、斷言 9 項，時序抖動＋fix 分組未跑）；逐組重截＋86b 補截後回復 **146／0／143／142**。其後因 fix-round 重截（ending 全格、review、detail、dayres、v422、recap、fix e1／dayend）完整性曾兩度跌至 139／142（v422 單獨重跑覆蓋咗 recap_states 嘅 gig-detail 態，21／22／35 錯態；86b 被 capture507 dayres 段覆蓋回 86c 態），分別以 `recap507_states.py`＋`capture_fix507.py e1`＋`capture_fix507.py dayend` 修復，最終 **146／0／143／142**（canonical 146、missing 0、distinct 143、3 組已登記別名、狀態斷言全過、計分分母 142、用戶回歸集 16 齊全）。教訓：**唔好單獨重跑 v422／capture507 dayres 段**——v422 會覆蓋 recap_states 嘅 gig-detail 態，dayres 段會覆蓋 86b；重跑後必須即刻 `check_reps507.py` 核實，錯態即用 recap／fix 對應組別修復。
- 幾何：`geometry507.py` 兩次（before／after --assert），兩次皆 paperTopRange 0、人物高差 0.0、exit 0、ASSERT_OK；`geometry507_before.json`＋`geometry507_after.json` 皆真實存在。
- 掃描：`scan507.py` exit 0：LEAKAGE_HITS 0；ORPHAN_BOTTOM_LINES 1 項（`45d_sick_hospital`、「手帳」、y-bucket 131）——同 v506 `orphan506.json` 逐字相同，係已知假陽性（獨立「手帳」掣），唔係回歸；PRESENT_CARD []。
- Sidecar 文字核實：`loc_rec_star`「主理 MV」有；`rom_commit_offer`「不扣到訪次數」有；`v423_25_09`「引薦」有；`board_detail_calc`／`detail_390x844`／`detail_430x932` 新 hint「向上滑動查看劇組安排與報名說明」有（舊「檔期」句無）；`35_awards_invite`「典禮夜」有；`27_dayres_01` 無「今天」（train35 log 全句證實）；`27_dayres_coffee`「阿叔說蜆很新鮮」有、「今天的蜆」無；`33b`「合共最多只容許」有、「只容得下」無；`end_E7_review1991` 傳聞卡全文可見（`END_SCROLL_E7 {st:115, max:115}`）；`review_e7_summary` 傳聞卡全文可見（`END_SCROLL_REVIEW_E7` 企穩＋捲上 12px 清 sticky 標題，`REVIEW_TOP_NUDGE {st:148, cardBottom:651, contBottom:664}`）。
- 目視自查（14 屏全數核實）：`25_film_loc` ✓、`28_clothing_shop` ✓（兩行，詞組不拆）、`33b_ending_gate` ✓、`end_E3_boss` ✓（成行）、`gap_travel_quota_exhausted` ✓（到訪次數）、`05_map_studio` ✓（底欄層級）、`35c_awards_result_p2` ✓（提示去重）、`35_awards_invite` ✓（門檻附註化）、`rom_commit_offer` ✓（額度＋在場）、`v423_25_09_ho_trust_60` ✓（句號＋空行）、`board_detail_calc`／`detail_390x844` ✓（新 hint）、`loc_rec_star` ✓（主理 MV）、`loc_tvb_harbour` ✓（逗號留喺錄音室後）、`v423_25_22` ✓（檔期行完全隱藏）、`end_E7_review1991` ✓（傳聞卡完整）、`review_e7_summary` ✓（捲到底＋頂行清）、`27_dayres_coffee` ✓（刪今天＋收工後重複）、`end_SK`／`end_E1` ✓（favorLine 成行）。

## 八、GPT 評級

- **首評**（`gpt507_second.py`，gpt-6.2-sol 經 88api2，142 calls，0 失敗，0 截斷；`gpt507_split_first.json`）：**A38／B104／C0**，對 v506 A40／B102／C0 淨 −2。改動屏真升 11（`05_map_studio`、`08b_loc_panel_tv`、`25_film_loc`、`38_confirm_choice`、`402_43b_wait_hired`、`dayres398_rest`、`v423_25_03_map_pin_commit`、`v423_25_08_ho_trust_mid`、`v423_25_09_ho_trust_60`、`end_E3_boss`、`end_E7_review1991`）、真跌 20；未改屏升 13、跌 6 屬重評波動。C0，無需 C 清除。
- 首評真跌 20 之中，13 屏結局格同因：favorLine 初版「目前沒有未了人情…」成行留「筆）」孤行——其餘結局格重截時仍用舊「目前」版（只重截咗 E3_boss＋E7）。**Fix round**：刪「目前」兩字（無測試釘住）＋重截全部 20 格結局（`capture_expand507.py endings`，`END_SCROLL_E7 {st:115, max:115}`），`end_SK`／`end_E1` 目視核實成行；`hint468` 刪「檔期、」（GPT 指檔期已在提示上方列出，列入提示會令人以為漏看另一段檔期；無測試釘住）；`27_dayres_coffee` 旁白刪「今天的」＋開首「收工後，」（副題已寫「夜晚收工後」，重複）；`review_e7_summary` 捲到底後頂行被 sticky 標題半截，捲上 12px（傳聞卡底 651＜容器底 664，仍完整）。重評 21 屏（刪對應 `gpt507/*.txt` 後重跑，163 calls 總計，0 失敗）。
- **定案**（`gpt507_split.json`）：**A48／B94／C0**，對 v506 A40／B102／C0 淨 **+8**。改動屏真升 13（首評 11 屏＋`board_detail_calc`、`detail_390x844`）、真跌 12；未改屏升 12、跌 5 屬重評波動。改動屏 85 屏。
- 定案仍跌 12 屏，當中 fix 目標未升 4 屏（GPT 轉挑新 nitpick）：`end_E1`（傳聞「天王接班呢個位都唔會係你」略拗口，內容措辭）、`end_SK`／`end_E4`／`end_E6_leave`（合併行仍似記數簿報表，主觀語感；E6 建議主句＋次要明細，留待下輪）、`detail_430x932`（角色「特約・聯歡鄰里」似場景描述，內容數據）、`27_dayres_coffee`（大排檔插畫面孔模糊，資產質素）、`review_e7_summary`（「來歷」行離分隔線偏緊，間距；具體可修，留待下輪）。其餘：`userlabels4_430x707_user`（成衣店籤蓋飛機，見 §九）、`86c`（偏差，見 §九）、`27_dayres_03`（快進標題層級，隨機內容波動）、`paper_full_p1`（捲讀提示對比＋雙續讀指示，見 §九）、`gap_awards_midceremony`（揭曉卡數交代，見 §九）。
- 預判命中／漏判：命中——who-note 兩行（容器所限，GPT 未挑一行問題，挑咗「巧遇時間不定」過簡但後半句已交代，屬可接受）；favorLine「筆）」孤行（首評 13 屏同因，修復後定案仍有 3 屏轉挑報表感，屬預判到方向但未預判到語感層面）；hint468「檔期」矛盾（自查時已留底，首評即中）；E7／review_e7 傳聞卡（捲到底核實命中，review_e7 頂行半截係新發現，已修）。漏判——`userlabels4_430x707` 成衣店籤蓋飛機（v506 已有，GPT 今輪先挑）；`paper_full_p1` 提示對比（暗底低對比）；`27_dayres_coffee` 插畫面孔模糊（資產質素，UI 自查未覆蓋插畫細節）；`gap_awards_midceremony` 揭曉卡數（典禮流程交代）。

## 九、偏差記錄（GPT 叫修但唔跟，有根有據）

| 屏 | GPT 叫修 | 唔跟原因 |
|---|---|---|
| 27_dayres_05 | 移除「本週限制：目前不能繼續安排行程。」 | logic-test 釘住嘅 v504 定稿（v505 已證實，改寫會出額外 FAIL）；本屏無其他真缺陷 |
| 35c_awards_result_p2 | 照片說明「散場報道的觀察對象，是陳偉翔。」重述主角、似編輯備註 | GPT 誤讀佈局：該句係文章 lead 句，唔係相片圖說（圖說係上面粗體行「陳偉翔憑《新春團圓》入圍，散場時離開會場。」）；`tests/test_v401_logic.js:140` 釘住此 lead 寫法（v493 刻意釘住防重述入圍作品） |
| 27_dayres_01 | 快進掣旁先點明「先執行今日行程」 | 快進說明句係 v505 已按語言硬規則收口的定稿，唔好再為 GPT 改寫 |
| 35_awards_invite | 「典禮夜」用語生硬 | `tests/test_awards213_logic.js`／`test_awards213_static.py` 釘住「典禮夜：」及「典禮於當晚收工後舉行」；只做呈現（門檻段附註化），措辭記偏差 |
| 33b_ending_gate | （舊句待核實） | **已核實＋已修**：v507 重截初版仍顯示舊句「只容得下一項」＋「電影擔正」——原因係結局總結 renderer（L18436）顯示儲存嘅 `gaps95`（舊寫法），唔係即時 `end95BuildGaps` 輸出；已加第二重 replace 對齊新句「合共最多只容許」，重截後 sidecar 核實「合共」出現、「只容得下」消失。「電影擔正」係儲存嘅 miss422 舊標籤，未改（同 E1 閾值用語一致，另案）。 |
| 86c_rest_dayend_ended | 「本週限制：目前不能繼續安排行程。」重複＋「目前不能」易誤讀為暫時鎖定 | 同 27_dayres_05 同一句，logic-test 釘住嘅 v504 定稿；印章已交代狀態，唔為追分改測試。下輪若要處理，需連測試一併重新立項（同 27_dayres_05 一併處理）。 |
| userlabels4_430x707_user | 成衣店籤蓋住部分飛機插畫 | **已核實係 pre-existing**：v506 同 viewport 同位置一樣蓋住，當時評 A；v507 會場籤收窄改變視覺分組，GPT 今輪先挑。修法需改成衣店錨點，經推撞鏈效果不可預測（會場籤教訓），且 390×844 主 viewport 已乾淨；留待下輪做地圖標籤佈局專項，唔喺本輪做錨點手術。 |
| end_SK／end_E4 | 合併行「沒有未了人情（已還清 0 筆，別人欠你 0 筆）」似記數簿報表 | 數字保留係誠實要求（0 筆就係 0 筆），合併一行係本輪目標；GPT 要嘅係語感（主句＋次要明細分行），同「合併一行」目標有張力。留待下輪決定係咪改主句＋明細兩層寫法。 |
| 27_dayres_coffee | 大排檔插畫食客面孔模糊 | 資產質素問題（生成圖面孔抹糊），唔係 UI 文字／佈局；需重新出圖，留待下輪資產處理，唔喺 UI 輪修圖。 |
| paper_full_p1 | 捲讀提示暗底低對比＋同「第二版」雙續讀指示 | `.paper-hint493`（#6b5636）喺報紙下方暗底對比偏低；「第二版」係翻頁掣，捲讀提示係捲動指示，兩者分工唔同但玩家未必一眼分清。需針對報紙 modal 做提示對比／文案專項，留待下輪。 |
| gap_awards_midceremony | 「已揭曉 1/3 位」但卡區只見 2 張卡，第 3 位去向唔清；「入圍名單」位置易誤認入口 | 典禮揭曉流程交代問題，唔係本輪改動屏；留待下輪典禮流程專項。 |

## 十、v506 已知事項跟進狀態

- gap 頁底「額度」→「次數」：已改（§一 #9）。
- `v423_25_22` 取景：固定捲上 46px 兩次失敗；三處取景全部改用量度迴圈（§四）。
- `end_E7_review1991`：見 §三，唔加 padding，改擷取核實。
- `27_dayres_01`「今天」：已改（§一 #10）。
- `v423_25_09_ho_trust_60` 句號＋空行：已改（§一 #11）。
- `userlabels4_390x844_ctrl` 會場籤：見 §二——原 16px 方案錯誤已推翻，改籤身收窄，飛機完整露出。

## 十一、環境事故

- 2026-12-07 約 05:56 UTC，`/tmp` 全部檔案消失（首任統籌嘅 probe 截圖＋第一版 suite 輸出 `/tmp/suite507_first.txt`——當時已跑到 262 檔、2 FAIL，進程亦一併消失）。教訓：**一切持久輸出寫入 `~/workspace/`，唔好放 `/tmp`**。Suite 已重跑，輸出改寫 `~/workspace/linji-ui-audit-2026-11-24by/suite507_final.txt`。
- 本輪 capture 期間發現本地 CONNECT 中繼（127.0.0.1:18081）已死，無嘢 listen；已按紀錄重起 `(nohup python3 ~/workspace/local_proxy.py > /tmp/local_proxy.log 2>&1 &)`，核實 listen 正常先開 capture。
