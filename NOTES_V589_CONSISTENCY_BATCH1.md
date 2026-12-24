# v589 全部圖像一致修復第一批（身份級急修）

用戶 2026-12-24 拍板按次序逐批修、改圖遷就設計圖、最高標準。審計：~/workspace/linji-all-images-consistency-2026-12-24/REPORT.md

## 修復
1. 頒獎像素鍾楚凝／蘇芷茵成套掉轉 6 檔：核實三向（south/east/west）一致掉轉，屬檔名掉轉——px_chung_choning_* 畫嘅係蘇芷茵（長直髮、米白冷衫碎花裙）、px_so_jiyan_* 畫嘅係鍾楚凝（黑大波浪、墨綠裙、駝色西裝、金耳環）。互換檔名修正，圖本身唔郁。頒獎入場以 starId 載入 px_<starId>_<dir>.png，修後身份正確。
2. 何生 smile 灰髮舊設計：候補鏈 npc→story/c1→story→dialog，npc 無 smile 檔，c1 灰髮版第一命中。Nano Banana 3 以 npc default＋fullbody base 做錨重出微笑版（黑髮後梳、瘦削面、金絲眼鏡、淺灰雙排扣、紅領帶、胸袋筆、平塗），864×1152。四處候補位（npc 新增、story 新增、c1 替換、dialog 替換）統一新版，灰髮 smile 全清。

## Proofread（最高標準）
- 鍾楚凝三向：黑大波浪、墨綠吊帶長裙、駝色西裝、金耳環、高跟，同設計圖一致；蘇芷茵三向：長直黑髮、米白冷衫、碎花長裙、平底鞋，同設計圖一致；遮髮可分。
- 何生 smile 同 default/frown/raise_brow 並排：同一面孔、髮型、眼鏡、西裝、領帶、筆、背景、平塗風格，只表情不同。
- 無偽字、無年代問題。唔改 code／判定／文案。
