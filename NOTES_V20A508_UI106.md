# NOTES_V20A508_UI106 — 第一百零六輪（v508）

> 基線 v507（main `5015d409`，suite 438／11，GPT 定案 A48／B94／C0，計分 142）。本輪目標：v507 定案真跌 12 屏。

## 1. 改動一覽（11 項，3 檔）

| # | 屏／位置 | 改動 | 依據 |
|---|---|---|---|
| 1 | 27_dayres_03 | 快進說明標題 `::first-line` 加粗（`ff-note508`）；schedule 變體末句前加空行 `\n\n`；字句不變，fallback 變體不郁 | v507 真跌：標題層級弱＋末句似第三條件 |
| 2 | 27_dayres_coffee | 大排檔圖 Gemini 重出（`assets/story/locs/bg_wf4_dpd495.jpg`，檔名不變；舊圖下緣食客面孔局部模糊） | v507 真跌：插畫面孔模糊 |
| 3 | userlabels4_430x707_user | MAP403_ANCHORS「花園街成衣店」x 78→68（HTML 靜態 left 同步 68%）；LOCS x:78 不變 | v507 真跌：籤蓋飛機 |
| 4 | detail_430x932 | `gig_1990_tv_110` roleLabel「特約・聯歡鄰里」→「特約・鄰里青年」，roleHint 首句同步；通告名不變 | v507 真跌：角色名似場景描述 |
| 5 | end_E1 | 傳聞末句「都唔會係你」→「都唔會輪到你」（書面語；唔跟口語「輪唔到你」） | v507 真跌：末句拗口 |
| 6 | end_SK／end_E4／end_E6_leave（＋E3_boss 共享 renderer） | 人情總帳零筆變體兩層寫法：主句「沒有未了人情」＋次行細字兩短句（13px #6E6250）；非零變體不變 | v507 真跌：記數簿報表感 |
| 7 | paper_full_p1 | paper-on 提示改淺色粗字 `#e8dcc0` 700；文字改「向上滑動，繼續閱讀本版其餘內容」（區分「第二版 →」） | v507 真跌：暗底低對比＋雙續讀指示 |
| 8 | review_e7_summary | 來歷行 `<p>` 加 `padding-bottom:9px`（修前文字底至分隔線 0px，現 9px，與其他分段一致） | v507 真跌：分段節奏唔齊 |
| 9 | gap_awards_midceremony | caption 加「入圍名單 ·」前綴＋「尚有 N 位未揭曉」（實數，0 時省略）；入圍拍次條改空值（:empty 隱藏）；剩餘數 keep452 不拆行（另加 `.awd62-caption .keep452` 規則——keep452 原只喺 #mask／ending375-sheet／#loc-sheet 生效，字幕唔喺容器內） | v507 真跌：揭曉卡數交代不足（PREDICT507 漏判） |
| 10 | 詳情提示 hint468 | 按已渲染內容分提示：有 `.cn-kv-weekly`（多日）講明劇組安排，無則講明報名說明、劇情簡介與角色說明（`total` 在另一函數作用域，初版誤用令電視劇都攞一日版，已改驗 DOM） | v507 跟進：其他類型摺內容唔同 |
| 11 | 86c／27_dayres_05 | 無改動。GPT 移除「本週限制」句建議唔跟（logic-test 釘住 v504 定稿）；偏差記錄 | v507 真跌（偏差維持） |

## 1b. Fix round 改動（首評後，5 項 code＋1 項圖片＋1 項還原）

