# NOTES_V20A526_E8 — 語言層收尾（D2-1＋D2-7）

- 基線：`160cca13`（v526 E3 已入，suite 454／11）；工作副本 `~/workspace/linji-work526-E8`，分支 `v526-E8`。
- 施工單：`~/workspace/linji-player-ui-v526-prep-2026-12-10/SPEC.md` §E8 ＋ `part_D_settle_lang_helpers.md` §2 ＋ `ANCHORS.md`「語言殘留」。
- 證據：`~/workspace/linji-player-ui-v526-2026-12-10/qa526_E8/`（單元探針 `probe_e8.js`／`probe_e8.log`、瀏覽器探針 `probe_e8_browser.py`／`browser.log`、截圖、`suite526_E8.txt`）。

## 改咗乜（只做兩處＋一個測試斷言同步）

### D2-1 — E4 專屬 crisis beat `speaker:"系統"` → `""`
- 錨點核實（行號對基線已漂移，SPEC 寫 L17834，實測 **L17874**）：`ending410EveNode`（L17850 起）內
  `const crisis = { speaker: "系統", kind: "system", lines: [...] }` → `speaker: ""`，`kind:"system"` 保留，對白兩句一字唔郁。
- 點解安全：`spIsSystemBeat`（L14896）`kind==="system"` 即回 `true`，speaker 值唔影響抑制；`currentLine`（L15233–15238）system beat `displayName` 寫死 `""`。修後 `index.html` 全檔 `speaker: "系統"` 歸零（grep 0 命中）。
- 唔郁：content pack 174 處、`story_beats_phase1.json` 4 處、`content/tutorial_zh_HK.json` 7 處（已修妥）、草稿檔——全部留 pack 清理票／唔理。

### D2-7 — `showResult` 有選項版零 notes 唔再出系統味 fallback
- 錨點核實：`showResult` L15617；fallback L15666；有選項版 body L15732–15737；無選項版 L15727–15731（本身已以 `notes.length` 把關）。
- 修法（SPEC 選項 a：同無選項版看齊）：① `lis` 刪 `|| "<li>選擇已記下。</li>"`；② 有選項版 body
  `<p class="sp-impact492">劇情影響</p><ul>${lis}</ul>` → `${notes.length ? `<p class="sp-impact492">劇情影響</p><ul>${lis}</ul>` : ""}`。
  零 notes 抉擇結算唔出 `<ul>`、唔出「劇情影響」標題、唔出「選擇已記下」；有 notes 照出 list。`playerNotes`（L15575 起）防線唔郁，唔繞過。
- 修後 `index.html` 全檔「選擇已記下」歸零（grep 0 命中）。
- 附帶：L15660 註解同步改寫（刪字面「選擇已記下」，免新斷言被註解誤觸）。

### 測試同步（唯一例外改動）
- `tests/test_ending525_B4_logic.js:59` 原斷言釘住舊行為（「有選項版『你的選擇』／『選擇已記下』保留」），同 D2-7 修法直接衝突——已改為新行為斷言：
  有選項版保留「你的選擇」＋`showResult` 內無「選擇已記下」；加一斷言：兩版皆以 `notes.length` 把關（共 2 處）。
  其餘斷言唔郁。呢個係行為變更本身要求嘅測試更新，唔係為咗過 suite 而放寬。

## 驗收

### 靜態
- `grep -c 'speaker: "系統"' index.html` → 0；`grep -c "選擇已記下" index.html` → 0。
- `git diff --stat`：`index.html` 4 行改、測試檔 2 行改（＋1 行），**行數零漂移**（總行數唔變，kwan151／tang152 類釘行唔受影響）；主檔 5,765,393 字節（基線 5,765,197，＋196 字節，註解為主），上限 5,826,915，餘 61,522。

### 單元探針 `probe_e8.js`（抽真 `showResult`／`ending410EveNode`／`spIsSystemBeat` 執行）— 14/14 PASS
- D2-1：E4 局 crisis beat 插喺倒數第二位、speaker `""`、kind 保留、對白逐字相同、`spIsSystemBeat` 照認旁白；非 E4 局唔插。
- D2-7：零 notes 有選項抉擇結算無 fallback、無 `<ul>`、無「劇情影響」標題，但保留「你的選擇」＋選項名；有 notes 照出 `<ul>`＋真 notes＋標題；無選項版零 notes 無倒退。

