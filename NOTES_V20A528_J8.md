# NOTES_V20A528_J8 — v528 J8 回顧收口＋病倒交代

基線：常駐 clone main `14703643`（v527 已落地，suite 457／11）。主檔 `index.html`
5,822,367 字節／59,166 行 → **5,823,432 字節／59,174 行（淨 +1,065 字節／+8 行）**。
上限重訂 +100,000（→5,926,915）由 H0 票另行處理，本票冇郁上限常數；新主檔仍在舊上限
5,826,915 之內（headroom 3,483），poster85／ux68 冇因本票 FAIL。

## 改動（index.html，全部逐項 grep 核實 live 行號先做，brief 行號有漂移）

### B-S3 回顧收口：(a)＋(b) 一齊做
- (b) 單獨做唔夠：回顧手帳落回憶頁見到卡，但一轉 tab 返總結嘅路又唔見；
  (a) 單獨做唔夠：第一次落手帳係行程頁，冇總結上下文。兩樣一齊：
- (a) 手帳殼頂常駐掣：`.memo141-row` 喺 `#home-tab-exit` 之後加
  `<span class="home-shell-toggle526" id="ending410-review528" role="button" tabindex="0" hidden>重睇結局總結</span>`。
  用 span 唔用 button——靜態 `<button` 數釘死 115（test_v396／397／398），先例 home-shell-toggle526 同款。
  CSS：`#ending410-review528{ position:static; transform:none; width:auto; padding:0 10px; align-self:center; white-space:nowrap;}`＋`[hidden]{ display:none;}`（覆寫類別 `display:flex`，否則 hidden 無效）。
  `enterHome` 喺 `show("v-home")` 之後：`rb528.hidden=!S.ending410`，`onclick` → `showEndingSummary410()`，
  `onkeydown` Enter／Space → `rb528.click()`（property 賦值，冪等；跟 toggle526 先例）。
- (b) 結局後預設 tab：`enterHome` 預設 tab 由 `"plan"` 改做 `(S.ending410? "memory": "plan")`，
  `initialTab` 顯式傳入仍然優先。回顧手帳即落回憶頁，剪報頁「三年埋單」卡（`#ending410-review-btn` → `showEndingSummary410()`）在視線內。
- 剪報卡本身冇改；`renderClippingsPane` 同回憶頁一齊由 `setHomeTab("memory")` 渲染。

### B-K3 病程進度：只改非病癒日
- 非病癒日結 note 由 `休養中（尚有 ${c.sick.to - today} 日）` 改做
  `病程進度：第 ${dayNo}／共 ${c.sick.days} 日，尚有 ${c.sick.to - today} 日`。
- 病癒日結收束句核實足夠，冇改：`病咗 ${c.sick.days} 日，總算退燒企得返起身——個人清晒，壓力 −${CONSEQ61_CFG.sickRelief}`（講明總日數＋退燒＋壓力清零）。
- 日結標題 `病倒休養（第 ${dayNo} 日）` 冇改（test_stress163_static.py:54 釘住）。

### B-K4 週結算紙病假行：揀結算紙，唔改加速邏輯
- 兩條加速匯總 flush 路徑（`flushWeekAccelSummary`、mapish `runScheduleFromToday`）本身已經逐行列出病日，
  剩低嘅缺口係週結算紙：病好咗之後結算紙對病嗰週隻字不提（v525 C3「病假尚餘 N 日」行只覆蓋結算嗰刻仲病緊）。
- `weekSettleHtml525` 喺 C3 block 之後加：計 `S.execLog105` 過去 7 日（dayIndex−7 … dayIndex−1，
  呈現嗰刻 dayIndex 已經係新週一）「sick」日數，n>0 出
  `<div class="settle-sub settle-row484"><span>病假休養</span><span>${n528} 日</span></div>`。
  同 C3 剩餘日數行正交（過去 vs 將來），唔會重複計。

### 唔做（按 brief）
醫院場景圖／病程三態 bust（資產批）；唔改病假流程（`hosp96TreatGate`、`dayEndSickLabel525`、
`conseq61ResolveSickDay` 判定）、加速邏輯、金額／扣款週次；治療費 $60（`LOC96_CFG.treatFee`）係設計常數，唔郁；
唔改結局門檻、頒獎贏線 0.875、SAVE key、年份 source；v525 truth helper 只讀。

## 測試

### 新檔 tests/test_j8_528_static.py（13 項，全 PASS）
B-S3 span 存在／唔係 button（總數仍 115）／`rb528.hidden=!S.ending410`／開總結／預設回憶 tab／剪報卡完整；
B-K3 進度行／標題不變／病癒句不變；B-K4 結算紙病假行／C3 行不變；
紅線（`conseq61ResolveSickDay` 定義、`flushWeekAccelSummary` 定義未郁）。

