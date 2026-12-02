# v20a461 UI60（第六十輪）落地 NOTES

基線：v460 main `ff5540da`。本輪第一優先來自用戶 2026-12-02 實機截圖：巧遇對白態人物沉到只剩頭頂。

## 第一優先：對話人物切位錨定紙頂

- 根因：巧遇 `.e79-char` 以舞台底百分比定位（bottom:-28%、height:60%）對固定高對話盒；舞台越矮，可見部分急縮。修前實量可見比例：390×844＝0.181、430×707＝0.113、430×932＝0.215、430×640＝0.069；主線 `.dlg106-char`（bottom:-16%）為 0.487／0.436／0.512／0.401。固定 138 屏只有巧遇選項態，ENC79 對白態未入分母，故自查與 GPT 均未見此狀態。
- 修法：巧遇 `.e79-box` 改 flex 流程位（`position:relative;flex:0 0 auto`），`.e79-char` bottom 改 `calc(-0.45 * var(--dlg108-char-h,60%))` 錨定盒頂；`.e79-char3`／halo 同步 -23.4%。主線 `.dlg106-char`／`.dlg119-halo`／全屏規則 bottom 改 `calc(var(--dlg461-anchor,144px) - 0.45*var(--dlg108-char-h,60%))`；`dlg108FitApply` 實量紙頂距舞台底寫入 `--dlg461-anchor`；新增 resize listener 重算；v420 `margin-bottom:28px` 改 0。
- 修後實量：巧遇與主線四視口可見比例一律 0.55；巧遇選項態 0.55；第三方影 0.55。目視確認頭＋肩＋軀幹完整、切位落腰至大腿、人物似企喺場景入面、唔浮空唔沉底。鞋部被紙面遮住屬用戶拍板，非缺陷。
- 用戶回歸集新增 `user_enc_dialogue_430x707`、`user_enc_dialogue_390x844`（硬斷言：overlay 在場、「下一句」可見、雙人圖載入完成、可見比例 0.50–0.65）；回歸集共 8 屏，每輪必查。

## v460 B 級遺留處理

- 86 快進說明改「先執行今日，再逐日結算其後 N 日行程；期間跳過地圖操作，遇殺青或試鏡停下。」；確認 modal 同步縮短；`.modal-note202` 加 `word-break:keep-all`，折行落標點位。
- 何生「聽風聲」hint 加第三行「引薦由何生另行派發」，choiceHint 同步。
- rom_commit_offer 主卡副行改「確認後即赴約並播放劇情；到訪已計入出行額度，不另計」；副行與右下成本字重疊已加 padding 並重截確認。
- 成本籤去掣化：地點卡 `.cost` 去框去底改純文字；金額費用由費用欄正規化統一標「收費 $X」（cost105），醫院 $50 去金框；「還人情／送禮」說明縮短避免「償還」拆行。

## 驗證

- 用戶回歸 8 屏硬斷言全過；固定 138 屏 `CANONICAL 138 MISSING 0`。
- GPT second opinion（138 屏）：A11／B127／C0。改動屏：loc_hospital B→A、08_loc_panel B→A（成本去掣化）；23b A→B，批評為場景構圖上半牆面，切位獲確認自然（頭肩軀幹完整、切位落腰至大腿）。未改屏 A 增減屬重評波動，不作進步宣稱。預判命中：對白切位、86 語意、何生引薦分流、醫院標示；漏判：何生自費卡欠「收費」字（已即修並重評）。
- Suite：439／10（穩定 pre-existing 十項：flash51、slot50、soft_tip_111、start53、weave43_static、weave44、weave49、wf5_87、wrap38_static、wrap38_logic）。index.html 淨 +24 行，行號釘逐個 resync 覆驗（dlg106／108／109、gift185、rom159／176、tang152／171／173、text125、travel114、dayend189）。
