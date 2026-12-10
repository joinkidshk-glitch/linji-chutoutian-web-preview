# NOTES_V20A526_E4 — 玩家階段適配（日常循環減負第三波 E4）

工作副本 `linji-work526-E4`（分支 `v526-E4`，基線 `160cca13`，E1＋E2＋E3 已入）。
主檔 5,765,197 → 5,772,225 字節（+7,028），上限 5,826,915，餘 54,690。
驗收報告：`~/workspace/linji-player-ui-v526-2026-12-10/qa526_E4/REPORT.md`。

## 改動（只改呈現層候選資格同文案分支，數值／門檻／獎勵／結局／人情／頒獎贏線 0.875／SAVE key／年份 source 全部唔郁）

### E4a 通告欄
- `board526SealEligible(g)`（新 helper）：fame ≥ 100 嗰陣 category「臨記通告」唔入紅印候選。界定用 category 唔用 tier（全庫 330 張，臨記通告 120 張，tiers 分散五級，tier 唔可靠）。
- `doScout` 紅印計法改由候選池計 `maxPay524`；保留 `test_v524d_board.js` 釘住嘅逐字字串同兩個紅印字串；加同分並列守衛。全部可報名都係臨記嗰陣無印。
- `board526EmptyLine()`（新 helper）：空欄按聲望分三版——< 40 早期／40–99 中期／≥ 100 後期；唔用週數做主判準（低聲望後期玩家仍然需要早期建議）。

### E4b 報紙／頒獎
- `newspaperPlayerRef` titled 級再分級（門檻 15／40 唔郁）：fame ≥ 100 →「當紅紅星阿偉」；否則有 `S.awardsLog` won 紀錄 →「得獎小生阿偉」；否則留返「人氣新人阿偉」。`TRAJ_PAPER_REF49` 覆寫仍然優先。
- `VENUE99_PRESS_DEK` 三句＋`VENUE99_NP_DEK` 兩句改通用寫法，唔寫「第一次／新人」（保留金禧大酒店）。
- 新 helper 群 `awards526PriorMediumWins`／`awards526PriorCeremonyCount`／`awards526WinLine`＋`VENUE99_INVITE_DEK_AGAIN526`／`awards526InviteDek`：請柬 dek 同 winLine 按入圍／贏獎次數分首次／再度版，計數讀 `S.awardsLog`（建 pack 嗰陣今屆未寫入 log，見到嘅全係往屆）。
- `AWARDS188_CATEGORIES` 加 `winLineRepeat` 欄位（只係 `cat_ad_lead_m`／`cat_music_newcomer` 兩格）；`buildAwardResultPack` 接線。

### 錨點核實（SPEC 行號對 f74e5c3e，live 行號已漂移）
- `PAPER_NAME_TITLED = 40` **喺 live repo 唔存在**；實際係 `PAPER_NAME_TIER_TITLED = 40`（L43125），另有 `PAPER_NAME_TIER_NAMED = 15`（L43124）；`newspaperPlayerRef` L43133。
- `VENUE99_INVITE_DEK` **無 TV 項**（只有 ad／music／film）；TV 請柬 dek 用 stub 原句（`content/STUB_AWARDS_CEREMONY_v1.json:40`），再度版由 `awards526InviteDek` 喺原句上改寫。

### 測試
- 新增 `tests/test_v526e4_logic.js`（19 項斷言）：ALL PASS。
- 全套 suite：**TOTAL PASS 455 FAIL 11**（`qa526_E4/suite526_E4.txt`），FAIL 清單同 E3 基線 11 項穩定 pre-existing FAIL 完全相同；+1 PASS 係新增測試。
- Resync：E4 淨 +105 行，6 個測試檔新 FAIL（零行數漂移釘行／總行數帳本＋T03 文案釘）已用 `qa526_E4/resync526e4.py`（difflib 映射＋單次掃描 dict 查表，內容逐字核實純漂移；歷史註解行唔郁）修復；`test_newspaper214_award_logic.js` 嘅 `NEW_AWARD_STUB` fixture 跟 live press dek 同步。`qa296/derive296.json` 已還原，唔入版。

## 驗收（Playwright 實駕，390×844）
- 紅印 A/B 對照（6 次獨立確認）：1992 夏九龍電視台板（fame 300），E4 紅印只落香港歲月（`duty392_ad_b`），接機群演（$644）無印；baseline（pre-E4，同一 seed）紅印落接機群演。截圖 `qa526_E4/e4h_board_1992summer_day882.png`（已目視）。
- 空欄三版真機 modal 文字＋截圖：早期／中期／後期各一（`e4h_empty_early.png`／`e4g_empty_mid.png`／`e4g_empty_late.png`；後期已目視）。
- 頒獎 pack 探針 `qa526_E4/probe_pack.js`：ALL PASS（`cat_ad_lead_m` 首次「第一次」／再度「再度」；請柬首次／再度版 music＋TV；後備 dek 無「第一次」／無「新人」）。

## 要跟進嘅張力（玩家視角判斷，唔係 bug）
- 1992 夏板上紅印落喺 $150「香港歲月」，$644 接機群演無印；按 SPEC 啱，但紅印文案逐字寫住「可報名中總片酬最高」，同一版面 $644 明明高過 $150，玩家肉眼會覺得紅印講大話——文案同新規則唔夾，唔係計法錯。建議跟進票：紅印文案加階段限定或加出印門檻；要改文案＋`test_v524d_board.js` 釘住嘅字串，唔喺 E4 授權範圍，今次唔郁，等拍板。

## 未覆蓋
- E4b 全程真玩贏獎兩次以上同一格未做，只做咗定向 pack 探針。
- 報紙稱呼 fame ≥ 100「當紅紅星阿偉」只經 unit test 證實，未經全程真玩報紙版面目視。
- 探針發現（非 E4 範圍）：seeded day-jump（S.dayIndex 由 0 直跳 882）之後，第二次入天星音樂會觸發 N2「後巷」主線（11 節），探針完成故事後玩家彈返地圖，再入又重觸發——懷疑係 day-jump 令故事旗標唔完整嘅探針 artifact（v522 零播種全程並無 N2 卡住報告）。空欄中／後期已改用獨立 fresh-context 首次入場驗證，唔受影響。
