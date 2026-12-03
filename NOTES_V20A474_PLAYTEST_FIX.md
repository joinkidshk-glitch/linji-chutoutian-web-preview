# v474 試玩修復票（顯示口徑八項）

基線：v473 `2a98565e`。範圍：只改顯示口徑，唔改任何門檻／結局判定／頒獎贏線 0.875／經濟數字／試鏡數值。顯示值一律讀判定函數或 snapshot，同源供應，UI 唔另計一套。語言：除對白外香港式書面語。SAVE key、softRev、產品 `?v=`、source 年份全部未郁。

## 逐項改動

1. **ID 對照信用顯示**：`resolveEnding410` snapshot 新增 `idWindow474`（實信用下限、對照信用 `counterCredit`、上限 `max(60, fame*0.9)`、負面印記）；稱號頁加「人氣身份」行，交代下限看實際信用、上限看對照信用，上限以一位小數精確顯示。順手修 `titles162` 內 `(T422.e1LeadFilm||2)` fallback 與常數 1 不一致的漂移，改讀常數（判定結果不變）。
2. **E4 守門警告**：新增 `e474FirstLeadWarning(gig)`，同源讀 `end229ClassifyLead` 與 `leadStats229Of(S)`，第一宗電影／電視擔正時回傳條件句「若獲聘並完成此通告，將失去靠曝光入格的資格：該格須未有電影或電視擔正。」(a) `openCastingNoticeDetail` ready 分支 confirm `bodyHtml` 尾加此句；(b) `favor158UseChannel` modal 加同一句；(c) 稱號頁加曝光行（自選廣告與綜藝宗數／月數，讀 snapshot）。
3. **E1 季節鏈後果警告**：`prog71GateItems` 時間項，節點屬 `SPINE95_REQUIRED` 且時間未到或窗口 30 日內截止時，時間句後加「；錯過此窗，將無法走完整條主線。」來源同源 `evalGate3Y`／`season371WindowDays`，唔寫死年份，唔重複加「主線期限」欄。可選的 `season371List` 預告期放寬未做（只做逐幕行，降低風險）。
4. **截格關係顯示**：snapshot 新增 `creditLead474`、`shares474`（電影／電視／唱片用 `share95`，自選綜藝用自選佔比，喜劇／動作片種佔比連樣本門檻）、`bestShare474`（判定函數內選最高，UI 只格式化）、`dutiesStrong474`。稱號頁加三行：信用領先（對 +30）、最高專長佔比連分母口徑、幕後職務對強幕後 4 宗／2 種／3 製作。`duty422ProgressText` 尾句同步補強門檻。
5. **情報站入口**：新增 `intel381Lock474()` 同源讀好感／月額；`mockAskDefs` cafe 分支唔再 filter 隱藏，鎖定時保留行動加鎖定態（「須達陸柏言好感 25（現 X）」／「本月名額已用，下月再來」），卡面半透明；`openLoc` 打聽 click 先攔截 toast 原因，唔彈確認框。
6. **人情總帳**：`renderDebtPane` 說明之前加總帳行，讀 `favorLedgerCounts()` 的 `settled`、`creditsHeld`，顯示「已還清 X 筆，持有債權 Y 筆，兩者合計 Z 筆」及方向提示（兌現令持有減少，靠人情脫困與江湖總量都受影響；還清令已還清增加，只對江湖總量有利，靠人情脫困只認持有）。唔直接數 `S.mockCredits.length`。
7. **頒獎湊桶提示**：`awards62Standing` 新增 `worksCount474`、`thisYearWorks474`（同源 `awards62YearWorks`／`awards62YearOf`）；`renderAwardsPane62` 歷史列表前加「下一屆湊桶」，兩行分開：入圍計數（近兩年）`wraps/wrapMin`（廣告 1／音樂 1／電影 2／電視 2）、計分桶 `worksCount/3`（其中本年 N 部）。入圍門檻唔寫成 3。
8. **武師班明示口徑**：`stamina422AudNote`、`train75ApplyLesson` 第 5 堂提示、通告詳情武師班行、`enrolledTrainItems` hint 統一講明「堂數是結局身份條件（5 堂成形），試鏡只看體能數值」，唔寫結局名，唔再暗示堂數令試鏡更穩。數值未改。

## 數字紀律口徑修訂記錄

稱號頁舊註解紀律「數字行唔准出玩家面」與本票「距離可自查」衝突。本票經用戶批准，數字照顯示；註解口徑同步修訂為：數字可出玩家面供自查，但須入完整句子交代口徑，齋列「仲差 N」式數字行仍唔准；數字讀 snapshot／判定常數，唔另計。

## 驗收證據

- 靜態測試：`test_titles162_static.py`、`test_v422_systems_static.py`、`test_progress71_static.py`、`test_awards62_static.py` 全部 PASS。
- Node 抽函數驗證（真函數抽取）：snapshot／稱號五行／E4 helper／武師班文案 18 PASS／0 FAIL；`awards62Standing` 欄位核對 8 PASS／0 FAIL（電視 wraps 3／wrapMin 2／桶 3／本年 2；廣告 wrapMin 1；電影桶 1／1）。
- Playwright 實駕（390×844 dsf 2，播種 localStorage）：稱號頁五行真出現且數字同 snapshot 一致；進度頁第 7 幕時間行真出現後果句；情報站鎖定卡顯示「須達陸柏言好感 25（現 0）」、點擊 toast 原因且無確認框、本月已用態正確；人情頁總帳「已還清 3 筆，持有債權 3 筆，兩者合計 6 筆」；頒獎頁下一屆湊桶兩行真出現；E4 確認框（《飛車追擊戰》男主角，電影擔正第一宗）真出現紅色條件句；favor158「用人情免試鏡」modal（武指渠道）真出現同一句；通告詳情武師班行真出現「結局身份條件須 5 堂」。
- 截圖：`~/workspace/linji-playtest-v460-2026-12-02/fix474_shots/`（01_titles_ladder、02c_e4_detail、02c_e4_confirm、02d_e4_favor_modal、03_progress、05a_intel_locked、05b_intel_toast、05c_intel_month_used、06_debt_total、07_awards_next、08_stamina_detail）。逐張目視判合理：資訊一眼明、無塞爆、無犧牲操作。
- 全套 suite：**TOTAL PASS 438 FAIL 11**，與基線一致（11 項穩定 pre-existing FAIL：slot50、wrap38、flash51、soft_tip_111、start53、weave43/44/49、wf5_87）。行號釘漂移逐個 resync（gift185、handbook156、rom159、rom176、tang152、tang171、tang173、text125、travel114），內容逐行核實純漂移。`qa296/derive296.json` 已還原，唔入版。

## 未做事項

- `season371List` 預告期放寬（第 3 項可選部分）：未做，只做逐幕後果行。
- UI-2（戲服閘 modal 裁切）、UI-3：已轉交 UI 循環，唔入本票。
