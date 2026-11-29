# v435 UI36（第三十六輪）

基線：v434（main ce4d3abb）。處理 GPT_PLAN434 點名六項。

## 修改
1. 週日格露出一角：根源係 fold408Schedule() 將跨折位嘅行推落折位之下（量度：inline margin-top 42.64px，週日 top＝notebook bottom，peek 0px）。改為週日跨折位唔推；再收窄鎖定模式句至一行、日格 padding/gap、提示籤邊距、貼紙尺寸，週日成格入鏡（bottom 715 ≤ nbBottom 717，390×844）。
2. 「行程已定」印章縮細降重：24→19px、52→44px 高、3→2px double、letter-spacing .32→.22em、opacity .93→.82；短屏 20→17px。頂部狀態句已交代已定＋下一步，印章唔再同佢爭重量。
3. 捲動提示籤降字重去框：700→400、刪虛線框同底色，純文字提示唔再似掣。
4. 通告板卡要求欄欄名「要求」→「門檻」，唔再同內容「演技要求 31」重複。
5. 刪印章下級別字（gt-seal-lab430 span＋變數＋CSS 一併刪，唔留死 code）。
6. 鎖定日詳情標題補「（只可查閱）」，捲落詳情區都就地交代點解撳唔到。
7. 「確定本週行程」掣名加 nowrap，唔拆行。

## 驗證
- 代表集：REPS_CANONICAL 105 屏逐屏核對，MISSING 0；scan ISSUES 0。
- 旁白／對白統一回歸：三視口（390×844、430×707、430×932）框底 8.1px、旁白同紙質框無名牌、長旁白捲動不截字。
- v433 四項真玩修復抽查：地圖「確認本週行程」掣（map-confirm-plan433）、缺圖後備（setHomeAwi433 重掛 onerror）code 在位；本輪未改相關路徑，suite 基線不變。
- Suite：435 PASS／10 FAIL，10 項全屬穩定 pre-existing（flash51、slot50、soft_tip_111、start53、weave43、weave44、weave49、wf5_87、wrap38_static、wrap38_logic）。行號釘漂移以 qa435/resync435.py（difflib 映射＋人手核實重複行）重寫。
- GPT-6.2-sol second opinion：105 屏全 B（A0／C0），未全 A；C0 無需修後重評。GPT 仍挑：印章缺級別說明、底部印章紅框仍搶眼、捲動提示偏弱／重複、板卡片酬與預期日薪重量同排序說明未對齊、篩選板頭偏擠、鎖定詳情「行程工具」俾底欄截半、「外出機會剩 0 日」意思要猜、詳情「可報名試鏡」紅印似掣。預判命中／漏判見審計目錄 PREDICT435.md，下一輪候選見 GPT_PLAN435.md。

## 範圍紀律
只改 UI／呈現層同文案連貫；玩法、數值、結局條件（v432 新梯同常數）、SAVE key、softRev、產品 ?v= 全未郁；source 年份未手改。
