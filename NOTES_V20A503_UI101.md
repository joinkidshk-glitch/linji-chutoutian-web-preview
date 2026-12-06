# v503 UI101（第一百零一輪）

## 修正
- 地圖：標籤四邊夾實（框內緣 ≥6px，實作 pad 8px 吸收字體沉降差異，deCollide 收尾 clamp 為最終權威，字體就緒後重定位）；未開始／額度用完地名籤與會場籤共用禁用紙色 `#E8E1D3`、地名 `#51483B`、次行 `#62584A`、圖釘 opacity .65 且 saturate(0)；「目前位置」2px 深色描邊；會場籤 13/16px、次行 12/15px、「典禮日開放」11/14px `#745638`。
- 等消息卡：獲聘機率段與簽約金句分段，日期獨立一行，掣高與留白收斂。
- 病假卡：正文四句分段；無錢版只改「餘下行程」→「的行程」避免拆行；兩掣日數／收費／復工日對齊。
- 休息日結：訓練片改 `object-fit:contain` 完整入框不裁切。
- 結局：三掣列 gap 14px、margin-top 24px、左右 padding 8px、bottom padding 32px；傳聞右內距 30px、`line-break:strict`＋`word-break:normal` 修正右溢，關鍵詞組以 keep452 整組不拆行（影藝獎最佳男主／配角提名、天王接班、都有你份喇、出事等）。傳聞原文與 focus 框保留。
- E7 評核：遮罩選擇器提高權重後實際生效 rgba(32,24,18,.58)；背景分頁去邊框／陰影、opacity .08；正文與「第二年年尾」不變。
- 通告板：清單與固定底欄分層（清單 gap 8px、清單去遮罩；漸隱改套清單容器底 12px，捲到底 board-end503 收起）；對齊以第一張越界卡為界，靜止底邊落在卡間空帶，底欄掣字不被漸隱橫過。

## GPT 方案對照與偏差
- 地圖、等消息、病假、結局、E7、通告板方案（gpt503_plan_map.txt／gpt503_plan_other.txt）全採納。
- 偏差：訓練片鏡中倒影對應屬資產偏差，UI 只防裁切放大，不宣稱倒影已修正。
- 首評後補修：傳聞折行拆詞（提名／有你份等）為本輪 `word-break:normal` 引入，補 keep452 詞組後重評結局簇。

## 驗證
- Suite：TOTAL PASS 438 FAIL 11（11 項穩定 pre-existing）；行號釘 resync（qa503/resync503.py，CSS +30，舊行號 ≥9878 全 +30，逐釘核實純漂移）。
- 完整性：CANONICAL 146 MISSING 0、DISTINCT 146、計分 145（86b 非計分）、狀態斷言全過、回歸集 16 齊全。
- 幾何：paperTopRange 0、人物高差 0（geometry503 after ASSERT_OK）；洩漏掃描 0 hits；孤行掃描 2 項為背景層文字。
- Probe：地圖三態標籤四邊違規 0；通告板靜止空帶 15.7px、半截卡 0；結局傳聞右距最小 31px；E7 遮罩 rgba(32,24,18,.58)、背景分頁陰影 none。
- GPT：首評 A26／B119／C0；傳聞拆詞修復後重評結局簇，定案 A38／B107／C0，淨 +1；改動屏真升 14、真跌 10，未改屏升 4、跌 7 屬波動。
- 證據：~/workspace/linji-ui-audit-2026-11-24by/（SELF_REVIEW503.md、PREDICT503.md、gpt503_split.json、reps503_integrity.json、geometry503_after.json、suite503_final.txt、probe503_rest_run7.log、probe503_run2.log）。
