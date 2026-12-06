# v498 UI96 NOTES

基線 v497 `01a35dc2`，suite 438／11，GPT 145 計分屏 A25／B120／C0。本輪處理 v497 真跌 31 屏。

## 改動
- 背景無字化：結局、日結、試鏡確認、教學彈窗開啟時，背景地圖／手帳／地點面板文字改 `color:transparent`（連 `-webkit-text-fill-color`），保留紙邊、卡框、頁縫輪廓；不用全黑遮罩，前景紙卡聚焦、背景脈絡保留。
- 教學：首步文案加「本步先按「下一步」。」；聚光改單圈（保留教學層金圈，目標掣 `box-shadow:none`）。
- 通告欄：展開排序與篩選時隱藏板頭狀態行，排序／媒介狀態只在面板出現一次；面板間距收緊；底欄 padding 收緊（量度高 54px）；列表底邊 12px 漸隱。
- 詳情：檔期虛線移除；續讀提示改置中獨立列；casting 返回掣改 1px 單線降層。
- 地點：額度句改實底深字；負責人名牌與立繪留 8px 距；有負責人時簡介寬收窄；遠觀卡改「背景在場」，前文「今日未有可觸發巧遇」，遠觀句不再寫另一地點。
- 確認／結算文案：劇情確認後果句不再重複「確定後」；試鏡確認改「試鏡日期為 X（今日）· 全日。」＋「該日原定行程將改為試鏡。」；日結限制句只講「今日不能出發。」；等消息卡收短至兩段正文（保留成數句）。
- 日結標籤：壓力改標「壓力變化」；休息日結改行同一 ledger 格式。
- 其他：覆蓋核對欄與掣拉近；地圖行程行高 1.45；結局尾頁字級／行距放鬆、掣底留距。

## 測試
- 行號釘 resync 兩輪（qa498/resync498.py、resync498b.py），總行數 56549→56591（+42），錨點逐字核實純漂移。
- 全套 suite：TOTAL PASS 438 FAIL 11（11 項為基線 pre-existing FAIL）；`qa296/derive296.json` 已還原不入版。
- 不改 SAVE key／softRev／產品 `?v=`／結局門檻／頒獎贏線 0.875／經濟數字。

## UI 檢視
- 完整性門檻：canonical 146、missing 0、distinct 146、dup 0、state assert fails 0、計分 145（86b 非計分探針）、用戶回歸集 16 齊；三態幾何 paperTopRange 0、人物高差 0。
- GPT 首評即定案（C0，無需複評）：A39／B106／C0，較 v497 淨 +14。改動屏 120：真升 24、真跌 9；未改屏 25：升 4、跌 5（波動）。v497 真跌 31 屏：升 16、同級 15、再跌 0。v497 真升 7 屏：守住 3（25_training_loc、43f_phone_fail_call、review_e7_trigger），跌 4（12_notebook_progress、32b_intel_detail、v423_25_03_map_pin_commit、detail_390x844；detail_390 屬焦點環裁決保留，12／32b 屬 GPT 轉挑其他彈窗背景字，留待下輪）。
- 證據：`~/workspace/linji-ui-audit-2026-11-24by/`（gpt498_split.json、SELF_REVIEW498.md、PREDICT498.md、check_reps498_run2.log、geometry498_run.log、suite498_run2.txt）。
