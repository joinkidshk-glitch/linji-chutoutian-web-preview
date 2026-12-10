# NOTES_V20A528_J5 — v528 第五波「回報與高潮」J5 感情收尾

基線：常駐 clone main `14703643`（v527 已落地，suite 457／11）。
工作副本：`~/workspace/linji-work528-j5`，分支 `v528-j5`。**唔合併、唔 push。**

## 改動一覽（只做 J5 票：B-R2／B-R1／B-R3／B-R4）

| 項 | 位置 | 改動 |
|---|---|---|
| B-R2 | `endingRomanceScene410`（L18495 一帶） | 六線 commit 段尾各加一句專屬收束句（inline 寫入各 return；見下表）。hiu 三變體（贏獎有事實／贏獎無事實／無贏獎）全部有。 |
| B-R4 | 同上，choi／lan／xu／yip／so 五段 | 「埋單那晚，」→「嗰晚，」（中性寫法，見下節理據）。hiu 本來無「埋單那晚」，唔郁。 |
| B-R1 | `showResult`（L16029 一帶） | 認 CMT 節點＋寫咗 `flag_<line>_commit` 嘅 a 選項（regex `^CMT_(hiu\|choi\|lan\|xu\|yip\|so)_commit$`＋`effects.flags` 檢查），結算紙加收束紙：定格句（同 B-R2）＋「手帳感情線已更新——之後去邊，睇手帳「下一步」。」。`resultBeats` 從來唔經主播放器消費，所以收束紙掛喺 `showResult`，唔係 resultBeats 之後。雙人同框圖要新資產，留資產批，唔出圖、唔准用剪影／資料卡頂替。 |
| B-R3 | `rom528CommitNotice`（新 helper，L35060 一帶）＋`rom159FlushNotices(fromHome528)`＋`enterHome` 呼叫點 | 沿用 `rom159FlushNotices` 入屋路徑，唔新開通知系統。來源用現成 `romance422TailClue(who)`（只認 `kind==="commit"`，commit 閘本身唔郁）。無 pendingNotice 嗰陣先試 commit 提示；`enterHome` 傳 `true`，`openLoc` 呼叫點唔傳參（唔喺入地點嗰陣彈）。提示每線只出一次，marker 存 `S.romance159.commitNote528`（經 `saveQ()` 持久化，唔係判定旗標）。文案：標題「佢喺度等你」，正文「**名**喺「地名」等你，有話想說清楚。」＋副文「去搵佢即刻去嗰度；遲啲再算，提示唔會再出。」掣：「去搵佢」（主）／「遲啲再算」（次，零副作用，marker 照設，提示唔再出，地圖／手帳「下一步」仲指住嗰度）。「去搵佢」＝先 `book70ExitHome()` 返地圖再 `openLoc(clue.loc, {travelFree:true})`——實機捉到：唔經呢步，地點 sheet 會開喺手帳 view 之下，玩家見唔到。 |

唔改：判定、旗標、commit 閘（`commit48Available`）、排他鎖、v527 G4 鎖定警告；結局門檻、頒獎贏線 0.875、金額、SAVE key、年份 source；上限常數（H0 票處理）。

## 六線 × 兩路徑靜態對照表（B-R2／B-R4）

兩路徑：(A) CMT 節點 commit（1992 秋，`CMT_*_commit` 抉擇）；(B) pack ending HE（`story_detail_romance_*.json` 內 HE 抉擇）。核實：pack 三檔各寫 `flag_*_commit` 兩次（lan／xu、hiu／choi、yip／so），同 CMT 路寫同一支旗；`resolveEnding410` 讀旗分唔到來源（L18136–18141：commit 旗 → `romance={line, kind:"commit"}`），兩路都經同一支 `endingRomanceScene410` 渲染同一段結局文案。兩路 commit 都喺 1992 秋，時序錨「埋單那晚」一句兩路都唔啱——所以 B-R4 用中性寫法，唔分版。

