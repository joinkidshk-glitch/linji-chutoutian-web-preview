# v528 J9 Probe 報告 — G4 舊檔靜默鎖量度＋遷移通知驗證、G5 實機驗收

工作副本 `~/workspace/linji-work528-j9`（分支 `v528-j9`，HEAD `14703643`＝main v527）。
方法：Playwright（venv `/home/hatch/pwenv49/bin/python`；Chromium headless shell `chromium_headless_shell-1248`；網絡經 `~/workspace/local_proxy.py` 127.0.0.1:18081；viewport 390×844 dsf 2；播種直接寫 localStorage key `starVolunteer_map_v19w`，唔經 `saveQ`）。
`rom159*`／`saveQ`／`contFromSlot` 係大 script IIFE 內部閉包變數，唔係 window global——probe 只用 window 暴露入口（標題畫面掣、`window.S`、`StoryOC.bumpRel`、`StoryPlay.start`、`GiftShop`），同玩家實際路徑一致。

## 接手狀態

上一手工人做到一半被 daemon restart drain 中斷，留低 `qa528/probe_j9/`：
`probe_j9.py`＋`probe_j9_results.json`（A1／A2／A3＋B1）、`probe_j9b.py`＋`probe_j9b_results.json`（B2 最愛，rel 2）、`probe_j9c.py`＋`probe_j9c_results.json`（B2 差反應）、截圖 19 張。
統籌已核實副本狀態，續做部分：G4 fix＋驗證（probe_j9e／j9f）、B2 最愛乾淨版（probe_j9d）、NOTES、commit、suite。

## A. G4 量度（基線 build，probe_j9.py）

| 檢查 | 結果 |
|---|---|
| A3 生態路徑：舊檔 `rel_hiu=5`、無旗 → reload → 「繼續」 | flag `false→true`，who `hiu`；`pendingNotice` 仍 `null`；無 modal、無 toast。**靜默鎖證實，翻轉 1 次** |
| A1 受控觸發：`StoryOC.bumpRel('rel_choi',1)` | 同上：flag `false→true`、who `hiu`、`pendingNotice null`、無 modal。翻轉 1 次 |
| A2 綁定：`hiu 5 ／ choi 5` | 首位 `hiu` 勝出，`pendingNotice null`——**玩家無從選擇，靜默鎖可能鎖錯人證實** |
| A2 對照：`choi 6 ／ hiu 5` → `choi`；`choi 5` 單獨 → `choi` | 次序正確，跟 `order = ["hiu","choi","lan","xu","yip","so"]` |

結論：probe 證實靜默鎖 → 按票要求落一次性遷移通知（唔係「只量度＋記錄」）。

## B. G4 fix 驗證（fix 後 build，probe_j9e.py／probe_j9f.py）

Fix：`rom159EnsureLock()` 立旗後加 `if(!st.pendingNotice) st.pendingNotice = { type:"lock", who:best };`（6 行，+521 字節）。

| 檢查 | 結果 |
|---|---|
| E1 舊檔載入（同 A3 狀態） | flag `true`、who `hiu`；**鎖定 modal 即刻彈出**（「你心入面已經有人喇／由今日起，你揀咗林曉晴……」＋「知道喇」）。`pendingNotice` snapshot 係 `null`——因為載入路徑本身已經 flush 並彈出 modal，通知已送達，唔係無咗 |
| E2 關閉 modal 後 | `pendingNotice` 保持 `null`、flag 仍 `true`——通知一次性，唔重複彈 |
| E3 綁定 5v5 | who `hiu`，`pendingNotice`＝`{type:"lock", who:"hiu"}` |
| E4 新 bump 4→5（push1 階段，probe_j9f） | `bumpRel` 回傳 5，rel 4→5，flag `true`、who `hiu`、`pendingNotice` 恰好 `{type:"lock", who:"hiu"}`——`rom159SetLock` 通知原封保留，無覆寫、無重複 |
| E5 無假陽性（全 rel 0 bump） | flag `false`、`pendingNotice null` |

