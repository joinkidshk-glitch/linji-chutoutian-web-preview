# v576 修 404 探測＋廣告牆核實（2026-12-21）

用戶批准（真玩驗收 v575 新發現 1、2）。

## 根源
- `poster59Path` 對任何有效 gigId 都回 `assets/posters/poster-<id>.webp`；無 posterBrief 嘅 126 張散工冇海報檔，顯示層逐張探測 404（真玩正常 26／SS 38 次），靠 onerror 降級，玩家面無爛圖但係噪音。
- 作品牆廣告 0 但廣告擔正 1：全庫唯一 `gig_1992_ad_203`（聖誕百貨宣傳，ad_lead）category 係臨記通告，結局計擔正、作品牆只收 category 作品，兩邊口徑打架。

## 修法
- `poster59Path` 先經 `work59GigLookup` 查 gig：無 posterBrief 或查唔到一律回空，顯示層跌返 CSS 卡，零探測。有 posterBrief 204 張路徑不變（同 assets/posters 204 檔逐一對齊核實）。
- `work59IsNamed`：擔正級 roleScale（film_lead_big／tv_lead_long／music_lead／ad_lead／variety_host_lead）一律入牆，gig 回查唔到嗰陣用殺青紀錄 roleScale。現行數據只新增 gig_1992_ad_203 一張入牆（CSS 卡，無海報）。
- 測試：新增 `tests/test_v576_poster404_adwall.js`；`test_poster59_logic.js` synthetic gig 補 posterBrief 跟新合約。

## 驗證
- 新測試 ALL PASS；poster59／asset_integrity525 ALL PASS。
- Suite 見 commit message；headroom 見 commit。
