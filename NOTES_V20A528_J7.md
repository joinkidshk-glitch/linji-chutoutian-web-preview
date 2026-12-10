# NOTES_V20A528_J7 — 第五波「回報與高潮」J7：作品牆搜尋＋典禮揭曉

基線：常駐 clone main `14703643`（v527 已落地，suite 457／11）。主檔 `index.html`
5,822,367 字節 → **5,829,134 字節（+6,767）**。上限重訂 +100,000 → 5,926,915 由 H0 票
另行處理，本票冇郁上限常數；新主檔喺新上限內，低 97,781 字節。

## 做咗咩（W3／S3／S4／S6）

### (a) 作品牆片名搜尋框
- `worksWall526` 加 `q:""`；牆頂加 `<input type="search" data-works528-q>`（即時過濾，
  讀現成 `e.work`，唔使新數據；打字改 `q` 再重 render，之後還原 focus＋caret 去字尾）。
- 零結果文案分流：搜尋／得獎／媒介各有寫法。

### (b) 「其他」掣
- 牆頂補 `chip526("other","其他")`（`typeOf526` 嘅 `other` 桶本身已有計數，之前淨係冇掣）。

### (c) 「得獎」篩選
- 新 helper `worksWallWonTitles528()`：唯讀 `S.awardsLog`（`categories[].repTitle`＋
  `outcome==="won"`），唔改存檔。牆頂加「得獎 N」掣（toggle，`data-works526-won`）。

### (d) 「？」卡獎項名小字
- `buildCardsData208` 每張卡帶 `cat`（當格 label）；`cardsInnerHtmlFor208` 出
  `data-cat528`；CSS `.awd63-card:not(.show)[data-cat528]::after{content:attr(data-cat528)...}`
  卡底金色小字。揭曉（`.show`）後規則失效，得主金籤（`.win::after`）照舊；邊格未知、
  唔劇透得主。

### (e) 「只睇我入圍嗰格」跳格掣
- 舞台加 `.awd62-skipmine528`（跳過掣上方），只喺「有玩家格＋有非玩家格＋非觀禮／推辭」
  之夜出現。撳落去跳去下一格玩家格嘅 `catTitle` beat（`nextPlayerBeat528`；
  跳過嘅非玩家格 beats 唔播，結果卡照出）；冇下一格玩家格嗰陣自動收起；
  glamour 期間跟跳過掣一齊收起。`advance()` 每次轉 beat 同步掣顯隱。

### (f) 請柬獎項列改讀全晚表
- 入圍／得獎請柬唔再列 pack 抽格（1–2 格）：改讀 `awardsTruth525(pack).nightCats`，
  列「今晚獎項：〈全晚表，典禮播出次序〉」，玩家格加「（你競逐）」標記。
  `awardsTruth525`／`awardsAwardCopy525` 只讀唔改；`pickN` 抽格邏輯唔郁；
  truth 讀唔到（舊沙盒／合成 pack）先跌返 pack 舊寫法「你競逐的獎項：…」。
- **取代 v20a200 殘留**：該殘留釘住 nominee 請柬「淨列你爭嗰 2 格」，同本票 (f)
  直接衝突。更新兩檔測試以反映新行為（見下）。

### (g) 請柬／報紙／舞台語言統一（呈現層，唔郁數據）
- 新共用變量 `--np528-red:#b32020`（`:root`）；報頭名改用佢，舞台橫額
  `linear-gradient(180deg,var(--np528-red),#8f1a1a)`（金邊留低；字體早已係
  `var(--print363)`）。
- 請柬 eyebrow「頒獎禮」換成維港日報報頭元素（同結果報紙共用
  `.np214-masthead`／`.np214-name`／`.np214-eng`／`.np214-dateline` 規則，
  選擇器擴至 `.awd-sheet`）：名＋`VICTORIA HARBOUR DAILY`＋日期行
  （典禮夜日期經 `fmtNewspaperDate`，同結果報紙翌日日期同一寫法；
  右欄「娛樂快報 · 頒獎禮請柬」）。

