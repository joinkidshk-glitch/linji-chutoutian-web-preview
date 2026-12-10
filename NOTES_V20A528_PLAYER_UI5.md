# NOTES_V20A528_PLAYER_UI5.md — v528 第五波「回報與高潮」綜合

基線：main `14703643`（v527，suite 457／11，index.html 5,822,367 字節／59,166 行，上限 5,826,915，headroom 4,548）。
落地：11 票合併＋final resync＋2 個合併修正，suite **460／11**（11 項全部係穩定 pre-existing，零新增）。
主檔：**5,851,368 字節／59,427 行（＋29,001 字節／＋261 行）**，低 H0 重訂後上限 5,926,915 共 **75,547 字節**。
上限重訂：用戶 2026-12-10 21:57 HKT 拍板＋100,000 開 v528，唔分拆 index.html。
未拍板（唔入本波）：J10 G1 gap 修法、rumorEcho 接入／刪除、E1 結局 CG 構圖、B16 影角色。
資產票（作品圖 203 張、結局 CG 17 格、雙人圖 6 線等）另開，唔入本波。

## 各票（合併次序照 SPEC）

| 票 | Commit | 內容 | 主檔 | 驗收 |
|---|---|---|---|---|
| H0 上限重訂 | `56bcef9b` | 兩檔測試常數→5,926,915＋註解＋NOTES；index.html 0 字節 | ＋0 | suite 457／11（分支） |
| J1 F2 殘留 | `087e9d1a` | `.stat-scale453` 還原 1 行 CSS（人氣 0／300 尾標；聲望行係死碼，v467 已定只留頁首便箋）＋測試 1 行 | ＋308 | suite 457／11；Playwright 定點 |
| J2 結局數據總帳 | `07ae488e` | `endingThreeYear528`（殺青／獎項／擔正／代表作／埋單錢快照＋lookback528）＋總結頁「三年數字」＋回望摘要行 | ＋6,511 | **零播種全程 E1 day 1096**，數字逐項重算全符；錢 4 次重開讀數一致；零殺青 E0 探針通過 |
| J3 作品牆誠實文案 | `74b141b3` | `poster59Path` 接 `assets/posters/poster-<gigId>.webp`（203／203 非空，磁碟實存 0／203，8 處 img 補 onerror）＋註腳誠實兩態＋拍攝簿預設收合 | ＋2,716 | suite 452／16（分支；5 項逐個直跑 PASS，suite 波動）；Playwright ALL PASS |
| J4 典禮開場 | `ec273663` | 開場 beat 0 即見人、舞台門檻 850→844、黑帶改資訊欄、四場 tint＋logic break 側修 | ＋4,033 | suite 457／11；17 檔 static resync |
| J5 感情收尾 | `41fbb208` | 六線專屬收束句＋commit 收束紙＋`rom528CommitNotice`＋結局感情段按 commit 來源分版（B-R4 中性寫法） | ＋3,637 | suite 457／11；六線播種定點真玩全過，24 張截圖 |
| J6 殺青報紙 | `e0699777` | 無相版面重排＋steady rumor 變體池＋頭條防溢出＋晨報首屏對齊；**rumorEcho 零改動** | ＋3,686 | suite 457／11 |
| J7 作品牆搜尋＋典禮揭曉 | `d42a4418` | 片名搜尋＋「其他」／「得獎」掣＋「？」卡獎項名＋跳格掣＋請柬讀全晚表＋語言統一 | ＋6,767 | Playwright 28／28；suite 454／16（分支；逐個直跑 PASS） |
| J8 回顧收口＋病倒交代 | `7b24e9ba` | 手帳殼頂常駐「重睇結局總結」＋結局後預設回憶頁＋病程進度行＋週結算紙病假行 | ＋1,065 | suite 458／11（分支）；Playwright 定點 24／24 |
| J9 G4 量度＋G5 實機驗收 | `0468d75a` | G4 靜默鎖證實＋1 行遷移通知（舊檔載入即彈鎖定 modal）；G5 N15 長段／送禮去數字化實機 PASS | ＋521 | suite 449／19 第二跑（8 項 .py static 逐個直跑 PASS） |
| J11 巧遇文案改寫 | `40125537` | ENC79_DLG 全量改寫 79 句（顧明輝「夜總會」→酒廊 6 句、駱家聲「廟街」→舊貨攤 1 句）；13 核心詞歸零 | −243 | suite 457／11；實機截圖 3 張 |

