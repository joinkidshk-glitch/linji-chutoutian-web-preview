# v541 W1 唱片 40 張海報入 repo

基線：main `165c461d`（v540）。用戶 2026-12-18 批准「開 W1 唱片 40 張，
之後逐波匯報」——本版只做 W1，唔自動開 W2。主檔零改動
（5,909,587 字節，headroom 17,328，上限 5,926,915）。

## 改動

1. **W1 唱片 40 張入 repo** `assets/posters/poster-<gigId>.webp`
   （720×720、q82，由 `~/workspace/linji-poster-w1-2026-12-18/raw/`
   1024×1024 原圖轉；每張 23,476–86,754 字節，合共 1,764,960 字節）。
   覆蓋 1990 年 14 張、1991 年 12 張、1992 年 14 張唱片通告；
   連 v540 試點 10 張，`assets/posters/` 共 50 張（2,453,550 字節）。
   餘下 154 張（電影／電視／綜藝／廣告）分 W2–W5，缺圖照舊
   onerror 降級 CSS 卡。
2. **測試 resync 海報數 10→50**（逐字核實先改）：
   `tests/test_v540_poster_static.py` 加 W1_REC 40 id 清單、恰 50 張
   ＋逐張比例 1:1／<200KB 斷言；`tests/test_newspaper214_wrap_static.py`
   S09 改名 `S09_v541_poster85_table_gone_posters50`、計數 ==50。

唔改 index.html／SAVE key／softRev／?v=／數據／門檻。

## 驗收

- 全套 suite `qa541/suite541_final.txt`：TOTAL PASS 466 FAIL 11，
  11 FAIL 逐項同 v540 基線（466/11）一致，零回歸。
  `qa296/derive296.json` 已還原唔入版。
- 播種真玩抽查（證據 `~/workspace/linji-v541-evidence/SUMMARY.md`，
  390×844）：播種 9 張 W1 樣本（1990／1991／1992 各 3）＋試點
  gig_1992_rec_109＋缺圖 gig_1990_film_101 入作品牆，唱片卡全
  149×149（1:1）、natural 720×720、contain 唔裁、底帶片名＋主唱
  齊讀到；缺圖跌 CSS 卡；pageerror 0，唯一 404 係缺圖對照。
