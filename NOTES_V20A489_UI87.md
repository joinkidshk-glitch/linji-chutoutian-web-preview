# NOTES V20A489 — UI 第八十七輪

基線 v488（main 37ec3664）。本輪逐屏處理 v488 改動屏跌 12 屏，並按代表集完整性修正升級評級門檻。

## 修改
- 教學第一步文案寫明「按『下一步』後，到通告欄看看有什麼工作」，玩家不用猜前往方法（content/tutorial_zh_HK.json）。
- 結局分段分隔線上下留白睇齊：grp 統一 margin-top 22px／padding-top 2px；尾段 last-child 覆蓋規則（margin-top:auto／padding-top:24px）改為同一節奏，量度覆核感情末句至分隔線由 3.1px 回復與其他段一致。
- SS 傳聞去除「嗰陣／今屆」時間衝突，保留條件句與提名。
- 回望負面紀錄句改為先講現有項數、再講稱號上限與後果。
- 通告欄：清單與底欄之間加分隔線、卡距統一、卡底留白；底掣離面板底邊留紙面。
- 地圖：額度用完地點籤退色（現址籤保持高亮）；會場籤改不透明紙底；額度提示首字離開虛線。
- 獲聘通知：結算口徑句改為「未標明結算時間的變動已即時計入」；「壓力 +N 代價」籤與數值加間隔。
- HE 尾段續玩提示：預告與操作說明拆成兩句。
- 行號釘 resync：index.html 淨 +8 行，8 檔測試釘行逐行核實純漂移（gift185、rom159、rom176、tang152、tang171、tang173、text125、travel114）。

## 代表集完整性
- 評級門檻升級：146 canonical 齊全之外逐張 SHA-256，完全相同即阻擋評級集；命名狀態加可見文字硬斷言，失敗只重截受影響狀態。
- 首輪檢查：不同畫面 133 張、重複組 12，評級集被阻擋；按根因重截未達命名狀態的畫面（手帳建議／成本／填滿、體能提示、E1 進度行、巧遇選擇、情報詳情、約人地點、感情線結果／HE 頁／HE 尾段、26_date_loc、33b 現行句）。
- 86b 登記為有意別名作非計分回歸探針，計分分母 145 個不同畫面（canonical 檔案 146 個）；最終檢查 DISTINCT_SCREENS 146、DUP_GROUPS 0、STATE_ASSERT_FAILS []。

## 驗證
- Suite：TOTAL PASS 438 FAIL 11（與基線一致，11 項穩定 pre-existing FAIL）。
- 幾何：三態紙頂差 0、人物高差 0px（geometry489 ASSERT_OK）。
- GPT 評級（145 個計分畫面）：A23／B122／C0。改動屏升 11（43f_phone_fail_call、end_SK、end_AK、end_E3_director、end_E4、end_E2、end_ID、end_E6_leave、end_E7_review1991、paper_full_p1、gap_bankruptcy_settlement）、跌 9（27_dayres_03、39_shoot_schedule、86c_rest_dayend_ended、loc_ad_adm、loc_tvb_kowloon、rom_he_tail、end_E0、end_E6_job、gap_settings_controls_state）；未改屏升 3 跌 7 屬重評波動。跌屏分類：覆蓋修正（rom_he_tail、86c）、GPT 誤判（end_E6_job 誤讀「你嗰陣」、gap_settings probe 口徑落差）、裁決保留（end_E0 焦點框、巧遇籤去卡框）、nitpick 轉挑（27 斜線詞組、39 代價語序、額度說明長度）。
- 結局屏四次複評 A 數擺動 15→24→17→23，屬重評波動；分母口徑與舊輪分開比較，不把去重變化講成進步。
- 證據：~/workspace/linji-ui-audit-2026-11-24by/（SELF_REVIEW489.md、PREDICT489.md、gpt489_split.json、suite489_final.txt、reps489_integrity.json）。
