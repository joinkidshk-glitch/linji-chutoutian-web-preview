# NOTES_V20A528_J2 — 第五波「回報與高潮」J2：結局總結頁「三年數字」＋回望摘要行

基線：常駐 clone main `14703643`（v527 已落地，suite 457／11）。工作副本 `~/workspace/linji-work528-j2`、分支 `v528-j2`（接手重派：上一手工人建好副本後被 runtime 執行風險檢查攔截；統籌已核實係例行本地工作誤判，副本乾淨，HEAD 14703643，直接沿用，開工再核實 `git log`／`git status` 無異樣）。
主檔：5,822,367 字節／59,166 行 → **5,828,878 字節／59,249 行（淨 +6,511 字節／+83 行）**。上限重訂 +100,000 → 5,926,915 由 H0 票另行處理，本票無郁上限常數；現低上限 98,037 字節。
票面估算約 1,100–2,000 字節；實際 +6,511 字節，主因係新函數＋行內註釋（已收短說明註釋一次，省約 200 字節；其餘為必要 code＋中文註釋，3 字節／字）。

## 改動（只做呢票）

### 1. 新純函數 `endingThreeYear528(st, rec)`（`endingSummaryHtml410` 之前）
唯讀彙總，唔改判定／SAVE／計數器：
- 殺青：`careerStats95Of`（總數＋分媒介）。
- 擔正：`leadStats229Of`（SPEC 2.9 窄定義，唔讀舊闊口徑 `leadByMedium`）。
- 獎項：逐格掃 `S.awardsLog`，同獎項頁口徑（won／nominated 按 categories 計；獎名經 `awardsAwardLabel525`，查唔到用「獎項紀錄」兜底，同獎項頁一致）。`end95Awards` 只回總數（每屆贏格數），唔夠逐格計數，所以直接掃 log——`endingAwardFact` 同款做法，唔改 helper。
- 代表作：作品牆 `worksWallEntries59()` 聲望最高一作，同分取最近殺青；作品牆無名作嗰陣跌返 `wrapHistory` 最高聲望一作（`work59WorkOf`／`work59YearOf` 解題名／年份）；零殺青 → `rep = null`，唔出呢行，唔估。
- 錢：優先讀快照 `rec.moneyAtEnd`；舊檔無快照先讀 live `S.money`；兩者都無先唔出呢行。

### 2. 總結頁「三年數字」一段（`endingSummaryHtml410`，聲望／信用行之後）
```
三年數字
殺青 N 部（電影 a · 電視劇 b · 唱片 c · 綜藝 d · 廣告 e）   ← 只列非零媒介
獎項：得獎 X 格 · 入圍 Y 格——影藝獎・最佳男主角、台慶・最佳男配角……
  （零入圍：獎項：未曾入圍）
擔正 M 次（電影 a · 電視劇 b · 唱片 c · 綜藝主持 d · 廣告 e）
代表作：《片名》 · 媒介 · 年份   ← 零殺青唔出
埋單存款 $X   ← 快照優先，舊檔 live 兜底，無則唔出
```
七圍終值唔加（總結頁唔係查數嘅地方）。

### 3. 回望摘要行
- 兩個寫入點（`ending410ResolvePresent410` 正常埋單、`conseq61PresentForcedEnding` 強制 E7）喺 `endingInserts410` 之後存 `S.ending410.lookback528 = inserts[0]`（正常路無 inserts 先取 `gaps95[0]`；強制 E7 無 gaps95 欄，淨取 inserts 首行）。後續 `saveQ()`（favorDisplay 嗰個）已覆蓋寫入。
- 兩個寫入點同加 `moneyAtEnd: (Number(S.money)||0)` 快照欄（新欄位，唔改 SAVE key 語義；舊檔讀唔到 → renderer 跌返 live `S.money`）。
- Renderer：`look528` 為空嗰陣行為同舊版完全一致（淨 gaps95）；有 `look528` 嗰陣，「回望三年」段首加摘要行，之後先係 gaps95 各行。強制 E7 舊版無 gaps95 所以無回望段，而家有摘要行先有回望段。