## 測試釘檔更新（因 (f) 取代舊行為）
- `tests/test_awards192_logic.js`：N4 nominee 斷言改做全晚表 4 格（沙盒 fixture cat
  冇 outcome，故無「（你競逐）」標記；標記喺 J7 邏輯測驗）。
- `tests/test_awards200_static.py`：「今晚獎項：」字面由 1 次改 2 次（gallery＋nominee），
  另加 J7 斷言（invite 讀 `awardsTruth525`＋`nightCats`）。
- 新增 `tests/test_j7_works528_static.py`（29 項）＋`tests/test_j7_awards528_logic.js`
  （9 項，truth nightCats 4 格／玩家格 2 格／請柬全晚表＋報頭），兩檔齊晒；
  副本留喺 `qa528/`。

## 實駕（qa528/drive_j7.py，390×844 dsf 2，proxy 18081，port 8978）
**28／28 PASS，零 pageerror。** 播種：新遊戲後改 live S——5 部殺青作品（電影《梭哈》／
電視《歡樂街坊》／唱片《雨夜心聲》／廣告《凝脂》＋舞台劇《雷雨夜》）＋awardsLog 一筆
won（《梭哈》）；影藝獎 pack 經 `__awards.debugForceSeasonWindow` 建再將男配角＋男主角
兩格置為 nominated（其餘 gallery），經真實預約→到期→晚間播出流程。
- 搜尋「梭哈」即出唯一結果；「其他」掣＝全部減四類（《雷雨夜》1 部）；「得獎」只出《梭哈》。
- 導航列：搜尋行 1 行（35px）＋篩選行 2 行（66px：5＋2 掣）＋排序行 1 行（30px）——
  每組唔超過兩行，390px 無溢出（截圖 `j7_wall_all.png`）。
- 入圍 2 格之夜：開場撳跳格 → 第 1 格最佳男配角；行完再撳 → 跳過第 2／3 格，
  直落第 4 格最佳男主角；結果卡兩格玩家格齊晒（維港日報報紙）。
- 觀禮之夜無跳格掣；每格「？」卡有獎項名（`data-cat528`＋`::after` 實測內容一致）。
- 請柬→典禮→結果卡四連截圖：`j7_invite_nominee.png`／`j7_stage_open.png`／
  `j7_stage_jumped.png`／`j7_result_nominee.png`（＋觀禮 `j7_invite_gallery.png`／
  `j7_stage_gallery.png`／`j7_result_gallery.png`，牆 `j7_wall_*.png`）。

## 已知／注意
- 作品庫 65 部「作品」入面 `other` 類係 0 部（全部歸入電影／電視／唱片／廣告四類）；
  實駕嘅 other 樣本係後備路徑殺青紀錄（`gigId` 查唔到，`h.type="舞台劇"`），
  用嚟證明 `other` 桶＋掣本身行得通。
- 實駕 pack 係人手將兩格置為 nominated（S 得 1 部電影作品，門檻行照讀 S standing，
  會話「今年還差 2 部電影作品先夠入圍（現在 0/2）」——門檻行同測試 pack 唔一致係播種
  人為所致，唔係 J7 改動；請柬獎項列本身正確）。
- 實駕頭兩次失敗係 drive 腳本問題（作品頁未經 `enterHome` 開、手掣實體點擊被場景遮罩
  攔截、跳格撳得太遲錯過第 1 格），唔係遊戲問題；已修 drive（`__phase2.enterHome()`＋
  JS 直接點掣＋開場即撳跳格），第三次 28／28。
- 舞台兩側深色剪影人形係無 px 幀提名人嘅既有 fallback（中性剪影），唔係 J7 引入。

