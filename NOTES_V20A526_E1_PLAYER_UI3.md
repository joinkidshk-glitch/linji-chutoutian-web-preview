# v526 第三波 E1：幽靈背景＋長紙七區＋手帳殼

- 基線：常駐 clone main `f74e5c3e`（v525 已落地，suite 454／11）。工作副本 `~/workspace/linji-work526`，分支 v526。
- 落地：本票一個 commit（見 git log，message「v526 E1: ...」）；統籌 squash merge 推 main。
- 主檔：`index.html` 5,745,065 → **5,753,355 字節**（＋8,290；淨 +122 行，58,213→58,335），低上限 5,826,915，餘 73,560。**上限冇郁。**
- Suite：**TOTAL PASS 454 FAIL 11**（`~/workspace/linji-player-ui-v526-2026-12-10/qa526_E1/suite526_E1.txt`，resync 後重跑）。11 項 FAIL 同 v525 基線逐項相同（slot50×2、wrap38×2、flash51、soft_tip_111、start53、weave43/44/49、wf5_87），零新增。
- 施工單：`~/workspace/linji-player-ui-v526-prep-2026-12-10/SPEC.md` §E1 ＋ `part_A_ghost_longpaper.md` ＋ `ANCHORS.md`「共用殼／長紙七區」兩節。錨點開工前對工作副本 re-grep 核實（行號會隨編輯漂移，改每處前再 grep）。
- 驗收：Playwright 實駕，零播種真流程為主（N1＋日結＋手帳＋進度抽屜），獎項／晨報／結局用真渲染函數出 HTML、注入真 `#modal-inner` 驗收（`modal()` 係 IIFE 內部，console 叫唔到）。**v4 22／22 通過**（`qa526_E1/accept_e1d_results.json`，`ACCEPTANCE_E1.md`）。Node 渲染次序驗證 17／17（`qa526_E1/render_e1.js`）。

## 修法總方向（共用層，唔係逐屏補丁）

三個根源，各落喺一個共用開關／helper，玩家面只准經佢哋：

1. 幽靈背景 → 背景層開關 `setUnderlyingInert()`：`ui-hide-under396` 由 `opacity:.5` 還原做 `display:none!important`（v396 原意；v406 變暗留底係幽靈根源）；`dayres-scene397` 只留地圖相本身做承托，其餘成層收起。遮罩深淺唔郁（.68／.72，結局 .40），紙邊卡框輪廓不變，唔用全黑遮罩。
2. 長紙切字 → `fold-shrink526`（`modal()` 掛 class，`closeModal()` 清除）＋ `fold408Align()` 收高分支通用化（settle490 條件擴展到 `fold-shrink526`）；固定帶模式 `fixedBandHtml`／`settleFooterHtml` 同源；五套捲動提示統一 CSS。
3. 手帳殼 → `#home-shell-toggle526` 收合掣（`span`，唔用 `<button>`，靜態掣數釘住 111），toggle `#v-home.home-shell-collapsed526`。

## 逐項

### E1a 幽靈背景

- `ui-hide-under396` 兩條規則（L3337 一帶）：`opacity:.5`／`pointer-events:none` → `display:none!important`。`test_v396_static.py` 釘住選擇器結構，保留分開兩條規則。
- `dayres-scene397`（L3346 一帶）：加 `#v-home` 成層、`#v-map.bar`、`.map-hint`、`.map-legend`、`.map-start-strip493`、`#map-money-tip`、`.map-focus-bar`、`.map-me363`；只留 `.map-polaroid` 內地圖圖＋相框。`test_v397_static.py` 釘住 `#app.dayres-scene397 #map-pins,` 已保留。
- 刪 v499「彈窗背景無字化」`color:transparent` 規則（換 v526 註解）；刪散落補丁：reconfirm 三條＋map-hint 背景規則、`.bar opacity:.55`、結局 `#home-awi visibility:hidden`。
- 保留：L9144 地圖名標籤 `display:none`、`body:has(#mask.on).toast{visibility:hidden}`、`.nb-fade440` 地圖規則、reconfirm 遮罩 .70、全部遮罩深淺。
- **取捨（已記錄，玩家視角可接受）**：結局 .40 遮罩而家背後係深色 `#app` 殼色，唔再見到淡淡嘅屋企場景（v501「頭像同紙框輪廓可辨」意圖讓路畀去幽靈）；前景結局紙卡輪廓＋.40 遮罩不變，唔係全黑。加速確認 modal 實測背景全隱、紙卡零幽靈字（`qa526_E1/shots/d0004_e1a_accel_confir_weekaccelconfirmmodaloverhid_2.png`）。

