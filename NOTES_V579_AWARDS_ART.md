# v579 頒獎禮三層接入（2026-12-22）

用戶批准批量落地（試點＋任務A生圖、任務B接入方案）。

## 資產（assets/awards/，共約1.1MB）
- 四場平塗舞台底 stage_ad/music/film/tv.webp：1530×2720 cover裁960×864（10:9），地板線對FLOOR 72.7%，無字（橫額／白牌DOM排），63–131KB。
- 三條高清pixel動畫 fx_host/fx_accept/fx_applause.mp4：sprite sheet 8幀切幀拼片，960×864、3秒loop、h264 muted，170–280KB。攞獎用winner_v2（獎座複製已修）。
- 揭曉大圖 reveal.webp 720×1280。

## 接入（只改awards62PlayCeremony內部＋小段CSS，唔加改beat）
- 底圖：AWDS_STAGE_ART按ceremonyId揀圖，canvas drawImage cover（pan照傳），載唔到跌返awards181DrawBase程式舞台。
- 動畫：三個video預載toggle（pointer-events:none，z1）；主持=open/catTitle/suspense、攞獎=walkup、掌聲=reveal/comfort/out下段條（height38%，唔遮得主）。syncFxVid掛advance＋init，cleanup pause。
- 揭曉大圖：reveal beat右44% panel（z2）；玩家贏出reveal.webp，非玩家／落選出得主poster，載唔到唔出。cap同字幕同源，panel底padding避跳過掣。
- 測試resync：tang152釘行+7（CSS）、awards166 inner_block窗口900→1900；新增test_awards_art_static.py。
- headroom見commit（上限5,926,915不變）。

## 驗證
- 頒獎相關測試逐個跑全PASS；新測試ALL PASS。
- 實駕390×844四場（廣告won／金碟nominated／影藝won／台慶gallery）：底圖啱場、主持／攞獎／掌聲／揭曉大圖按beat出現，pageerror 0、404 0。
- Suite見commit message（並行負載下有OOM/fluctuation，FAIL逐個覆驗同基線對比）。
