# NOTES_V20A529_P1_FIX.md — v529 P1 修復票（F1／F2／F3／F5）

基線：v528 main `48b5be40`（suite 460／11）。證據報告：`~/workspace/linji-player-ui-v528-fullarc-2026-12-11/REPORT.md` §4。
用戶 2026-12-11 09:25 HKT 批准開票修 P1 四項。F5 判定 driver 問題，零改動。

## 合併次序與 HEAD

- J10（G1 逐項還原，用戶 09:26 HKT 揀逐項還原）先由主對話合併：`eeb11f43`＋NOTES `d120660b`。
  J10 改咗三檔帳本同一行 ledger，同 F2／F1／F3 嘅 resync 撞行，合併嗰陣逐檔雙邊合併（見下）。
- F2 `8aa38eb8` → F1 `788b1e0f` → F3 `aed789fd`（本 NOTES 隨後 commit）。
- 主檔：5,851,368 → 5,859,133 字節（F2 +2,722／F1 +51 行／F3 +3 行），總行數 59427 → 59511。
  上限 5,926,915，頭房剩 67,782 字節。
- Suite：`~/workspace/linji-player-ui-v529-2026-12-11/suite529_final.txt`，**TOTAL PASS 460 FAIL 11**，
  11 項同 v528 基線逐項相同（slot50_logic、wrap38_logic、flash51_static、slot50_static、
  soft_tip_111_restore、start53_static、weave43／44／49_static、wf5_87_static、wrap38_static），零新增。
  註：第一次跑 suite 嗰陣誤用 `bash qa131/run_suite.sh` 唔帶參數（ROOT／OUT 空字串，307 行寫入失敗），
  已 kill 咗重跑（正確用法：`bash qa131/run_suite.sh <repo-root> <outfile>`）。
  `qa296/derive296.json` 已還原，唔入版。

## F1 殺青報紙頭條溢出（commit `0aaaea55`，工作副本 `linji-work529-f1`）

- 根因：`renderMorningPaperHtml`，v493 將首段（第一個空白前全部字）包成 `np214-nobreak` span，
  成組唔准斷行；J6 `headClass216` 字級降到 14px 底，但 14px 每字 14px，F1 首段 23 字實繪 322px，
  紙面內容闊只得 268px（Playwright 實測 `h3ClientW=268`），「角」字衝出紙邊被裁。
  同一機制仲有兩個 latent 洞：tpl3 句式首段 20 字（280px）、tier 3 首段 10 字（26px＋2px 字距＝280px）。
- 修法（修機制，唔修單一標題、唔改文案）：新增 `headSeg529`（L45079），按字級計每行容量；
  首段夠闊照舊成組一行、輸出同 v493 一字不改；超容嗰陣喺頂層 token 邊界貪心拆行，
  每行獨立包 nobreak，單一 token 本身超容先至去 nobreak 任佢逐字斷。第一版＋第二版頭條共用同一函數。
- 新斷言：`tests/test_newspaper216_logic.js` R6（R6a–R6e）＋ in-file `newspaperCheck()` r6。
  `test_polish48_logic.js`「headline still rendered」改去空白後比對（該標題修好後斷成兩行，內容一字不變）。
- 驗證：Playwright 播種探針 `qa529f1/probe_f1.py`，6 個 case 量度（F1 原題／tpl3／超長書名／三個對照），
  修前 322／280／392px 超欄，修後全部 268px 無超；目視核實「角」字完整在紙內。`pageerrors: []`。

## F2 擔正數兩個版本（commit `0a4e61ca`，工作副本 `linji-work529-f2`）

- 判定：正確定義係 SPEC 2.9 窄定義（`end229IsLead`／`leadStats229Of`）。結局頁、E1 判定、
  稱號進度頁、gaps 文案、E4 守門警告本來已經全部讀佢——全部啱。
  錯誤來源係 `careerStats95.leadByMedium`，由 `end95ClassifyWrap` → `end95IsLead` 闊定義餵
  （`film_second_lead`／`tv_lead`／`tv_second_lead`／`music_lead`／`ad_lead`／`variety_host_lead`
  scale 或「主角／男主／女主／主演／主唱／擔正」字串都計）。全檔 9 處 `leadByMedium` 冇任何玩家畫面直接讀佢，
  但佢存入 `S.careerStats95`，喺 `ending_final.json` 暴露第二個版本（15），同結局頁 13 衝突。
  ＋2 兇手（v528 全程 85 單逐單雙定義分類鎖定）：`gig_1992_rec_111`《銅鑼灣》MV 男主角（scale `mtv`，
  靠「男主」字串計）同 `gig_1992_ad_110`《櫥窗少年》廣告主角（scale `ad_print`，靠「主角」字串計）。
