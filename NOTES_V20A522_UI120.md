# NOTES_V20A522_UI120 — 35c 摺位 JS 票 1（border-aware 對齊）

版本：v522（第一百二十輪，實裝票，唔係覆核輪）
基線：main `a9cb5fa5`（v521，零 code 改動輪）
分支：`v522-awd403-border-aware`（工作副本 `~/workspace/linji-work522`）
評估：`~/workspace/linji-ui-audit-2026-11-24by/JS_ASSESS518.md`（§1 函數現況、§2 改法、§3 影響範圍、§4 風險 R1–R7、§6 驗收 A1–A7）
探針：`~/workspace/linji-ui-audit-2026-11-24by/probe35c_522run.py`（三樣本 × baseline/fixed/mt0 × 844/682）、`probe35c_522_a5.py`、`probe35c_522_a5_08b.py`；量度 JSON＋截圖喺 `probe35c_522/`。

## 1. 改咗乜（index.html 1 檔，34 insertions、5 deletions）

### 1a. `awd403FoldAndHint()`（L29870–29949；實改 L29906–29949 收集段＋迭代迴圈）

前：
```js
if(r404.height > 0 && !(r404.height > 40 && r404.width < 24)) lines404.push(r404);
...
const hit404 = lines404.find(r404 => (r404.top + shift404) < fold - 1 && (r404.bottom + shift404) > fold + 1);
shift404 = Math.min(64, fold - hit404.top + 1);
```
後：
```js
if(!(r404.height > 0 && !(r404.height > 40 && r404.width < 24))) continue;
/* v522：border-aware——hit 行命中後，沿 pe404 向上搵最近的有框祖先
   （border-top-style 唔係 none 且 border-top-width > 0，getComputedStyle 驗；
   仲要 border-bottom-width > 0——淨係得頂邊係分隔線（例如 .np214-caption 嘅 1px
   實線，圖說兩行可以喺摺位中間分開，唔使成個圖說移落摺位下面），有齊頂＋底邊
   先係盒（psr-weak62 四邊虛線＋底色）。只認「框頂離行頂 ≤12px」的近框
   （psr-weak62 係 7px：padding-top 6＋border 1）；effectiveTop = 框 border-box 頂。
   唔可以一路行到 .paper-sheet／.np214-page——紙邊離行頂以百計 px，會衝爆 64px cap。
   底緣用 max(行底, 框底)：框夠高嗰陣，摺位可以喺行與行之間切穿個框（例如圖說少一行，
   框頂 ~705，冇任何文字行跨摺位，但框本身橫跨摺位）——淨係認行會漏咗呢個 case。 */
let eff404 = r404.top, bot404 = r404.bottom, box404 = false;
try{
  let anc404 = pe404;
  while(anc404 && anc404 !== scope404 && anc404 !== sheet){
    const cs404 = getComputedStyle(anc404);
    const bw404 = parseFloat(cs404.borderTopWidth || "0");
    const bbw404 = parseFloat(cs404.borderBottomWidth || "0");
    if(cs404.borderTopStyle !== "none" && bw404 > 0 && bbw404 > 0){
      const br404 = anc404.getBoundingClientRect();
      if(br404.top <= r404.top && (r404.top - br404.top) <= 12){ eff404 = br404.top; bot404 = Math.max(r404.bottom, br404.bottom); box404 = true; }
      break; /* 只認最近的有框祖先，再遠一定更遠 */
    }
    anc404 = anc404.parentElement;
  }
}catch(_e404b){}
lines404.push({ t: r404.top, b: bot404, e: eff404, box: box404 });
...
const hit404 = lines404.find(r404 => (r404.e + shift404) < fold - 1 && (r404.b + shift404) > fold + 1);
shift404 = Math.min(64, fold - hit404.e + (hit404.box ? 8 : 1));
```

### 1b. L9564：`margin-top:32px` → **36px**（保留＋收窄論證，見 §5）

### 1c. 冇郁嘅嘢
- `fold408Align`（L29926，全 modal 共用）、`align403ScrollEdges`、收集段骨架、重置邏輯、`_fold417` 重跑機制、提示插入邏輯、64px cap——全部原封不動。
- 冇改任何 UI 文案（唔使 grep 釘字串）。
- 冇改 SAVE key／softRev／產品 `?v=`。

## 2. 根因（已證實）

