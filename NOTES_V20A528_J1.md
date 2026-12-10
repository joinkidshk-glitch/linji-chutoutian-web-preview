# NOTES_V20A528_J1 — v528 第五波「回報與高潮」J1：F2 殘留 `.stat-scale453` 仍被隱藏

- 工作副本：`~/workspace/linji-work528-j1`（接手上一手工人已建好嘅乾淨 clone，唔係重新 clone）
- 分支：`v528-j1`，基線 main `14703643`（v527 已落地，suite 457／11）
- 上限：H0 票另行處理 +100,000 → 5,926,915，本票冇郁上限常數

## 開工核實（逐項 grep 對 live main，唔用舊行號硬上）

| 錨點 | 實測行號 | 結果 |
|---|---|---|
| 隱藏規則 | `index.html:7763` | `#home-pane-stats389.stats-grid.stat.barline,....stat-scale453{ display:none!important;}` 屬實 |
| v527 F2 條形還原 | `index.html:9061`（＋`9570` 第二條還原規則 `.stat:not(.stat-stress).barline`） | 只還原 `.barline`，`.stat-scale453` 冇還原，屬實 |
| 模板 | `index.html:57477`（`ledgerStatsParts`） | 只有 `fame`／`popularity` 兩行出尾標；`dispCap418`：fame=350，其餘=300 |
| 註腳 | `index.html:38235`（`renderStatsPane389`） | 「七圍與人氣以 300 作量尺」屬實 |
| `.stat` 佈局 | `index.html:7762` | `display:grid; grid-template-columns:1fr auto`，尾標必須 `grid-column:1/-1`，屬實 |

## 重要發現：聲望行唔喺資料卡頁（v467 設計決定，唔係 bug）

- `ledgerStatsParts` 嘅 `keys` 係 `["acting","stage","vocal","looks","stamina","iq","charm","stress","popularity"]`——**冇 `fame`**。
- `renderStatsPane389` 註明（v467 UI66）：「聲望／信用只留頁首便箋，資料卡不重複」。
- 實機 `#home-stats` 頁首便箋：`存款 $1,200　幕前聲望 5　業內信用 10`——聲望喺嗰度，唔喺卡面。
- 所以模板 `fame` 分支係死碼；資料卡頁實機能出嘅尾標**只有人氣 0／300**，冇聲望 0／350。
- 本票原 brief 寫「聲望行 0／350＋人氣行 0／300 兩個端標」——**前半句前提唔成立**。要出聲望尾標就要加返一整行聲望行，係設計改動（推翻 v467），唔係 1 行 CSS 還原，超出本票範圍，留待拍板。**本票只還原實際存在嘅人氣尾標。**
- 其餘七圍＋壓力行本來就無尾標，冇加。冇改 STAT_MAX（999）、冇改量尺口徑、冇改註腳文字。

## 改動（2 檔）

1. `index.html:9063`（加喺條形還原規則之後，1 行，+308 字節連註釋）：
`#home-pane-stats389.stats-grid.stat.stat-scale453{ display:flex!important; grid-column:1/-1; justify-content:space-between;}`
- `grid-column:1/-1` 必須（`.stat` 係 `1fr auto` 兩欄，唔跨欄會縮喺右欄）。
- `justify-content:space-between`：令「0」貼左、「300」貼右（仿 `#home-pane-ledger.stat-scale453` L4334 寫法）；brief 建議句冇呢個，唔加會兩粒字黐埋左邊。
2. `tests/test_v403_static.py`（第 48 行之後加 1 行斷言，仿第 47–48 行條形斷言範式）：
`chk('⑤ 資料卡量尺端標可見（v528 J1：…）', '#home-pane-stats389.stats-grid.stat.stat-scale453{ display:flex!important; grid-column:1/-1' in src)`
- 冇加 `display:none not in src` 嗰半：L7763 隱藏規則原句仍在（被後面 `!important` 還原規則壓過），加咗會誤 FAIL。

## 實機驗證（Playwright，`qa528_j1/drive_j1.py`）

