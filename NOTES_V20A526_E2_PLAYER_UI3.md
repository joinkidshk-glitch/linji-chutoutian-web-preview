# v526 第三波 E2：結算覆蓋閘（延遲唔係取消）

- 基線：工作副本 `~/workspace/linji-work526`，分支 v526，HEAD `e1b65577`（E1 已入，suite 454／11）。落地：本票一個 commit（見 git log，message「v526 E2: ...」）；統籌 squash merge 推 main。
- 主檔：`index.html` 5,753,355 → **5,754,545 字節**（＋1,190；淨 +16 行，58,335→58,351），低上限 5,826,915，餘 72,370。**上限冇郁。**
- Suite：**TOTAL PASS 454 FAIL 11**（`~/workspace/linji-player-ui-v526-2026-12-10/qa526_E2/suite526_E2.txt`，resync 後重跑）。11 項 FAIL 同 v525 基線逐項相同（slot50×2、wrap38×2、flash51、soft_tip_111、start53、weave43/44/49、wf5_87），零新增。
- 施工單：`~/workspace/linji-player-ui-v526-prep-2026-12-10/SPEC.md` §E2 ＋ `part_D_settle_lang_helpers.md` §1 ＋ `ANCHORS.md`「結算閘」一節。錨點開工前對工作副本 re-grep 核實（SPEC 行號對 `f74e5c3e`，E1 已加 122 行，行號漂移；以下行號係 E2 落地後嘅現況）。
- 驗收：Playwright 實駕（390×844，headless shell；播種直接寫 localStorage key `starVolunteer_map_v19w`，唔經 `saveQ`；零播種實際 UI 點擊為主）。證據 `~/workspace/linji-player-ui-v526-2026-12-10/qa526_E2/`（腳本＋log＋截圖＋報告 `REPORT.md`）。

## 問題（pre-existing，v524／v525 同款）

結算 modal 未關，`refreshLocAfterStory` 已經 50 ms 輪詢重開地點，排隊巧遇 142 ms 內蓋住結算。實測基線（修前）：結算出現後 145.2 ms 巧遇覆蓋（day 646 closeup39，`qa526_E2/baseline/base1.log`；v525 量度 142.3 ms／v524 137.9 ms）。全域流程 bug，唔止 closeup39。

## 根因鏈（工作副本核實，行號係 E2 落地後）

- `applyChoice` → `markDone` → `refreshLocAfterStory()`（`markDone` 內）。
- `refreshLocAfterStory` L52667：即試＋50 ms 輪詢最多 20 次。
- `isStoryPlayActive` L52605：只睇三個鎖（`_storyPlayLocked`、`#mask.story-play-on`、`#app.story-play-lock`），`settle490` 唔係條件。
- `showResult` L15657：先清鎖、再開結算 modal（`{settle490:true}`）；下一 tick 即重開地點。
- `openLoc` L52889：攔截 rom176 → enc79 → wf4（L52939／L52944／L52948）；`enc79TryIntercept` L50168 嘅 `enc79StoryPendingAt` 壓制喺 `markDone` 後即失效；`encStage524` L50407 起 `#enc79-overlay`（CSS L50265，`z-index:1200` 全屏不透明）蓋住結算。
- `modal` L31082 掛 `settle490`；`closeModal` L31180 清除。`wrapBtn`／`onDismiss`（showResult 一帶）關閉時已呼叫 refresh，所以延遲唔會令地點永不重開。
- 適用全部節點（有選項 `pickChoice`、無選項 `finishEmptyNode525`、自動預設，全部匯合 `markDone`；N17 例外，唔行通用結算）。

## 修法：兩道閘，16 行插入，0 行刪除

### 第一道閘：`refreshLocAfterStory` 嘅 `tryOpen`（L52675–52686，＋12 行）

輪詢期間，以下任何一項成立就 return false（繼續等，唔開地點）：

1. `#mask.settle490` 在場（結算 modal 開緊）；
2. `#mask.on` 在場（任何 modal 開緊）；
3. `#v-map` 唔係 `.on`（玩家已離開地圖，例如結算撳咗「進度」入咗手帳）。

第 2／3 項係刻意加埋：`closeSheet()` 唔清 `atLoc`，冇 view check 嘅話，撳「進度」入返手帳 50 ms 後輪詢會照重開地點 sheet（兼擲巧遇），蓋住手帳。`refreshLocAfterStory` 得三個呼叫點（`markDone`、`wrapBtn`、`onDismiss`），全部係結算路徑，額外條件喺範圍內安全。