### E1b 長紙切字七區

**共用層**

- `fold408Align()`（L30898）：收高分支條件由 `scroller.id==="modal-inner" && mask 有 settle490` 通用化做 `(modal-inner || progress-list) && (settle490 || fold-shrink526)`。收高到行界嗰陣置中 modal 會整體移位（v524 註解已講明，用相對座標）——見「玩家視角判斷」。
- `modal()`（L31086 一帶）：`opts.fixedBandHtml` 同 `settleFooterHtml` 同源（`band526 = opts.settleFooterHtml || opts.fixedBandHtml`）；有固定帶或 `opts.foldShrink526` 時掛 mask class `fold-shrink526`；`closeModal()`（L31181）清除。
- 捲動提示統一 CSS（`.paper-hint493,.journal-hint471,.shop-scroll-hint471,.cn-scroll-hint468,.ending466-band`）：12.5px／600／#6b5636／透明底／頂線 #d8c9a8／margin-top 4px；`::before` 一律 ⌄（`.paper-hint493` 由 ↑ 改 ⌄）。報紙暗底例外 `#mask.paper-on.paper-hint493` 保留。`plan-scroll-hint418`（可撳入流紙籤）同 `mem-hint442`（回憶頁紙籤）角色唔同，刻意唔入呢組。
- 日結固定帶 CSS：`#mask.day-res.settle-footer524` 頂線分隔、ledger／next 行距收緊。

**日結** — 新 helper `dayResFixedBand526(bodyHtml, ended)`（L26870）：由正文抽 `<p class="dayres-ledger397...">`（數值總帳行）同 `<p class="dayend-next202...">`（今日安排行）做固定帶；抽唔到原樣返。`afterDayModal`、`afterDayRes`（休息 fallback／27c 通用日結卡）、`presentRestSleepDayEnd`（休息卡）三處改傳 `fixedBandHtml:_band526.band, foldShrink526:true`。週結路徑次行由標題下移去固定帶（保留 v486 意圖）。

**進度抽屜** — `openProgressDrawer389`（L37702）：modal html 加靜態 `<h3 class="prog71-h prog71-h-fixed526">主線進度</h3>` 喺 `#progress-list` 之前；`renderProgressPane71` 輸出入面嘅 `<h3 class="prog71-h">` 刪走（空狀態嗰個都刪埋）；傳 `foldShrink526:true`。**62vh 唔郁**：`tests/test_v155_static.py:63` 逐字釘住 `#modal-inner #progress-list{ max-height:62vh; ...`。CSS `.prog71-h-fixed526{ color:#43301c; margin:0 0 8px; }`（L9880）。

**得獎報紙／晨報** — `renderAwardResultHtml`：`dualLine`（`.psr-dual`，邊個贏＋加幾多）由兩個 page 之後搬去 page1 dek 之後；刪尾部 `${dualLine}`。`tests/test_v401_logic.js` 釘住零值唔出 `psr-dual`（仍成立）。`renderMorningPaperHtml`：`fameLine`（`.paper-fame`）由成張紙之後搬去 page1 masthead 之後、kicker／標題之前。`tests/test_newspaper214_core_static.py` R12（`'聲望未有變動' in fn and 'paper-fame' in fn`）仍成立。`presentAwardResult`、`presentDueMorningPaper` 加 `foldShrink526:true`。注意：`dualLine` 計算原本喺 page1 之後（const TDZ），搬行嗰陣成個 dual 計算要搬去 page1 之前，否則 runtime ReferenceError（已修正，`node --check` 驗證）。

**結局** — 新共用 helper `endingShowPages526(pages)`（L18699）：`[{h, body}]` 逐頁出 modal，頁數動態計（「第 N／M 頁」），最後一頁掣「查看手帳總結」，其餘「下一頁」，傳 `foldShrink526:true`。`ending410ResolvePresent410`（主線）同 `conseq61PresentForcedEnding`（E7 提早收場）：inserts（「——呢三年——」／「——這段日子——」＋最多 8 項）拆去獨立第 3 頁（有 inserts 先 3 頁，否則 2 頁）；第 3 頁 h3 用「呢三年」／「這段日子」。`showEndingSummary410` 兩個分支加 `foldShrink526:true`。