`.psr-weak62`（L827）：`border:1px dashed`＋`padding-top:6px`，框 border-box 頂比第一行文字頂高 7px。舊 JS 只認文字行：影藝獎樣本框第一行行頂 730.5，hit 測試要 top < 730（fold 731 − 1），±1px 容差 miss，shift 0，框實切 7.5px（v521 真缺陷，截圖見 §6）。

## 3. 探針樣本（Playwright 實駕，viewport 390×844 dsf 2，另覆 390×682）

摺位＝`#modal-inner` 底緣；dist＝摺位 − 框頂（正數＝被切；負數＝框頂喺摺位之下）；cut＝有文字元素俾摺位橫切。

| 樣本 | 典禮／條件 | baseline（v521 檔） | 修後（mt36 檔） |
|---|---|---|---|
| S1 std | 廣告賞，1 廣告殺青，入圍最佳廣告男主角 | 框頂 740.9、dist −9.9、cut 空、shift 0、紙頂 89 | 框頂 744.9、dist −13.9、cut 空、shift 0、紙頂 89（同 baseline 完全一致） |
| S2 film2 | 影藝獎，2 電影殺青，入圍最佳男主角 | 框頂 **723.5、dist +7.5、cut=[psr-weak62]**、shift 0——v521 真缺陷 | 框頂 **739、dist −8.0**、cut 空、shift **11.48**、紙頂 100.5（baseline 89，跌 11.5px ≤15） |
| S3 rec1 | 金碟夜，1 唱片殺青，入圍最佳新人獎／男歌手（類別抽籤隨機） | 框頂 825.3、dist −94.3、shift 6.89、紙頂 95.9；圖說 `<B>` 714.6–749 橫跨摺位（行級：摺位落喺兩行之間，正常摺位行為） | 框頂 829.3（+4 係 mt36）、dist −98.3、**shift 6.89（同 baseline 完全一致）**、紙頂 95.9（跌 0） |

## 4. 圖說誤認事件（本票最大發現，初版修法已推翻）

- 初版規則「任何 border-top 喺 12px 內就當框」誤認 `.paper-sheet .np214-caption`（L5178–5181：`border-top:1px solid #1a1a1a`＋`padding-top:4px`，圖說頂幼線）：金碟夜樣本圖說第一行行頂 707.71，figcaption 頂 702.71（差 5.0px ≤12px），boxFound=true、effectiveTop 702.71、clearance +8，首輪 shift 即 36.28px（baseline 6.89），紙頂跌 29.4px，**超 A4 上限 15px**。
- 修法：有框祖先必須同時有 `border-top-width > 0` **同** `border-bottom-width > 0`——淨頂邊係分隔線（圖說頂線），有齊頂＋底邊先係盒（psr-weak62 四邊虛線＋底色）。頂邊分隔線嘅祖先唔 break，繼續向上搵（walk-up 只喺搵到完整框嗰陣先 break）。
- 修後 S3 返晒 baseline（shift 6.89、紙頂 95.9），S2 仍達 dist −8.0。教訓：border-aware 唔可以淨認頂邊；分隔線同盒要結構區分（頂＋底邊）。

## 5. 偏離評估 §2 嘅兩點（有實測理據）

1. **Clearance 唔係劃一 +8**：評估 §2.3 原文公式係 `fold − effectiveTop + 8`。劃一 +8 經證實會令圖說兩行嗰類密行級聯（上一行再成 hit 行，紙多移 ~24px，A4 紙頂超 15px）——金碟夜初版 36.28px shift 就係證據。現行：**有框嗰行先 +8，無框沿用 +1**（舊行頂目標已證實穩定）。
2. **L9564 保留 36px（唔係刪除）**：影藝獎樣本要補 shift 15.5px 先達摺位下 8px，紙頂跌 15.5px、超 A4 上限 15px；margin 36px 將框預先墊高 4px，JS 只須補 11.5px。捲到底間距 32→36px 仍係分段感。A2 mt0 證明（見 §6）已證 JS 本身頂得住，36px 係為咗 A4 紙頂上限，唔係兜底——兩重修正有明確分工，唔係靜默疊加。

## 6. 驗收 A1–A7 逐項證據

