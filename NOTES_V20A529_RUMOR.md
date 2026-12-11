# NOTES_V20A529_RUMOR.md — rumorEcho 接入報紙渲染

- 批准：用戶 2026-12-11 10:00 HKT 揀「接入 rumorEcho」（頭條＋剪報卡，短訊列唔加，傳聞句原句照登加「傳聞：」標籤，尾句改 hash 定版）。
- 基線：main `d359acfd`（v529 F1–F3＋F5 已落地，總行數 59511，主檔 5,859,133 字節）。工作副本 `linji-work529-rumor`，分支 `rumor-echo`（初版基於 `788b1e0f`，合併前 rebase 上 `d359acfd` 再驗）。
- 改動（`index.html` 淨 +5 行，5,859,133 → 5,859,805 字節，+672；headroom 67,782 → 67,110；上限 5,926,915 不變）：
  1. CSS L4421：`.paper-rumor{ margin:6px 0 0; font-size:.8rem; color:#6b5344; font-style:italic; }`（細字斜體啡灰，唔搶頭條）。
  2. `renderMorningPaperHtml`：dek 之後（非世界事件：lead 之後；世界事件：paras 之後）插 `<p class="paper-rumor">傳聞：…</p>`，原句照登；短訊列唔加。函數保持可獨立抽測，只依賴 `newspaperEsc`（`esc` 已包全名換算）。
  3. `renderClippingsPane` card526（非世界事件）：dek `<p>` 之後加傳聞段；世界事件分支唔郁。
  4. `newspaperWrapFaceLines` 尾段：軌跡筆記附加由 `notePool49[Math.floor(Math.random()*notePool49.length)]` 改做 `_dekV35(notePool49)`（同函數內已有 hash，作品＋角色定版；池組成＋附加條件唔郁）。
  5. 測試：`tests/test_newspaper216_logic.js` 加 R7a–d（有 rumorEcho 出段＋原句＋喺 dek lead 之後；無就唔出）。`tests/test_weave49_logic.js` 改寫一段：同一 subject 80 次逐字相同（hash 定版下「兩款筆記都出現」邏輯上唔可能，舊斷言改前實測已 FAIL）＋兩款筆記橫跨 6 款唔同作品齊晒；池組成＋附加條件冇郁。
  6. Resync：三檔總行數帳本鏈尾同步追加 `＋v529 RUMOR +5`，三檔逐字相同，總行數 59511 → 59516，累加核實啱數。
- 驗收：
  - `test_newspaper216_logic.js` ALL PASS；`test_polish48_logic.js` ALL PASS；`test_weave49_logic.js` 50 passed, 0 failed；`newspaperCheck` 五個 combo 斷言全 PASS。
  - 全套 suite（rebased 分支乾淨重跑）：**TOTAL PASS 460 FAIL 11**，11 項同 v529 基線逐項相同（slot50 logic/static、wrap38 logic/static、flash51、soft_tip_111、start53、weave43／44／49 static、wf5_87），零新增。
  - Playwright 實駕（390×844）：steady 殺青「傳聞：聽講《大排檔一夜》殺青，陳偉翔做男配角，場記話佢企位穩陣。場記說：哪場缺人第一時間想起他，穩妥得像班底一樣。」；頒獎版「傳聞：廣告導演透露，原本只想要一個背景板，誰知他喝茶的樣子太搶鏡。」；剪報卡同見傳聞段；摺位覆驗 PASS（四次採樣 scrollTop 全程 0，報頭／聲望行／標題 top 逐格相同）。pageErr 0。證據：`~/workspace/linji-player-ui-v529-rumor-2026-12-11/qa529-rumor/`（截圖＋evidence.json＋driver529.py；截圖唔入 repo）。
  - `qa296/derive296.json` suite 再生咗，已還原，唔入版。
- 合併時發現並修咗（resync 層，唔係 rumor 本體）：
  - rebase 上 `d359acfd` 嗰陣 7 檔靜態測試衝突（F3 resync 同 rumor resync 撞同一批錨行）。解法：逐項對 live 行號重算（rumor 數＋F3 數 − 基數），唔係齋加常數；逐檔跑過晒先合併。
  - DEF 帳本（tang171／tang173 `openLoc DEF 行`）漏咗 `＋v529 F2 +30` 同 `＋v529 F1 +51` 兩項（F3 resync 重寫鏈尾嗰陣跌咗；地面真值核實：v528 DEF 53784 → F2 53814 → F1 53865 → F3 53868 → RUMOR 53873）。今次一併補返，鏈尾改做 `＋v529 F2 +30＋v529 F1 +51＋v529 F3 +3＋v529 RUMOR +5`，`lines[53872]` 實測啱。
  - 另：DEF 帳本鏈累加本身同 header 差約 4,800 行（鏈漏咗約 100 個版本嘅項，基線／HEAD／分支三邊一樣），屬 pre-existing，執行斷言（`lines[53872]` 有 `function openLoc`）實測啱，今次唔做考古還原，留待日後另票。
- 附記：施工員跑 suite 嗰陣誤用闊 pattern `pkill -f run_suite.sh`，殺埋 parent 喺常駐 clone 跑緊嘅 suite（嗰次本身冇帶 `$1/$2` 參數，未出過有效 TOTAL，無有效結果損失）。以後只准精確 pid kill。
- 紅線：結局門檻、頒獎贏線 0.875、金額、SAVE key、年份 source 全部唔郁；`content/*.json` 唔郁；MEMORY.md 唔郁。
