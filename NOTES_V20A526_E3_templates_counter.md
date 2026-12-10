# NOTES_V20A526_E3 — 模板首次／重複版＋終身計數器

- 版本：v526 E3（日常循環減負第三波）
- 工作副本：`~/workspace/linji-work526`，分支 `v526`，基底 HEAD `92ba7dc8`（E1＋E2 已入，suite 454／11）
- 施工單：`~/workspace/linji-player-ui-v526-prep-2026-12-10/SPEC.md` §E3 ＋ `part_B_templates_voice.md` B-01–B-08、B-11 ＋ `ANCHORS.md`「模板／計數器」一節
- 日期：2026-12-10（HKT）
- 證據：`~/workspace/linji-player-ui-v526-2026-12-10/qa526_E3/`（`probe_e3_logic.js`、`accept_e3.py`、`suite526_E3.txt`、截圖、`save_after_A.json`）

## 1. 做咗乜

### E3a — 終身計數器 `S.tpl526`（只供文案分支，唔參與任何判定／門檻／數值）

- 新欄（`fresh()` L21438）：`tpl526:{aud,hire,fail,dayEnd,accel,dayEndWeek,dayEndKey526,dayEndFullKey526}`；`S.aud91Log` 上限 12 不變；SAVE key `starVolunteer_map_v19w` 不變；`S.wrapHistory` 長度繼續作殺青數，唔另加計數器。
- Helper（L55871 `tpl526Get`、L55886 `tpl526Backfill526`）：缺欄補預設、抽出嚟跑嘅 stub S 唔拋錯。舊檔回填（冪等）：`fail`＝log 落選單數；`hire`＝max（log 獲聘，殺青＋拍攝中去重）；`aud`＝max（log＋等消息，hire＋fail＋等消息）；`dayEnd`／`accel` 無痕跡可衍生，由 0 起計（載入後首週／首次快進會再出一次完整版）。
- 計數點：
  - `aud`＋1：`aud91CreatePending`（L55955）push 後，`via!=="favor158"` 先計（人情免試鏡唔係試鏡，唔計；board＋排程 `job:` 兩路都經呢度）。
  - `hire`／`fail`＋1：`aud91PresentOne`（L56144）公佈嗰刻計，唔受 modal 點閂影響；人情直聘同樣係獲聘，照計。
  - `accel`＋1：`confirmWeekAccel` 真正出確認 modal 嗰陣。
  - `dayEnd`＋1：`dayEndContinueButtons`（L28340，三路日結卡共用掣列）。**去重**：同一 (week, dayIndex) 只計一次（見 §2）。

### E3b — 模板分支（首次完整版，其後短版；結果＋錢＋檔期／日期永遠保留）

| 位置 | 首次 | 其後短版 |
|---|---|---|
| 試鏡卡 `doAudition`（L56486） | 完整解釋（等候期間可做乜＋去邊查） | 只留 `等候期間可照常生活。`＋動態日期／等待句／機率行 |
| 通告詳情 pending 分支 `openCastingNoticeDetail`（L24837） | —（本身就係動態） | 改讀 `aud91PendingHint`／`aud91WaitLine525`（試鏡咗幾多日＋確實回音日）＋一句照常生活；取唔到 rec 跌返舊靜態文案 |
| 獲聘 `aud91PresentOne` | 來電句＋排期句（＋簽約日） | 只留結果＋錢＋檔期；`defer392` 留待下週例外照留一行 |
| 落選 `aud91PresentOne` | 何生來電句＋`audFailTutLine525` 教學句（本身只出一次） | 只留結果＋delta 行＋對手行＋日期 |
| 日結快進說明 `dayEndContinueButtons` | 每週首次完整版（自由日／殺青試鏡日分行列明） | 釘住短字串（`test_dayend189_logic` 一字不改）；病假版照舊 |
| 快進確認 `confirmWeekAccel` | 完整段落（先執行今日行程…共 N 日） | 只列 `<ul>` 清單 |
| 報紙 rumor `newspaperWrapFaceLines`（L43138） | steady 版逐字不變（`test_weave49_logic` 釘住） | spotlight 版加 hash 定版尾句變體池 3 款（副導企位／同組最遲走／場記一次過） |
| 報紙 p1 填充句 `renderMorningPaperHtml`（L44365 `_fill526`） | 按媒介＋季節輪換（電影／電視／廣告／樂壇 × 春夏秋冬；樂壇夏留原句；未知媒介跌返原句） | 欄頭＋class 不變 |