- **A1（P1 頂，摺位下 ≥8px、cut 空、兩 viewport）✓**
  - 844：S1 dist −13.9、S2 −8.0（剛好達標）、S3 −98.3，cut 全部空（S3 圖說 `<B>` 元素級旗標同 baseline 一致，行級正常）。
  - 682：摺位係 569（唔係 731——摺位隨 viewport 縮放，評估 A1 寫 731 係以 844 為準；682 按當屏摺位量）。S1 框頂 690.8、dist −121.8、cut 空、shift 0；S2 框頂 684.7、dist −115.7、cut 空、shift 11.25。全部達標。
  - 目視對照：baseline film2 P1 截圖見框頂虛線喺摺位上被切（虛線喺「↑ 向上滑動」提示上邊緣露出）；修後首屏乾淨，masthead→大標→副文→相片→圖說→cat490 完整收尾，框完全喺摺位之下。
- **A2（≥3 樣本，L9564 還原 0 證 JS 本身頂得住）✓**
  - mt0 檔案版量度：S1 框頂 739、dist −8.0、shift 23.09；S2 框頂 739、dist −8.0、shift 40.48；S3 框頂 800.3、dist −69.3、shift 6.89。三樣本框全部達 dist ≤ −8，JS 本身頂得住。
  - 邊界註記：mt0 下 S1／S2 嘅 cat490 末行行框底恰好 732.0（摺位 731＋1px 容差邊界），元素級 cut 旗標有佢，但字形本身完整（行高 24px、字 13.5px，字形底約 727）——同 baseline 金碟夜圖說同一類 ±1px 容差邊界行為，唔係新缺陷。檔案版（mt36）唔出現呢個邊界（S1 shift 0、S2 shift 11.48，cat490 底 703）。
- **A3（P1 底／P2 頂／底同改前一致、cut 空）✓**
  - P2 頂／底：三樣本 headline2／subhead／factbox 座標同 baseline 逐 0.1px 相同，scrollH 相同——P2 完全唔郁。
  - P1 底：三樣本 switchrow／頁腳／「第二版 →」掣完整，scrollH 差 ≤2px；S1／S2 P1 底截圖目視同 baseline 一致（相片、圖說、弱框、引言、何生金句、同屆提名、頁腳、「收下這晚」齊全）。
  - 註：P1 底量度有 25px section-top 數字差異（S1 baseline −343 vs 修後 −317.9），但 scrollH 只差 2px、截圖目視一致——屬捲動時序量度噪聲，唔係版面差異。
- **A4（摺位唔郁、shift ≤64px、紙頂唔低過改前多 15px）✓**
  - modal 底 828、摺位 731 恒定（三樣本、兩 viewport 皆然；682 摺位 569 係 viewport 縮放，唔係摺位郁咗）。
  - shift：S1 0、S2 11.48、S3 6.89（844）；682：S1 0、S2 11.25——全部 ≤64px cap。
  - 紙頂跌幅：S1 0、S2 11.5px、S3 0——全部 ≤15px。
- **A5（回歸五屏：等級唔跌、摺位唔切行）✓**
  - 09_board、board_detail_calc、33_ending_summary：同 shots518／v521 代表集 **SHA-256 byte-identical**。
  - 27_dayres_01：同一屏（昨日結算／演技訓練・1月3日），內容差異係遊戲本身隨機——訓練加成 +7／+12 vs +6／+9、結語文案唔同、本輪多咗「課堂小插曲」隨機事件；版式、摺位 cut 空。唔係回歸。
  - 08_loc_panel：同一面板（星河電視台・九龍塘，沈卓衡，四張行動卡齊全）；sidecar 文字框對照 dx 0、dy ≤2px（2px 係底行巧遇列高度差）；唯一內容差異係底行「今日巧遇」——v521 係「已遇見葉敏芝」，本輪探針為壓住隨機巧遇（starDay／romDay triggered:99）先截到面板本身，故顯示「今日未有巧遇」。巧遇 NPC 抽籤本身每輪唔同，byte-identical 本來做唔到。唔係回歸。
  - 守衛證明：五屏 `.awd-result396` 數目全部 0——改動函數喺佢哋身上行到守衛即 return。註：`typeof awd403FoldAndHint` 由 page evaluate 睇係 `undefined`（成個 script 包喺 wrapper 入面，唔係 window global），所以唔可以直接由外部呼叫做前後對照；守衛證明靠 nAwd=0＋函數頭三行代碼（已讀）＋三屏 byte-identical。
  - 附帶：10_gig_detail／board_detail_calc 摺位量度有「預計播出」行元素級旗標（摺位 699.7 橫切該行框）——同 v521 baseline byte-identical，係 pre-existing 行為（可捲內容底行貼摺位），唔係本票引入。