- 改動（index.html 淨 +30 行）：`end95ClassifyWrap` 嘅 `lead` 改讀 `end229IsLead`；
  `end95DeriveStats` 及 `end392SelDeriveStats` gig 搵唔到嗰陣跟 `end229DeriveLeadStats` 同款兜底，
  唔再寫死 `lead:false`；`careerStats95Of` 讀取嗰陣以 `leadStats229Of` 覆寫舊檔闊值；
  `end95IsLead` 本身唔郁——頒獎提名 `awards188IsLead` 仍用佢做「做過主角」判準，頒獎行為零變。
- 驗證：Node 探針 26／26 PASS；v528 真玩 85 單重播，兩計數器同為 13（1／4／2／5／1）；
  Playwright 播種 8 單，兩計數器同為 {1,1,1,1,1}，pageErr 0。
- 殘留：舊檔 `S.careerStats95.leadByMedium` 原始存值本身唔會被重寫（讀取嗰陣先覆寫）；
  日後若有新讀者繞過 `careerStats95Of` 直接讀，會再見舊闊值。

## F3 作品牆／殺青／拍攝簿三數自洽（commit `b6cc537e`，工作副本 `linji-work529-f3`）

- 判定（對 v528 main code 核實）：
  - 牆 57 ＝ `wrapHistory` 過濾後「有名製作」子集（`work59IsNamed`：`category === "作品"` 且
    `!entryTier && !softBridge`）。74 − 57 ＝ 17 部係無名／臨記／散工類殺青紀錄。
  - 簿 88 ＝ 殺青 74 ＋ 未殺青／試鏡雜項 14（`booked`＋`shoots`＋`pendingAud`＋`aud91Log`）。
    摘要數將未獲聘／未開拍／等消息都計成「部」，口徑錯。
  - 「電視 45」根因：`typeOf526` 將「綜藝」同電視劇共用同一個 `tv` bucket。
  - 文案兩處假話：空牆文案「無海報不上牆」（實際完全唔按有無海報篩選，57 張全部係片名卡）；
    有作品腳註兩態分支（`withPoster528` 恆等於 `es.length`，0 分支係死碼；現實 0／203 張海報存在）。
- 改動（淨 +3 行）：綜藝獨立 `variety` bucket＋chips 加「綜藝」掣；
  `jobsN528 = wrapHistory.length`，summary 改「拍攝簿（N 部殺青紀錄）」；
  `jobs72SectionHtml` 嘅 `slice(0,12)` 刪，全列殺青紀錄（拍攝簿展開列全列 74 部，統籌已定）；
  空牆文案＋腳註＋頭註改寫跟實際行為；作品頁加總帳行
  「作品牆 N 部 ＝ 拍攝簿 M 部殺青紀錄中有名製作；其餘 K 部係臨記／散工等，只記入拍攝簿。」
- 驗證：Playwright 播種探針 `qa529-f3/probe529_f3.py`，19／19 PASS。
  播種組成：電影／電視劇／綜藝有名各 2、唱片／廣告各 1、entryTier 對照 1、無名 1、fallback 有名／softBridge 各 1、
  booked／pendingAud／aud91Log 各 1。實測牆頭「作品牆 · 9 部」、總帳行「作品牆 9 部 ＝ 拍攝簿 12 部殺青紀錄中有名製作；
  其餘 3 部係臨記／散工等，只記入拍攝簿。」、chips 全部 9／電影 3／電視 2／綜藝 2／唱片 1／廣告 1、
  綜藝 chip 篩出 2 張、電視 chip 篩出 2 張、拍攝簿摘要「拍攝簿（12 部殺青紀錄）」、已殺青履歷全列 12 部。
  pageerror 0；http404 全部係 `assets/posters/`（已知 P2 海報資產債，onerror 降級做片名卡屬預期）。
- 附帶發現（非 F3 範圍）：讀檔會即場結算 seeded pendingAud，觸發「何生來電」落選 modal；
  pendingAud 1→0、aud91Log 1→2。

## F5 1992 影藝獎撞 N15（判定：driver 問題，零改動，工作副本已刪）