### 8 項 resync（qa528/resync528_j8.py，純行數漂移，逐釘內容逐字核實）
J8 淨 +8 行令 8 檔行號釘 FAIL：gift185（總行數）、rom159（6 釘＋全佳行）、rom176（6 釘）、
tang152（2 釘）、tang171／tang173（總行數＋openLoc DEF）、text125（3 釘）、travel114（FREE 44 行＋COUNT 13 行＋DEF＋WRAPPER）。
全部按 repo 慣例 resync（difflib／內容對位，單次掃描 dict 查表，`qa528/resync528_j8.py`，dry-run 驗證後 `--write`，
冪等；另修咗 tang152 註解重複附加一次嘅手尾）。重跑後 8 檔＋j8 檔全部 PASS。
教訓：tang173 `lines[5511]`（idx 5511 ＜ 9917，喺插入點之前）唔郁——suite 只報總行數＋DEF，唔好憑直覺一併改。

### 全套 suite
`bash qa131/run_suite.sh`（工作副本；重跑後 `git checkout -- qa296/derive296.json` 還原）。
基線 457／11；resync 後 TOTAL：（見回報；目標 458 PASS／11 FAIL＝基線 11 項 pre-existing＋新 test 1 項）。
11 項 pre-existing FAIL（主檔 pristine 驗證過，J8 之前已經 FAIL）：
test_slot50_logic.js、test_wrap38_logic.js、test_flash51_static.py、test_slot50_static.py、
test_soft_tip_111_restore.py、test_start53_static.py、test_weave43_static.py、test_weave44_static.py、
test_weave49_static.py、test_wf5_87_static.py、test_wrap38_static.py。

### 實機（Playwright，qa528/drive528.py；證據 ~/workspace/linji-drive528/）
- B-S3 `--only ending`：10／10。地圖閘開總結（`三年埋單・手帳總結`）；回顧手帳兩次都落回憶頁，
  殼頂 span 可見可撳、剪報卡可撳，來回三次都返到總結；轉行程 tab 殼頂掣仍然可見可撳。
  截圖 `528_ending_summary*.png`、`528_ending_home_r1/r2.png`。
- B-K3／B-K4 `--only sick`：7／7。連續三日病假：day-1 卡有 `病程進度：第 1／共 3 日，尚有 2 日`；
  day-2 卡 `病程進度：第 2／共 3 日，尚有 1 日`；day-3 病癒卡 `病咗 3 日，總算退燒企得返起身——個人清晒，壓力 −35`；
  週結算紙有 `病假休養 3 日` 行。截圖 `528_sick_day15/16/17.png`、`528_settle.png`。
- B-K4 加速 `--only sickaccel`：7／7。快進 3 日後加速匯總 `本週加速摘要` 列出
  `1. 病倒休養（第 1 日） — 病倒休養，行程作廢`、`2. …（第 2 日）`、`3. …（第 3 日）`＋病癒句，
  結算紙同樣有 `病假休養 3 日` 行。
- 司機修復（drive528.py，唔係遊戲改動）：① `todayFact525` 病假主掣第 2 日起係「休養並過日」
  （treated／lastDay → needsTreat 假），舊 CONTINUE 表缺呢個，day-2 卡空轉——已補；
  ② 快進確認 modal 主掣係「開始加速」，「返回日結」係取消，FIRSTBTN 會撳錯——已加專用分支；
  ③ 未分類選擇 modal 加 FIRSTBTN 後備（街頭巧遇二揀一）；④ 病假卡撳唔到嗰陣 dump 診斷就停，唔空轉 220 步；
  ⑤ 日結卡喺 dayIndex=D+1 先現身，快進觸發日由 17 改 18。
- 零播種全弧真玩：fullarc driver（`~/workspace/fullarc/driver.py arcJ8 balanced`，URL `http://localhost:8901/index.html`）
  已開跑，事件 log `~/workspace/linji-drive528/fullarc_j8.log`／`~/workspace/fullarc/arcJ8/events.jsonl`；
  完成狀態見回報（若未完成，B-S3／B-K3／B-K4 已經由上述定點真玩覆蓋）。

## 檔案
- 工作副本 `~/workspace/linji-work528-j8`，分支 `v528-j8`
- `qa528/resync528_j8.py`（resync 腳本）、`qa528/drive528.py`（實機司機）
- `tests/test_j8_528_static.py`（新 test）
- 證據：`~/workspace/linji-drive528/drive528.json`、`~/workspace/linji-drive528/shots/`、
  `~/workspace/linji-drive528/suite528_j8_resync.txt`