- 環境：venv `/home/hatch/pwenv49/bin/python`；headless shell `/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/...`；proxy `127.0.0.1:18081` 已起；本地 `python3 -m http.server 8932` 服工作副本；viewport 390×844 dsf 2；零播種新局（`#btn-new` → 跳過教學 → 寫手帳 → 帳本組 → 能力與狀態）。
- 結果（`ALL PASSED`）：
- 尾標恰好 1 個：人氣（另計）`0／300`，computed `display:flex`，rect 316.2×25.2；
- 尾標同數值行零重疊（`overlapV: false`）；
- 條形 9／9 可見；
- A／B 對照（改前 stash vs 改後）：改前尾標 `display:none` rect 0×0；改後 `flex`；人氣行條形闊度同為 5px（值 0 → min-width），條形闊度不變。
- 截圖：`qa528_j1/shots/j1_stats389.png`（人氣行見到條形下「0 …… 300」，七圍／壓力行無尾標，註腳「七圍與人氣以 300 作量尺」在場）＋ `j1_stats389_full.png`。
- 目視：尾標字體沿用卡面繼承字階（比記數簿 L4334 嘅 10.5px 大），同卡面手寫風一致，唔壓數值，合理，唔收細。

## 全套 suite——⚠️ 8 項新增 FAIL（純行數漂移，已停低，唔 commit）

- `bash qa131/run_suite.sh . /tmp/suite528j1_out.txt`（註：第一次誤以無參數起咗，OUT 為空令結果無處寫，已 kill 重起；正確用法要帶 `ROOT OUT` 兩參數）
- TOTAL：**PASS 449 FAIL 19**（總數 468，同基線一致）
- poster85／ux68：**全部 PASS**——主檔 5,822,675 仍低於舊上限 5,826,915，brief 預期嘅漂移冇出現。
- 19 項 FAIL 當中 **11 項係基線已有**（已用 `git stash` 喺 pristine `14703643` 逐個重跑核實，11 項同樣 FAIL）：`test_slot50_logic.js`、`test_wrap38_logic.js`、`test_flash51_static.py`、`test_slot50_static.py`、`test_soft_tip_111_restore.py`、`test_start53_static.py`、`test_weave43_static.py`、`test_weave44_static.py`、`test_weave49_static.py`、`test_wf5_87_static.py`、`test_wrap38_static.py`——同 v527 嘅 11 項穩定 pre-existing FAIL 一致。
- **8 項新增 FAIL，全部係我加嗰 1 行（L9063）令之後行號 +1 嘅純漂移，內容本身零變動**（逐項核實）：
  1. `test_gift185_static.py`——總行數 59166 vs 預期 59165（公式尾未加 J1）。
  2. `test_rom159_static.py`——6 個行號釘（block 頭／bumpRel／CMT_lan_commit／StoryPlay 預備鉤／載入覆寫呼叫／rom159SoMeetGate）。
  3. `test_rom176_static.py`——6 個釘（NPCS lan L6152／載入點／ROM176 block／rom176ApplyGiftOverrides／addLocTalkGiftActs／openLoc 攔截）。
  4. `test_tang152_static.py`——`normaliseTangStub152` 兩釘（定義行＋TEXTFIX 前呼叫行，`lines()[]` 索引）。
  5. `test_tang171_static.py`——總行數＋openLoc DEF 行。
  6. `test_tang173_static.py`——總行數＋openLoc DEF 行。
  7. `test_text125_static.py`——3 個錨點 `ls[15382/15699/22248]`；INFO 行直認內容而家喺 15383／15700／22249（+1）。
  8. `test_travel114_static.py`——免費清單釘行（10777／12407／19724／19737／19749…）指到下一行（帶旗）。
- 按 brief「11 項以外新增 FAIL 停低回報」：**已停低，冇 commit**，等統籌決定修法：
  - **(a) 照 repo 慣例做 resync**（如 `qa527/resync527_final.py`）：difflib 映射＋單次掃描 dict 查表（唔逐對 re.sub，見 AGENTS.md v160／v162 教訓），8 檔釘行 +1、總行數公式加「＋v528 J1 +1」，逐項核實內容逐字相同純漂移；之後重跑 suite 應返 457／11。
  - **(b) 改我嗰行 CSS 寫法**：將還原規則接喺 L9062 `.barline i` 嗰行尾（同行多規則，檔內 L9570 等已有先例），淨行數 0，8 檔釘行完全唔郁，唔使 resync；但一行會變長，風格上稍遜於獨立一行。
