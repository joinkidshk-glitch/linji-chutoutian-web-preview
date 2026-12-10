# NOTES_V20A527_PLAYER_UI4 — 玩家次序 UI 優化第四波「劇情可信度」

- 基線：main `38a03f96`（v526 已落地，suite 455／11，Pages md5 `5f5e6b3280cadae59bcdbbcfa68096b8`）。
- 主檔：5,791,244 → **5,822,367 字節**（+31,123），上限 5,826,915 唔郁，**餘 4,548 字節**（頭房極緊，下一波新增文案前必須先處理上限或慳字）。
- 總行數：58,738 → **59,166 行**（淨 +428）。
- 施工單：`~/workspace/linji-player-ui-v527-prep-2026-12-10/SPEC.md`＋`ANCHORS.md`＋part A–D；證據目錄 `~/workspace/linji-player-ui-v527-2026-12-10/<ticket>/`。
- 合併方式：10 票逐票 `git fetch <副本路徑> v527-<票>`＋`git merge --squash FETCH_HEAD`（中間 commit 之後 `reset --soft 38a03f96` 合一；落地下文）。
- 合併衝突處理：測試釘檔取 main 版（--ours），最後一次過 `qa527/resync527_final.py` 重對（內容搜尋＋difflib 映射核實，單次掃描 dict 查表）；index.html 衝突只得 G4 一處，見下。

## 各票落地（分支 commit／內容／驗收）

### F1 紅印文案（`d356a82d`，v527-f1；6 檔；index.html +95 字節，0 行）
- 兩枚印一齊改（`index.html:54808`）：單一「合資格通告中總片酬最高」、並列「合資格並列最高片酬」。
- 揀「合資格」唔揀「非臨記」：fame＜100 嗰陣全部可報名都合資格，寫法喺兩個聲望段都真；「非臨記」喺低聲望印落臨記卡嗰陣會講錯。
- 施工單更正：SPEC 話只改 `test_v524d_board.js`，live main 其實有 4 檔測試釘住舊字串（v524d、v392:78、v426:13、v427:14），全部同步改埋。
- 零播種實駕：fresh profile 到 day 922（1992-07-11，fame 341），中環廣告板 5 張卡，`gig_1992_ad_107`「聚沙成塔」$546 有新印文逐字「合資格通告中總片酬最高」，其餘 $336／$308／$172／$84 無紅印，舊字串全板零出現（FULL）。九龍電視台板 6 次讀板（day 904–910）每次只得 1 張卡 `gig_1992_tv_202`「啟德機場接機群演」$644、臨記通告、無紅印，全部正確。
- 未驗證：$644／$150 同板對照喺呢個 run 唔可以重現（`duty392_ad_b` $150 已喺 day 669 殺青，`isGigConsumed` 令佢永遠唔再上板）；並列印未喺實機見過（實駕期間無同分並列），由 `test_v524d_board.js` 靜態釘住。
- Suite 455／11（`test_v524d_board.js` 單獨 13／13）。

### F2 stats389 條形（`d8b91234`，v527-f2；2 檔；index.html 1 行，+95 字節）
- 用戶 2026-12-10 16:30 拍板 (a) 還原條形，睇到 300 量尺（推翻 v484 有意決定）。L9549 `display:none`→`display:block`；L9549（v484，比重 1,4,0）先係真正 suppressor，L7742 已被 L9040（v468）override。
- Live 量度：9 格全部 n／300 對數，跨頁誤差 ≤0.0002。
- 殘留：L7742 仲隱藏 `.stat-scale453`（stats389 人氣「0／300」尾標唔見，手帳頁見到）——要另開跟進票。
- Suite 455／11。

### G1 派圖映射（`4a988e09`＋resync `9109cdc4`，v527-g1；index.html +75／−3，淨 +72 行）
- 40 個 A_* 節點入 soft 表，6 個場景 override（N17_epi→屋企、天台／走廊降級），`bg_wf4_*` 白名單，影角色名牌。
- 探針四數字：void 41／182 行 → **0／0**；走廊 23／168 → **49／287**（唔係回歸——28 個 void 節點係電視台內景，走廊係唯一誠實現有圖；B7–B10 資產之後會再降）；影 45 不變（B16 嘅工）；4 星缺檔 4 不變（B15）。
- 更正：淨漂移 +72 唔係 +75（75 insertions／3 deletions；總行 58738→58810）。
- Pre-existing 鏈算術 gap：舊鏈加埋 57348 vs header 58738，差 1390——**等拍板係咪成條鏈修**。
- Suite 455／11。