## 合併紀錄（統籌，2026-12-10 晚）

- 11 票逐票 `git fetch <副本路徑> <分支>` → `git merge --squash FETCH_HEAD` → commit；各票分支 HEAD 事前逐一核實。
- index.html 衝突只出喺 J7 一票（對 J3／J4）：三處全部雙邊合併，唔係二揀一——(1) worksWall526 狀態（J7 q／won）＋J3 worksJobsOpen528 並存；(2) 空牆訊息用 J7 搜尋感知版＋J3 誠實 note528 並存（J7 舊承諾句已被 J3 版取代，合併嗰陣確認 return 行係 J3 版）；(3) 頒獎卡 img 保留 J3 onerror＋J7 data-cat528 並存。合併後 grep 核實 0 conflict markers，兩邊功能字串齊全。
- 其餘測試釘檔衝突（gift185／rom159／rom176／tang152／tang171／tang173／text125／travel114 八檔，每票 resync 各自改同一批釘）一律取 main 版，之後一次過 final resync（見下）。
- J2 合併嗰陣確認：staged diff 含 rumorEcho 0 處；J6 亦然。

## Final resync（`qa528/resync528_final.py`，commit `f22f72c8`）

- 方法：difflib 由基線 14703643 映射全部釘行，內容逐字核實純漂移；寫檔 regex 錨點（唔用舊數值硬對）。
- 結果：總行數 59249→59427；openLoc DEF 53606→53784（L53784，全部 +261 行都喺 DEF 之前）；wrapper 38836→38949；travel114 FREE 44→45（**＋J5 L35241** `openLoc(clue.loc, {travelFree:true})`，commit 提示「去搵佢」掣）、COUNT 13 不變、openLoc( 總數 63→64。
- rom159／176／tang152／text125／tang173 各錨點新行見腳本輸出（例：rom159 block 34788、rom176 block 51541、tang152 [20325]／[20514]）。
- awards 六檔（160／170／177／181／211／62／64_chibi）＋v403 全部內容搜尋式斷言，無絕對行號釘，唔使 resync。

## 合併修正（兩單，全部係合併層問題，唔係各票實裝問題）

1. **re.sub 食咗 backslash-n**（commit `13592c60`）：final resync 第一版 `re.subn(pat, repl, s)` 將取代字串入面嘅 `\n` 解讀做真換行，gift185／tang171／tang173 嘅 `count("\n")` 斷言變 SyntaxError（第一輪全套 suite 456／15 嘅其中 3 項）。修法：三檔逐檔修返 `\\n`＋`sub_file` 改經 lambda 傳 repl；教訓已寫入腳本註解——以後 resync 取代字串一律經 lambda，唔好直接傳字串。
2. **j8 掣數釘 115→117**（commit `735f5742`，amend）：J8 測試釘 `html.count('<button') == 115`，J7 加咗 2 個 `<button` 字面（作品牆「得獎」掣 wonChip528＋典禮揭曉行多一粒掣），合併後實數 117。修法：釘改 117＋註明來源；J8 掣本身係 span，唔佔數。教訓：`grep -c` 計行唔係計出現次數——J7 初查誤讀 116（有一行含兩個 `<button`），以後計掣數用 Python `str.count`。

## Suite 證據

- 第一輪（resync 後、修正前）：`~/workspace/linji-player-ui-v528-2026-12-10/suite528_final.txt`，**456／15**——11 穩定＋gift185／tang171／tang173（上述 SyntaxError，逐個直跑揭發）＋j8_528（掣數釘，見上）。
- 第二輪（兩單修正後）：`~/workspace/linji-player-ui-v528-2026-12-10/suite528_final2.txt`，**460／11**——11 項同 v527 基線逐項相同（slot50×2、wrap38×2、flash51、soft_tip_111、start53、weave43／44／49、wf5_87），零新增。PASS 457→460（＋3：J7 新測試 ×2、J8 新測試 ×1）。
- `qa296/derive296.json` 兩輪後已還原，唔入版。

## 驗收（波級）

- 各票定點驗收見上表（J2 全程零播種 E1、J5 六線播種定點、J8 定點 24／24、J3／J7 Playwright）。
- 合併後短程零播種實駕（統籌，`accept_short/`）：新局 → 跳過教學 → day 0 開局劇情（何生來電）→ 手帳（J8「重睇結局總結」在位、hidden、文案正確）→ 事業頁 → 作品牆空牆，全程 pageErr 0、consoleErr 0。播種探針（S.wrapHistory 加 2 部，探針用）：搜尋框「搜尋片名…」＋「得獎」／「其他」掣＋誠實註腳（>0 變體）＋搜尋「銀禧」空牆句全部正常渲染；唯一 404 係 `assets/posters/poster-gig_1990_film_101.webp`（已知資產債 0／203，J3 onerror 已處理，唔係合併問題）。附帶發現：牆顯示《梭哈》而非播種標題（ gigId 反查 GIGS 攞真名），拍攝簿 2 部但牆只 1 部（gig_1990_tv_201 無對應 GIGS 紀錄被濾走）——播種寫法問題，唔係實裝問題。原始碼探針：endingThreeYear528／worksWallWonTitles528／rom528CommitNotice／poster59Path 檔案路徑／works-search528／stat-scale453／data-works526-won 全部在位。
- 誠實缺口：**合併後零播種全程重玩到結局未做**——J2 嘅 E1 全程跑喺 J2 分支（未含 J3–J11），J8 指出 fullarc driver 有三處過時（無 proxy、開局掣文案、報紙 modal 循環）要修先重跑；全弧驗收留待下一波開工前補做，唔好講成已驗收。
- J5 零播種真玩到結局未做（播種定點＋單元測試代替）；J8 全弧同上。

## 跟進票（唔阻 v528 落地）

- J10 G1 gap（等拍板）：三檔測試「＋補差1390」，0 主檔字節。
- rumorEcho 接入（＋200–400 字節）／刪除（淨減 1.5–2.5KB）（等拍板）；J6 已做部分完全避開 rumorEcho。
- E1 結局 CG 構圖、B16 影角色（等拍板，資產票範圍）。
- J1 殘留：L9062 行尾註釋＋測試斷言仍寫「聲望 0／350＋人氣 0／300」，實情只出人氣 0／300（聲望分支係死碼），日後清理。
- J9 探針附帶發現：`careerStats95Of`／`leadStats229Of` 優先讀累計計數器，淨清 `wrapHistory` 會留低舊數（真正零殺青局唔建立計數器，J2 讀數正確，唔係 bug；探針寫法要注意）。
- 全弧驗收（見上）：修 fullarc driver 三處過時後，零播種重玩同一路徑到結局。
- 下一波開工前再檢討主檔上限（現 headroom 75,547 字節，約 3–5 波）或分拆主檔（觸發條件：再重訂多兩次至約 6.1 MB，或原生時間表確定推遲）。

## 紅線核實

- 結局門檻／頒獎贏線 0.875／金額／扣款週次／SAVE key／年份 source／STAT_MAX：無票改動；v525／v526／v527 truth helper 只讀唔改。
- 上限：H0 批 +100,000 就係上限，無票再加；最終 5,851,368 ＜ 5,926,915。
- 無圖誠實：J3 註腳分兩態，唔假裝有圖；J7「？」卡用 CSS 唔係假圖。
