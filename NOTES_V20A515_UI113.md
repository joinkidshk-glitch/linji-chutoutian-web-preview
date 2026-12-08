# NOTES_V20A515_UI113.md — 第一百一十三輪（v515）

## 0. 接手交代

出貨員接手工作副本 `~/workspace/linji-work515`（分支 `v515-ui113`，HEAD v514 `e406a4ef`＋未提交改動），範圍只係跑全套 suite、resync 行號釘、還原 `qa296/derive296.json`、寫呢份 NOTES 草稿。**無改 `index.html`、無改 MEMORY.md、無 commit、無推 main。**GPT 首評／fix1／fix2 split、完整性、幾何數字按統籌 brief 寫實（出貨員未獨立覆核評級原始 log）；suite、resync、主檔字節係出貨員實測。

## 1. 修復清單（全部 index.html，改前已 grep tests）

| # | 屏／位置 | 改動 | 依據 |
|---|---|---|---|
| F1 | loc 全族 | tuck 統一 6（`LOC443_NPC_ANCHOR`＋fallback）。同步更新 `tests/test_locfull120_logic.js`（tuck-6：中間值 176→154、落地 bottom 416→438／img 354、短屏 276→254／bottom 394）。 | v514 定案：tuck 各屏唔一致，個別企姿鞋部被裁 |
| R1 | loc 全族 | clamp 改「咬幾多縮幾多」＋resize 補錨（L52379–52384、L52427）。 | F1 後 clamp 架空 tuck（見 §6 教訓 ①） |
| F2 | 09c_board_peak_bottom | `#6b5636`→`#5a4632`。 | v514 定案：峰值卡字色對比唔夠 |
| F3 | loc_ad_adm | 標題去「 · 金鐘」後綴。 | v514 定案：標題後綴疊地名（同 F2 wanchai／ad_central 同一寫法） |
| F4 | 劇情卡全族 | 「 · 」改逗號接合。 | v514 定案：劇情卡分隔符同正文斷句唔一致 |
| F5 | 09b_board_filtered | 選單揀完即收起＋L478 死 selector 修復。 | v514 定案：揀完選單唔收起；live 探針點 chip 核實（見 §6 教訓 ⑥） |
| F6 | loc 額度牌全族 | 額度牌恆常句「不另計到訪」（三態都出，舊句退役）；約人卡／衣櫃 intro 一詞統一；醫院註解修正。同步更新 `tests/test_locpanel118_logic.js`、`tests/test_locpanel118_static.py`。 | v514 定案：規則句只喺用完態交代，玩家入場前估唔到場內行動計唔計到訪 |
| F7 | 33b | word-break normal＋句間距 10px。 | v514 定案：33b 斷句／間距 |
| R2 | 12_notebook_progress | keep471 包「兩個稱號」（renderer 第二重 replace）。副作用：span 拆散 leaf，33b 斷言要改 GATE_VIS 路線（見 §3）。 | v514 定案：「兩個稱號」要 keep 埋一齊唔斷行 |
| F8 | 87 | 衣櫃底線收起。 | v514 定案：87 衣櫃底線多餘 |
| — | loc_hospital | 醫院簡介「救護車」→「車輛出入」。 | v514 定案：簡介用詞唔準（救護車唔係地點常駐設施） |
| R3 | agency「聽風聲」 | 「人情」→「信任」三句（彈窗＋兩 toast）。殘留見 §5（主線提示三處未改）。 | v514 定案：聽風聲問嘅係信任，唔係人情債 |

### Fix round 1（首評後）

| # | 屏／位置 | 改動 | 依據（首評理由） |
|---|---|---|---|
| fix1-1 | loc 額度牌 pill | pill 次行「場內行動不另計到訪」（加範圍限定詞，裸句退役）。`tests/test_locpanel118_*` 再同步改。 | 首評：pill 規則句同通告欄卡重複／範圍唔清 |
| fix1-2 | loc_tvb_longmen | tuck 10。 | 首評：龍門人物企姿鞋部 |
| fix1-3 | loc_rec_wanchai | 簡介框 108px。 | 首評：簡介框壓錄音燈（v514 F9 130px 後仍疊；見 §6 教訓 ⑦） |

### Fix round 2（fix1 定案後）

| # | 屏／位置 | 改動 | 依據 |
|---|---|---|---|
| fix2-1 | 28_clothing_shop | 入口卡刪「，不另計到訪」（pill 次行已講同一規則，卡面重複）。同步更新 `tests/test_costume265_static.py:165`。 | fix1 定案：28 入口卡同 pill 次行重複 |
| fix2-2 | loc_rec_wanchai | 簡介逗號改空格（等效斷句；`<br>` 行唔通，見 §6 教訓 ⑤）。 | fix1 定案：wanchai 簡介斷句 |