### G2 在場人物（`c426fad1`，v527-g2；10 檔；index.html +121 行）
- `spDlgPairIds` 讀節點 `cast`＋當前 beat 在場語義（speaker＞named＞cast 排序，cap 仲係 2）；pcSilent patch、開場旁白預覽、同影去重保留。
- B-U1 更正：part_B 話 D-1／D-B2 喺 R_choi_crisis 永遠唔觸發係錯——pack 有 `pcSilent: true`，baseline beat 0 係［阿偉，編輯影］；真正缺陷係阿偉之後消失，已修。
- 限制：stage cap 2，29 個 cast≥3 節點永遠唔可以全員同場；N8 beat 1 空舞台係 pre-existing，唔入範圍。
- Suite 455／11。

### G3 選擇確認分家＋掛場景＋數字代價（`6c1a290e`，v527-g3；11 檔；index.html +60 行）
- 確認 consequence 同結算 notes 分家（218 條 notes 逐條審：A 結果敘述 214／B 後果預告 1／C 混合 3；N17 例外保留）；`confirmChoice236` 預設掛場景＋舞台快照底 `storyStageSceneHtml527`／`.modal-scene527`；WF4 式數字代價行。
- 決定：v398 pin vs G3 預設掛場景——**G3 設計企得住，v398 pin 已更新（唔係靜默刪除）**，5 行註解講明 supersession＋實機證據。
- Suite **456／11**（新測試檔 +1）。

### G4 鎖定／commit／BE 即場警告（`25a8857d`，v527-g4；15 檔；index.html +96 行）
- 確認層不可逆警告（優先 commit＞BE＞鎖定），helper `rom159WouldLock527` 純讀取預判；送禮＋約會好回應路徑同樣警告；取消零副作用。
- C-U4 更正：commit 節點係 runtime `COMMIT48_NODES`（`CMT_*_commit`），唔係 pack `R_*_ending`——一個 fix 覆蓋六線兩條 commit 路。
- C-U2 flush gap 係真（得 `enterHome`／`openLoc` 叫 `rom159FlushNotices`）；C-U7 實機核實（鎖定提示喺結算 modal 閂咗之後 1.58 秒出）；C-U8 舊存檔靜默鎖影響**未量化**（搵唔到舊存檔樣本）。
- Suite 456／11。

### G5 數字計數器去座標化（`7939d18e`，v527-g5；15 檔；index.html 淨 −10 行）
- 數字字串換階段名（0–7：未相識／初相識／漸漸熟絡／好朋友／越嚟越近／心意已定／親密無間／心心相印）；「你們更親近了。」等；送禮 cap 句保留防蝕功能唔報 7／7；`第 X／Y 節`元素刪除；`本句 n／m`→非尾頁 `▸`。
- 未驗證：多 beat 分頁尾（尾頁 dataset 刪除）、送禮非 cap 結果句實機（單元測試＋靜態 grep only）。另修 `rk176` 地圖缺葉敏芝／蘇芷茵。
- Suite 455／11。

### G6 服裝呈現（`a4eefdea`，v527-g6；10 檔；index.html +70 行）
- 衫店／衣櫃出服裝圖（32 張核實：c1／c4／c8／c10 × 8 表情）、試穿預覽、缺圖一次性 toast、換衫 toast＋衣櫃即時換圖；缺圖 fallback 零 404（c11 全 N1 實玩 24→0）。
- 64 張缺服裝圖仲係資產票。
- Suite 455／11。

### G7 語言 pack 清理（`8bb482d3`，v527-g7；4 檔；JSON 專用例外）
- 178 個 `speaker:"系統"` → `""`（174＋4）；測試同步更新（story157 SHA 重計、`ALLOWED_SPEAKERS`＋`""`、rom159 N13→`""`、N8 入 `_ml_touched`）。
- 22 處 journalCandidate 重寫**喺 SPEC 範圍內**（SPEC G7＋brief 都話「順道處理」），唔係 overreach。
- Suite 455／11；FAIL 清單逐個對過 v526 基線。