- `qa296/derive296.json`：重跑後已 `git checkout -- qa296/derive296.json` 還原，唔入版（`git status` 已乾淨，只剩本票 2 改＋2 新檔）。

## 收尾：統籌拍板 (b) 零淨行數寫法（2026-12-10）

- 決定：唔做 resync（合併嗰陣最終 resync 會一次過重對全部漂移，J1 單獨 resync 會被重做）。將 L9063 還原規則搬去 L9062 `.barline i` 行尾（同行多規則，檔內 L9570 有先例），刪走獨立一行。
- 執行：開工先核實副本狀態——HEAD `14703643`、分支 `v528-j1`、`M index.html`／`M tests/test_v403_static.py`／`?? NOTES_V20A528_J1.md`／`?? qa528_j1/`，diff 同工人回報一致（index.html 只加 L9063 一行＋註釋，test 只加 1 行斷言）。
- 接駁檢查：L9062 原行以 `}` 收尾，後面加空格再接新規則＋原註釋 verbatim；兩條規則之間有正確分隔，CSS 語法有效；註釋保留喺同一行尾，淨行數 0 增。
- 結果：`index.html` 回復 **59,166 行**，字節 **5,822,675**（5,822,367＋308；搬行前後字節不變——刪 1 個換行、加 1 個空格，互相抵銷）。`git diff --stat`：index.html 2 +-（1 行改）、test 1 +。
- `test_v403_static.py` 新斷言唔使改：斷言係 grep 字串（`'#home-pane-stats389 .stats-grid .stat .stat-scale453{ display:flex !important; grid-column:1/-1' in src`），唔係行號釘，搬行後仍然搵得到；重跑全過（新 J1 斷言 PASS）。

## 全套 suite（(b) 寫法後重跑，2026-12-10 晚）

- `bash qa131/run_suite.sh "$PWD" /tmp/suite_j1_out.txt`（註：中途第一次誤以無參數起咗，OUT 為空令結果無處寫，已 kill 重起；正確用法要帶 `ROOT OUT` 兩參數——同工人上次同一錯誤）
- TOTAL：**PASS 457 FAIL 11**（總數 468，同基線一致，返晒 v527 水平）
- 11 項 FAIL 逐項對過，同基線 11 項穩定 pre-existing FAIL 完全一致：`test_slot50_logic.js`、`test_wrap38_logic.js`、`test_flash51_static.py`、`test_slot50_static.py`、`test_soft_tip_111_restore.py`、`test_start53_static.py`、`test_weave43_static.py`、`test_weave44_static.py`、`test_weave49_static.py`、`test_wf5_87_static.py`、`test_wrap38_static.py`——**零新增 FAIL**，8 項漂移全部消失，唔使 resync。
- poster85／ux68：**全部 PASS**（`test_poster85_static.py`、`test_ux68_static.py`、`test_ux68_logic.js`）。
- `qa296/derive296.json`：重跑後已 `git checkout -- qa296/derive296.json` 還原，唔入版。
- 註：重跑期間另有 J2／J4／J8／J9／J11 兄弟票 suite 並行，CPU 爭用下全程約 35 分鐘；結果不受影響。

## 已知前提更正（統籌 brief 指示，記入 NOTES）

- brief 話「聲望行 0／350＋人氣行 0／300」——前半句唔成立。`ledgerStatsParts` 只有七圍＋壓力＋人氣，無 `fame`；v467 UI66 拍板聲望／信用只留頁首便箋，資料卡不重複；模板 fame 分支係死碼。實機能出嘅尾標只有人氣 0／300，本票修復範圍就係呢個，唔加聲望行。（同上文「重要發現」一節結論一致；L9062 行尾註釋同 test 斷言描述沿用工人原寫法「聲望 0／350＋人氣 0／300」，未逐字改，留待日後清理時一併處理。）

## 主檔字節

- 改前：5,822,367；改後：5,822,675（+308；規則本身約 130 字節，其餘係中文註釋）
- 上限 5,926,915（H0 已處理），頭房充足。
