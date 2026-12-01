# v451 感情線修復票（2026-12-01，用戶 14:29 HKT 拍板「修兩項＋覆核送禮庫存」）

基線：v450 `c53c315f`。施工單：`~/workspace/linji-romance-fix-investigation-2026-12-01/PATCH_PLAN.md`；證據：同目錄 `maptip/`、`awards-overlay/`、`gift-inventory/` 三份報告。開工前已對 live code 重新核實施工單每個 identifier／行號／前提（v450 只改 UI 呈現，相關邏輯無變，核實屬實）。

## 修法一：mapTip 同地點碰撞

問題：`refreshStoryMapTips()` 同地點 first-wins，非鎖定 `R_hiu_crisis`／`R_hiu_ending` 可遮住鎖定女角尾段 tip；`romance422AddCommitMapTips` 只填空位，commit tip 亦可被遮；`openLoc` 第一卡跟 tip 走，令 crisis 卡排第二。

修法：新增共用 rank helper（`romance451StoryRank` 等）：主線 N 節點 rank 0（N17 例外見修法二）、鎖定女角 commit 1、鎖定 ending 2、鎖定 crisis 3、其他 `R_*_ending` 4、N17 讓路時 5、其他 6，同級保持 `listOpen()` 原次序。`refreshStoryMapTips` 同地點改比較 rank 取代；commit tip 改「已有候選 rank 高於 commit 先取代」，主線不被取代；`openLoc` 第一卡入場後若同地點有 rank 更優先 open 節點改用該節點，fallback／第二卡用同一 rank 選取，commit tip 時只讓 rank 更優先主線先行、commit 卡作第二入口，不出第二張 story 卡。

## 修法二：結局閘佇列／story 與頒獎互斥

問題：story 與頒獎舞台無互斥可疊層擋點擊；台慶解決後同一晨鏈強制播 N17，`R_<locked>_ending` 無呈現窗口。

修法：① `StoryPlay.start` 開頭加 `awards62CeremonyActive()` 閘，典禮進行中不開 story；② `openLoc` 在 ending／story 閘後、出行額度扣除前加同一閘：典禮中不開地點 sheet、不扣額度、不擲巧遇；③ `awards213PlayBookedEvening` 加 story active／`_storyPlayLocked` 閘：story 進行中不開頒獎舞台，預約不清，保留到期狀態待下一次晨鏈／日結續鏈；④ `story165CanPlay()`：候選 N17、未到 backstopDay 1096、且仍有 pending `R_*_ending`（`evalNode` checkNodePhase ok）時本晨不強制播 N17，玩家可入地點播 R ending，亦可主動播 N17 卡，backstop 後不再讓路。未改結局判定、commit 旗邏輯、頒獎贏線 0.875、SAVE key、softRev、產品 `?v=`。

## 送禮庫存：定性非遊戲 bug，不改 code

證據（`gift-inventory/REPORT.md`）：送禮攔截路徑（`rom176TryIntercept`→`loc176TryGiveGift` canGive 失敗分支）只出 toast＋openLoc，不扣庫存；調查重現中庫存差異來自 driver 快照窗口內紅星巧遇送禮消耗名筆，屬測試 driver 快照時序假象，非遊戲扣錯。覆核結論維持：不改 code。

## 驗證（播種修復驗證，非真玩證明）

- 新增 `tests/test_rom451_logic.js`；更新 `test_story198_static.py`、`test_wf4_203_static.py` 錨點（CanPlay 仍經 `story165NextOpen()`＋`romance451N17ShouldYield()`；典禮閘位置改查 `story165NextOpen()`）。Targeted tests 全 PASS：rom451、wf4_203（logic＋static）、story198、story165、awards213（static＋logic）、rom159 logic、r342。
- mapTip 重現（播種存檔）：day 882、locked `lan`，`S.mapTips.tvb_longmen.nodeId === "R_lan_crisis"`；地點卡序第一「播劇情：調組令」、第二「播劇情：同場搶通告」；`CMT_hiu_commit` 取得 tip 且帶 `commitId`。
- 頒獎／結局閘重現：典禮後 `storyActive=false`、N17 未自動播（openIds `["N17"]`）；典禮中 JS 入場被擋、無疊層；無典禮對照 `R_yip_ending` 真實點擊完成；A-window 補驗：典禮後入星河電視台卡序第一「播劇情：企你嗰邊」、選項可撳，`R_yip_ending=true`、`flag_yip_he=true`，其後 N17 卡「最後一版通告牌」排第一。
- 全套 suite：首跑 431／18，多出 8 項全屬行號釘漂移（gift185、rom159_static、rom176_static、tang152、tang171、tang173、text125、travel114），difflib 對位核實內容逐字相同後 resync，逐個覆驗 PASS；重跑 **439 PASS／10 FAIL**，FAIL 恰為穩定 pre-existing 10 項（flash51、slot50、soft_tip_111、start53、weave43、weave44、weave49、wf5_87、wrap38_static、wrap38_logic）。`qa296/derive296.json` 已還原不入版。
- 玩家合理性：鎖定女角尾段在地圖／地點卡優先呈現，玩家不會再被非鎖定節點遮住而找不到 crisis；頒獎與 story 不再疊層，結局前 ending 節點有明確呈現窗口且選項可撳可推進；N17 讓路只限 backstop 前且玩家仍可主動播 N17，不鎖死流程。無為指標犧牲體驗之處。

## 落地

工作副本 commit 後，常駐 clone fetch＋`git merge --squash FETCH_HEAD` 推 main（不開 PR）；Pages 核實 byte-identical 後刪工作副本。