### H1 約會二次確認（`01b13f3d`，v527-h1；8 檔；index.html +19 行）
- 約會經 `confirmChoice236` 二次確認（費用＋1 日＋衝突代價）先扣數；衝突 modal 保留；扣數行 `applyWithReceipt525`。
- Resync +19；finisher 另 resync 多 3 組 travel114（COUNT_LINES、DEF_LINE、WRAPPER_LINE）——唔係可以唔做，否則檔仲 FAIL；逐行核實過。
- Suite 455／11。

## Daemon restart 事故（2026-12-10 16:37:56 HKT）
- 重啟殺咗 F2／G4／G5 三名工人（errored，無 live runtime handle／restart checkpoint），無 commit；三個副本 HEAD 仍係 `38a03f96`。
- 根因：10 個工作副本 clone 嗰陣被打斷，git index 空晒（`git ls-files` 0，status 6,235 個 D 項），部分 working tree 缺檔（268 檔）。`git reset -q` 全部重建 index＋`git restore .` 修復後先再派工；**未修復副本絕對唔可以 commit**（會整出一個刪晒成個 repo 嘅 commit）。三票重派（F2 `9250ca38`、G5 `f0a83035`、G4 `d73c86d5`）全部完成。
- G7 原工人（`46dc6b2a`）回報 clone 被打斷＋系統 execution-risk check 叫佢問用戶先繼續；副本修復後重派（`4728aeef`），指示唔好繞過 block、再 block 就停低逐字回報；已向 parent 備案（G7 之後落地 `8bb482d3`，完成前無停低指示）。

## 合併紀錄（常駐 clone，中間 commit 之後 squash 合一）
- 順序：F2 `97572b1f` → F1 `3e6439e4` → G7 `c0b4ff53` → H1 `6f7cc120` → G5 `d787a016` → G6 `3c827df9` → G1 `d1ac284a` → G3 `fab68b9f` → G2 `82708efd` → G4 `4847b3b6`。
- 行數核對（每票合併後）：58889（H1+19／G5−10／G6+70／G1+72）→ 58949（G3+60）→ 59070（G2+121）→ **59166**（G4+96），同預期 58738+428 完全一致。
- 測試釘檔衝突：每票 resync 同一組釘（gift185／rom159／rom176／tang152／tang171／tang173／text125／travel114），取 main 版（--ours）再最終一次過重對——**唔係逐票取後者**，因為後者會食咗前者嘅有意測試改動（G7 story157／rom159 斷言、G5 rom183／menu72／rom176_logic 期望、G3 v398、G4 reconfirm 計數）。
- index.html 唯一衝突（G4 vs G3／G5，`openGiftPick`）：HEAD 嘅 G5 capLine379 新講法＋G4 嘅 lockLine527 預判 block 兩邊都要，合併後 `lockLine527` 定義一次、用一次；`storyChoiceConsequence236` 嘅 G3＋G4 內容 git 自動合併正確（G4 警告 block 喺 N17 句之後、return 之前，出現一次）。
- 有意測試改動合併核實：
  - `test_reconfirm236_static.py`：H1（13→14 呼叫點）＋G4（14→15）兩邊都加咗一個呼叫點，合併後實數 15 個呼叫點＋1 定義＝16 次 `confirmChoice236(`，斷言改為 `== 16`（兩邊舊值 `== 15` 合併後會錯）。
  - `test_rom183_static.py`：G5 嘅「感情進度：」講法（HEAD）＋G4 嘅 `flag_romance_locked == 7` 兩邊保留；G4 版「感情進度 」（無冒號）會 FAIL，已棄用。
- 兩 script block `node --check` 通過；10 票 marker 全部喺合併版在位（見下「合併核實」）。