**排程／回憶／人脈三區** — 預期唔使改 code（`nb-end420` 機制、`hint471` 固定槽位、`mem-hint442` 已在位），只做真機覆核（見驗收 C4／C5）。

### E1c 手帳殼

- `#home-tabs`（已有 `position:relative`）右端加 `<span class="home-shell-toggle526" id="home-shell-toggle526" role="button" tabindex="0" aria-label="收起手帳頂部">⌃</span>`（L10136；**唔用 `<button>`**，靜態掣數釘住 111）。絕對定位右端（`right:8px; top:50%; transform:translateY(-50%)`，28×28px，`z-index:2`）。CSS L9884–9885。
- 撳佢 toggle `#v-home.home-shell-collapsed526`（接線 L57755 一帶，dataset guard 防重複，支援 click＋Enter／Space）：`.home-top`＋`.memo141-row` `display:none`，`#home-tabs` padding-top 8→6px（`!important`，因為 L7788 已有 `!important`），約慳 150–160px。toggle 後呼叫 `planScrollHint418()`＋`fold408Schedule()`＋`align403ScrollEdges`（遍歷 `#v-home.journal-scroll, #v-home.notebook` 可見者）重計。
- `.nb-end420` 漸隱已在位，只做真機覆核（C5 通過）。

## 測試更新（行為意圖保留，只改斷言形狀）

E1b 故意改咗舊組裝形狀，以下測試斷言跟住改：

| 檔 | 改動 |
|---|---|
| `tests/test_dayend202_static.py` | 三處：afterDayModal／resolvePlannedDay 兩分支／休息卡，改斷言 `dayResFixedBand526(...)`＋`fixedBandHtml:`＋`foldShrink526:true` |
| `tests/test_dayend202_logic.js` | eval 埋 `dayResFixedBand526`；(d)／(e) 斷言改去 `m.opts.fixedBandHtml`（下一行喺固定帶，唔再喺 `m.html`） |
| `tests/test_conseq61_logic.js` | eval 埋 `endingShowPages526`（E7 收場經 helper 出 modal） |
| `tests/test_r345_fullarc_fix.js`、`tests/test_v394_logic.js` | eval 埋 `endingShowPages526` |
| `tests/test_weave410_logic.js` | eval 埋 `endingShowPages526`；(d) 段改三頁流程（第 2 頁感情＋去留，第 3 頁插入段；斷言改用「一筆勾銷」區分插入句，因為去留名單本身都會提芬姐）；c13 段改去第 3 頁檢查 |

## Resync（行號漂移，唔係行為回歸）

- 第一次全套 suite 446／19（基線 454／11）：8 個新 FAIL 全部係行號漂移（E1 淨 +122 行，58,213→58,335；最早插入點 L3325，L5356 之後 +19 行）：test_gift185_static、test_rom159_static、test_rom176_static、test_tang152_static、test_tang171_static、test_tang173_static、test_text125_static、test_travel114_static。
- 按 repo 慣例寫 `qa526/resync526.py`（仿 qa525 寫法）：difflib 映射舊→新行號，逐行斷言舊新內容逐字相同，單次掃描 dict 查表寫檔；ok() 名入面嘅 L 號係歷史標籤唔郁；總行數鏈加「＋v526 +122」（58,335），DEF 鏈加 difflib 計出嘅漂移（DEF 52780→52877，即 +97）。映射例子：rom159 34080→34170、12275→12315、35006→35096；rom176 10418→10458、19914→19973、50549→50646；tang152 0-based 19779→19838；text125 0-based 15190→15230；travel114 DEF 52780→52877、WRAPPER 38152→38244；tang173 L5356 0-based 5467→5480。留意：`line(19914)` 同行出現兩次（計數 2）；`lines[5467]` 出現 8 次。resync 後 8 檔逐個重跑通過，再全套重跑回復 **454／11**。
- `qa296/derive296.json` 係 suite 會再生嘅衍生檔，跑完 `git checkout -- qa296/derive296.json` 還原，唔入版。

## 玩家視角判斷（每項改完判合理性）