重用 v525 helper，冇重複造輪：`aud91WaitLine525`、`aud91PendingHint`、`applyWithReceipt525`（收據層，數字只讀）、`confirmSpendDay opts.costs`。v525 truth helper 只讀唔改。冇改結局門檻／梯次、人情口徑、頒獎贏線 0.875、經濟數字／金額／扣款週次、年份 source。

## 2. A2 雙建根因（實駕捉到，修咗）

- 現象：week 1 首張日結卡出咗 SHORT 版，`dayEnd` 計咗 2 次，`dayEndWeek` 已標 1。
- 根因：休息日結算建掣列兩次——resolver（L28972）預建 `btns`，然後 `presentRestSleepDayEnd`（L54890）再建一次；第一建嘅 LONG note 連掣列一齊被丟棄，第二建見同一週出 SHORT。兩建共用同一 `dayIndex`（卡面日期翌日已過），係同一呈現再建，唔係兩張卡。
- 修法（淨係改 E3  own code，唔郁 resolver 流程）：`dayEndContinueButtons` 以 `(week, dayIndex)` 做 key 去重——同一 key 只計一次（`dayEndKey526`），同一 key 第二建沿用首次嘅完整版（`dayEndFullKey526`）。`fresh()`／`tpl526Get`／`tpl526Backfill526` 補兩個 key 欄（預設 `""`）。
- 淨行數變化 0（58,461 行不變，resync 有效）；主檔 5,765,197 字節，上限 5,826,915，餘 61,718。
- 玩家視角：每週第一張見到嘅日結卡一定係完整版；重建唔會偷食旗。`ended` 週結卡本身無快進說明，唔受影響；無快進 link 嘅卡（週結／剩餘自動日 0 嘅殺青卡）照舊無 note——計數照計，因為佢哋係日結卡，只係無加速選項。

## 3. 驗收

### 3.1 邏輯探針 `probe_e3_logic.js`（抽真碼跑，stub 依賴）— 39／39 PASS

- 回填／冪等／`tpl526Get` 補預設／`aud91Log` 上限／SAVE key；
- 日結：首週 FULL → 同一張卡第二建沿用 FULL（唔重計）→ 同週下一張卡 SHORT → 新一週 FULL → 新一週自由日 FULL；
- 快進：首次完整＋計數 1 → 第二次只列清單＋計數 2；
- rumor：steady 逐字不變、spotlight ≥2 變體、仍以「幾搶眼」起首；
- 填充句 IIFE 抽真碼：電影夏／冬／春、電視冬／夏、樂壇夏留原句、樂壇冬、廣告全年同一句、未知媒介 null、預設句仍在模板；
- 通告詳情 pending 分支抽真碼：有 rec 出動態 hint（試鏡咗 2 日）＋何生會打嚟通知＋等待句、無舊靜態文案、有短版照常生活句；無 rec 跌返靜態文案。

### 3.2 Playwright 實駕 `accept_e3.py`（390×844，零播種為主）

