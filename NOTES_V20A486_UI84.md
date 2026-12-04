# NOTES V20A486 UI84 — 第八十四輪 UI 打磨

基線 v485（main 27ce5ae4）。GPT 146 屏：A30／B116／C0（v485 A21／B125／C0，淨 +9）。

## 本輪修正（對應 v485 改動屏跌 10 屏）
- **05b 地圖確認行程**：後果先行——今日自由日「確認後，今日仍可到訪 N 處」，非自由日「確認後，今日行程即時執行」；預覽改「其後：」起頭。
- **11 手帳**：今日自由行動卡加主掣「外出前往地圖」（黏底，首屏完整可見）、標籤「今日可外出」、今日卡標題「今日安排 · 週X」、週摘要「本週尚餘 N 日自由行動（包括今日）」；今日可外出時睡覺降次掣；次導航三籤統一紙頁籤（等寬、當前籤 2px 底線、「進度」拆標題＋狀態兩行）。
- **38 抉擇確認**：亮帶根源經探針定位為手帳底部漸隱層 `.nb-fade440`（掛 body）洩漏到地圖／劇情畫面，加視圖守衛；確認卡開啟時摘要改純紙底＋收起貼紙；文案「你們日後會互相通報消息」「好感度將會上升」。
- **42／gap 存檔覆蓋**：加核對列「我已核對存檔位 N」（勾選先啟用危險掣）、遮罩加深＋6px 模糊、文案「原有存檔 · …」「新一局將取代原有存檔，原有進度無法復原。」；管理流程確認疊在存檔列表上（壓暗＋目標列描邊）。
- **86b 日結**：頂欄新一週未編排「須先編排行程」（計劃週戳判斷）、未開始行程「開始行程後可到訪」；日結限制句升至標題正下方；活動與結算日同列。
- **loc_tvb_kowloon**：額度卡次序「場內行動不扣額度。」→入場收據→「到訪額度用完後，仍可使用此處的服務。」；簡介改順。
- **rom_commit_offer**：赴約成本一句「赴約不耗天數 · 收費 $0」。
- **end_E0**：傳聞尾句收口。
- **評級中途 C 修復**：地點面板卡距收窄＋尾段留白，尾段標題首屏完整露出（v423_25_07／08）；未開始行程頂欄口徑（v423_25_01）。複評回 B，C 清零。
- **v423_25_21**：v485 跌因屬轉挑 nitpick，本輪無真缺陷證據，未改。

## 測試
- Suite：438 PASS／11 FAIL（穩定 pre-existing：slot50 logic/static、wrap38 logic/static、flash51、soft_tip_111、start53、weave43／44／49、wf5_87）。行號釘 resync：rom159／rom176／tang152／tang171／tang173／gift185／text125／travel114（difflib 映射逐行核實）；文案斷言跟新口徑更新（v400／v436／v437／v438／dayend202）。
- 幾何硬斷言：paperTopRange 0、人物高差 0px。分母 146 MISSING 0，用戶回歸集 16 MISSING 0。
- 證據：`~/workspace/linji-ui-audit-2026-11-24by/`（SELF_REVIEW486.md、PREDICT486.md、gpt486_split.json、suite486.txt）。

## 拆分（split486）
- 改動屏升 16：08_loc_panel、41_settings、43f_phone_fail_call、loc_tvb_kowloon、43_audition_after_accept、confirm_390x844、nb_locked_preselect、nb_locked_day_selected、end_SK、end_E3_director、end_E3_boss、end_E6_job、paper_full_p1_bottom、review_e7_trigger、gap_intel_list_scrolled、gap_slot_manage_overwrite_confirm。
- 改動屏跌 10：04_opening_story、11_notebook_plan、402_43b_wait_hired、86c_rest_dayend_ended、v423_25_02_loc_who_crisis、board_detail_calc、end_SS、end_CR、end_ID、gap_settings_controls_state（逐屏核實屬轉挑 nitpick／既有設計，11 外出掣黏底後複評仍 B）。
- 未改屏升 4 跌 1 屬波動。
