# v564 一致性修復第一波：角色圖遷就結局／感情 CG 平塗風（2026-12-21）

用戶批准：以結局 CG 17 格＋感情 HE CG 6 張（Nano Banana 3 平塗）為基準，先修唔一致核心。審計：`~/workspace/linji-consistency-audit-2026-12-21/REPORT.md`（fullbody.md／stand-bust.md）。海報唔一致 45 張未批，本版冇掂；唔自動開下一波。

## 修咗 29 張

fullbody 近寫實核心 20 檔（舊圖做身份錨，面／髮型／記認／定裝強跟，渲染改平塗賽璐璐；表情以新 base＋舊表情圖雙參照出，組內同一人同一衫）：
- chai_zanhoi 6（base/angry/serious/shy/smile/think）
- crew_laolinji 3（base/serious/smile）
- tong_souwan 4（base/sad/serious/think）
- uncle_kim 3（base/serious/smile）
- boss v2b 四位各 1：boss_film_lion（羅勁威）、boss_rec_wanchai（梁廣成）、boss_tvb_harbour（顧學禮）、boss_tvb_longmen（沈卓衡）

era bust 設計對唔上 9 張（stand＋fullbody base 做設計錨，跟返設計）：
- ngai_wingnaam_bust default/frown/smile：長髮馬尾 → 短髮、綠藍運動外套黑背心
- luk_baakyin_bust default/frown/smile：黑皮褸白 tee → 酒紅雙排扣西裝黑樽領（跟 fullbody 定裝；stand 深藍版色差屬既有偏差，本版唔郁 stand）
- yip_manji_bust default/frown/smile：露肩粉紅衫 → 米白冷衫、黑髮

## 規格

- fullbody：跟既有 RGBA 透明底 WebP（白底生成→邊界 flood 去底→trim→6px margin）。組內高度統一至該組既有最高（chai 2394／crew 2823／tong 2684／kim 2145，boss 各跟自己舊高），順手修 crew／tong 組內混解像度切表情銳利度跳變。
- era bust：保留既有 864×1152 RGB 米白底，唔改透明。理由：其餘 12 張 era bust＋core／npc bust 全部米白底焗死，bust 係後備顯示路徑，只改 9 張做透明會同同組其他 bust 跳底色；要透明化應成批做，唔係本波範圍。顯示兼容：同舊檔同尺寸同格式，零 code 改動。
- 冇改 index.html／SAVE key／softRev／?v=；headroom 13,523（v563 後；本版冇郁 index）。

## Proofread

新舊並排逐張（拼圖 `linji-consistency-audit-2026-12-21/fix-wave1-sheet.jpg`，工作檔 `~/workspace/linji-consistency-fix-wave1/`）：29 張面孔／髮型／記認／定裝同舊設計相似（唔係「可接受」級），平塗程度對齊 CG 基準，表情組內同一人、表情可分辨，無偽字、無多餘肢體。首輪全數合格，冇重出。可接受保留：chai base 略窄身（生成比例，顯示按高縮放無礙）；老年角色保留簡化皺紋線（年齡記認，平塗線條非寫實皮膚渲染）。

## 驗證

- suite `qa131/run_suite.sh`：見 commit message（基線 466/11）；derive296 已還原唔入版。
- Playwright 實駕抽查相關角色顯示（390×844）：見回報。
- Pages byte-identical 核實：見回報。
