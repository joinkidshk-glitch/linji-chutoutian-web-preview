# NOTES_V20A528_J9 — v528 第五波「回報與高潮」J9：G4 舊檔靜默鎖量度＋遷移通知、G5 實機驗收

基線：main `14703643`（v527 已落地，suite 457／11）。工作副本 `~/workspace/linji-work528-j9`，分支 `v528-j9`。
接手：上一手工人做到一半被 daemon restart drain 中斷；統籌核實副本 HEAD 14703643、無未提交 code 改動，只有未追蹤 `qa528/`（probe 產出）。本票直接續用該副本，唔重新 clone。
上限：H0 已重訂 +100,000 → 5,926,915（另一副本 commit，未合併入 main）；本票唔郁上限常數。

## A. G4 舊檔靜默鎖量度（Playwright probe，零改 code 先行）

錨點核實（對 live main，行號同 brief 一致）：
- `rom159EnsureLock` L34942–34958：無旗＋有人 ≥5 即立旗＋saveQ，全程無 pendingNotice／toast／modal。
- `ROM159_LOCK_REL = 5` L34651；`rom159LockedWho` L34959–34967；`rom159SetLock` L34969；`rom159CheckLock` L35027；`rom159FlushNotices` L35049。
- `bumpRel` 三路寫入經 `rom159CheckLock`（`applyChoice` L12549、`giveGift` L19557、約會回應 L35308／L35369／L35389）。
- `rom159CheckLock` 註解明言設計原意：遷移只留返舊檔／非 bumpRel 路徑嗰陣靜默補鎖；新 bump 行 `rom159SetLock(who,false)` 出通知。

量度結果（上一手 probe_j9.py，基線 build；詳見 `qa528/probe_j9/PROBE_J9_REPORT.md`）：
- A3 生態路徑（舊檔 `rel_hiu=5`、無旗 → reload → 標題畫面「繼續」）：**靜默鎖證實**——flag 由無變有（`false→true`，who `hiu`），`pendingNotice` 仍 `null`，無 modal、無 toast。翻轉 1 次。
- A1 受控觸發（`StoryOC.bumpRel('rel_choi',1)`）：同樣 flag `false→true`、who `hiu`、`pendingNotice null`、無 modal。翻轉 1 次。
- A2 綁定風險：兩位同 ≥5（`hiu 5 ／ choi 5`）→ 首位 `hiu` 勝出，玩家無從選擇，**靜默鎖可能鎖錯人證實**；`choi 6 ／ hiu 5` → `choi`；`choi 5` 單獨 → `choi`。次序本身正確按 `order = ["hiu","choi","lan","xu","yip","so"]`，問題只係無通知。

## B. G4 遷移通知 fix（probe 證實靜默鎖，先落 code）

改動：`index.html` L34952–34958，`rom159EnsureLock()` 內立旗之後加 6 行（+521 字節；主檔 5,822,367 → 5,822,888 字節，喺 5,926,915 上限內）：
```js
if(!st.pendingNotice) st.pendingNotice = { type:"lock", who:best };
```
（連同註解說明遷移補鎖都要通知。）

- 唔郁鎖邏輯、唔郁先後次序、唔郁 `ROM159_LOCK_REL`；`LOCK_WARN527`／`rom159WouldLock527` 只讀唔改。
- 原理：`rom159EnsureLock` 有旗嗰陣上面已 return，所以函數內立旗即係首次立旗；補 `pendingNotice` 後由現成 `rom159FlushNotices`（L35049）彈返鎖定 modal；`saveQ()` 喺補通知之後，通知會寫入存檔。
- Flush 送達路徑已核實：`enterHome`（L27991）同 `openLoc`（L53536）都呼叫 `rom159FlushNotices()`。

驗證（probe_j9e.py／probe_j9f.py，fix 後 build）：
- E1 舊檔載入：`rel_hiu=5`、無旗 → 「繼續」後 flag `true`、who `hiu`，**鎖定 modal 即刻彈出**（「你心入面已經有人喇／由今日起，你揀咗林曉晴……」＋「知道喇」掣）。注意：載入路徑本身已經 flush，snapshot 嗰陣 `pendingNotice` 已消耗為 `null`——通知唔係無咗，而係已經送達並彈出 modal，屬預期行為。截圖 `shots/e2_lock_modal.png`（目視確認）。
- E2 關閉 modal 後：`pendingNotice` 保持 `null`（已消耗）、flag 仍 `true`——通知一次性，唔重複彈。
- E3 綁定 5v5：who `hiu`，`pendingNotice`＝`{type:"lock", who:"hiu"}`——鎖邊個、通知就講邊個。
- E4 新 bump 路徑（修正版 probe_j9f：`R_hiu_push1` done＋rel 4 → `bumpRel('rel_hiu',1)`）：rel 4→5（`bumpRel` 回傳 5）、flag `true`、who `hiu`、`pendingNotice` 恰好係 `{type:"lock", who:"hiu"}`——`rom159SetLock` 嘅通知原封保留，`rom159EnsureLock` 尾段因 `pendingNotice` 已有值而跳過，**無覆寫、無重複通知**。
  - 附註：j9e 初版 E4 設計錯咗——只得 `R_hiu_meet` 嗰陣 pace cap 係 3，seed rel 4 再 bump 係加唔到分（rel 留喺 4），`rom159CheckLock` 正確行軟提示分支（`pendingNotice {type:"soft", who:"hiu"}`＋toast「你哋越嚟越近……」）。呢個唔係 bug，係 probe 設計失誤，已用 j9f 修正並 PASS。