## 全套 suite（接手重派：2026-12-10 22:42 後重跑）
- `qa131/run_suite.sh . qa528/suite_j7.txt`：**TOTAL PASS 444 FAIL 26**（470 檔；基線 main 457／11＝468＋2 新 J7 檔）。
- **預期漂移 2 項**：`poster85`／`ux68`——主檔 5,829,134 字節已過舊上限 5,826,915（H0 新上限 5,926,915 喺另一副本，未合併入 main；本票冇郁上限常數）。
- **基線對照（/tmp/basecheck，pristine HEAD 14703643，淨係跑返 26 檔 FAIL）**：基線本身已經 FAIL 其中 16 檔（`slot50_logic`／`wrap38_logic`／`flash51`／`poster85`／`rom159`／`rom176`／`slot50_static`／`soft_tip_111_restore`／`start53`／`tang152`／`ux68`／`weave43`／`weave44`／`weave49`／`wf5_87`／`wrap38_static`）——即係話「11 項穩定 FAIL」呢個數字本身已經波動（v151 教訓：每次跑失敗項唔同），唔可以直接用 11 做分母。
- **J7 引入嘅新增 FAIL：10 檔（相對基線）**，全部係測試釘位漂移，唔係行為回歸——J7 淨加 44 行（60 插／16 刪），實駕 28／28 仍然有效：
  1. `gift185`／`tang171`／`tang173`：總行數釘 59166→實數 59210（＋44）。
  2. `tang171`／`tang173`：`openLoc` DEF 行釘 53523→實數 53567（＋44，全數插入點皆喺其前）；`tang173` 另釘 L5356 CSS 行→實數 L5359（＋3，749 ＋1／822 ＋2）。
  3. `travel114`：`FREE_LINES` 44 個釘行＋`DEF_LINE` 53523——分段漂移：＜21373 嗰 10 行各＋6；33763–37796 嗰 6 行各＋29（作品牆＋23）；51035 起各＋44；DEF＋44→53567。
  4. `text125`：三個釘行——`currentLine` 15383→15389（＋6）、`advance` 15700→15706（＋6）、`applyFamilySafeToNode` 22249→22278（＋29）；新行內容已核實係對應 fallback 行。
  5. `v396`／`v397`／`v398`：靜態 `<button` 總數釘 115→實數 117（＋2：得獎掣模板 `wonChip528`＋跳格掣模板 `skipmine528`；「其他」掣用現成 `chip526` 模板，零新字面）。
  6. `awards166`／`buttons197`：兩檔只係釘住字面 `'awd62-skip">跳過揭曉</button>' + "</div>" + glamHtml`，J7 (e) 喺中間插咗跳格掣三元式，字面唔再存在；行為冇變——跳過掣仍然喺 canvaswrap 入面、glamHtml 仍然喺閂標記之後（awards166 排序斷言嗰行仍然 PASS）。
- **按 brief「11 項穩定 FAIL 以外新增 FAIL 停低回報」：未 commit，等統籌決定。**建議跟進票：用 difflib 對位核實純漂移後 resync 上述 10 檔釘位（沿用 v398–v405／v525 既定 resync 做法，單次掃描 dict 查表，唔逐對 re.sub；awards166／buttons197 嗰兩句字面斷言要放寬容納可選跳格掣，唔係刪斷言）。resync 完成後重跑全套，預期 TOTAL 444＋10＝454 PASS／16 FAIL（基線波動集）。
- 還原：重跑後 `git checkout -- qa296/derive296.json`（未做，commit 前必須做）。