- **A6（靜態測試＋suite）**
  - 三個靜態測試全過（修後重跑兩次）：`test_awards207_static.py` TOTAL FAIL 0；`test_awards62_static.py` ALL PASS；`test_newspaper214_award_static.py` RESULT PASS。
  - 全套 suite：見下 §7。
- **A7（L9564 去留）✓：保留，32→36px**，理據見 §5 第 2 點。

## 7. 全套 suite

- 第一跑（未 resync）：**TOTAL PASS 432 FAIL 17**——6 項新增 FAIL 全部係行號釘漂移（見下），唔係功能回歸。
- 新增 FAIL：`test_gift185_static`（總行數鏈）、`test_rom159_static`（3 釘行＋全佳行）、`test_rom176_static`（4 釘行）、`test_tang171_static`／`test_tang173_static`（總行數鏈＋openLoc DEF 行）、`test_travel114_static`（FREE／COUNT 釘行 36 處）——全部喺插入點 L29906 之後，＋29 行漂移。
- Resync：`qa522/resync522.py`（跟 v517 做法：difflib 映射＋內容逐字核實純漂移＋手算段 shift 交叉核對；段 shift：≤29905 ＋0，≥29907 ＋29；L9564 同行替換淨 0）。改咗 6 個測試檔：總行數鏈追加 ＋v522 +29（== 56926 → == 56955）；rom159 33183→33212、34109→34138、33964→33993、全佳 0-based 33210→33239；rom176 49274→49303、49633→49662、51347→51376、51539→51568；tang171／173 DEF lines[51493]→[51522]；travel114 DEF_LINE 51494→51523、WRAPPER_LINE 37197→37226、FREE／COUNT 集合重寫（<29906 唔郁，≥29906 ＋29）。6 檔 resync 後逐個重跑全過。
- 第二跑（resync 後）：**TOTAL PASS 438 FAIL 11**——回到基線。11 FAIL 全部係已知 pre-existing：slot50 logic／static、wrap38 logic／static、flash51、soft_tip_111_restore、start53、weave43、weave44、weave49、wf5_87。**零新增 FAIL。**
- 證據：`~/workspace/linji-ui-audit-2026-11-24by/suite522_final.txt`。`qa296/derive296.json` 跑完已還原，唔入版。
- 主檔：5,651,063 字節，低上限 5,726,915 字節 75,852 字節。

## 8. 玩家合理性判斷

- 修後首屏（尤其影藝獎）讀落係完整一版報紙，喺段落位收尾，唔再見到被切一半嘅虛線框——自然。
- 紙頂跌幅最大 11.5px（影藝獎），首屏唔見大片空白；捲到底間距 32→36px，肉眼唔覺。
- 操作唔變：摺位、提示、切頁、收掣全部原樣；P2 零變動。
- 副作用：只影響含 `.awd-result396` 嘅頒獎結果紙（全檔唯一生成點 L39672）；其他 modal 守衛即 return，A5 三屏 byte-identical 證實。

## 9. 教訓（記低，唔好重犯）

1. **border-aware 唔可以淨認頂邊**：分隔線（淨頂邊）同盒（頂＋底邊）要結構區分，否則圖說呢類兩行文字會成個被推落摺位下面，多移 ~29px。修法：要求 `border-bottom-width > 0`。
2. **劃一 +8 clearance 會級聯**：密行（圖說兩行）上一行再成 hit 行，紙多移 ~24px。修法：有框先 +8、無框 +1。
3. **mt0 證明要用檔案版量度**：注入試驗會高估（v517 教訓）；今次 mt0 係直接改檔再跑探針，數字作準。
4. **A5 08 屏要壓住隨機巧遇先截到面板本身**：`starDay`／`romDay` 設 `triggered:99`；settle 條件要查埋 `#modal` 可見性同 `#enc79-overlay`，淨查 `#mask` 會誤判（巧遇 overlay 唔經 mask）。
5. **27 日結訓練加成＋小插曲係隨機**：回歸對照要認版式唔認數字。
6. **探針直接呼叫唔到包喺 wrapper 入面嘅函數**：`awd403FoldAndHint` 唔係 window global，守衛證明靠 nAwd=0＋讀 code＋byte-identical。
