# NOTES_V20A532 — P2／P3 小修復票

- 基線：main `48bee518`（v531）；用戶 2026-12-11 17:40 HKT 批准開票。
- 範圍：F7 印章遮字、N14 場景副題裁字、F4 結局總結補七圍、F6 card_mismatch 判定。F8 海報 404 資產債與典禮下半深色空位不入本票。
- 不改結局門檻、頒獎贏線 0.875、金額、SAVE key、年份 source、STAT_MAX。
- 主檔：5,860,692 → 5,861,817 字節（+1,125），總行數 59,520 不變；上限 5,926,915，頭房剩 65,098。零行數變化，行號釘無漂移。

## 1. F7 印章遮字

「偉」印根因係 v528 J8「重睇結局總結」掣同備忘紙、吊牌爭闊，備忘紙被擠窄後右下印章壓住業內信用 536 的「36」。`.memo141-row` 改可折行，重睇掣獨佔下一行全寬；修後備忘紙回復闊度，存款／聲望／信用全見，印章落紙面右下空白。

v528 d0554「已殺青」印跨副題核實屬實：日結標題 flex column 將印章 stretch 至全寬。`.wrap-stamp369` 加 `align-self:flex-start` 並調整 transform-origin／margin，印章收回貼字闊、獨佔副題下一行左端；日結／週結共用 class 一併受惠。

## 2. N14 場景副題裁字

`.sp-setting` 兩行 `max-height` 未計 border-box 下的上下 padding，副題折兩行時第二行下半被裁。兩處上限改為 `calc(2.7em + 21px)`／`calc(2.6em + 21px)`，修後 clientHeight 等於 scrollHeight，兩行完整且仍維持兩行上限。

## 3. F4 結局總結補七圍

結局總結「三年數字」組首補兩行：演技／台風／歌藝／外貌，及魅力／智商／體能。數值逐圍讀 `costume265EffStat(key)` 的 eff 口徑（底數＋著緊衫加成；舊抽取環境跌返 `S` 底數），不硬編驗收局數字。390×844 實機以底數加古裝戲服加成核對，顯示值與預期 eff 一致，無橫向溢出，總結可自然捲動。

## 4. F6 card_mismatch 判定：driver 問題

v531 14 次（7 簇）與 v528 21 次（9 簇）同機制：上一間機構空通告欄未關，driver 找不到「返回地點」（誤找「返去地點」）且空板不被認作 boardOpen，繼而用 JS 點下一間地圖 pin 穿過 mask；mask-click 後遊戲還原上一間面板，driver 再開上一間空板，卻拿下一間 `S.board` 清單對比。14 次畫面標題全是上一間機構，沒有「標題對、卡錯」；`doScout` 同一 `shown` 寫入 `S.board` 並渲染。實機 A 序列完整複製錯配，B 玩家正確序列通告欄標題與 teaser gid 與 `S.board` 逐一相同。判定玩家面無影響，遊戲零改動；driver 應修正返回掣文案、空板辨識、enter_loc 後 mask／地點斷言及開板後標題／gid 核對。詳細逐次分類與重現證據在 `~/workspace/linji-player-ui-v532-2026-12-11/c/F6_CARD_MISMATCH.md`。

## 5. 驗證

- A／B 分支各自 Playwright 390×844 dsf 2 實機驗證，pageErr 0；證據在 `~/workspace/linji-player-ui-v532-2026-12-11/a/`、`b/`、`c/`。
- 相關測試：`test_j8_528_static.py`、`test_book141_static.py`、`test_story_header525_logic.js`、`test_dayend202_logic.js`、`test_ending525_B1/B2/B4_logic.js`、`test_lock78_ending.js` 等通過。
- 合併後全套 suite 結果見 commit message／統籌回報；`qa296/derive296.json` 如再生須還原，不入 commit。