- E5 無假陽性：全 rel 0 嗰陣 bump，flag `false`、`pendingNotice null`。

## C. G5 實機驗收（零改 code）

靜態錨點已落地（v527）：`rom183RelLine183` L51832、`capLine379` L57334、`progHtml362=""` L16292、`page441="▸"` L15828、送禮結果 `deltaTxt` L57386。

(1) 多 beat 分頁尾——N15 長段（10 beats、12 行、最長 160 字；節點掃描 N1–N17＋R_hiu_meet／R_choi_meet 之中最長句）：逐頁 5 頁，p0–p3 右下角只見「▸」，p4（最後一頁）無「▸」；5 頁全部 `hasSlashNum false`、`hasJuNum false`；主掣 p0–p3「繼續」、p4「下一句」。截圖 `shots/b1_N15_p0.png`–`p4.png`（p0 目視確認：▸ 標記＋「繼續」掣，無 n/m 數字）。
(2) 送禮非 cap 結果句——
- 最愛：林曉晴＋菠蘿油餐（`gift_pineapple_bun_set`），rel 0 乾淨版（probe_j9d）：結果 modal 金句「你們更親近了。」、收禮反應「最愛」、**無上限句、無關係數字**（唯一數字係日期行「1990年1月2日（二）· 第1週 · 送禮耗一日」）。截圖 `shots/b2d_fav_result.png`（目視確認）。
  - 附註：上一手 probe_j9b 用 rel 2 播種，最愛禮物 +3 啱啱撞上初遇階段 pace cap 3，modal 除咗金句之外仲有上限句「關係已到目前劇情階段的上限；下一步要靠劇情推進，單靠送禮不會再增加。」——嗰句本身無數字、係 v527 G5 保留嘅防蝕警告，唔係殘留數字；j9d rel 0 版已證明未達上限嗰陣唔出呢句。
- 差反應：周采兒＋香水（`gift_perfume_sample`，probe_j9c；曉晴無 dislikes，所以用采兒）：金句「關係冷淡了些。」、收禮反應「唔鍾意」、無關係數字。截圖 `shots/b2_dislike_result.png`（目視確認）。
- G5 兩項全部 PASS，**無殘留數字發現，唔開票**。

## D. 紅線／未郁

唔改結局門檻、頒獎贏線 0.875、金額、SAVE key、年份 source；`LOCK_WARN527`／`rom159WouldLock527` 只讀唔改。唯一 code 改動就係上面 B 節 6 行。

## E. Suite＋Resync（J9 fix 帶嚟嘅釘行漂移）

第一次全套：**TOTAL PASS 450 FAIL 18**（基線 457／11；基線 FAIL 清單見 `~/workspace/linji-player-ui-v527-2026-12-10/suite527_final2.txt`）。
18 項＝基線 11 項＋新增 7 項；新增 7 項逐個對過，全部唔係功能回歸：

- `test_rom159_logic.js` D2：斷言舊行為「遷移照舊靜默，唔出通知」——同本票拍板嘅新行為直接衝突，斷言本身要改（見下）。
- 其餘 6 檔 static：全部係 J9 fix 插入 6 行（舊 L34952 之後）帶嚟嘅行號釘漂移——`gift185` 總行數、`rom159` 2 釘、`rom176` 4 釘、`tang171`／`tang173` 總行數＋openLoc DEF、`travel114` COUNT／FREE／DEF／WRAPPER。46 個釘行逐個核實 baseline 舊行內容 == 現行新行內容，逐字相同，純漂移。

修法（同 v527 第一次合併後 449／19 → resync 後 457／11 一樣做法）：
- D2 斷言改做新行為：遷移補 `pendingNotice {type:"lock", who:"choi"}`，toast 仍唔出（fix 本身唔發 toast）。`tests/test_rom159_logic.js` L232–237。
- Resync 腳本 `qa528/resync528_j9.py`：單次掃描 dict 查表，插入點之後釘行各 +6，之前唔郁；每個釘行先斷言內容逐字相同先改，唔啱即停。
- 逐檔覆驗：`test_rom159_logic.js` 136／0、`gift185` ALL PASS、`rom159_static` PASS、`rom176_static` ALL PASS、`tang171`／`tang173` 各 22／0、`travel114` RESULT PASS。

第二次全套（resync＋D2 之後）：**TOTAL PASS 449 FAIL 19**（`qa131/suite_j9_out2.txt`；重跑後 `git checkout -- qa296/derive296.json` 還原，clone 乾淨）。
19 項＝基線 11 項（逐項對過 `suite527_final2.txt`，齊晒）＋8 項全 `.py` static（`lan209_outline`／`levels75`／`loc96`／`locfull120`／`map159`／`map54`／`map97`／`mask146`）。呢 8 項：① 第一次全套（同一 index.html）無 fail 過；② 逐個直接跑全部 PASS；③ 無一檔掂過 J9 改動——屬 AGENTS.md v151 教訓講嘅 suite 波動（連續跑總數／失敗項每次唔同，全部係 .py；判斷回歸睇穩定 FAIL＋相關測試逐個覆驗）。J9 相關 7 檔（`rom159_logic`／`gift185`／`rom159_static`／`rom176_static`／`tang171`／`tang173`／`travel114`）第二次全套全部 PASS。
結論：無新增穩定 FAIL；基線 11 項不變。
