# NOTES V20A488 UI86 — 第八十六輪 UI 打磨

基線 v487（main f2457498）。GPT 146 屏：A26／B120／C0（v487 A26／B120／C0，淨 0）。

## 本輪修正（對應 v487 改動屏跌 13 屏）
- **地點額度（08／loc_tvb_kowloon／gap_intel）**：入場收據改「今次入場已扣額度，上面是扣完後的餘額」，同「今日還可到訪 N 處」關係講明；行動清單加 scroll-snap 對齊；巧遇籤去卡框，唔再似可按卡片；電視台簡介收短，唔再孤字拆行。
- **日結（27_dayres_05）**：遮罩漸變壓暗（.42→.56），地圖背景退後；限制句改「未排好新一週行程之前，今日不能出發」，同掣名唔再重複傳達。
- **設定（41_settings）**：未推出列左右邊距 10px→14px，同其他列睇齊。
- **電話（43f）**：「唔使等喇。」整組唔拆行。
- **結局（end_E3_director／E5／E2／review_e7_summary）**：三段間距統一（grp margin 12/8、段落 margin-bottom 歸零）；人情來歷改人話（「N 筆是劇情裡欠下的人情」），唔再用債權分佈報表口吻。
- **報紙（paper_full_p1_bottom）**：遮罩 .74→.80，收下掣貼近紙面；娛樂版看點收短做一句焦點短訊。
- **存檔覆蓋（gap_slot_manage_overwrite_confirm）**：加「勾選核對後掣先會啟用」提示，掣列底 padding 加闊。
- **confirm_390x844**：焦點環屬裁決保留（無障礙），淺色橫帶係手帳底層紙面，屬既有設計，唔推翻。
- **評級中途 C 修復**：破產結算句加「結算時」講明時序；海港影業簡介收短；E7 評核信破折號改句號斷句。複評回 B，C 清零。

## 測試
- Suite：438 PASS／11 FAIL（穩定 pre-existing）。行號釘 resync（qa488/resync488.py，difflib 映射逐行核實）；文案斷言跟新口徑更新（dayend202／locpanel118／favor259）。
- 幾何硬斷言：paperTopRange 0、人物高差 0px。分母 146 MISSING 0，用戶回歸集 16 MISSING 0。
- 證據：`~/workspace/linji-ui-audit-2026-11-24by/`（SELF_REVIEW488.md、PREDICT488.md、gpt488_split.json、suite488.txt）。

## 拆分（split488）
- 改動屏升 13：27_dayres_05、35c_awards_result、38_confirm_choice、39_shoot_schedule、41_settings、45c_sick_day2、86c_rest_dayend_ended、loc_ad_adm、loc_tvb_kowloon、end_TK、end_E0、paper_full_p2、gap_settings_controls_state。
- 改動屏跌 12：02b_newgame_after、05b_map_labels_h682、09b_board_locked、33b_ending_gate、board_390x844、end_SK、end_E3_producer、end_E3_boss、end_SS、end_CR、end_ID、gap_travel_quota_exhausted（逐屏核實屬轉挑 nitpick／既有設計）。
- 未改屏升 5 跌 6 屬波動。
