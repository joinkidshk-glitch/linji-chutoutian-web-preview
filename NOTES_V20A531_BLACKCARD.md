# NOTES_V20A531_BLACKCARD — 對話黑卡修復（8 行映射）

- 基線：v530 main `db6c3543`；分支 `v531-blackcard`（clone 式工作副本 `~/workspace/linji-work531`）。
- 用戶批准：2026-12-11 11:58 HKT「開票修 8 行映射」。
- 改動：零資產、零改圖；唔改結局門檻、頒獎贏線、金額、SAVE key（`starVolunteer_map_v19w`）、年份 source、STAT_MAX。

## 1. 8 個映射前後對照（`SP_SPEAKER_LEGACY`，index.html L14983–14984，DLG119 影區）

修前：8 個顯示名全部唔喺表內 → `spResolveSpeakerId` 回 `extra_unknown` → 跌入 `sp-bust-sil`「影」黑卡。
修後（全部經 `dlg106HasFullbody` → DLG106 全身舞台，影 asset 已有檔）：

| 顯示名 | 出處 | 修前 | 修後 |
|---|---|---|---|
| 姐姐仔 | N8 化妝間（`content/story_detail_n1_to_n17.json` L2508） | `extra_unknown` → 黑卡 | `shadow_female` |
| 店員 | N10 酒廊（同上 L2032） | `extra_unknown` → 黑卡 | `shadow_male` |
| 珍姐 | N10 酒廊（同上 L2060） | `extra_unknown` → 黑卡 | `shadow_female` |
| 阿成 | N10 酒廊（同上 L2053）＋ index.html「阿成最後一更」內嵌 `{sp:"阿成"}`（L32943，WF4 `wf4_ev_cha02`） | `extra_unknown` → 黑卡 | `shadow_male` |
| 江湖戲導演 | N11 黑西裝與舊風褸（同上 L2305） | `extra_unknown` → 黑卡 | `shadow_male` |
| 警匪戲導演 | N11（同上 L2312） | `extra_unknown` → 黑卡 | `shadow_male` |
| 唱片舖後生女 | N14 樂壇前哨（同上 L2757、L2764） | `extra_unknown` → 黑卡 | `shadow_female` |
| 排片部負責人 | 藍若曦感情線 `R_tang_meet_stub`（`content/story_detail_romance_lan_xu.json` L1032） | `extra_unknown` → 黑卡 | `shadow_male` |

寫法：8 鍵追加喺 DLG119 影區同一行（`「老臨記」…「保安」` 行尾續寫），另加行尾 `/* v531 … */` 註解。**刻意零行數變化**（總行數維持 59520 行，見 §4 教訓）。

## 2. 斷言

- `tests/test_dlg119_static.py` 新增 v531 區段（獨立於 38 名表，唔郁 38 名計數同盤點 CSV 對照）：8 名逐個 `LEGACY → 影 id → GAZE 有鍵 → 磁碟檔（base／dim／halo）存在`。
- 單跑：`test_dlg119_static.py` PASS（`PASS v531 黑卡 8 名逐名解像全過`）、`test_dlg119_logic.js` PASS、`test_dlg106_static.py` PASS。

## 3. 實機證據（Playwright，390×844 dsf 2，headless shell＋127.0.0.1:18081 中繼）

- 驅動：`StoryPlay.start(node, {force:true, allowDuringPlanner:true})` ＋ `StoryPlay.advance()` 逐句推進（註：掣面 `.sp-next` JS click 唔推進，要直呼 `advance()`）。
- 結果：8／8 PASS，pageErr 0。逐句 `data-speaker-id`＝影 id，`.dlg106-char` 含對應 `shadow_male_base.webp`／`shadow_female_base.webp`，`.sp-bust-sil` 全部 False。
  - N10 三連同一場：店員（beat 1，男影；同場聽者顧明輝）／阿成（beat 4，男影；同場聽者何生）／珍姐（beat 5，女影；同場聽者何生）。
  - N8 姐姐仔（beat 1，女影；聽者阿偉）、N11 江湖戲導演（beat 1）／警匪戲導演（beat 2，皆男影；聽者阿偉）、N14 唱片舖後生女（beat 1，女影；聽者阿偉）、R_tang_meet_stub 排片部負責人（beat 0，男影獨角）。
- 截圖＋機器記錄：`qa131/shots531/`（8 張 PNG ＋ `drive531.json`，pageErrs: []）。