- Phase A 零播種全程：**26／26 PASS**（2026-12-10 04:29 run）。A1 試鏡#1 FULL（手帳行＋日期，aud==1）；A2 日結#1 FULL（未排定的自由日）；A3 快進#1 FULL（accel==1）；A4 日結#2 SHORT（釘住字串，dayEnd≥2）；A5 快進#2 只列清單（accel==2）；A6 獲聘#1 FULL（來電句＋簽約金＋檔期，hire==1）／落選#1 FULL（引言，fail==1）——兩個 outcome 喺唔同 run 各自見過；A8 通告板 race 到達＋試鏡#2 SHORT（aud==2）。附截圖 `A*.png`。
- Phase B 播種重複版（存檔手術：複製 `save_after_A` 嘅 pending《梭哈》記錄，revealDay 設今日，計數預設 5；經真 UI 晨鏈揭曉）：**7／7 PASS**（04:34）。B1 獲聘重複 SHORT（無來電句，簽約金＋檔期保留，hire==6）；B2 落選重複 SHORT（無引言，聲望-2／壓力+10 保留，fail==6）。附 `B1_hire_repeat.png`、`B2_fail_repeat.png`。
  - 注意：重複落選卡全文無「冇你份」（引言係唯一出處），識別靠「何生來電＋片名＋delta＋日期」；舊 B2 檢查寫錯咗，已改。
- Phase C 實時報紙（由 `save_after_A` 起連續行 14 日，Jan 10→Jan 24）：**1／3**。C1 live filler ≥2 變體 FAIL（14 日只得 1 份有填充句嘅報紙：電影冬「賀歲檔將至」）；C2 live rumor ≥2 變體 FAIL（0 句）；C3（空真通過）。見 §4。
- 實駕發現（已修，全部係 driver 問題，唔係 game bug）：
  - `advance_to_map` 1.5s settle 錯過地圖空窗（＜1.5s）→ 改 300ms 緊密 polling，第一次見地圖空窗即回；
  - 晨鏈本身會推進日子，accel 取消後唔使經地圖開日——改為直行 `advance_to_dayend`，只有 `nomodal`（自由地圖日）先經地圖／手帳開日；A3c／A5c 誤導性檢查改為「日數有推進」；
  - 週結後玩家留喺手帳週計劃頁（`vhome`、無 modal）→ `advance_to_dayend`／`advance_to_map` 見閒置手帳撳「返回地圖」；
  - 新一週未確認（`S.homeEditable`）地圖主掣係「確認本週行程」唔係「過一日」→ `map_start_day` 補呢條路（手帳「確定本週行程」／警告 modal「照此編排」）；
  - 無快進 link 嘅日結卡（週結 ended 卡、剩餘自動日 0 嘅殺青卡）`is_dayend` 認唔到→ `advance_to_dayend` 記錄 `昨日結算` 出現，A6 檢查認埋呢個；
  - `map_start_day` 唔好信 `dd['btns']`（截到 30 個，pins 會逼走「過一日」）→ 直接 `d.click()`。

### 3.3 全套 suite — TOTAL PASS 454 FAIL 11（回到 E2 基線）

- `qa526_E3/suite526_E3.txt`。11 項 FAIL 同 E2 基線逐項相同（`test_flash51_static.py`、`test_slot50_logic.js`、`test_slot50_static.py`、`test_soft_tip_111_restore.py`、`test_start53_static.py`、`test_weave43_static.py`、`test_weave44_static.py`、`test_weave49_static.py`、`test_wf5_87_static.py`、`test_wrap38_logic.js`、`test_wrap38_static.py`），零新增。
- 7 個測試檔因 E3 淨 ＋110 行漂移要 resync（`qa526/resync526_E3.py`，單次掃描 dict 查表、逐字核實純漂移）：gift185（總行數鏈 ＋110）、rom159（4 針）、rom176（4 針）、tang171／tang173（總行數＋`openLoc` DEF）、text125（3 針）、travel114（`WRAPPER_LINE` 38244→38269 係 E2 腳本漏咗嘅一項，今次一併補返）。resync 後 7 檔逐個重跑 PASS。
- `qa296/derive296.json` suite 後還原，唔入版。
- 注意：第一次 suite 呼叫漏咗 `run_suite.sh <repo-root> <outfile>` 兩個參數，出咗個無效嘅 TOTAL；正確重跑後先係上面數字。唔好信無參數嗰次。

