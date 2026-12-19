# v542 W2 電影前半 37 張海報入 repo

基線：main `0d6b13a8`（v541）。用戶 2026-12-19 批准「用返原本設計做錨，
再開 W2」，逐波匯報——本版只做 W2，唔自動開 W3。主檔零改動
（5,909,587 字節，headroom 17,328，上限 5,926,915）。

## 錨（原本設計，唔用 2026-12-19 新候選圖）

四位無立繪紅星錨圖固定存 `~/workspace/linji-poster-anchors/`，W3–W5 續用：
`wu_meilam_anchor.webp`（胡美琳 final 全身圖：高髮髻、嘴角美人痣、粉紅
西裝白裙）、`kong_siying_anchor.webp`（江詩盈按 samples204 原本規格新出：
耳下短 bob、黑樽領）、`shum_yingsuet_anchor.webp`（沈映雪按原本規格新出）、
`hon_sauting_anchor.webp`（韓秀婷 fullbody v3）。

## 改動

1. **W2 電影前半 37 張入 repo** `assets/posters/poster-<gigId>.webp`
   （720×1080、q82，由 `~/workspace/linji-poster-w2-2026-12-19/raw/`
   848×1264 原圖轉；合共 4,038,128 字節）。喜劇 11／動作 11／武俠 5／
   賭片 4／江湖黑幫 4／警匪 2，全部 2:3、底 18% 無字標題帶、阿偉跟
   roleLabel 企位、類型構圖跟 1990–92 reference 規律。連試點＋W1，
   `assets/posters/` 共 87 張。餘下 117 張（W3 電影後半＋綜藝 37／
   W4 電視 47／W5 廣告 33），缺圖照舊 onerror 降級 CSS 卡。
   出圖通道：Gemini（88api）403 限額未解，37 張全用 media 後備；
   統籌並排覆核重出 5 張（胡美琳髮髻被畫成長髮，帶錨圖重出；
   另 1 張重出請求失敗，保留原圖申報）。
2. **測試 resync 海報數 50→87**：`tests/test_v540_poster_static.py`
   加 W2_FILM 37 id 清單、恰 87 張＋逐張比例 2:3／<200KB 斷言；
   `tests/test_newspaper214_wrap_static.py` S09 改名
   `S09_v542_poster85_table_gone_posters87`、計數 ==87。

唔改 index.html／SAVE key／softRev／?v=／數據／門檻。

## 驗收

- 全套 suite `qa542/suite542.txt`：TOTAL PASS 466 FAIL 11，
  11 FAIL 逐項同 v541 基線一致，零回歸。
  `qa296/derive296.json` 已還原唔入版。
- 播種真玩抽查（證據 `~/workspace/linji-v542-evidence/SUMMARY.md`，
  390×844）：9 張 W2 樣本（六類型齊）＋試點＋缺圖入作品牆，
  電影卡全 149–150×222（2:3）、natural 720×1080、contain 唔裁、
  底帶片名＋主演齊讀到；缺圖跌 CSS 卡；pageerror 0，
  唯一 404 係缺圖對照。
- 質素較弱申報：《龍虎夜廟街》胡美琳髮髻唔明顯（重出請求失敗保留原圖）、
  《千門群英會》男主角偏老、《喜氣洋洋》群像較擠畫風偏繪本、
  《雪山雙劍傳》面較細；全部可接受級。