| # | 屏／位置 | 改動 | 依據／結果 |
|---|---|---|---|
| 12 | end_E1／end_E3_boss／end_SS／end_CK（共享 renderer） | 人情總帳零筆變體：刪次行明細，只留主句「沒有未了人情」 | 首評四屏一致指零筆明細似照填欄位。**再評後還原（見 13）**：刪行版只得 2A，兩層版 3A；SK／E4／E6_leave／E6_job／E3_boss 五屏一致要求次行返嚟（「欠了本輪指定的細字」、「無法分辨從未有過人情往來定曾經欠下而已還清」）。刪行期間嘅 span CSS 一併刪走，還原時補返。 |
| 13 | 同上 | **還原兩層寫法**：零筆變體恢復主句＋次行細字兩短句（同 §1 項 6） | 再評：E1 A、E6_leave A、CK A、review_e7_summary A（兩層版共 4A，勝刪行版 2A）。SK／E4／E6_job 再評仍 B（同設計首評 A，屬重評波動，唔再追）。 |
| 14 | 27_dayres_coffee | 大排檔圖再重出一次（Gemini，檔名不變；底緣只係枱面餸菜，面孔全部喺底緣之上；新圖 1408×768 橫幅） | 首評：新理由——前景食客面孔被卡底緣裁到眼位。結果：再評 A。 |
| 15 | 25_film_loc | trainHint「報名即佔用」→「報名即佔用今日行程」（唔寫「1 日」數字，成本欄已交代） | 首評：齋「佔用」唔知佔用咩。結果：trainHint 不再被點名（GPT 轉挑另一項，見偏差），屏仍 B。 |
| 16 | detail_430x932／detail_390x844 | 報名成本提示 cost-note476 加深加粗（#43301c 700；只限 casting-sheet） | 首評：提示字色偏淡、層級易被忽略。結果：detail_430x932 B→A；detail_390x844 維持 A。 |
| 17 | 全部結局格（傳聞卡） | `.e499-rumor .sub` margin-top 6px→10px（傳聞末句「傳聞未經證實。」同對白拉開間距） | 首評 end_CK：末句易被讀成對白一部分。結果：end_CK 維持 A；end_AK B→A（附帶）。 |
| — | end_E7_review1991 | 無 code 改動。favorLine 還原後內容縮短（scrollHeight 744→697，max 162→115），頂行半截問題自行消失（重截核實全文完整） | 首評真跌：頂部結算文字被標題區裁切。根因係內容變長令捲到底位置切到頂行；兩層版還原後內容回復原高，問題消失，唔使加 capture nudge。 |

## 2. 探針量度（本輪）

- 成衣店籤：430×707 籤右緣 331.3，飛機左緣 ~336，清 5.0px；430×932／390×844 無縱向重疊；三視口無新籤碰撞；會場籤不退化（430×707 top 169.4–214.4；390×844 top 253–298）。
- review_e7：來歷文字底至分隔線 0px→9px（探針量度 box bottom 仍顯示 0，padding 喺 box 內，以文字底計先見 9px）。
- hint468：電視劇摺下有劇組安排行（`.cn-kv-weekly` 存在，total>1 先出）；綜藝（1 日）摺下無；兩類提示覆核正確。
- favorLine：span 13px #6E6250 display:block；零筆變體次行兩短句分行（同非零變體「筆<br>」分行一致）；次行內用 `<br>` 而唔用「 · 」（免被其後「筆 · 」replace 食走分隔符——探針證實舊寫法「 · 」會被食走）。
- paper_full_p1（probe508_fix.py）：modal-inner 溢出 78px（scrollHeight 692／clientHeight 614），提示正確——捲落去會見到紙面下方「聲望 +4」行（y 731–761，喺摺底之下）。「收下這份剪報」下方深色矩形身份已確認：係地圖底欄「開始今日行程」掣（`button.map-start-today`，深啡底，y 776.5–825.9），經遮罩壓暗後露出，屬正常 modal 背景，唔係 UI 缺陷，唔修。
- end_E7_review1991：favorLine 還原後重截，頂行「年終評核未達標」全文完整，唔使 capture nudge。

## 3. 完整性（check_reps508_fix2，最終）

- CANONICAL 146 MISSING 0；REGRESSION_USER 16 MISSING 0；DISTINCT 143；DUP_GROUPS 3（皆已登記別名，BAD_DUPS []）；STATE_ASSERT_FAILS []；REPS_WRITTEN 142（計分分母 142，同 v507）。
- distinct 143（同 v507；首輪曾報 144，係 rom_commit_result／rom_he_tail 別名對當時唔相同，fix round 重截後一致，回復 143——分母無變，唔係進步或退步）。
- 過程中攔截到嘅重複（全部經 fix／recap 重截修好）：11_notebook_plan 家族 6 檔同一 hash；32b／intel_spot_397；v423_25_28／35；rom_commit_choice／rom_he_tail；rom_commit_dialogue／rom_he_career_page；v423_25_21／22（見 §4 順序教訓）。
- 幾何：geometry508_after MAIN 390×844 paperTopRange 0、awi／lin_hiu 高差 0.0；ASSERT_OK。geometry508_before 亦 0／0.0（本輪無改幾何）。
- 掃描：scan508（fix 後）LEAKAGE_HITS 0；ORPHAN 1 項已知假陽性（45d_sick_hospital「手帳」）；PRESENT_CARD []。

