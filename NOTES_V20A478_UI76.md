# NOTES_V20A478_UI76 — UI 第七十六輪

基線：v477 main `aad96975`，GPT 146 屏 A21／B125／C0，suite 438／11。

## 本輪修復（只改呈現／文案，唔改玩法、數值、結局條件、SAVE key、softRev、`?v=`、年份）

1. 病假日頂欄額度改「病假｜今日不可到訪」（紅棕字淡米底），同病假卡「行程取消」一致。
2. 額度用完提示改全寬紙條置地圖與行程紙之間（唔遮地名牌、唔遮主掣）；名牌次行「可打聽」改「情報活動」。
3. 地圖週界主掣「返回手帳確認行程」改「確認本週行程」，同右下常駐「手帳」分工。
4. 地點面板：成本層級（耗時／非零收費先入眼、零成本退次層）；簡介 `word-break:keep-all` 按標點斷行；底欄安全距加大（掣下緣距視窗底 ≥28px＋safe-area）；訓練卡文案改「報名後可在此練習」；醫院措辭改「以低 X 點的壓力值計算」。
5. 手帳：已過日選中上方提示先交代只供查閱；選中框降 1pt 灰啡線；日卡 min-height 84→78px 令詳情標題行完整入鏡；提示判斷週日卡半切都算未入鏡；壓力尺三點形狀分工（線現時／圓週末／菱形高峰）＋圖例，同值合用一個標記。
6. 獎項空態四格縮成 52px 紙標籤（去空星、1pt 實線）；計分卡下加「本頁完」收紙邊。
7. 通告欄彈窗高 93→88dvh 減底留白（首卡含縮圖時三卡幾何放不下，收邊取第二卡完整＋第三卡圖釘連標題完整露出）。
8. 違約金註講明「逾期未完成拍攝時從現金扣除」。

## 驗證

- 分母固定 146 屏 MISSING 0；回歸集 16 屏齊全；人物幾何三態 paperTopRange 0、人物高差 0（geometry478 --assert 通過）。
- Suite 438 PASS／11 FAIL（11 項穩定 pre-existing；行號釘按 difflib 映射 resync，文字釘跟新文案更新）。
- GPT 146 屏 **A20／B126／C0，淨 −1**：改動屏真升 8（26_date_loc、27_dayres_coffee、45_sick_card、86_rest_dayend、loc_ad_adm、loc_rec_wanchai、v423_25_28_neg_pane_1、gap_travel_quota_exhausted）、真跌 4（27_dayres_01、86b_rest_dayend_after_cancel、userlabels4_430x707_user、gap_slot_manage_overwrite_confirm；理由與本輪改動無關）；未改屏升 3 跌 8 屬波動。
- 證據：`~/workspace/linji-ui-audit-2026-11-24bw/`（SELF_REVIEW478.md、PREDICT478.md、GPT_PLAN478_A/B/C.md、gpt478_split.json、gpt478/、gpt478b/、suite478.txt）。

## 下輪候選（GPT 新 nitpick）

- 11c 詳情紙條下半截、15b 空態與計分卡範圍交代、nb_locked「已過」籤疊圖示＋查閱提示重複、08 同列成本位置不一＋巧遇紀錄粗體、09 第三卡收邊、05 主掣確認範圍、27_dayres 結算註對比、gap_slot 覆蓋文案斷行。