### Playwright 實駕 `probe_e8_browser.py`（390×844，headless shell，本地伺服器＋127.0.0.1:18081 代理）
- **D2-1 PASS**：新局 → in-page 將 `S` 改寫成真 E4 狀態（fame 60、industryCreditDelta −30 → 信用 0、wrapHistory 6 宗自選廣告橫跨 6 個月、film／tv 擔正 0、獎 0、幕後職務 0；讀真 `resolveEnding410` 判定鏈）→ `StoryPlay.start('N17', {force:true})` → 真 UI 點擊逐句播到第 47 撳，crisis beat 出現（第 19／22 節，本句 1/2），截圖 `e8_02_crisis_beat.png`：旁白紙面「（化妝間門口，何生剛剛接完一個電話，面色不太好：」，**無任何講者名牌**（`.sp-speaker` 0 個，`sysSpeaker=[]`），無「系統」。`crisis_state.json` 有記錄。
- **D2-7 回歸 PASS**：reload 後 `StoryPlay.start('N1', {force:true})`，揀「跟張子駿班底學動作戲」→ 確定選擇 → 結算 `e8_03_settlement.png`：有「你的選擇」＋「劇情影響」＋`<ul>` 兩行真 notes（`settleHasUl=true`，`settleHasFallback=false`）。有 notes 版呈現無倒退。
- 探針過程發現兩個坑（已入探針，唔係產品問題）：① 主 script 係 IIFE，`resolveEnding410` 唔係 global——in-page stub 函數無效，必須改寫 `S` 行真判定；② 新局要撳「新遊戲」先有 `S`（title 畫面 `S` 係 null）。

### 全套 suite — `suite526_E8.txt`：**TOTAL PASS 454 FAIL 11**，同基線 454／11 一致
- 11 項 FAIL 逐檔對過 E3 嘅 `suite526_E3.txt`，同一批：`test_slot50_logic`、`test_wrap38_logic`、`test_flash51_static`、`test_slot50_static`、`test_soft_tip_111_restore`、`test_start53_static`、`test_weave43_static`、`test_weave44_static`、`test_weave49_static`、`test_wf5_87_static`、`test_wrap38_static`——全部係穩定 pre-existing，零新增。
- `qa296/derive296.json` suite 重跑後再生，已 `git checkout --` 還原，唔入版。工作區最終只剩 `index.html`＋測試檔兩改。

## 未覆蓋／明講
- **D2-7 零 notes 實例搵唔到**：掃過全部 `content/*.json`——零個抉擇嘅 effects 會經 `applyChoice`＋`playerNotes` 後得零 notes（flags 會變「旗標」但被過濾；已知 stat／金錢經 `apply()` 會出可見行；rel／tags／ripple 會出翻譯行；`eff.notes` 會保留）。即係話 D2-7 觸發條件喺現行 pack 無真實個案，係防禦性收尾；驗收靠靜態＋抽真函數嘅單元探針（上面 14 項），唔係實駕命中。日後 pack 加咗 flags-only 抉擇嗰陣，呢個分支先會真正行到。
- **無全程零播種 E4 真玩**：由 day 0 打到 N17 前夕要成局 E4 路線，超出細票範圍；D2-1 實駕用定向探針（in-memory 真 E4 狀態＋`force` 開 N17＋真 UI 逐句點擊），渲染層係真路徑。crisis beat 第二句「站得有多高…」喺同一 beat 嘅第 2 句，截圖嗰刻只播到第 1 句（逐句渲染），第二句未同屏驗證——beat 數據本身單元探針已逐字核實。
- 第一輪 browser probe 因上述兩個坑失敗（`e8_02_NO_crisis.png`／`e8_03_NO_settlement.png` 留喺證據目錄做失敗記錄），修正探針後第二輪全過；失敗圖唔代表產品問題。