## 4. 順序教訓（v508 新，寫入流程）

- recap508_states 必須喺 fix 鏈之後跑（佢係 v423_25_21／22／28／29 嘅最後寫入者）。本輪先跑 recap（09:10）再跑 fix stamina（09:39），fix 嘅壞版本覆蓋咗 recap 嘅好版本，要重跑 recap 先修好。
- fix stamina 嘅 scrollIntoView 選 `children.length<3` 首個匹配，命中 `.notice_sheet_body` 本身（1 個子元素），scrollIntoView 對容器本身係 no-op；DQ 迴圈又因檔期行 fully-hidden 而唔捲，結果兩張都影到詳情頂部、完全相同。recap 用最短文字匹配（SPAN.k「動作底子」）先捲得郁。fix 腳本呢個缺陷留待下輪修（改佢要重跑全套，本輪只重跑 recap）。
- keep452 唔係全域：只有 `#mask .keep452`／`.ending375-sheet .keep452`／`#loc-sheet .keep452` 三條 scoped 規則；L8723 註解話「全域」但 selector 係 scoped，屬舊註解誤導。新容器用 keep452 要補 scoped 規則（本輪補 `.awd62-caption .keep452`）。
- capture508 其餘 sections 單次運行 server 會中途死（9380 connection refused，notebook 之後全 fail）；分兩批重跑成功。原因未明（非 pkill 所致），下輪留意。
- service restart 會中斷長時間 exec；長時間任務用 nohup＋log 檔，唔好靠 exec session。

## 5. GPT 評級（gpt-6.2-sol 經 88api2；142 屏；首評 141 calls＋1 fail（end_E1 HTTP 400，重試成功）；fix round 24 calls；fix2 10 calls）