時序（讀 code 核實）：掣 `onclick` 先行 `b.on()`（呼叫 refresh）後行 `closeModal()`，所以閘會擋住即時嗰次，輪詢喺 `closeModal` 清除 `settle490` 後重試；mask-click dismiss 先行 `closeModal()` 後行 `onDismiss`，嗰條路徑 refresh 照常通過。

### 第二道防線：`openLoc`（L52897–52900，＋4 行）

喺 `awards62CeremonyActive` 互斥守衛之後：如果 `#mask.settle490` 在場而且唔係 `opts.forceRestore`，early return（唔開 sheet、唔扣額度、唔擲巧遇），仿現有典禮互斥寫法。`forceRestore` 還原路徑唔擋。

### 唔郁嘅嘢

- 唔改 `enc79TryIntercept`、`encStage524`、`showResult` 本身；唔改結局門檻／梯次、人情判定、頒獎贏線 0.875、經濟數字、SAVE key、年份 source；巧遇機率／冷卻／上限／數值唔郁；content pack 唔郁；v525 truth helper 只讀唔改。

## 驗收結果（量度數字）

| 階段 | 做法 | 結果 |
|---|---|---|
| Baseline（修前） | closeup39，day 646 | 結算 → 巧遇 **145.2 ms**（蓋住結算） |
| A | closeup39 → 關閉 | 結算乾淨 3 秒；關閉後巧遇 **+351 ms**；`starDay.triggered` 0→1、`starWeek` 0→1、`doneToday={luk_baakyin:1}`——延遲唔係取消，計數有 |
| A2 | 巧遇後點頭離開 | 地點 sheet 重開，標題「獅子山製片 · 沙田」，`v-map` on，`starTriggered=1` |
| B／B2b | 結算 → 進度 | 手帳 2–2.5 秒：無巧遇、無 sheet、`starTriggered` 保持 0；經「外出前往地圖」返地圖 → `v-map` on、sheet 關閉、無巧遇 |
| C | mask-click dismiss | 巧遇 **+284 ms**（延遲唔係取消） |
| D2 | 有選項節點 R_yip_push2（「站出來：當眾講明她是憑訓練入圍，不是靠關係」＋確定選擇），agency_ho | 結算乾淨 3 秒；關閉後 sheet 喺首個 100 ms 輪詢 tick 內重開；該處無排隊巧遇（正確） |
| E2d2 | N10（3 選項，「幫何生追數：把話說到明，限期還清」），tvb_harbour，day 700，enc79 顧明輝排隊中 | 結算乾淨 3 秒；關閉後 enc79 顧明輝 **+266 ms**；`doneToday={gu_mingfai:1}`——第二個節點＋地點＋攔截組合 |
| F2 | 排程續鏈 slot（N10，day 699，slot＝「休息」） | 結算乾淨 3 秒；關閉 **+303 ms** 後續鏈執行（今日結算 休息·12月1日、本週結算 第100週、回家編排新一週行程）；day 699→700；無巧遇、無 sheet |
| E2 sweep | 17 個地圖 pin，day 646 | 乾淨入場：agency_ho、gift_shop、hospital、clothing_shop、home；enc79 film_lion 陸柏言；rom176 rec_hk 葉敏芝（首次 fresh 觸發）。之後各地重覆報同一葉敏芝 overlay 文字，判為 sweep skip 處理嘅殘留 overlay 假象，唔係可靠嘅逐地結果（已記入 `phaseE2_sweep.json`）。sweep 入面無 wf4 modal（baseline pLoc ≈ 0.03，約 5 次乾淨入場零命中唔出奇） |

靜態證明：rom176／enc79／wf4 三個攔截喺 `openLoc` 入面各只有一個呼叫點（grep：L52939／L52944／L52948），所以閘住 `openLoc`／`refreshLocAfterStory` 喺結構上堵住三者。rom176 實駕入場個案有：rec_hk 葉敏芝、tvb_harbour 周采兒。

## 未覆蓋項（誠實記低，唔扮有）

