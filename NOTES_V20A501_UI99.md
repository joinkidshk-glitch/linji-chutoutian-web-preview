# v501 UI 第九十九輪 NOTES

基線 v500 main `8a2472d5`，GPT A40／B105／C0，suite 438／11。

## 本輪修復
- 地圖底欄未確認態改「仍可點選地點探索」，額度數字只在頂欄出現一次。
- 成本文案：「報名會佔用 1 日行程」；試鏡確認代價先行；簽約卡「拍攝檔期 N 日」與簽約日分列。
- 週結限制句：「本週行程已結束，請先編排新一週行程。」
- 何生信任差額歸屬與底欄「試鏡門檻：」分標籤。
- 地點額度規則去重（有額度時不重述場內不扣）；用完態服務句改紙面左邊註記式；通告入口「查看通告欄（N）」。
- 地點行動區底緣漸隱只在可捲動未到底時出現，內容不捲動時紙面與底欄實接。
- 巧遇線索加標籤去引號，深色舞台收高。
- 結局遮罩 .68→.40（修復 specificity 被 paper-on 蓋過的失效規則），三掣 48px，紙面底板同色同圓角。
- 詳情片酬與簽約金左右並列，續讀提示加箭頭。

## 驗證
- 完整性：canonical 146、hash 去重 146 個不同畫面、計分 145、回歸集 16、狀態斷言全過；幾何三態 0px；洩漏掃描 0 hits；孤行掃描 2 項經核實為背景層文字。
- GPT：首評 A31／B114／C0，修復後重評受影響 38 屏，定案 A29／B116／C0。改動屏真升 8、真跌 20（結局遮罩減暗漣漪與 nitpick 轉挑為主），未改屏升 5 跌 4 屬波動。
- Suite：TOTAL PASS 438 FAIL 11（11 項 pre-existing）；行號釘 resync 見 qa501/resync501.py，逐行核實純漂移；qa296/derive296.json 已還原不入版。
- 未改 SAVE key／softRev／產品 ?v=／結局門檻／頒獎贏線／經濟數字。

證據：~/workspace/linji-ui-audit-2026-11-24by/（SELF_REVIEW501.md、PREDICT501.md、gpt501_split.json、reps501_integrity.json、geometry501_after.json、leakage501.json、orphan501.json、suite501_final.txt）。