## 4. 施工教訓：插行會漂移釘行測試

- 第一版用 3 行新行（註解＋2 行映射）寫入，suite 跌到 452／19：tang152／text125／travel114 等 8 個測試因行號釘位漂移＋3 而 FAIL（以 `git stash` 還原 pristine index.html 逐個覆驗，確認 pristine 下全部 PASS）。
- 修法：改寫成零行數變化（同行追加＋行尾註解），suite 回返基線。**以後喺 index.html 任何位置加碼，預設零行數變化；非加不可嗰陣，先跑釘行測試。**

## 5. 順道核實（兩項待核實，全部只寫 NOTES、唔郁 code）

### DLG106_GAZE：表頭數字過時，唔係跌鍵

- 實測：`DLG106_GAZE` 37 鍵、front 27、left 6、right 4、flipSafe=true 11 條。表頭（L13904–13906）話 39 條／front 29。
- 原因：v297 刪咗 vera／kwan_hoimei 兩鍵（兩格皆 front），39→37、29→27。測試已跟進（`test_dlg106_static.py:71`、`test_dlg119_static.py:75` 斷言 37 鍵）。
- 逐個對照：`SP_SPEAKER_LEGACY` 34 個 distinct id 全部喺 GAZE 入面（GAZE 多出嘅 3 個係 `awi_s2`／`awi_s3`／`generic_cinema_asst`，唔係跌鍵）。**冇角色因 GAZE 缺鍵跌入 bust 分支 → 冇實時症狀，唔修。**唯一殘留係表頭註解數字過時（39／29），留待日後順手改，今票唔郁。

### WF4 鏡像 `wf4DlgCharsHtml108`（L33800）：latent，唔修

- `wf4SpeakerId108` 只認「阿偉」→`awi`，其餘講者一律回 null；`wf4OnTableIds108` 只會納入有全身圖嘅阿偉。所以 WF4 舞台永遠只企阿偉，影／真人區分去唔到嗰度，唔存在實時症狀。**唔修。**

### 阿成內嵌節點 `wf4_ev_cha02`「阿成最後一更」（index.html L32939–32947）：附帶說明

- 呢個節點係 WF4 隨機地點事件（`trig:"loc"`，茶餐廳，`cond:{yearMin:1991}`），唔係 StoryPlay 節點；WF4 內部（`wf4PlayEvent`／`DAILY_EVENTS_WF4`）封喺 IIFE，頁面 evaluate 叫唔到，實機觸發要 1991 年存檔＋入茶餐廳＋隨機抽中，今票範圍內唔直接實駕。
- 程式核實：`wf4SpeakerId108("阿成")` 回 null → 阿成嗰句行 `wf4BeatStageHtml108`，台上只得阿偉做聽者（0.6 暗），唔經 `sp-bust-sil`，本身唔出黑卡。另更正 brief 一句講法：WF4 **唔係**同 N10 共用 `spResolveSpeakerId` 解析鏈（WF4 用自己嘅 `wf4SpeakerId108`）；「阿成」→`shadow_male` 一行映射覆蓋嘅係 StoryPlay／共用 resolve 鏈（N10 內容檔嗰句），同時將個名 canonical 化，WF4 呈現本身唔受影響（亦唔需要受影響）。

## 6. Suite

- `bash qa131/run_suite.sh <工作副本> <outfile>`：**TOTAL PASS 460 FAIL 11**，返基線。
- 11 個 FAIL 同 pristine main 全套重跑嘅 FAIL 清單逐項相同（`test_slot50_logic.js`、`test_wrap38_logic.js`、`test_flash51_static.py`、`test_slot50_static.py`、`test_soft_tip_111_restore.py`、`test_start53_static.py`、`test_weave43_static.py`、`test_weave44_static.py`、`test_weave49_static.py`、`test_wf5_87_static.py`、`test_wrap38_static.py`），**零新增 FAIL**。
- `qa296/derive296.json` suite 重跑再生，已 `git checkout --` 還原，唔入 commit。

## 7. 主檔變化

- `index.html`：5,860,135 → **5,860,692 字節（+557）**，總行數 59520 行不變（上限 5,926,915，頭房剩 66,223）。
- Commit 檔案：`index.html`、`tests/test_dlg119_static.py`、`NOTES_V20A531_BLACKCARD.md`、`qa131/shots531/`（8 張 PNG＋`drive531.json`）。唔 push，合併由統籌做。