### 紅線核對
- 唔改結局門檻／梯次、頒獎贏線、金額／扣款週次、SAVE key、年份 source。
- `endingAwardFact`／`endingFavorDisplay525`／`careerStats95Of`／`end95Awards`／`leadStats229Of` 只讀唔改；無新設計數器；無改 SAVE。
- 逐格靜態對照 `endingCareerScene410` 嘅 `switch(c)` 分支（E7 另有 `earlyEnd` 分支）：本票只係 renderer 讀數＋兩個寫入點加欄，唔郁任何分支。

## 單元抽驗（Node，直接抽 `endingThreeYear528` 驗 6 個 case）
- C1 零殺青＋快照錢：total 0、rep null、money 5000、wins／noms 0。
- C2 豐富態：total 5、wins 2、noms 1、wonNames「影藝獎・最佳男主角｜台慶・最佳男配角」、leadTotal 4、rep 取同分最高聲望最近殺青（戲王之王，1991）、money 123456。
- C3 舊檔無快照 → live 錢 12345。C4 兩者皆無 → money null（唔出錢行）。C5 作品牆空 → wrapHistory 兜底（散工戲，1992）。C6 零殺青 → rep null。
全部 PASS（`/tmp/j2_unit.js`，臨時檔，唔入版）。

## Suite
- 第一跑 TOTAL **PASS 447 FAIL 21**：11 項 pre-existing（slot50×2、wrap38×2、flash51、soft_tip_111、start53、weave43／44／49、wf5_87）＋ poster85／ux68（舊上限漂移，票面已預期）＋ **8 項行號釘漂移**（gift185／rom159／rom176／tang152／tang171／tang173／text125／travel114——同 v527 首次合併嗰 8 檔一樣，全部係 +83 行移位，內容逐字相同）。
- Resync：`qa528-j2/resync528_j2.py`（照 `qa527/resync527_final.py` pattern：每釘內容搜尋求真行＋對 HEAD 逐字核實純漂移先寫檔；寫檔單次掃描 dict 查表；travel114 用 difflib 映射）。對位：19193–23613 區間釘 +80，其後釘 +83，18887 之前唔郁；總行數 59166→59249（`html.count("\n")`），openLoc DEF 53523→53606，WRAPPER 38753→38836，FREE 44／COUNT 13 全部 difflib 對位內容相同。
- 第二跑 TOTAL **PASS 455 FAIL 13**（11 pre-existing＋poster85＋ux68）。`qa296/derive296.json` 兩跑後都已 `git checkout --` 還原，唔入版。
- poster85／ux68 兩檔 FAIL 原因：主檔 5,828,878 已超出舊上限 5,826,915（超 1,963 字節）——票面已預期嘅舊上限漂移；H0 票重訂上限 +100,000（→5,926,915）之後恢復 headroom 98,037 字節。統籌合併嗰陣留意 H0＋J2 嘅先後次序。

## 實駕驗收（已完成）
- **E1 全程零播種真玩**：重用 v522 全程 driver（`~/workspace/j2-play528/`，port 8931，直接 serve 工作副本）。中途 driver 被 runtime 重啟殺過兩次（day 56、day 866；無 traceback，profile 完整），每次 `resume` 續跑。終點 **day 1096（1993-01-01），E1「天王接班・留下來的人」**，N1–N17 全 done（N6F 路線），`pageErr=0 consoleErr=0`，sick 0 日。終值：聲望 402、信用 521、雙軌 923、錢 $49,780、殺青 92、擔正 film2／tv4／music2／variety5／ad1、獎 4 屆。E1 十閘全 pass（fame≥70、credit≥65、dual≥350、negTags≤1、awardWins≥1、五媒介擔正、spine 全 done）。證據：`~/workspace/j2-play528/ending_final.json`、`driver.log` FINAL 行、截圖 `shots/d1096_ending_*.png`。
- **總結頁實拍**（`shots/d1096_ending_三年埋單手帳總結.png` 及捲到底版）：
  ```
  三年數字
  殺青 92 部（電影 12 · 電視劇 44 · 唱片 7 · 綜藝 23 · 廣告 6）
  獎項：得獎 4 格 · 入圍 6 格——星河台慶・年度頒獎夜・最佳男配角、星河台慶・年度頒獎夜・最佳司儀、維港影藝獎・最佳男主角、星河台慶・年度頒獎夜・最佳司儀
  擔正 14 次（電影 2 · 電視劇 4 · 唱片 2 · 綜藝主持 5 · 廣告 1）
  代表作：《香江銀禧》 · 電視劇 · 1992 年
  埋單存款 $49,780
  ```
  回望三年段：先出 `lookback528` 摘要（「這三年，與你交情最深的那個，是張子駿——…」），再出 gaps95（「三年前你站在佈景後面等一句對白；…」）——次序同票面一致。
