# NOTES_V20A526_PLAYER_UI3 — 玩家次序 UI 第三波「日常循環減負」

- 基線：main `f74e5c3e`（v525）。落地：v526 squash merge，一個乾淨 commit。
- Suite：TOTAL PASS 455 FAIL 11（E4 加咗 tests/test_v526e4_logic.js 一個新測試檔；11 項 FAIL 同 v525 基線逐項相同：slot50×2、wrap38×2、flash51、soft_tip_111、start53、weave43/44/49、wf5_87）。
- 主檔 5,791,244 字節，低上限 5,826,915，餘 35,671；上限冇郁。
- `qa296/derive296.json` 重跑後已還原，唔入版。

## 八票（各票詳情見同名 NOTES）

- **E1 殼層**（NOTES_V20A526_E1_PLAYER_UI3.md）：幽靈背景（`ui-hide-under396` 改 `display:none`，刪 v499 `color:transparent` 規則＋散落 `visibility:hidden` 補丁）；長紙七區（`fold-shrink526` 通用化、五套捲動提示統一、日結固定帶、進度標題移出捲動區、結局真分頁）；手帳殼收合掣（九頁 pane 高 +166px）。
- **E2 結算覆蓋閘**（NOTES_V20A526_E2_PLAYER_UI3.md）：`refreshLocAfterStory`／`openLoc` 加閘，結算開緊唔重開地點（延遲唔係取消）；修前結算→巧遇 145.2 ms，修後結算乾淨 3 秒、巧遇 +351 ms，計數唔少一次。
- **E3 模板＋計數器**（NOTES_V20A526_E3_templates_counter.md）：終身計數器 `S.tpl526`＋8 個模板分支（首次完整版，其後短版）；另修休息日結算雙建根因。
- **E4 階段適配**（NOTES_V20A526_E4_player_stage.md）：fame ≥ 100 臨記通告唔入紅印候選、空欄三階段、報紙稱呼再分級、請柬 dek／winLine 按贏獎次數分首次／再度版。已知張力：紅印文案「可報名中總片酬最高」同新規則唔夾（$150 有印、$644 無印），跟進票。
- **E5 能力頁**（NOTES_V20A526_E5_ability_scale.md）：量尺 100→300（改顯示口徑；`STAT_MAX` 999 不動）。新發現：stats389 頁七圍／人氣條形 pre-existing 唔渲染（`.barline` display:none），跟進票。
- **E6 卡牆＋詳情**（NOTES_V20A526_E6_cards_detail.md）：成本規則收歸一處、試鏡帶 1990 年出單行未開放列（推翻 v524 刻意隱藏，SPEC §E6a 指示；最終驗收判玩家視角合理）、發出人固定頁頭、折算只留整數加「估算」、單張補「下一步」盒。
- **E7 後期導航**（NOTES_V20A526_E7.md）：作品牆篩選＋排序、人脈四組收合、剪報年份跳轉。
- **E8 語言收尾**（NOTES_V20A526_E8_LANG.md）：L17874 crisis beat speaker 清空、showResult 刪「選擇已記下」fallback。

## 合併後最終驗收（accept_final/REPORT.md）

- E1／E2／E3／E5／E6／E7／E8 PASS；E4 PARTIAL（紅印文案張力，見上）。
- 誠實缺口：零播種短程只到 day 22（唔係約 day 400），day 22 後靠播種後期存檔（day 646／882／1060–1071／1092）補位；E2 rom176／wf4 live case 未建；430×932 未跑；E1 手冊其餘六頁未逐張目視覆核。
- E3 rumor 變體未經玩家面渲染（`rumorEcho` 只在數據管道，未接入報紙渲染），留跟進票；唔好講成「玩家見到兩個變體」。

## 合併教訓

- 平行五分支合併：index.html 零 code 衝突；衝突只出喺行號釘測試檔，取後一票版本再最終一次過 resync。
- Resync 更正：總行數 58,738（唔係 58,548）、openLoc DEF 53,118（唔係 52,999）、掣數 111→115（唔係 112→114；E7 分支算式漏咗已合併嘅 E6 +1）；v398 除咗掣數仲有「約」check 要跟 E6b 新寫法。
