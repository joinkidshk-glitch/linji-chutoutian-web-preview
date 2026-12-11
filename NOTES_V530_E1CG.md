# v530 E1CG：E1 結局第 1 頁接天王獨照 CG

基線：main `d726c8ef`（v529 RUMOR，suite 460／11，index.html 5,859,805 字節，總行數 59516，上限 5,926,915，頭房剩 67,110）。

## 已決事項

- 構圖天王獨照（用戶 2026-12-11 10:13 HKT 拍板）；橫向 4:3 主版全寬顯示；只做 E1 一格，其餘 16 格結局 CG 唔喺呢票做。
- 成圖已定，唔使重新出圖：`~/workspace/linji-e1cg-2026-12-11/candidates/cg_e1_solo_43_v1.png`（1200×896 PNG，648,026 字節，sha256 `7c6f18e02ead47e6c78d4bb3db41fa39cbebb693cbfc62d9ddfa6664cc0692e2`；統籌已親自目視三項全 pass：構圖單人台中央＋獎座、角色對得上風格錨／hero_awi.jpg、無字）。直向 3:4 版係後備，今次唔用。

## 改動（index.html 淨 +4 行，5,859,805 → 5,860,135 字節，+330 字節，頭房剩 66,780）

1. 新圖：`assets/story/ending/cg_e1_solo.webp`（新目錄，跟 `assets/story/newspaper/`、`assets/story/locs/` 慣例），PIL 轉 webp quality 85，**81,726 字節**。轉換劣化量度：縮圖逐像素平均絕對通道差 0.53／255、最大 2.0，無明顯劣化。
2. 接線（只改 E1）：`endingCareerScene410` case `"E1"`（L18356–18378）return 尾段第三段「獎座不重…」之後加 `<figure class="ending-cg-e1"><img src="assets/story/ending/cg_e1_solo.webp" alt=""></figure>`（alt 留空，裝飾圖）。得獎／無獎兩版共用同一 return 尾段，一次接線兩版齊有。
3. CSS（`.ending410-scene` 附近，L4357–4359）：figure margin `12px 0 0`、img `width:100%／height:auto／display:block`，顯示 386×~288，唔推走文字、唔遮字。
4. 測試：`tests/test_ending525_B1_logic.js` 加 4 斷言（E1 得獎版／無獎版有圖、圖喺第三段之後、E2 無圖）；`tests/test_asset_integrity525.js` §5 更新已錄現況（舊斷言「17 格全部純文字」改為「E1 一格有圖＋磁碟實存＋全函數只得一張 `<img>`」）。
5. 紅線無掂：結局門檻、頒獎贏線 0.875、金額、SAVE key、年份 source 全部唔郁；其他 16 格結局文字／頁數邏輯唔郁。

## 驗證（Playwright 實駕，經 N17→尾聲→結局第 1 頁真 UI 流程，390×844 dsf 2）

探針：`~/workspace/linji-e1cg-2026-12-11/verify530/probe_e1cg530.py`（改編 `probe/probe_e1.py`，serve 工作副本 127.0.0.1:8902）。

- **得獎版**（`verify530/won/`）：E1，第 1／3 頁。CG 386×288.2，`naturalWidth 1200／naturalHeight 896／complete true`，figure 頂＝末段底 ＋12px（margin，無遮字），圖底距捲動區底 175.9px；`scrollHeight＝clientHeight＝756`，零捲動；pageErr 0、console error／warning 0、HTTP 404 0。截圖 `verify530/won/e1_page1.png`，量度 `verify530/won/e1_measure.json`。
- **無獎版**（`verify530/nowin/`）：E1，第 1／3 頁，文案行無獎分支（「埋單那晚，你回望這三年——」）。種子用舊檔形狀（awardsLog won 格無 `id`：`end95Awards` 照計 wins=1，E1 閘過；`endingAwardFact` 因無 `c.id` 回 null，走無獎文案）。CG 同款 386×288.2，figure 頂＝末段底 ＋12px；文字總高 225.1（得獎版 247.9，短 22.8px）；`scrollHeight＝clientHeight＝756`，零捲動；pageErr 0、404 0。截圖 `verify530/nowin/e1_page1.png`，量度 `verify530/nowin/e1_measure.json`。
- Suite：初跑 452／19——其中 8 項係本票淨 +4 行引起嘅行號釘漂移（gift185／rom159／rom176／tang152／tang171／tang173／text125／travel114），其餘 11 項係基線已有。`qa530/resync530.py` 單次 difflib 掃描起 old→new 行號 dict，全部錨點逐字核實純漂移後重寫（總行數 59516→59520，openLoc DEF 53873→53877，WRAPPER 38983→38987，COUNT 13 處／FREE 45 處集合重寫，L5356 釘 lines[5541]→[5544]）；8 項逐個覆驗 PASS。**重跑全套：460／11**，11 項同基線完全相同（slot50_logic、wrap38_logic、flash51_static、slot50_static、soft_tip_111_restore、start53_static、weave43／44／49_static、wf5_87_static、wrap38_static——舊問題，唔喺本票範圍）。
- `qa296/derive296.json` suite 再生嗰陣已還原，唔入 commit。

## 殘留／注意

- 其餘 16 格結局 CG 仍係資產債（`test_asset_integrity525.js` §5 已錄：全函數只得 E1 一張 `<img>`）。
- 無獎版文案分支喺真玩要靠舊檔 awardsLog 形狀先出現（新局 E1 閘本身要 ≥1 勝出）；今次用舊檔形狀種子驗證版面，判定邏輯零改動。
