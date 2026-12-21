# v551 結局 CG 第一波：E0／E2／E3／E4／E6 五格接圖

基線：main `d9d1c6a4`（v550，suite 466／11，index.html 5,910,946 字節，上限 5,926,915，headroom 15,969）。
用戶 2026-12-21 批准逐波：第一波 5 格（E0 浮沉未定、E2 甘草王、E3 幕後之路、E4 泡沫偶像、E6 退圈），唔開第二波；其餘 11 格（E5／E7／SS／FK／TK／SK／GH／CK／AK／ID／CR）仍純文字，等批准。

## 出圖
- 通道：Gemini／88api 兩條 key 401 已死，改 media 出圖工具帶風格錨（`style-anchor-awei-anime.jpg` 裁圖）參照；規格跟 E1：1200×896 webp、無字、阿偉主體大位、衫按結局身份換、1990–92 年代。
- E0 散場截的士（恤衫牛仔褲揹通告袋、戲院散場霓虹無字）；E2 化妝間飲茶後生請教、戲服架；E3 導演椅耳機揸劇本、攝影機場記板空白；E6 同阿媽食飯、電視頒獎禮模糊畫面。proofread 合格（保留理由：E0 車頭細廠徽非文字；E2 左手入 lap 輕微融合唔礙眼）。
- E4 第一張報紙有偽字行＋清晰女人相，判缺陷重出；第二張合格：閃片舞台裝化妝間鏡前、鏡中妝容華麗笑容對比真人疲倦、雜誌反轉空白面、電話靜置、凋謝花、冷色調。
- 拼圖：`~/workspace/linji-ending-cg-2026-12-21/wave1-sheet.jpg`（唔入 repo）。

## 改動（index.html +269 字節 → 5,911,215，headroom 15,700（helper 併入既有行，零行數漂移，免 resync 8 檔行號釘））
1. 新圖 5 張入 `assets/story/ending/cg_e{0,2,3,4,6}_solo.webp`。
2. 接線：`endingCareerScene410` 加 `cg551` helper（E0／E2／E3／E4／E6 共用既有 `.ending-cg-e1` class，文末 figure 全寬），10 個 return 文末 +cg551（E2×1、E3×1、E4×2 含 rescued、E6×3 三變體、E0 default×3 三分支）。E1 原有接線不變。
3. 測試同步：`test_asset_integrity525.js` §5 更新為 6 格有圖＋五張磁碟實存＋兩處 `<img>`；`test_ending525_B1_logic.js` E2 斷言改為有 cg_e2_solo。兩檔逐個跑 ALL PASS。
4. 紅線無掂：結局判定／門檻、金額、SAVE key、年份 source、其餘 11 格文字全部不變。

## 驗證
- Suite、Playwright 實駕抽查、Pages 核實結果見 commit message 同統籌回報（證據目錄 `~/workspace/linji-ending-cg-2026-12-21/`，截圖按常規清理、報告保留）。
