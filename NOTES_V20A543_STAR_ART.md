# v543 五位紅星人物圖補齊

用戶 2026-12-19 批准開工。藍若曦、胡美琳、江詩盈、沈映雪、韓秀婷原本設計錨（`~/workspace/linji-poster-anchors/`，江／沈為用戶親自提供原本設計圖）直接摳圖，唔重畫、唔新設計。

## 新增檔（14）
- `assets/story/fullbody/{wu_meilam,kong_siying,shum_yingsuet,hon_sauting}_base.webp`：透明底全身摳圖（藍若曦已有 fullbody 八表情，唔重出）。
- `assets/story/era_stars/{lan_ruoxi,wu_meilam,kong_siying,shum_yingsuet,hon_sauting}_{stand,bust}_default.png`：864×1152 米底，跟現有 12 星規格；stand 腰上、bust 頭肩，由錨圖／藍全身圖裁出。
- bust smile／frown 唔出：現行 code 只讀 bust_default（stand 候補鏈後備）；SP_ERA_STEM 表情 bust 只覆蓋原 5 星，駱家聲先例亦只有 bust_default。唔出多餘檔。

## 接線（index.html）
- `ENC423_NO_ART` 清空：四星回復巧遇 presence／觸發／在場行，唔再出藝員資料卡／剪影。
- `DLG106_GAZE` 加四條（front、flipSafe=false，痣／分界／叉腰手唔翻）：對話舞台行透明全身圖。
- `dlg106ExprFor`：四星只有 base 表情，直接回 base，唔試表情缺檔 404。
- 人脈頁縮圖：冇 BUST109_EXTRA 鍵但已有 stand 嘅星行 stand 首圖，唔再塞中性剪影（剪影只留畀真缺圖）。

## 驗證
播種真玩 390×844：人脈頁五位已見面縮圖全真圖（藍 fullbody、其餘 stand 864×1152）；五位逐個播種在場入主場觸發巧遇，舞台全身圖正確載入（胡 397×1425／江 327×1278／沈 352×1313／韓 548×1401／藍 surprise），pageerror 0、零 404。證據 `~/workspace/linji-v543-evidence/SUMMARY.md`。

## 測試 resync
- 首跑 suite 445/32：21 項新 FAIL 全係釘數／釘行（GAZE 37→41、名冊 35→39、fullbody 261→265、真檔 236→240、配對 92→110、總行數 59914→59939、釘行 +25、資產豁免表清空、r296 base 斷言反轉），逐檔 resync 後逐個覆驗 PASS；身高比表補四鍵 1.00（同行加，零漂移）。