| 線 | 物件 | 收束句（兩路共用） | 結局段開頭（兩路共用） |
|---|---|---|---|
| 林曉晴 hiu | 天台 | 天台嗰陣風，由嗰晚起，係兩個人一齊吹。 | 後台走廊…（三變體：贏獎有事實／贏獎無事實／無贏獎） |
| 周采兒 choi | 奶茶 | 嗰杯奶茶飲完，佢哋坐慣嗰張枱，由嗰晚起多咗一個人嘅位。 | 嗰晚，你們沒有去什麼大地方——金龍茶餐廳… |
| 藍若曦 lan | 半首歌 | 嗰半首歌唱完，下一首，佢哋一齊揀。 | 嗰晚，錄音室熄滅了大半燈光… |
| 徐寶珊 xu | 禮物 | 嗰份禮物唔再係還禮，係佢哋之間第一份唔使計數嘅嘢。 | 嗰晚，中環廣告大堂只剩你們兩個人… |
| 葉敏芝 yip | 企邊 | 企邊呢家嘢，嗰晚之後，佢哋企埋一邊。 | 嗰晚，選美後台的燈還未熄… |
| 蘇芷茵 so | 錄音帶 | 嗰盒錄音帶錄好咗，之後每一首，第一個聽嘅人都係你。 | 嗰晚，灣仔唱片大堂… |

- 六句互不重複（抽出函數單元驗證＋實機結算紙逐線核對）。
- 六段結局文案全部有「正式成為情侶」；almost／solo 無收束句（單元驗證通過）。
- 檔內剩低 8 處「埋單那晚」全部唔係感情段：事業結局（E1／E3 回望）、人情兌現、總帳，唔郁。

## 字節／行數

- 主檔：5,822,367 字節／59,166 行 → **5,826,004 字節／59,189 行（+3,637 字節／+23 行）**。
- 票面估算約 1,500–2,000 字節，實際超出原因：六句收束句要寫兩份（`endingRomanceScene410` inline＋`showResult` 本地 `CLOSE528`，見下節）＋B-R3 helper 約 17 行＋書面語註釋。H0 上限已重訂到 5,926,915，頭房足夠；舊上限 5,826,915 亦未穿（剩 911 字節）。

## 兩次中途修正（實機／suite 捉到）

1. **收束句唔可以靠外部 const（suite 捉到）**：初版 `ROM528_CLOSE` 全局 const，`endingRomanceScene410` 八處 return 用 `+ ROM528_CLOSE.<line>`。抽出函數測試（`test_cleanup100_enc`、`test_ending525_B1_logic`）獨立 eval 函數，`ROM528_CLOSE is not defined`，連帶 `test_weave410_logic`（結局頁 builder）一齊 FAIL。修法：六句改 inline 寫入各 return，`showResult` 用本地 `CLOSE528`；全局 const 已刪。修後三檔＋`test_ending525_B4_logic` 全過。抽出函數單元驗證（`/tmp/j5_close_verify.js`，9 項：六線各一＋hiu 贏獎變體＋almost／solo 無收束句）ALL PASS。
2. **行號釘 resync（suite 捉到）**：+23 行令 8 檔靜態行號釘 FAIL（`test_gift185_static`、`test_rom159_static`、`test_rom176_static`、`test_tang152_static`、`test_tang171_static`、`test_tang173_static`、`test_text125_static`、`test_travel114_static`），全部純漂移。按慣例做 resync，腳本 `qa528/resync528j5.py`（內容實量核實先改數，唔估數）：釘行按段 shift（<16032 唔郁、16032–35051 +6、≥35052 +23）；總行數鏈 59166→59189（＋v528 J5 +23）；`travel114` FREE_LINES 加新免費呼叫點 L35068（B-R3「去搵佢」`openLoc` travelFree）＋DEF 53523→53546＋WRAPPER 38753→38776。腳本由頭重跑驗證過（`git checkout -- tests/` 後重跑，結果同直接改動一致，只差 DEF／WRAPPER 行尾註解寫法）。

## 實機證據（Playwright，播種定點真玩六線 commit）

環境：venv `/home/hatch/pwenv49/bin/python`；Chromium headless shell；`~/workspace/local_proxy.py` 127.0.0.1:18081；viewport 390×844 dsf 2；driver `/tmp/drive528j5.py`（serve sha `cbe5f7b06321`）。流程：新遊戲 → 跳過教學 → 播種 `S.dayIndex=1010`（1992-10-07 秋）、`rel_<line>=6`、crisis＋meet done、排他鎖 → 手帳 → B-R3 → 去搵佢 → 地點 sheet commit 掣 → beats → a 選項（表明）→ reconfirm「確定選擇」→ 結算紙 → 關閉 → 手帳驗「已經一齊咗」。