## 2. GPT 評級（gpt-6.2-sol）

- **首評 A59／B82／C0**（141 屏，對 v514 A69／B72／C0，淨 −10 A）：改動屏真升 2、真跌 3；未改屏升 6、跌 15 屬波動。
- **fix1 後定案 A69／B72／C0**（對 v514 持平；對首評 ＋10）：改動屏真升 11、真跌 2；未改屏升 6、跌 15 屬波動。
- **fix2 後最終 A70／B71／C0**（對 v514 淨 ＋1）：改動屏真升 11、真跌 1；未改屏升 6、跌 15 屬波動。
- **分母 141**（distinct 143，已登記別名：86b 非計分探針＋v505 三對＋v514 detail_390x844／10_gig_detail）。
- **改動屏真升 11**：`08b_loc_panel_tv`、`09c_board_peak_bottom`、`25_film_loc`、`loc_ad_adm`、`loc_ad_central`、`loc_film_cotton`、`loc_hospital`、`loc_rec_star`、`loc_tvb_harbour`、`loc_tvb_kowloon`、`v423_25_09_ho_trust_60`。
- **改動屏真跌 1**：`loc_rec_wanchai`（fix2 後留 B，轉挑通告欄卡「不另計到訪」與 pill 重複——fix3 候選，見 §5）。
- `28_clothing_shop` 輪內 A→B→A，net 持平，唔入兩邊名單。

## 3. 完整性＋幾何

- 完整性檢查：CANONICAL 146 MISSING 0、DISTINCT 143、計分分母 141、用戶回歸集 16、STATE_ASSERT_FAILS []。**通過**
- 33b 斷言改用 GATE_VIS 路線：R2 keep471 span 令句變非 leaf，TEXTBOX_JS 收唔到，check 覆核 sidecar 殘留證據；scrollTop 0 版已棄用——會令 33b 同 33_ending_summary byte-identical。
- 幾何三態 paperTopRange **0**、人物高差 0。**通過**
- 洩漏掃描：LEAKAGE_HITS 0。ORPHAN 1 項（45d「手帳」）屬掃描誤報，唔修（同 v510–v514）。

## 4. 預判命中／漏判

- **命中**：何生腳仍唔見（R1，self-review 捉到，修後 v423_25_09 首評 B→A）；霞姐腳藏膝頭以下（R1 同批）；夏文心腳唔見（R1 同批，loc_film_harbour 最終升 A）；33b「兩／個」拆行（R2，修後無再被挑）；agency「人情」vs「信任」（R3，修後無被挑）；08b 門框懸空——實質命中但轉屏：預判係 08b，GPT 喺 08_loc_panel 挑同一門框問題（鞋底對門框上沿似懸喺門頂），fix1 tvb_longmen tuck 10 修好，兩屏齊升 A。
- **命中但處置錯**：F6 pill 重複——預判寫「pill 講場內規則、卡面講該行動，分工唔同，唔刪任何一邊」，但 GPT 先後兩次挑重複（28 定案 A→B、wanchai fix2 轉挑），最終要刪卡面嗰句先清（fix2-1）；分工講法唔成立，同一規則喺同一屏出現兩次就係重複。
- **漏判**：①pill 次行適用範圍唔清——預判只諗到重複，冇諗到「不另計到訪」單獨讀會誤會入場本身免費（08＋loc_rec_hk 首評齊跌，fix1 加「場內行動」修好）。②F1 只改 tuck 設定值、無探針核實 clamp 下實效圖底（PREDICT514 漏判已轉化為硬檢查，本輪同一錯誤重現——見 §6 教訓 1）。③簡介首行重複漏掃——F3 去後綴掃到 ad_adm，但簡介首行「金鐘新晉創意社」重複漏咗（今輪 GPT 無再挑，留待下輪評估）。
- **預判咗但無發生（好嘅 miss）**：溫子峰右鞋尖淡入（rec_star 最終升 A，無被挑）；09c 兩句黐埋一行／層級拉唔開（升 A）；09b 展開態只露兩張卡（維持）；87 底線收起後唔一致（維持）；loc_hospital 簡介「車輛出入」文不對圖（升 A）；32c 682 首屏見唔到「打聽補位消息」（維持）；ad_adm 簡介首行重複（升 A，無被挑）。

## 5. 偏差記錄（唔修）