- 首評：A45／B97／C0（對 v507 定案 A48／B94／C0 淨 −3）。改動屏真升 14、真跌 11；未改屏升 7、跌 13（波動）。
- 定案：**A47／B95／C0**（對 v507 定案 A48／B94／C0 淨 −1）。改動屏真升 17、真跌 11；未改屏升 6、跌 13（波動）。見 `gpt508_split.json`（定案）／`gpt508_split_first.json`（首評）。
- 定案改動屏真升 17：05b_map_labels_h682、10_gig_detail、27_dayres_03、27_dayres_05、27_dayres_coffee、40_start_day、43f_phone_fail_call、44_date_after_pick、45c_sick_day2、86c_rest_dayend_ended、loc_ad_adm、userlabels4_390x844_ctrl、userlabels4_430x707_user、detail_430x932、end_E1、end_E6_leave、review_e7_summary。
- 定案改動屏真跌 11：05_map_studio、25_film_loc、38_confirm_choice、dayres398_rest、v423_25_03_map_pin_commit、rom_he_tail、end_E3_boss、end_SS、end_ID、end_E6_job、end_E7_review1991。其中結局格 5 屏（end_SS、end_E3_boss、end_E7_review1991、end_ID、end_E6_job）內容與 v507 基本相同（favorLine 同兩層版、傳聞 sub 只加 4px），首評／fix／fix2 三輪等級互換，屬重評波動，唔係實質退步。
- 目標屏 13 屏結果：升 A 9 屏（27_dayres_03、27_dayres_05、86c、userlabels4_430x707、end_E1、end_E6_leave、review_e7_summary 首評已升；27_dayres_coffee、detail_430x932 fix round 升）；留 B 4 屏（end_SK、end_E4——兩層版首評 A、定案再評 B，屬重評波動；paper_full_p1、gap_awards_midceremony——見偏差）。
- 偏差記錄（唔跟／唔追）：
  - 86c／27_dayres_05「本週限制」句：logic-test 釘住，唔跟移除。
  - gap_awards_midceremony：v507 話揭曉卡數交代不足，補咗之後 v508 話 caption 重複（「已揭曉 1/3 位」已暗示剩 2 位＋類別已喺舞台牌）——兩輪 GPT 互相矛盾，保留補交代版（清晰優先於精簡）。
  - review_e7_summary 密度／焦點環：焦點環屬結局 focus 框裁決保留；密度講法含糊，唔追。
  - 38_confirm_choice：遮罩下空白膠囊籤＋無字掣框——係背景去字化嘅副作用，推翻去字化更差，唔修。
  - 05_map_studio：會場籤落喺跑道上——錨點手術風險高（v507 證實反推斜率 −2.86），籤可讀且無蓋飛機，唔郁錨點。
  - v423_25_03：GPT 指「過一日」掣壓住「金鐘創意」籤——目視核實截圖無重疊（掣喺右下，籤喺左下），屬 GPT 誤讀，唔修。
  - end_AK「嗰陣」：GPT 誤引為「個陣」並建議書面語「當時」——對白係廣東話，「嗰陣」自然正確，唔跟。
  - rom_he_tail：綠色提示卡末行「等著阿偉。」孤行——face506 係動態生成字串，長度隨場景變，無乾淨改法；v506 已修最差拆法，唔重構生成器。
  - paper_full_p1：頁腳「第一版 · 娛樂版」同捲讀提示衝突＋掣下深色矩形——探針證實提示正確（捲落去有「聲望 +4」行），矩形係經遮罩壓暗嘅地圖底欄掣（正常 modal 背景），唔修。
  - dayres398_rest：結算正文邊緣無露出下一行——提示本身存在且正確，改 modal 佈局風險大，唔修。
  - 25_film_loc：trainHint 修好後 GPT 轉挑「底部摺疊列只寫『已完成（1）』」——旋轉 nitpick，唔追。
  - end_E1 傳聞末句：fix 後 GPT 話「輪到你」書面腔——同 v507「拗口」互相矛盾，書面語收口已按 brief，唔再改。
  - end_ID 傳聞語序：內容層 nitpick，唔改傳聞文案。
- 預判命中／漏判：見 PREDICT508.md §4。

## 6. Suite

- 尾行：`TOTAL PASS 438 FAIL 11`（`suite508_final.txt`，fix round 後重跑）。11 項與 v507 基線完全相同（slot50 logic/static、wrap38 logic/static、flash51、soft_tip_111、start53、weave43、weave44、weave49、wf5_87）。
- resync：第一輪 `qa508/resync508.py`（index.html 淨 +4：+1@L839、+2@L9517–9518、+1@L40974；9 測試檔，逐字核實純漂移；期間捉到自製 bug——註解放喺 spec 行中會食走其後內容，已修正並加註警告）。Fix round 後再漂移 +1（cost-note 規則 @L9116），`qa508/resync508b.py`＋`qa508/resync508c.py` 補 resync（N>=9116 加 1；resync508b 中途因 text125 驗證錨點寫錯（查 "FALLBACK" 字面而非其值）而停，rom159／rom176／tang152／text125 已修好並逐個 PASS，剩低 travel114＋總行數鏈由 resync508c 完成）。8 個測試逐個覆驗全 PASS 後全套重跑 438／11。
- `qa296/derive296.json` suite 重跑會再生，commit 前 `git checkout --` 還原，不入版。

## 7. 出貨

- main hash：`5087217f`（常駐 clone squash merge FETCH_HEAD，工作分支 `v508-ui106` commit `4c62e9d2`）。
- Push：經 gh_tunnel 推 main 成功（頭兩次 Broken pipe／remote hung up，egress proxy reset，第三次成功——v160 已知現象，重試即可）。
- Pages md5：`c94204a4cf39355ff671ffdccb09981c`（本地與 Pages 一致，byte-identical；初查時 Pages 仍係舊版 md5，約 5 分鐘後同步）。
- 工作副本已刪：`~/workspace/linji-work508`（`git worktree remove`／`rm -rf` 後核實）。
