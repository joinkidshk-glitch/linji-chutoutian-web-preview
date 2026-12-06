# NOTES V20A495 — UI 第九十三輪

基線 v494（main d4c2140a，suite 438/11，GPT 計分分母 145 個不同畫面 A17/B128/C0）。

## 修復重點
- 結局遮罩根因修復：`#mask.on:has(.ending375-sheet)` 補 `!important`，.94 加深真正生效（探針 computed rgba(12,8,4,0.94)），背景數字不再與結局紙搶眼。
- 捲讀提示去重：短確認紙不出 paper-hint493；商店 hint471 建立時即 hidden；`.ending466-band` 加入 modal 清理名單；人情／人脈提示統一「向上滑動查看其餘內容」。
- 外露路徑封閉：discoverNote 套用 boardNotePlayerOk 過濾；era 季節後備改「當季」；STORY_TITLE_SOFT 補 N18「上岸路」、N19「賭枱邊」。
- 文字紀律：狀態標籤「就嚟到期」全域改「即將到期」；玩家面「瞓覺」改「睡覺」；巧遇旁白改香港書面語；芬姐 sub 改「片場消息」；大排檔旁白改「收工後，阿偉在大排檔的長桌旁坐下」；教學句改「符合條件的通告，可即時報名試鏡」，教學講者「系統」不再渲染。
- 入口與確認去重：設定屏刪重複說明；存檔覆蓋改「勾選上方方格後」；禮品店入口改「查看禮物／禮物與售價」；地點訓練卡改「報名後可在此練習」。
- 版面收緊：作品卡「詳情 ›」貼底對齊加深；人情債狀態標籤與「去還」入卡頭同行；記數簿人氣獨立成行並刪註腳重複句；日結四項數值改兩欄；快進說明交代自由日停下；手帳底漸隱收短收淺；通告卡頂圖釘留白、檔期欄右側留白可折行、推介標籤避圖釘、通告板底部捲動留白加大；額度規則句降次層；整理面板收緊；「查看詳情」pill 加強。
- 大排檔場景圖：新增 `assets/story/locs/bg_wf4_dpd495.jpg`，`wf4_ev_day25` 改指新圖。

## 驗證
- 完整性門檻：canonical 146 missing 0、distinct 146、dup 0、state assert fails 0、計分分母 145（86b 非計分探針）；用戶回歸集 16 齊全。完整性修正：v423_25_21/22 以抑制巧遇種子重截；rom_he_tail 改截 HE 結算後進度頁作尾段狀態（定義修正，非 UI 進步）。
- 幾何：三態 paperTopRange 0、人物高差 0.0（430×932 與 390×844）。
- 探針：probe495 P4 反覆開關 3 次 paper=1、visible≤1；P1 注入 `.ending466-band` 後開新彈窗 band=0；結局遮罩 alpha 0.94。
- Suite：438 PASS / 11 FAIL（穩定 pre-existing：slot50 logic/static、wrap38 logic/static、flash51、soft_tip_111、start53、weave43/44/49、wf5_87）；行號釘 resync（qa495/resync495.py）逐字核實，qa296/derive296.json 還原不入版。
- GPT：首評 A32/B113/C0，淨 +15；首評無 C，無需 C 複評。升 23／跌 8 以 hash 拆分：改動屏真升 20、真跌 4（淨 +16）；未改屏重評波動升 3、跌 4（淨 −1）。

## 偏差記錄
- 預判命中：結局遮罩真正生效後多張結局屏回升；09_board／board398_organize／17_ledger／rom_he_tail 仍 B。
- 預判偏差：改動屏仍有 4 屏真跌（05_map_studio、27_dayres_03、27_dayres_05、gap_slot_manage_overwrite_confirm），屬本輪改動後 GPT 轉挑分隔點、結算卡密度、背景提示重複與覆蓋確認層級，下一輪跟進。
- 不為追分推翻裁決：鞋部不露出、立繪白邊、人物 55–60%、focus 框、傳聞講法、報紙標題字級取捨均保留。
