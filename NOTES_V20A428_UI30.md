# v428 UI 第三十輪

終極目標：原生 iOS app 上架；網頁版只係驗證載體。本輪只改 UI／呈現層及文案連貫，不改玩法、數值、結局條件、SAVE key、softRev、產品 `?v=`，不手改 source 年份。

## 修改

1. 旁白／對白呈現統一：旁白 plate 改用同對白同一紙質 `assets/ui-physical/notice/notice_paper.png`、同一撕邊 clip-path、drop-shadow、rotate(-.6deg)、同一膠紙、同一字體 `--hand363` 17.92px／26.88px、同一貼底間距與 scrim；旁白只缺名牌。旁白內容維持香港書面語，對白維持廣東話。角色立繪白邊按用戶拍板保留，未改動。
2. 板頭再收：狀態行改短句「最高總片酬置頂／按預期日薪排序／媒介：全部」；完整規則「推介：可報名通告中總片酬最高者置頂。」移入排序選單說明行。
3. 詳情名牌層次：舊覆蓋式名牌 `.cn-issuer-cap30v2` 停用；姓名與機構改為紙卡頂部一行，肖像區收高至 96px。
4. 檔期末行拆層：「不必每週做滿」獨佔一行、12px、次要字色、左對齊。
5. 確認框留白再收：padding 18/18/16、掣列上距 14px、正文 margin 8px；掣高 48px、掣距 12px 維持。

## 驗收

- 旁白／對白：三視口 plate 底與舞台底間距一律 8.1px；computed background、border、radius、clip-path、filter、transform、字體、字級、行距、字色一致，旁白只缺名牌。
- 長旁白：390×844 scrollHeight 349／clientHeight 338，430×707 349／275，430×932 349／349；捲動可達尾段，不截字；三視口按鈕可達。
- 板頭：三視口 overlap 0，板頭高 74.6px；選單內完整規則存在。
- 詳情：名牌行全寬單行，舊名牌 display:none；390 檔期末行底 692.8px 在 body 底 698.4px 內。
- 確認框：三視口 pad 18/18/16、gap 12px、掣高 48px；真玩取消 day 不變，提交 day+1 入等消息。
- 全覆蓋截圖 168 張，SECTION_FAIL 0。
- GPT-6.2-sol second opinion：88 屏 A0／B88／C0；共同屏升 0 跌 0；C 連續第六輪清零，仍未全 A。
- Suite：TOTAL PASS 423 FAIL 19（resync 前）；行號釘 resync 後，相關 9 項逐個覆驗通過，餘下 10 項逐個覆驗均為 HEAD 既有 pre-existing FAIL（flash51、slot50、soft_tip_111、start53、weave43、weave44、weave49、wf5_87、wrap38_static、wrap38_logic）。
- 行號釘：index.html 淨 +47 行（53886→53933）；resync 見 `qa428/resync428.py`；`qa296/derive296.json` 已還原，不入版。