六線全部通過（B-R3 提示＋去搵佢去到可見地點 sheet＋commit 後結算紙有專屬收束句＋「手帳感情線已更新」＋`flag_<line>_commit` 寫入＋手帳「已經一齊咗」）：

| 線 | B-R3 提示地點 | commit 地點 sheet |
|---|---|---|
| hiu 林曉晴 | 星河電視台 | 曉晴在廠景天台等你 |
| choi 周采兒 | 金龍茶餐廳 | 采兒在茶餐廳老位等你 |
| lan 藍若曦 | 香江唱片 | 若曦在錄音室門口等你 |
| xu 徐寶珊 | 中環廣告 | 寶珊在中環廣告大堂等你 |
| yip 葉敏芝 | 九龍電視台 | 敏芝在選美後台等你 |
| so 蘇芷茵 | 灣仔唱片 | 芷茵在灣仔唱片大堂等你 |

- hiu 另驗取消路徑：撳「遲啲再算」→ marker 設咗、提示唔再出、手帳「下一步」clue 仲在、清 marker 後提示重出。
- 截圖：`qa131/shots528j5/`（每線 `j5_<line>_b3_notice.png`、`_b3_loc.png`、`_b1_choices.png`、`_b1_settle.png`，共 24 張）。
- 期間修咗兩個 driver 問題（唔係遊戲 bug）：lan 線 beats 推進——打字機效果令 stage click 推進慢，改用「繼續」掣推進＋30 次上限；reconfirm 檢查係假陰性（「確定選擇」係 button，唔喺 `#modal-inner` innerText 入面，撳掣本身成功）。
- 結算紙「下一節劇情已開放」行跟喺收束紙之後，屬現有行為，唔係本票引入。

## Suite

- 全套 `qa131/run_suite.sh`：**TOTAL PASS 457 FAIL 11**，同 v527 基線完全一致；11 項全部係穩定 pre-existing FAIL（`test_slot50_logic`、`test_wrap38_logic`、`test_flash51_static`、`test_slot50_static`、`test_soft_tip_111_restore`、`test_start53_static`、`test_weave43_static`、`test_weave44_static`、`test_weave49_static`、`test_wf5_87_static`、`test_wrap38_static`——其中 `slot50_logic`／`wrap38_logic` 喺原版 main 逐個重跑一樣 FAIL，證實 pre-existing）。poster85／ux68 無 FAIL。
- 重跑後 `git checkout -- qa296/derive296.json` 還原，唔入版。
- 注意：第一次全套跑出 446／22，原因係 (a) `ROM528_CLOSE` 外部 const 令 3 檔 FAIL（已修，見上節）；(b) 8 檔行號釘漂移（已 resync）；(c) 其餘 11 項即上述 pre-existing。第二次全套跑 457／11。

## 未做／限制

- 零播種真玩到結局（任一線 commit）：未做。以播種定點真玩六線 commit＋抽出函數單元測試代替，等 parent 決定係咪要補。
- `resolveEnding410` 嘅 romance 判定未喺瀏覽器直接驗（IIFE 唔對外暴露），只靠靜態讀碼（commit 旗 → `romance={line, kind:"commit"}`）＋實機 flag＋手帳「已經一齊咗」間接證明。
- 兄弟票（H0／J1–J4 等）各自 resync 緊同一批行號釘；合併嗰陣釘行要最終對一次。

## 入版檔案

- `index.html`（+23 行）
- `tests/test_gift185_static.py`、`tests/test_rom159_static.py`、`tests/test_rom176_static.py`、`tests/test_tang152_static.py`、`tests/test_tang171_static.py`、`tests/test_tang173_static.py`、`tests/test_text125_static.py`、`tests/test_travel114_static.py`（resync 釘行＋總行數鏈，內容斷言零改動）
- `qa528/resync528j5.py`（resync 腳本）
- `NOTES_V20A528_J5.md`（本檔）
- `qa131/shots528j5/`（24 張實機截圖）
