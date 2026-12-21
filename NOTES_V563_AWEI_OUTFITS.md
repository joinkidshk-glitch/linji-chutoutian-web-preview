# v563 阿偉 8 件衫全身圖 64 張補齊

- 盤點：服裝系統 12 件衫（COSTUME265），c1/c4/c8/c10 原有各 8 表情；缺 c2 街坊波鞋套裝、c3 黑皮褸、c5 灰色三件頭、c6 晚宴禮服、c7 牛仔舞台服、c9 閃粉舞衣、c11 民初長衫、c12 古裝戲服，共 8 件 × 8 表情（base/smile/serious/sad/surprise/shy/think/angry）= 64 張。
- 出圖：Nano Banana 3（gemini-nano-banana-3）帶 awi_base＋awi_c1_base 雙參照，面髮型強跟、3/4 側身姿勢跟既有、衫逐件跟設計；base 先 proofread 先出表情，表情用該件 base 做 outfit lock。64 張零重出。
- 後製：白底 flood-fill 去背、trim、6px margin、高 3088、webp q92，透明底跟既有規格。
- code：COSTUME265_ART_IDS 擴至 12 件全齊，店／衣櫃縮圖同試身預覽全數有圖，唔再出「全身圖製作中」佔位。
- 測試釘：fullbody 總數 293→357 同步（dlg107/119/123/126/127/138、r296）。