## 4. 未覆蓋／發現（交俾統籌／用戶決定）

1. **Rumor 尾句變體玩家未必見到（E3b rumor 嗰半，邏輯已驗、呈現未證實）。** 探針證明 `newspaperWrapFaceLines` spotlight 版確實出 ≥2 款尾句；但 14 日實駕無一份報紙 modal 出現 `聽講…` 段落。追 code：`rumor` 以 `rumorEcho` 掛喺報紙 edition／剪報度（18 處全係數據管道＋測試），`renderMorningPaperHtml`（L44259–44460）同 `renderClippingsPane` 並無渲染 `rumorEcho`。換言之，rumor 變體而家好可能係死數據——E3 之前已經係咁，唔係 E3 整壞嘅（steady 版同樣唔渲染）。要佢玩家見到，需要另外將 `rumorEcho` 接入報紙渲染（或者接受 rumor 變體只係數據層完整性，唔當玩家可見驗收）。**唔好將 probe 嘅 rumor PASS 講成「玩家見到兩個變體」。**
2. **Filler 實時只見 1 款。** 報紙本身稀疏（14 日只得 1 份有填充句嘅報紙；填充句只喺短 dek＋無相嗰陣出）。實時見到嘅 1 款（電影冬「賀歲檔將至」）確實係 E3b 輪換嘅產物（舊固定句係樂壇金碟夜），但 9 個媒介×季節組合嘅輪換只由探針（抽真碼 IIFE）覆蓋，唔係實時。
3. **通告詳情 pending 分支無真 UI 入口。** 通告板濾走已試鏡（`isGigConsumed`）、手帳 pending 行只係資訊、`doAudition` 唯一重開詳情嘅重複試鏡閘要經通告板先入到——所以呢個分支實時行唔到。C7／C8 由探針抽真碼覆蓋（有 rec 動態／無 rec 跌返靜態），唔係實時 UI。
4. **舊檔 `dayEnd`／`accel` 回填係 0。** 設計如此（無痕跡可衍生）；載入舊檔後首週／首次快進會再出一次完整版，之後短版。
5. **Phase C 嘅 C3 係空真通過**（rumors 係空集，`all()` 恆真），唔當證據。
6. **Suite 總數會波動**，今次重跑啱啱好回到基線；判斷回歸以「11 項穩定 FAIL 集合不變」為準，唔係淨睇 TOTAL。

## 5. 改動清單（commit 用）

- `index.html`：＋110 行淨（58,351→58,461 行；5,765,197 字節，低上限 61,718）。E3a 計數器＋helpers、E3b 8 個模板分支、A2 雙建去重（淨 0 行，行號不變）。
- `tests/`：7 檔 resync（純行號漂移，逐字核實）：`test_gift185_static.py`、`test_rom159_static.py`、`test_rom176_static.py`、`test_tang171_static.py`、`test_tang173_static.py`、`test_text125_static.py`、`test_travel114_static.py`。
- `qa526/resync526_E3.py`（新檔）：resync 腳本，附 `WRAPPER_LINE` 補丁。
- 本 NOTES：`NOTES_V20A526_E3_templates_counter.md`（工作副本根目錄）。
- 證據（工作副本以外）：`~/workspace/linji-player-ui-v526-2026-12-10/qa526_E3/`。

## 6. 錨點（最終行號，工作副本核實）

`fresh()` tpl526 L21438；`tpl526Get` L55871；`tpl526Backfill526` L55886；`dayEndContinueButtons` L28340（計數＋去重 L28344，note IIFE L28396）；`aud91CreatePending` L55955；`aud91PresentOne` L56144；`doAudition` L56486；`openCastingNoticeDetail` L24837（pending 分支 L24840–24857）；`newspaperWrapFaceLines` L43138（rumor 尾句池 L43218–43222）；填充句 `_fill526` L44365；`confirmWeekAccel` 約 L28116。SPEC 行號對 `f74e5c3e`，E1＋E2＋E3 漂移後以此為準。