附註：j9e 初版 E4 設計失誤——只得 `R_hiu_meet` 嗰陣 pace cap 係 3，seed rel 4 再 bump 加唔到分，`rom159CheckLock` 正確行軟提示分支（`{type:"soft", who:"hiu"}`＋toast）。唔係 bug，已用 j9f（`R_hiu_push1` done，cap 5）修正並 PASS。

## C. G5 實機驗收（probe_j9.py B1、probe_j9b／c／d B2）

| 檢查 | 結果 |
|---|---|
| B1 N15 長段分頁（10 beats／12 行／最長 160 字，19 節點掃描中最長句） | 5 頁：p0–p3 右下角只見「▸」，p4 無「▸」；全部無 `n/m`、無「第 n／m 句」；主掣 p0–p3「繼續」、p4「下一句」。PASS |
| B2 最愛（rel 0 乾淨版，probe_j9d；林曉晴＋菠蘿油餐） | 金句「你們更親近了。」、收禮反應「最愛」、**無上限句、無關係數字**。PASS |
| B2 最愛（rel 2 版，probe_j9b） | 金句同上；另有上限句「關係已到目前劇情階段的上限；……」——因為 +3 啱啱撞上初遇 pace cap 3；句本身無數字，係 v527 G5 保留嘅防蝕警告，唔係殘留數字 |
| B2 差反應（probe_j9c；周采兒＋香水，因曉晴無 dislikes） | 金句「關係冷淡了些。」、收禮反應「唔鍾意」、無關係數字。PASS |

G5 兩項全部 PASS，**無殘留數字，唔開票**。

## 檔案

- `qa528/probe_j9/probe_j9.py`、`probe_j9_results.json`（上一手：A1／A2／A3＋B1）
- `qa528/probe_j9/probe_j9b.py`、`probe_j9b_results.json`（上一手：B2 最愛 rel 2）
- `qa528/probe_j9/probe_j9c.py`、`probe_j9c_results.json`（上一手：B2 差反應）
- `qa528/probe_j9/probe_j9d.py`、`probe_j9d_results.json`（本手：B2 最愛 rel 0 乾淨版）
- `qa528/probe_j9/probe_j9e.py`、`probe_j9e_results.json`（本手：G4 fix 驗證 E1–E5）
- `qa528/probe_j9/probe_j9f.py`、`probe_j9f_results.json`（本手：G4 fix 驗證 E4 修正版）
- `qa528/probe_j9/shots/`：截圖 26 張（上一手 19 張＋本手 7 張：`e1_after_load.png`、`e2_lock_modal.png`、`e2_after_dismiss.png`、`e4_fixed_fresh_bump.png`、`b2d_fav_picker.png`、`b2d_fav_confirm.png`、`b2d_fav_result.png`）
- `NOTES_V20A528_J9.md`（repo 根目錄）

## Suite

- 第一次全套（fix 後、resync 前）：**TOTAL PASS 450 FAIL 18**（基線 457／11）。18＝基線 11＋新增 7：`test_rom159_logic.js` D2（斷言舊靜默行為，同本票新行為衝突）＋6 檔 static 行號釘漂移（`gift185`／`rom159`／`rom176`／`tang171`／`tang173`／`travel114`）。
- 修法：D2 斷言改做新行為；`qa528/resync528_j9.py`（46 釘行逐個核實內容逐字相同，插入點之後各 +6）。逐檔覆驗全部 PASS（rom159_logic 136／0；gift185 ALL PASS；rom159_static PASS；rom176_static ALL PASS；tang171／173 各 22／0；travel114 RESULT PASS）。
- 第二次全套（resync＋D2 之後）：**TOTAL PASS 449 FAIL 19**（`qa131/suite_j9_out2.txt`；重跑後 `git checkout -- qa296/derive296.json` 還原）。
  19＝基線 11（逐項對過 `suite527_final2.txt`，齊晒）＋8 項全 `.py` static（`lan209_outline`／`levels75`／`loc96`／`locfull120`／`map159`／`map54`／`map97`／`mask146`）。呢 8 項第一次全套（同一 index.html）無 fail 過、逐個直接跑全部 PASS、無一檔掂過 J9 改動——屬 v151 教訓嘅 suite 波動，唔係回歸。J9 相關 7 檔第二次全套全部 PASS。
  結論：無新增穩定 FAIL；基線 11 項不變。