- **逐項對帳（獨立重算，唔信 renderer 自己講）**：probe（`~/workspace/j2-play528/j2_probe.py`，同一 profile 重開兩次）直接讀 live `S`，再用 Python 獨立計：
  - 殺青：`wrapHistory` 92 條，分媒介 電影 12／電視劇 44／唱片通告 7／綜藝 23／廣告 6——逐字對得上。
  - 獎項：`awardsLog` 12 屆 17 格，outcome 分佈 won 4／nominated 6／gallery 7；得獎 4 格（1992 台慶男配角、1991 台慶最佳司儀、1991 影藝獎最佳男主角、1990 台慶最佳司儀，log 新→舊次序同渲染一致）、入圍 6 格（淨 nominated，gallery 7 格正確剔走）。同獎項頁口徑一致：day 882 獎項頁實拍「得獎 3 項 · 入圍 4 項 · 觀禮 4 屆」，按當時已賽屆數重算吻合（won 3、nominated 4、gallery 屆數 4；1992 金碟夜嗰屆喺截圖嗰刻未開）。
  - 擔正：`wrapHistory` roleScale 逐條數——film_lead_big×2、tv_lead_long×4、music_lead×2、variety_host_lead×5、ad_lead×1，共 14；同 driver 獨立 leadBy（film2／tv4／music2／variety5／ad1）一致。注意：`leadStats229Of` 係 SPEC 2.9 窄定義（roleScale＋roleLabel 雙條件，替身唔計），同我手算嘅 roleScale 數法結果相同。
  - 代表作：有名作品 73 部之中聲望最高係《香江銀禧》fame 64（電視劇、1992），次高《銀禧同歡夜》62——渲染正確，無估。
  - 錢：快照 `S.ending410.moneyAtEnd` 49780；兩次重開 × 載入／開總結頁共 4 次讀數全部係 live `S.money` 49780——結局後重開數字穩定，snapshot 同 live 一致（鎖定後日子唔行，理論＋實證都穩）。
  - `lookback528` 已寫入 `S.ending410`（probe 讀到全文），舊檔無此欄先空字串，唔估。
- **零殺青 E0／E7 邊界探針**（`~/workspace/j2-play528/j2_zero2_probe.py`，用 E1 profile 嘅副本 `profile_zero`，真實 profile 無郁）：先將存檔 `wrapHistory`／`awardsLog` 清零、`ending410.career` 改 E0，再由頭載入，總結頁渲染為：
  ```
  殺青 0 部
  獎項：未曾入圍
  擔正 0 次
  埋單存款 $49,780
  ```
  **代表作行無出** ✓。教訓（已驗證）：第一次探針淨清 `wrapHistory`／`awardsLog`，殺青同擔正仍然顯示 92／14——因為 `careerStats95Of`／`leadStats229Of` 優先讀累計計數器（`S.careerStats95`／`S.leadStats229`），唔係即場由 history 衍生。真正零殺青局從來唔會建立呢兩個計數器（首次殺青先種子），所以探針要連計數器一併刪除先 faithful；刪除後三數歸零，證明 derive 路徑正確。**呢個亦係 J2 設計正確嘅旁證：總結頁讀嘅係同結局梯同一套真相來源（計數器＋logs），唔會同判定數字打架。**第一次探針方法錯誤嘅中間結果唔係 bug，已用正確探針覆蓋；舊探針檔 `j2_zero_probe.py`（in-page mutation，modal 已預先渲染，方法無效）留喺 run 目錄做反面教材，唔入版。

## 跟進／注意
- `endingThreeYear528` 讀 `worksWallEntries59()`（全域 `S`）：總結頁 renderer 喺瀏覽器環境先有齊，抽取環境（無 S／無 GIGS）有 try／catch 兜底回 null，唔會爆 renderer。
- 代表作同分取最近殺青（`>` 嚴格大於，先入者勝；entries 係殺青次序，首項最新）。
- 獎名清單用 `displayName・label`（同獎項頁「典禮名 · 獎名」寫法）；觀禮（gallery）格唔計入贏／入圍。
