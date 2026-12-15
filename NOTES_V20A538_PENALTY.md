# v538 懲罰層施工（分支 v538-penalty，未合併、未 push、未真玩）

基線：線上 v536 main `4a291cc4`。量度依據：`~/workspace/linji-v538-evidence/REPORT.md`（擺爛 1990 雙軌 35 E7、慢熱年結 169／391／464、hea 254／405／475）。

## 常數前後（CONSEQ61_REVIEWS，live 核實後改）

| 年 | floor 前→後 | warnLine 前→後 | boundaryWeek |
|---|---|---|---|
| 1990 | 45→60 | 65→100 | 52 不變 |
| 1991 | 120→150 | 160→190 | 104 不變 |
| 1992 | 140→170 | 180→210 | 156 不變 |

warnLine 一律 floor+40。警告／評核／手帳總結／稱號頁文案全部讀 `R.floor`／`earlyEnd.floor` 動態值，grep 無寫死舊數玩家文案（只剩歷史註解）。

不變：E0 drift 安全線（1991 雙軌 45–119、對照聲望 ≤40、raw ≤45）、最終雙軌豁免口徑、E0／明確路線豁免 1992 floor（`ending361FloorExempt`）、病倒／破產欠費／壓力／門檻／贏線 0.875／E1 閘／金額／年份 source／SAVE key。1991 雙軌 120–149 非 drift 玩家由過關變 E7，屬懲罰層目標對象，矩陣已守。

## 違約信用 delta

- 既有路徑核實：`failShootOverdue` 原有 v378 信用扣減（高級／稀有 −5、其餘 −3、無上限），經 `S.industryCreditDelta` 入帳。
- v538 改為統一每宗 −3、三年累計上限 −12：`BREACH538 = {per:3, cap:12}`＋`breach538Apply(st)`（回傳本宗實扣，封頂時可為 0–2），仍經 `industryCreditDelta` 入帳＋`syncDualTracks`。高級通告由 −5 變 −3，屬本票定數（每宗 −3）嘅直接結果。
- 玩家可見：違約結算行寫明「業內信用 −3（違約累計已扣 X，三年上限 12）」；達上限寫明「業內信用今次不扣（違約累計扣減已達三年上限 12）」，香港書面語。
- 舊檔兼容：新計數欄 `S.breachCreditLost538`；新局 `fresh()` 預設 0，`normalizeSaveObj` 缺欄補 0。只扣 v538 之後發生嘅違約，唔追溯舊違約；SAVE key 不變。

## 矩陣測試

`tests/test_v538_logic.js`（入 suite）＋同內容 `qa538/test_v538_logic.js`：32 項全 PASS——三線邊界 59/60、149/150、169/170、warn 帶 99/100、189/190、209/210、drift 90／119 照過、120／135／149 非 drift 收場、fame 50 非 drift、dual 44 低過下限、違約 pens 3,3,3,3,0,0,0 累計 −12、舊檔無欄唔追溯、累計 10 只扣 2 封頂、文案／預設接線。

既有釘舊數測試已 resync 到新常數（conseq61／conseq61_1992／fix65／gate136／jan67／p361／r345／v394／v432／v534／years66，含邊界 dual 值跟新線移，意圖不變）。

## Suite

全套 `bash qa131/run_suite.sh ~/workspace/linji-work538 qa538/suite538_final.txt`：**TOTAL PASS 464 FAIL 11**（v536 基線 463/11＋新矩陣 1 檔）。11 FAIL 逐項同基線一致：slot50 logic/static、wrap38 logic/static、flash51、soft_tip_111、start53、weave43/44/49、wf5_87。首跑 457/18，額外 7 項（gift185／rom159／rom176／tang171／tang173／text125／travel114）為 +13 行釘行漂移，`qa538/resync538.py` difflib 映射逐字核實後重跑返基線；kwan151／tang152 覆驗 PASS。

`qa296/derive296.json` 為 suite 再生衍生檔，已還原、唔入版。

## Headroom

主檔 5,899,313→5,900,326 bytes（+1,013），cap 5,926,915 不變，headroom 27,602→26,589。

## 真玩驗收（三局零播種全達標，證據 ~/workspace/linji-v538-evidence/impl/）

- 擺爛局：1990 年結雙軌 35，floor 60 差 25，day 364 E7 收場；警告 day 336 起逐週升級、357 明示差 25。warnLine 升至 100 無令警告更早（窗口固定最後 4 週），差距數字更明顯。pageErr 0。
- 慢熱局：年結 200／393／終局 471，警告零出現，完整結局 E3 製片老闆，無誤傷。pageErr 0。
- hea 局：年結 248／410／終局 468，警告零出現，E3 製片老闆（v536 hea E3 大導演 475，同格變體隨機）。違約 1 宗觸發信用 −3，文案「違約累計已扣 3，三年上限 12」實機可見；封頂文案未覆蓋（矩陣守）。pageErr 0。