- **rom176 結算覆蓋個案未建成**：day 700–703 掃描（tvb_harbour／rec_hk／cafe_cha／film_lion，N10 預先完成＋`homeEditable=true` 壓住 boot 強制播）：tvb_harbour 700–702 係 enc79 顧明輝、703 無；rec_hk 701／703 有 rom176 葉敏芝，但 content pack 入面無任何劇情節點用 `rec_hk` 做 locId（只得 shops／worldview 數據），所以無節點可以喺嗰度播完結算再等 rom176。改以 E2d2（N10＋tvb_harbour＋enc79）做第二組合＋單一 choke point 靜態論證頂住。
- **wf4 實駕個案未搵到**：約 20 次乾淨入場零命中（pLoc ≈ 0.03，預期約 0.6 次，零命中唔出奇）；未做無限期 hunt。頂住嘅係同一 choke point 論證（`wf4TryLocEvent` 唯一呼叫點喺 `openLoc` L52948）＋enc79 兩地實證。
- **N17 例外**：唔行通用結算，按設計唔測。
- **探針發現（唔係閘缺陷）**：N10 結算圖 dual band 313／369 無 delta——pre-existing 呈現，唔入本票範圍。`homeEditable=true` 播種會令開局入咗手帳編輯 view 而唔係地圖（E2d2 要先撳「返回地圖」先至係正常地圖流程）；`#loc-sheet` 內 `button.act-story` 喺 view 唔係地圖嗰陣 rect 係 0×0／offsetParent null，探針要用 class 直接撳，唔可以用可見度 filter。

## 玩家視角判斷

結算而家讀得完：關閉路徑自然（關閉 → 巧遇再 sheet；進度 → 乾淨手帳；dismiss → 同關閉一樣；排程 slot → 今日行程照行）。無內容被收起、無空屏。巧遇計數唔少一次（A 階段 `triggered` 0→1、E2d2 `doneToday` 有 gu_mingfai）。

## Resync（純漂移，difflib 逐字核實）

首跑 suite 449／16：5 項新增 FAIL 全部係「零行數漂移」釘（gift185 總行數、rom176 兩支 line() 釘、tang171／tang173 總行數＋openLoc DEF、travel114 FREE／COUNT 清單＋分類），唔係功能回歸。`qa526/resync526_E2.py`（已入版，跟 E1 `resync526.py` 同一模式；單次掃描 dict 查表，唔逐對 re.sub）：

- 總行數 58,335 → 58,351（＋16）；openLoc DEF 52,877 → 52,889（＋12，第一道閘喺 DEF 之前，第二道喺 DEF 之後）。
- rom176：`line(52712)` → `line(52724)`（＋12）、`line(52923)` → `line(52939)`（＋16）；其餘 4 支釘（10458／19973／50646／51000）核實唔郁。ok() 名入面嘅 L 號係歷史標籤，唔郁。
- travel114：FREE 清單——52675→52687、52757→52769、52821→52833、52822→52834（＋12，兩閘之間），其餘 13 個 ＋16；COUNT 清單尾 4 個 ＋16（56630→56646、56839→56855、57007→57023、57028→57044）——呢 4 個喺首跑嗰陣靜默錯位但僥倖 PASS，resync 一併修正；DEF_LINE 52877→52889；WRAPPER_LINE 38244 唔郁。
- tang173 L5356 釘 `lines[5480]` 喺插入點之前，核實唔郁（L5356 規則喺檔案行 5481，插入點喺 52674 之後，5481 < 52674；早前一度將 5481 誤讀做五萬幾行）。
- 改咗 5 個測試檔（各加 E2 resync 註記行頭）＋`qa526/resync526_E2.py` 新檔；resync 後 5 個測試逐個 PASS，再跑全套回復 454／11。
- `qa296/derive296.json` suite 重跑後還原，唔入版。

## 任務文本差異（已核實，提一提）

施工單話 closeup39 係「1991 秋，約 day 266–272」，但 v525 探針同本票實測都係 day 646（1991-10-08，第 93 週，秋）。day 266–272 會係 1990 年秋，所以施工單嗰個日數範圍似係錯；本票跟 day 646 實測。

## Housekeeping

- 證據目錄 `~/workspace/linji-player-ui-v526-2026-12-10/qa526_E2/` 入面有多個 Chromium profile（`profiles/`、`e2*/profile_*`，每個約 53–69 MB），任務唔要求刪，但體積大，提一提統籌。