- `v423_25_03` 金框圖釘：共用玩家標記，唔係地點縮圖。唔修。**本輪新增**。
- `gap_travel_quota_exhausted`：攔截 toast 已在位，黃色係故事提示金漸變。唔修。**本輪新增**。
- `loc_rec_wanchai` 留 B（轉挑，fix3 候選）：刪通告欄卡「不另計到訪」一句——但該句喺 L52073／L52111 兩處共用，會影響全部 loc 屏，留待 v516 評估。**本輪新增**。
- R3 殘留：主線提示 L12801／L13360／L13367 仍寫「何生人情」（`favorValue("agency_ho")` 同一數字，下輪一併改；`mockDebts`「何生人情債」係另一套，唔改）。**本輪新增**。
- `32c` 682 首屏見唔到「打聽補位消息」：正常捲動，唔修。**本輪新增**。
- 其餘 v514 偏差維持：對話唔露鞋部、立繪白邊可接受、人物 55–60% 舞台高、37b 聚焦偏暗、38 切位、「尚未推出」誠實標示、結局 focus 框、記數簿下半頁留白、86b／86c 底邊露題、review_e7 文案、32b 後果預告、confirm 焦點環、userlabels 主掣、傳聞來源句與 E7 結局名講法、報紙標題字級取捨、`detail_390x844` 雙描邊屬焦點環、loc_rec_wanchai「休息室」唔改名（tests 釘住＋全站一致成本標示）、09b_board_sorted「返回地點」下方空紙面（結構性）、`loc_rec_hk` 人物裁至膝下（GPT 誤讀）、`25_training_loc` 暗化波動、09b_board_locked 頁首分行、`v423_25_04`「點按即前往赴約」（v493 刻意決定）、`end_GH` 金框、`35_awards_ceremony`／`45c`／`45d` 留白、`27_dayres_01`／`86_rest_dayend` 底註貼邊、`402_43b_wait_hired` 對白框遮地圖、`05b_map_labels_h682` 地圖標籤（裁決保留）、`rom_he_tail` 印章位置、`43f_phone_fail_call` 留白、hint5 口徑（中段半截行係一般捲動常態，代表集用 settled st=0 態評）。

## 6. 教訓（本輪新增）

1. **F1 後 clamp 架空 tuck**：`imgH` 公式用常數 24 當標題佔位，但標題實際底緣 48，clamp 為保名牌壓落 32px，tuck 改幾多都無用；修 clamp 要讀 live titleBot，唔好信常數。
2. **682 全族曾經全部咬 clamp（修前 18–89px）**：682 全族探針要納入每輪硬檢查，唔好只驗三屏。
3. **R2 keep471 span 拆散 leaf**：renderer 加 span 會令 TEXTBOX_JS 收唔到裸文字，斷言方法要跟住改（GATE_VIS 路線）；唔好為咗過閘將截圖捲到 scrollTop 0（會撞 distinct）。
4. **`test_locfull120_logic.js` 三項 FAIL 唔係 pre-existing**：stash 返 v514 嗰陣 PASS，係 F1 tuck 改動引起；「修前相同」嘅講法要以 stash 對照核實，唔好信口頭保證。
5. **fix2-2 `<br>` 行唔通**：簡介經 `esc59` 轉義，desc 入面嘅 `<br>` 會原字顯示；等效斷句用空格。
6. **F5 自動收起只以 code diff 核實唔夠**：要 live 探針點 chip 核實（已補驗通過）。
7. **v514 註解有誤**：「木框伸到約 145、130px 已清開」實測框左緣係 124，130px 仍壓燈框 18px；量度數字要以探針為準，唔好信舊註解。

## 7. Suite／出貨

- suite 定案：`TOTAL PASS 438 FAIL 11`（11 項全部穩定 pre-existing，同 v514 基線逐項相同：slot50 logic/static、wrap38 logic/static、flash51、soft_tip_111、start53、weave43、weave44、weave49、wf5_87；首跑 430／19，8 項額外 FAIL 全部行號釘漂移，`qa515/resync515.py` difflib 映射重寫、內容逐字核實純漂移——總行數鏈 3 檔、openLoc DEF 2 檔、rom159 7 釘、rom176 6 釘、tang152 2 釘、text125 3 釘、travel114 FREE 46＋COUNT 13＋DEF／WRAPPER 常數——8 個測試逐個覆驗 PASS 後全套重跑回復 438／11）。
- `qa296/derive296.json` 已還原，唔入版。
- 主檔字節：5,641,075（上限 5,726,915，低上限 85,840 字節）；總行數 56,915（v514 56,902，淨 ＋13）。
- 出貨：main `ddda0f5e`（工作副本 commit `ce8558cf` squash merge，15 檔）；Pages md5 `7c9a6c60a0af72a21f451e38774e6cbb`，與本地 byte-identical（push 後約 3 分鐘同步，Last-Modified 已更新）；工作副本已刪。