## 最終 resync（`qa527/resync527_final.py`）
- 8 檔：gift185／rom159／rom176／tang152／tang171／tang173／text125／travel114；全部先核實後寫檔，單次掃描 dict 查表。
- 總鏈：58757→**59166**，鏈尾加「＋v527 G5 −10＋v527 G6 +70＋v527 G1 +72＋v527 G3 +60＋v527 G2 +121＋v527 G4 +96」。
- openLoc DEF 鏈：53137→**53523**，鏈尾上方貢獻「＋v527 G5 −10＋v527 G6 +70＋v527 G1 +72＋v527 G3 +60＋v527 G2 +121＋v527 G4 +73」（G4 其餘 +23 喺 DEF 之下；各分支 DEF 行逐支實量：G1 53190／G2 53239／G3 53178／G4 53191／G5 53108／G6 53188／H1 53137，基線 53118）。
- 逐釘真行（內容搜尋核實）：rom159 34272→34615／12352→12431／35217→35603／14782→14888／20012→20340／35072→35458／全佳 idx_lines[34299]→[34642]；rom176 10495→10516／20010→20338／50894→51280／51248→51634／52972→53358／53187→53573；tang152 lines()[19866]→[20203]／[20055]→[20392]（0-based）；text125 ls[15267]→[15382]／[15424]→[15699]／[21911]→[22248]（0-based，訊息行號同步改 1-based）；tang173 lines[5490]→[5511]（8 處）。
- travel114：base 值經 difflib 映射（FREE 44 項、COUNT 13 項，逐行內容對位核實）：DEF 53118→53523、WRAPPER 38348→38753；`openLoc(` 總數維持 63，無新增呼叫點。
- 重對後 8 檔逐個跑全部 PASS。

## 合併核實（合併版 index.html）
- F2：L9549 `display:block` 在位；F1：「合資格通告中總片酬最高」×1；G1：`STORY_SCENE_OVERRIDE154`×3、`spShadowPresent527`×2；G2：`spBeatLines527`×5、`spCastIds527`×3、`spMention527`×5；G3：`storyStageSceneHtml527`×2、`storyChoiceConsequence236`×3；G4：`rom159WouldLock527`×6、`COMMIT_WARN527`×2、LOCK／BE consts 在位；G5：「感情進度：」×1；G6：`COSTUME265_ART_IDS`×2、`costume527ThumbHtml`×5；G7：content JSON `speaker:"系統"` 已清（174＋4）；H1：`rom159DateConfirm527`×3。

## Suite（合併版）
- 全套 `qa131/run_suite.sh`：**TOTAL PASS 457 FAIL 11**（`~/workspace/linji-player-ui-v527-2026-12-10/suite527_final2.txt`）。
- 457 ＝基線 455＋G3 新檔 `test_v527g3_confirm_split.js`＋G4 新檔 `test_g4_lockwarn_logic.js`；11 項全部係已知 pre-existing（slot50 logic／static、wrap38 logic／static、flash51、soft_tip_111、start53、weave43／44／49、wf5_87），零新增。
- 第一次合併後全套係 449／19——8 項新增 FAIL 全部係行號釘漂移（gift185／rom159／rom176／tang152／tang171／tang173／text125／travel114），由 `qa527/resync527_final.py` 重對後逐個 PASS，唔係功能回歸。
- `qa296/derive296.json` suite 後還原，唔入版。

## 殘留／跟進（唔入本波）
- **頭房只剩 4,548 字節**（主檔 5,822,367／上限 5,826,915）：下一波加文案前必須處理上限或慳字，唔准靜默改上限。
- F2 殘留：L7742 仲隱藏 `.stat-scale453`（stats389 人氣「0／300」尾標唔見）——另開跟進票。
- G1 殘留：pre-existing 鏈算術 gap（舊鏈加埋 57348 vs header 58738，差 1390）——**等拍板係咪成條鏈修**；走廊 49／287 等 B7–B10 資產；影 45 等 B16（要用戶拍板先做）。
- G4：C-U8 舊存檔靜默鎖影響未量化（無舊存檔樣本）；C-U2 flush gap 係真（得 `enterHome`／`openLoc` 叫 `rom159FlushNotices`）。
- G5：多 beat 分頁尾＋送禮非 cap 結果句未實機驗證（單元＋靜態 only）。
- F1：並列印未實機見過（靜態釘住）；$644／$150 同板對照唔可以重現（$150 嗰單已殺青）。
- 資產票另開（B1 選美後台、B2 高爾夫球會所、B15 四星 stand＋bust、B3／B5／B7／B8／B4／B10／B11／B9／B6／B12／B13／B14、64 張服裝圖）；浮空簇、典禮黑空、E1 結局零 CG、作品牆空框、時段天色系統留原生階段。
- 下一波「回報與高潮」（作品牆、典禮／頒獎、結局 CG／片尾／感情尾段、三年回顧）——要先開調查＋SPEC，同第三／四波 pattern。
