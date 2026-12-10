# NOTES_V20A527_G4 — 確認層不可逆警告（鎖定／commit／BE）

- 版本：v527 第四波「劇情可信度」G4。基線 main `38a03f96`（v526，suite 455／11）。
- 主檔：`index.html` 5,791,244 → 5,797,980 字節（＋6,736），58,738 → 58,834 行（＋96）；
  上限 5,826,915，headroom 剩 28,935 字節，唔掂上限。無改任何門檻／旗／數值／SAVE key／年份 source。

## 做咗乜（4 處，全部只加呈現）

1. **三句警告 const（頂層，StoryPlay IIFE 外面）**——必須放外面：送禮／約會兩路喺 IIFE
   外面，放喺入面佢哋 `typeof` 會係 `undefined` 而跌返短句後備（實駕捉到，見下）。
   - 鎖定：`再行落去就會鎖定：邊個先到下一步，排他鎖就鎖邊個；鎖定之後唔可以轉。`
   - commit：`一旦 commit 不可轉：正式成為情侶之後，唔可以再轉人；就算之後保持距離，都唔可以返轉頭追第二個。`
   - BE：`關係就此結束：揀咗呢一步，之後唔可以再追返，commit 亦唔會再出現。`
2. **`storyChoiceConsequence236` 條件分支**（try/catch 包住）：commit 優先於 BE，BE 優先於
   鎖定（`R_*_ending` HE 同時寫 commit 旗＋rel +3，單出 commit 句唔疊句）。commit 判 flags
   尾 `_commit` 或 `CMT_` 節點；BE 判 flags 尾 `_be` 或 `flag_yip_be_route`／
   `flag_so_played_safe`／`flag_choi_deny_romance`；鎖定判 rel_+正數經 helper 預判。N17 句原樣保留。
3. **Helper `rom159WouldLock527(relKey, delta, nodeId)`**：純讀取，唔寫旗／唔 `saveQ`。讀原始鎖旗
   （唔經 `rom159LockedWho`，避開 `rom159EnsureLock` 靜默補鎖＋save 副作用）；cur ≥5、已鎖任何人、
   delta ≤0、非感情 rel 一律 false；分段封頂跟 `bumpRel`（push1 前 3、push1 後 5、push2 後 6、
   crisis 後 7；完成緊嗰節本身計新段）。
4. **送禮確認**（`openGiftPick`）：每件禮物撳入確認 modal 嗰陣，即場用 `calcDelta` 同一條數＋
   每週軟頂剩額預測實際落數，預測會衝上 rel 5 先加鎖定警告行；落 0 唔出警告。
5. **約會好回應**（`rom159DateScene`）：好回應會衝上 rel 5 嗰陣先經 `confirmChoice236`（鎖定警告句），
   確定先 `bumpRel`，取消返約會場景（金錢／日子早喺入場嗰陣已扣，唔重扣）；唔會鎖就維持原流程零確認。

刻意唔做：無加額外 flush 呼叫（確認框警告本身就係 SPEC P-C8 建議嘅「將軟提示併入抉擇確認框」
實現；結算閘輪詢已覆蓋故事完結後 flush）；無改 `rom159CheckLock`／`rom159SetLock`／
`rom159EnsureLock`／truth helper；無改排他鎖 rel 5／rel 6 commit 規則本身。

## 調查核實（C-U1–C-U8，全部對 live 工作副本重新 grep／實測）

- **C-U4（四線 commit，已修正調查前提）**：lan／xu／yip／so 嘅 commit 節點唔係經 pack
  `R_*_ending`，而係 runtime `COMMIT48_NODES` 追加（`CMT_lan_commit` 等），同 hiu／choi 行
  同一條 `pickChoice` → `storyChoiceConsequence236` 路；pack `R_*_ending` HE 選項亦寫
  `flag_*_he`＋`flag_*_commit`（rel +3），同樣經同一確認層。單點修復覆蓋六線兩條 commit 路。
- **C-U4 pack 實況**：六線 `R_*_ending` BE 選項寫 `flag_*_be`（rel −2）；crisis BE 類旗：
  `flag_choi_deny_romance`（R_choi_crisis 公關切割，rel −2）、`flag_yip_be_route`、
  `flag_so_played_safe`；`flag_lan_stepback`（R_lan_crisis 退後，rel −1）**唔斷線**
  （`commit48Available` 只查 `flag_*_be`），唔對佢出 BE 警告。
- **`flag_choi_deny_romance` 無 code 讀取**（`index.html` 內 0 次；但 `R_choi_ending` 嘅
  `openConditionsAny` 包含佢）。公關切割嘅 BE 警告係按 SPEC §2.5 定性＋任務明文要求做。
- **C-U3**：`rom159DateGate` 排他鎖句逐字核實：「你心裏已有（XXX），不能再約其他人。」
- **C-U2（軟提示 flush 時機）**：`rom159FlushNotices` 呼叫點全檔只得兩處——`enterHome` 同
  `openLoc`；flush 喺劇情進行中或 mask 開緊嗰陣 return false。連續劇情節點唔經呢兩點，玩家
  可以未見軟提示就鎖咗——缺口屬實。G4 以確認框即場警告覆蓋三路（劇情／送禮／約會）。
