# NOTES_V20A528_J6 — v528 J6 殺青報紙 N1／N2／N5／N4

基線：main `14703643`（v527 已落地，suite 457／11；index.html 59166 行、5,822,367 字節）。
本票改動：index.html +39 行淨增（59205 行、5,826,053 字節）、3 個測試檔；
上限常數唔郁（H0 已重訂，另一副本，未合併）。

## 接手狀態

上一手工人做到一半結束時無交回報；統籌核實副本 HEAD 14703643、分支 v528-j6，
未提交改動 4 檔＋未追蹤 `qa131/shots528j6/`（25 張截圖）全部保留續用，冇還原、冇重 clone。
核實結果：未提交 diff 全部喺票範圍內（N1／N2／N5／N4 四項，見下），無偏離、無掂禁區。

## 修法（全部由上一手實作，本手核實＋補測試＋suite＋commit）

- **N1 無相補版**：`renderMorningPaperHtml` 第一版，無相（`!headImg`）＋非世界事件
  （`!e.worldId`）嗰陣，插入現成第二版廣告格 `np214Page2Ads214()`（星光卡拉 OK＋
  金龍茶餐廳）；有相／世界事件唔郁。測試 `test_newspaper214_wrap_logic.js`
  F04 改釘「冇短訊嗰陣廣告提前到第一版」，加 F04b「有相嗰陣第一版唔出廣告」；
  `test_newspaper214_wrap_static.py` S19 呼叫次數 2→3（定義＋第一版＋第二版）。
- **N2 steady rumor 變體池**：`newspaperWrapFaceLines` steady 版 rumor 尾句由逐字
  「場記話佢跟得齊。」改做 `_dekV35` hash 定版變體池 4 款（原句留做池內一款；
  無角色版 3 款）；spotlight 版下面照舊覆寫，唔受影響。`test_weave49_logic.js`
  逐字釘改釘「固定前綴＋池內一款尾句＋軌跡筆記」，加 6 款作品至少 2 款尾句斷言。
  rumorEcho 數據管／欄位／測試原封不動（禁區，冇接入、冇刪除）。
- **N5 晨報頭條防溢出**：`headClass216` 改按渲染後字數定級——`esc()` 會將「阿偉」
  換成「陳偉翔」（＋1 字），舊寫法按原文計會險過紙邊；首段（不換行整組）13–16 字
  降到 16px（`.np214-headline5`）、≥17 字降到 14px（`.np214-headline6`），
  並補 `.red` 變體；無分段長標題（純中文可逐字斷行）唔郁。
- **N4 晨報首屏對齊**：`presentDueMorningPaper` 加開場回頂——首幀 rAF＋1300／2100ms
  各歸零一次，只限未有人手捲動（wheel／touchmove／keydown 設旗）且仍處底端嗰陣；
  另修 `align403ScrollEdges` 誤判：`scrollTop==0` 唔再當「捲到底」
 （初開內容未定高，`scrollHeight` 細過 `clientHeight+4` 會誤判而將成版捲到底；
  改為 `scrollTop>2` 先計）。

## 驗收（上一手實駕截圖，本手逐張核實與 diff 一致後重用，冇重做）

- 殺青 3 次：`fix2_390x844_paper1/2/3.png`——首屏報頭在頂、聲望行＋大標＋小檔案
  齊全，無大片空白，廣告格補版（星光卡拉 OK 見屏）；base 版
  `base_390x844_paper1/2/3.png` 對照為修前（空白／捲底）。
- 最長片名：`fix2_390x844_long1/long2.png`＋`fix2_430x932_long1/long2.png`——
  《賀歲大鑊：廟街兄弟》及《時裝雜誌護膚品宣傳平面模特兒》兩種闊度首屏無切字。
- N4 探針：`fixtop_scrollprobe.png`（回頂後報頭在頂）對照
  `noalign／nofold2／nohint／prereset／earlyreset／singlead／noads_scrollprobe.png`。
- N2：`test_weave49_logic.js` 49 passed, 0 failed（含 6 款作品至少 2 款尾句斷言；
  5 份連續殺青報紙 rumor 變體以此邏輯斷言覆蓋，rumor 文本本身唔喺報紙首屏顯示）。
- 針對測試全過：`test_weave49_logic.js` 49/0、
  `test_newspaper214_wrap_logic.js` RESULT PASS、
  `test_newspaper214_wrap_static.py` RESULT PASS。

## 全套 suite

`bash qa131/run_suite.sh <副本> qa131/suite528j6.out` → **TOTAL PASS 449 FAIL 19**
（基線 457／11；poster85／ux68 兩檔如預期一樣 PASS，冇出現舊上限漂移）。
重跑後已 `git checkout -- qa296/derive296.json` 還原，唔入版。

19 項 FAIL 分解（以乾淨 HEAD 14703643 臨時 worktree 逐檔覆跑對照）：
- 11 項基線 pre-existing FAIL（乾淨 HEAD 同樣 FAIL）：
  slot50_logic、wrap38_logic、flash51_static、slot50_static、
  soft_tip_111_restore、start53_static、weave43_static、weave44_static、
  weave49_static、wf5_87_static、wrap38_static。