## resync（跟進收尾票，2026-12-10 23:47）
- 方法：`qa528/resync_j7.py`——difflib 對位 HEAD 14703643 → 工作版 index.html（淨 +44 行），每釘獨立核實內容逐字相同純漂移後先寫檔；寫檔單次掃描 dict 查表，唔逐對 re.sub（沿用 qa527/resync527_final.py 做法）。
- 核實結果（全部同工人診斷一致，逐項獨立重算，唔係照抄）：
  - 總行數 59166→59210；openLoc DEF 53523→53567；tang173 CSS 行（test 0-based lines[5511]）→lines[5514]，ok() 名 L5356→L5359。
  - travel114 FREE_LINES 44 行：＜21373 各 +6（10 行）、33763–37796 各 +29（6 行）、51035 起各 +44（28 行）；DEF_LINE 53523→53567。
  - text125：currentLine 15383→15389（ls[15388]）、advance 15700→15706（ls[15705]）、applyFamilySafe 22249→22278（ls[22277]），新行內容已核實係對應 fallback 行。
  - v396／v397／v398：靜態 `<button` 115→117（+2：得獎掣模板 wonChip528＋跳格掣模板 skipmine528，實數）。
  - awards166／buttons197：舊字面 `'awd62-skip">跳過揭曉</button>' + "</div>" + glamHtml` 已無（J7 (e) 插咗跳格掣三元式）；斷言放寬做 regex，容納可選跳格掣三元式，唔刪斷言；另加跳格掣模板在場斷言。核實：跳過掣仍喺 canvaswrap 入面、glamHtml 仍喺閂標記之後（awards166 排序斷言照舊 PASS）。
  - awards166 額外發現：inner_block 窗 700 字唔夠——跳格掣三元式推後 `+ glamHtml` 到 rel 818，排序斷言本身都 FAIL；窗擴到 900 字。
  - travel114 額外發現（工人診斷漏咗）：COUNT_LINES 13 行＋WRAPPER_LINE 亦係同因漂移——COUNT 20927→20933（+6）、25232–38003 各 +29（8 行）、57432 起各 +44（4 行）；WRAPPER 38753→38782（+29）。COUNT 舊釘 12 行喺 suite 入面靜默 PASS（錯行一樣無旗），得 57432 一行 FAIL；DEF／WRAPPER 舊釘行根本無 openLoc( 行，檢查靜默唔執行。一併 resync；新 FREE 44 行全部帶旗、新 COUNT 13 行全部無旗、兩集無重疊。
- 10 檔逐個跑：全部 PASS（exit 0）。
- 全套 suite 重跑兩次（同一個工作版，唔郁 index.html）：
  - 第 1 次 `qa528/suite_j7_resync.txt`：**TOTAL PASS 432 FAIL 38**——FAIL 集＝基線 16＋22 項額外 .py 靜態測試（tang169／target74／taxi148／terms57／text125／text55／titles162／ui105／ui108／ui128a1–6／ui131b1–4／ui132／ui133／ui135）。22 項逐個直接跑全部 PASS（exit 0、零 FAIL），resync 冇郁過佢哋，係 v151 已記錄嘅 suite 波動（同 repo 連續跑、失敗項每次唔同、全部 .py）；當時機上另有 J4／J8 等兄弟副本 Playwright 在跑，load 6+、記憶體 ~90%。
  - 第 2 次 `qa528/suite_j7_resync2.txt`：**TOTAL PASS 454 FAIL 16**——FAIL 集同工人接手前嘅基線 16 完全一致，22 項波動全部返 PASS；10 檔 resync 目標兩次全 PASS。
  - 最終 FAIL 16＝11 項穩定清單（slot50×2、wrap38×2、flash51、soft_tip_111、start53、weave43／44／49、wf5_87）＋poster85／ux68（預期：主檔過舊上限，H0 新上限喺另一副本未合併）＋rom159／rom176／tang152（工人 /tmp/basecheck 證實 pristine 基線本身已經 FAIL，唔係 J7 引入）。brief 要求嘅「FAIL 集合＝11 項」喺呢個副本做唔到——poster85／ux68 要等 H0 上限合併，rom159／176／tang152 係基線波動項；resync 範圍內（10 檔）已清零，無新增 J7 回歸。
- 還原：兩次重跑後 `git checkout -- qa296/derive296.json`（已做，唔入版）。

## 檔案
- `index.html`（+6,767 字節）
- `tests/test_j7_works528_static.py`、`tests/test_j7_awards528_logic.js`（新）
- `tests/test_awards192_logic.js`、`tests/test_awards200_static.py`（釘檔更新，見上）
- `qa528/drive_j7.py`、`qa528/shots_j7/*.png`、`qa528/suite_j7.txt`、`qa528/suite_j7_resync.txt`、`qa528/suite_j7_resync2.txt`、`qa528/resync_j7.py`、`qa528_j7_edit.py`