- 遊戲流程本身無問題。截圖 `shots/d0975_awards_典禮.png` 親自目視核實：係典禮舞台 step 0，
  「維港影藝獎 · 9月1日晚上｜聲望 348｜你入圍 2 項｜最佳男配角《夜半無人聲》｜獎項進度：第 1 個 · 共 4 個」，
  唔係報告講嘅「畫面係地圖」（`shots_index.json` 嘅 `visible_head` 係 body innerText 順序，唔係畫面內容）。
  入圍 2 項同最終 +2 noms／+2 wins 吻合，報告「未能核對」可以收回。
- N15 喺 day 974 朝早播完（driver.log 00:49:23），典禮係收工之後經日結／晨鏈播，晨鏈典禮排第一、
  強制故事排最尾，係設計原意。「延至 day 976 入帳」係 driver `record_day` 每日只寫一次嘅快照 artifact；
  day 975–979 加速 2 秒跑完無 stall，證明典禮喺加速前已完成入帳。
- 遊戲有補行機制：`awards213DueBooked`（L41129）預約一日未播完就保留到期狀態；`restorePendingAward136`
  reload 後重建請柬；舞台只可以經 `finish()` 拆走，而 `finish()` 必然入帳。
  Driver 嗰晚無 AWARDS 事件，係因為舞台喺 `free_day` 迴圈中途打開，而 `handle_awards` 只喺 main loop 頂檢查。
- 跟進（driver 側，唔係遊戲票）：`free_day` 迴圈每次 `ui_flags` 之後 check `awardsOpen` 即轉 `handle_awards`；
  驗收「入帳日」要以 `awardsResults`／事件時間為準，唔好以 daily 行變化日子為準。

## 合併衝突處理（統籌親手做）

- J10 先行落地，改咗三檔帳本同一行 ledger；F2／F1／F3 嘅 resync 逐檔撞行。
  F2 合併：三檔以 Python 雙邊合併（J10 37 項還原保留＋F2「＋v529 F2 +30」，總數 59457，
  算術 61169−3132＋1390＋30 核實啱），三檔逐個跑 PASS。
- F1 合併：五檔衝突（gift185／rom176／tang171／tang173／travel114），`/tmp/resolve_f1_merge.py`：
  difflib 由 F1 分支 index.html（59478 行）映射到合併後 index.html（59508 行），逐個釘行核實內容逐字相同先重寫——
  ledger 總數 59508；rom176 四釘（20490／51622／51976／53700／53915）；travel114 COUNT 13 個＋FREE 45 個＋
  DEF 53865＋WRAPPER 38979 全部映射零失敗。五檔逐個跑 PASS。
  註：rom176 嗰陣 `line_has(` 唔係 `line(`，第一次 resolver 漏咗，要補一次（已核實 178 checks 0 FAIL）。
- F3 合併：七檔衝突（gift185／rom159／rom176／tang171／tang173／text125／travel114），
  `/tmp/resolve_f3_merge.py` 同款做法（F3 分支 59430 行 → 合併後 59511 行），映射零失敗；
  ledger 總數 59511（37 還原＋F2 +30＋F1 +51＋F3 +3）；rom159 六釘、rom176 五釘、text125、travel114 全數核實。
  七檔逐個跑 PASS。
- 合併後全套 suite 460／11（見上），零新增 FAIL。

## 殘留／跟進

- F1 殘留：無。F2 殘留：舊檔 `S.careerStats95.leadByMedium` 原始存值唔重寫（見上）。
  F3 附帶發現：讀檔即場結算 seeded pendingAud 觸發落選 modal（探針行為，唔係遊戲問題）。
- P2／P3（結局總結無七圍數字、海報 404 資產債、阿媽黑色剪影、典禮下半深色空位、card_mismatch 21 次、
  印章遮字、「詳情，」疑似裁切）唔入本票，等用戶拍板。
- 施工期間三次 execution-risk 攔截／安全提示（F3 初版、F5、F2 各一），全部針對常規本地 git 工作，
  工人按安全政策當成嵌入內容處理並繼續授權工作，做法正確；建議跟進係咪誤判規則要調。
- 工作副本 `linji-work529-f1／f2／f3` 待刪（F5 已刪）；F1／F2／F3 各票 qa 目錄（`qa529f1/`、`qa529/`、`qa529-f3/`）
  留喺副本做證據，刪副本嗰陣一併清（suite 證據已留 `~/workspace/linji-player-ui-v529-2026-12-11/`）。