- **C-U7（v526 E2 結算閘後 flush）**：實機驗證（見下「驗收」）：關結算 modal 後約 1.6 秒彈
  鎖定通知。code 層：`closeModal()` 本身唔叫 flush，但 `showResult` 結算 modal 嘅掣有 wrap＋
  `onDismiss`，都會叫 `refreshLocAfterStory()`（即試一次，唔得就 50 ms 輪詢最多 20 次）。
- **C-U8（舊檔靜默鎖影響面）**：未能量化——workspace 內搵唔到舊檔樣本，唔估數。

## 驗收（Playwright 實駕，零播種新遊戲＋播種 S，viewport 390×844）

證據：`~/workspace/linji-player-ui-v527-2026-12-10/g4/`（`g4_results.json`、
`g4_1`–`g4_5` 截圖、`g4_6_cu7_flush.png`、`cu7_result.json`、driver `drive_g4.py`、
`drive_cu7.py`、recon 腳本）。

| 案 | 路徑 | 結果 |
|---|---|---|
| 1 劇情鎖定 | rel_hiu 4 → R_hiu_push2「我哋一齊捱」 | 確認框見鎖定句全文；取消後 rel／旗／save 零變化 ✓ |
| 2 commit | 真 UI offer：星河電視台「曉晴在廠景天台等你」→ CMT_hiu_commit「向她表明」 | 確認框見 commit 句全文；取消後 `flag_hiu_commit` 無寫入 ✓ |
| 3 crisis BE | R_choi_crisis「公關切割」 | 確認框見 BE 句全文；取消後 `flag_choi_deny_romance` 無寫入 ✓ |
| 4 送禮鎖定 | rel_hiu 4 → 星河電視台送卡帶（最愛 +3） | 確認框見鎖定句全文；取消後卡帶庫存完整、rel／save 唔郁 ✓ |
| 5 約會鎖定 | rel_hiu 4 → 約人出街 → 廠景天台 → 好回應「談起廠景那些辛苦事，一起笑」 | 確認框見鎖定句全文；取消返約會場景，rel 仲係 4 ✓ |
| C-U7 | 播種 soft pendingNotice → R_hiu_push2 → 關結算 modal | 1.58 秒後彈「你心入面已經有人喇」鎖定通知（知道喇掣）；pending 已清、rel 6、已鎖 hiu ✓ |

實駕教訓（driver 修正，唔係 code 問題）：`StoryPlay.start` 要傳字串 id（`findNode` 回 wrapper，
唔可以直接傳）；開局 N1 會自動開場搶 session（播種 done.N1 先）；地圖針係 `.pin[data-loc]`
（`.mn68` 標籤 `pointer-events:none`，撳唔到）；約會入口係地點板「約人出街」，唔係人脈頁；
`abort()` 只清 session 唔閂 UI，唔好靠佢消 N1。另：三句 const 初版放咗喺 StoryPlay IIFE 入面，
送禮／約會 modal 只出短句後備「再行落去就會鎖定。」——已移去頂層，兩路而家都出全文。

## 測試

- 新增 `tests/test_g4_lockwarn_logic.js`：23／23 PASS（抽 `storyChoiceConsequence236`＋
  `rom159WouldLock527` 獨立測試；覆蓋 push1／meet 封頂、已鎖、CMT commit、`R_*_ending` HE 單句、
  六線 BE、`flag_lan_stepback` 零警告、N17 原句保留、普通選項零警告）。
- Resync：`qa527/resync527_g4.py`（difflib 對位舊版 `38a03f96:index.html`，逐處斷言內容逐字
  相同純漂移）。移位釘：rom159_static 6 處、rom176_static 5 處、tang171／173 openLoc DEF、
  travel114 FREE 44＋COUNT 13＋DEF／WRAPPER、總行數 3 處（58738→58834，鏈尾追加「＋v527 G4 +96」）。
  派工摘要有三處勘誤（已實測修正）：`line_has(14782)` 係會郁（→14790）；tang173 CSS
  `lines[5490]` 唔郁；rom176／travel114 釘摘要無列出，一併 resync。travel114 FREE 集現係 44 處
  （唔係舊數 46）。
- 全套 suite：見下。

## Suite

全套 `qa131/run_suite.sh`（正確參數：`run_suite.sh <repo-root> <outfile>`；唔帶參數會逐檔報
`: No such file or directory`——第一跑誤用咗裸跑，已作廢重跑）：**TOTAL PASS 456 FAIL 11**
（基線 455／11＋新增 G4 邏輯測試 1 檔 PASS）。11 項 FAIL 全部係已知 pre-existing 集：
slot50×2、wrap38×2、flash51、soft_tip_111、start53、weave43／44／49、wf5_87。
第一跑另見 4 項新增 FAIL（reconfirm236／rom183／tang152／text125），全部係 G4 改動嘅合法
後果，已用 `qa527/resync527_g4b.py` 跟進修復（見上）：reconfirm236 呼叫點 14→15
（G4 約會好回應新確認）、rom183 `flag_romance_locked` 6→7（helper 純讀取）、tang152
`lines()[N]`／text125 `ls[N]` 釘行移位；重跑後全過。`qa296/derive296.json` 已還原，唔入版。
證據：`~/workspace/linji-player-ui-v527-2026-12-10/g4/suite527_G4.txt`。