- **進度抽屜捲到底嗰陣 modal 縮 34px 重定中**：`fold408Align` 收高到行界嗰陣，`#modal-inner` max-height 減 34px，置中 modal 整體下移 34px（v524 註解已講明「modal 置中會移位」）。標題相對 modal 座標唔變（v4 量度 rel=13 前後一致），標題全程可見、唔跟內容捲——玩家見到嘅係紙卡一次過輕微收高，唔係標題跳走。可接受，唔為指標改行為。
- **結局遮罩背後變深**：見 E1a 取捨。紙卡本身輪廓＋可讀性不變，背景唔再透幽靈字，代價只係失去淡淡屋企場景。可接受。
- **晨報 `.paper-fame` 搬位後視覺**：由 footer 式樣變報頭下結果 strip（「聲望 +2」置中綠字、頂線分隔），乾淨圖核實自然、唔似 footer 錯位（`d0000_e1b_morning_p1_c_morningpaperp1viarealmodalin_2.png`）。
- **回憶頁內容短、收合後留空**：回憶頁內容本身短（得一張剪報），收合後 pane 高照加 166px，但內容唔會填滿——留空係內容短，唔係殼問題。作品頁相反：內容長，整頁捲動，收合後多見一行半。可接受。
- **手帳殼收合掣**：⌃／⌄ 切換即時，收起頭像＋備忘紙後行程格即時多見兩行，唔掏空畫面（雙層掣列＋內容區仲喺度）。

## 未覆蓋／已知缺口

- **E1a 逐類 modal**：真流程覆核咗教學（A1）、日結（B）、進度抽屜（D3）、快進確認（probe，兩次量度一致）四類；**請柬／病假／警告／感情鎖定四類未逐個真流程開過**。機制係共用嘅（全部經 `modal()` → `setUnderlyingInert()`，分層開關唔係逐類寫），風險低，但未逐類證實。
- **430×932 未跑**：驗收只跑咗 390×844（主）＋390×682（矮屏）。關鍵屏 430×932 未覆核。
- **獎項／晨報／結局未經真流程 modal() 出圖**：`modal()` 係 IIFE 內部，console 叫唔到；驗收用真渲染函數＋真 HTML 注入真 `#modal-inner`（同 modal() 用嘅容器＋class），次序由量度＋Node 渲染驗證，掣列用咗 dummy「關閉」（真掣係「下一頁」／「查看手帳總結」／「第二版 →」）。要真流程出圖，要打到典禮夜／晨報／結局先得，留待全程真玩嗰陣覆核。
- **休息卡固定帶未經真機截圖**：邏輯測試覆核咗（`test_dayend202_logic.js` (d)／(e)），真機截圖嗰張係拍攝日日結卡（v4 B 段）；休息卡行同一 helper＋同一 modal 呼叫形狀。
- **排程／回憶／人脈三區**：無改 code；覆核係九頁 pane 高量度（C4）＋行程頁 nb-end420（C5）＋作品／回憶兩頁目視；其餘六頁收合圖已截、未逐張目視。
- **注入 probe 兩次量度失誤（已修正，唔係遊戲問題）**：①晨報主標題係 `.np214-headline4`，`.np214-headline` 係隱藏短訊（「短訊一」），初版量度揀錯；②作品／回憶內 list 係按內容高（整頁捲動，L7211／L8163），C4 初版量內 list 高得 0，改量 pane 高後九頁劃一 +166px；③結局注入初版加錯 `story-play-on` class（真流程只傳 `foldShrink526`），令紙卡成屏高、標題貼頂，修正後正常。
- **Harness 教訓**：`pkill -f run_suite.sh` 會誤殺自己個 shell（命令列本身含字串），唔好再用；`D.cap(page, name)` 要傳 desc；加速確認 modal 取消掣係「返回日結」唔係「取消」。

## 檔案

- 工作副本 commit：`index.html`（+174／−52）、`tests/` 共 14 檔（E1b 斷言更新 6 檔：dayend202×2、conseq61、r345、v394、weave410；resync 行號 8 檔：gift185、rom159、rom176、tang152、tang171、tang173、text125、travel114）、`qa526/resync526.py`（新）、本 NOTES。
- 證據 `~/workspace/linji-player-ui-v526-2026-12-10/qa526_E1/`：`accept_e1d_results.json`（v4 22／22）、`ACCEPTANCE_E1.md`、`suite526_E1.txt`（454／11）、`render/`（獎項／晨報／結局 HTML＋`render_e1.js` 17／17）、`shots/`（日結 682、進度 844／682、手帳九頁收合前後、獎項／晨報／結局乾淨注入圖、加速確認圖）、`accept_e1d.py`／`probe_c4.py`／`probe_inject2.py`（驗收腳本；`accept_e1.py`／`accept_e1b.py` 已廢棄，見 ACCEPTANCE_E1.md）。
