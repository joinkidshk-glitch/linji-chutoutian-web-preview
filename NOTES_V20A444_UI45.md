# NOTES_V20A444_UI45 — UI 第四十五輪

基線 v443（fcb401f4，A0／B138／C0）。本輪按 GPT_PLAN444 四類 B 級共性扣分做呈現層改動，守住 138 屏不跌 C。

## 改動（全部呈現層）
- 抉擇卡面刪事後敘述預覽（effects.notes 不再上卡；按下後確認框照交代後果）。
- 抉擇語境行去重（場景已含標題時只出一段）；刪可見「請選擇」紙籤，改 role=group aria-label。
- 對白分頁末頁改「末頁 n/m」去翻頁箭嘴。
- 通告印章級別 caption 去「級別：」前綴，印章圖降裝飾（alt 空、aria-hidden）。
- 排序狀態行明示預期日薪口徑（片酬×成功率÷拍攝日數，與 boardExpCalc397 一致）。
- 出行額度改「出行已用 N/2」明示計算對象；地點簡介 word-break:keep-all 防拆詞。
- 頒獎典禮：單獎隱去冗餘進度；只剩一張未揭時提示改「點擊畫面揭曉」；字幕改「入圍名單 · 共 N 位」，獎名只留舞台牌。
- 標題屏次要掣改深啡霧底降視覺重量；立繪接地影加強（白邊原樣保留）。

## 驗證
- GPT second opinion 138 屏：A0／B138／C0，逐屏升 0、跌 0、同級 138。
- 用戶回歸集三屏硬斷言 ASSERT_OK；分母 138 MISSING 0。
- Suite：見審計目錄 suite444.txt（行號釘 resync qa444/resync444.py，淨 +5 行；rom159 全佳行、tang171/173 src.count 手動補，difflib 核實純漂移）。
- 證據：~/workspace/linji-ui-audit-2026-11-24ar/（ANALYSIS444、SELF_REVIEW444、PREDICT444、GPT_PLAN444、GRADE_COMPARE444、gpt444/）。