- **8 項新增 FAIL，全部係行號釘純漂移**（本票 index.html 淨增 +39 行所致，
  逐項核實如下；**未擅自 resync，等統籌決定**）：
  - gift185_static：總行數釘（59166→59205）。
  - rom159_static：7 項全部「行號釘」（ROM159 block 頭／bumpRel／CMT_lan_commit 等）。
  - rom176_static：6 項全部「釘：… L…」行號釘。
  - tang152_static：2 項機制釘——TEXTFIX 錨行由 HEAD 19885 移到 19899，
    恰好 +14（＝L5111 CSS 插入行數），stub／TEXTFIX 程式碼本身一字未郁
    （本票 diff hunk 只在 L5111／L31199／L43758／L44844／L44996／L45094 一帶）。
  - tang171_static：總行數＋openLoc DEF 行零漂移釘。
  - tang173_static：總行數／openLoc DEF／L5356 同行／L5356 註解平衡——
    全部源於 L5111 插入 +14 行令 L5356 內容下移。
  - text125_static：pinned 行（15383／15700／22249）指向舊位，fallback 檢查
    搵唔到；同檔「TEXT125 標記恰好 3 個」PASS，證明播放器 3 處修法原封未郁。
  - travel114_static：FREE_LINES pinned 行與實際 openLoc 呼叫點錯位
    （+14 行漂移），UNACCOUNTED 行全部係已分類呼叫點。
  - 其餘非釘檢查（如 tang152 刪線 4 項、text125 標記數）全部 PASS，無功能回歸。

## Resync（v528 J6 收尾，統籌批准後執行）

方法：`qa528/resync528_j6.py`——先用 difflib（基線 14703643 → 本票版）
逐個釘行對位核實內容逐字相同（純漂移），全部核實先寫檔；寫檔用單次掃描
dict 查表（唔逐對 re.sub；重疊錨點已避開：text125 歷史註解 `ls[15382]` 留原樣，
只改實碼 `FALLBACK not in ls[15382]`；rom176 `line(20338)` 同行兩處一併計數）。
J6 插入點（舊行號）：L5111 CSS +14／L31199 align403 +3／L43758 rumor 池 +3／
L44844 廣告格 +6／L44996 +1／L45094 回頂 +12，淨 +39；段移位 +14／+17／+39
三檔，全部由 difflib 實量，唔係心算。

逐檔獨立核實結果（全部內容逐字相同，純漂移）：
- gift185_static：總行數釘 59166→59205。
- rom159_static：7 項——block 頭 34615→34632、bumpRel 12431→12445、
  CMT_lan_commit 35603→35620、StoryPlay 預備鉤 14888→14902、載入覆寫呼叫
  20340→20354、rom159SoMeetGate 35458→35475、全佳 idx 34642→34659。
- rom176_static：6 項——NPCS lan 10516→10530、載入點 20338→20352、
  block 起點 51280→51319、rom176ApplyGiftOverrides 51634→51673、
  addLocTalkGiftActs 53358→53397、openLoc 攔截 53573→53612。
- tang152_static：2 項——函數定義 lines()[20203]→[20217]、stub 呼叫
  lines()[20392]→[20406]；TEXTFIX 錨行舊 L19885→L19899（+14，內容係
  `/* ==== v20a55 TEXTFIX：玩家面文字清洗…` 一字未郁）。
- tang171_static：總行數 59166→59205、openLoc DEF lines[53522]→[53561]（行 53562）。
- tang173_static：總行數＋DEF 同 tang171；L5356 同行 lines[5511]→[5525]（8 處一併改），註解平衡。
- text125_static：ls[15382]→[15396]、ls[15699]→[15713]、ls[22248]→[22262]；
  報錯字串行號一併更新（15383→15397、15700→15714、22249→22263）。
- travel114_static：COUNT 13 項＋FREE 44 項＋DEF 53523→53562＋WRAPPER
  38753→38770，全部逐行核實含 openLoc( 且旗狀態不變；openLoc( 呼叫點總數
  63 處不變（J6 無新增／刪除呼叫點）。
- index.html 實裝零改動；ok() 名入面嘅歷史 L 號標籤一律唔郁。

重跑全套 suite：`bash qa131/run_suite.sh <副本> qa131/suite528j6_resync.out` →
**TOTAL PASS 457 FAIL 11**，FAIL 集合＝11 項穩定清單（slot50_logic、
wrap38_logic、flash51_static、slot50_static、soft_tip_111_restore、
start53_static、weave43_static、weave44_static、weave49_static、
wf5_87_static、wrap38_static），零新增 FAIL。重跑後已
`git checkout -- qa296/derive296.json` 還原，唔入版。

## 紅線／禁區核實

- 冇改結局門檻、頒獎贏線、金額、SAVE key、年份 source、newspaperPlayerRef 稱呼分級、
  cropBanner398、newspaperMediumFromGigType。
- rumorEcho：grep 核實數據管／欄位／測試零改動（diff 4 檔入面無 rumorEcho 行）。
- 冇合併、冇 push、冇改常駐 clone main、冇改 MEMORY.md。

## 檔案

- `index.html`（59205 行、5,826,053 字節）
- `tests/test_newspaper214_wrap_logic.js`、`tests/test_newspaper214_wrap_static.py`、
  `tests/test_weave49_logic.js`
- `qa131/shots528j6/`（25 張實駕截圖，上一手留低，本手核實重用）
- `qa131/suite528j6.out`（suite 記錄，未入版）
- `qa528/resync528_j6.py`（resync 腳本：difflib 對位＋單次掃描 dict 查表）
- `qa131/suite528j6_resync.out`（resync 後 suite 記錄：457／11，未入版）
