# v529 F2：統一擔正數兩個版本（13 vs 15）

基線：v528 main `48b5be40`（suite 460／11）。證據：`~/workspace/linji-player-ui-v528-fullarc-2026-12-11/REPORT.md` §3 J2＋§4 F2、`ending_final.json`。

## 判定：窄定義啱，闊定義錯

- 正確定義＝SPEC 2.9 窄定義（`end229IsLead`／`leadStats229Of`）：電影 `film_lead_big`＋男主角／女主角／主角；電視劇 `tv_lead_long`＋男主角／女主角／主角；唱片 `rec_album`（＋`music_lead`）＋主唱；廣告 `ad_av`（＋`ad_lead`）＋代言／主角；綜藝 `variety_special`（＋`variety_host_lead`）＋主持；替身一律唔計。結局頁、E1 判定、稱號進度頁、gaps 文案、E4 守門警告本來已經全部讀佢。
- 錯誤來源＝`careerStats95.leadByMedium`（`end95ClassifyWrap` → `end95IsLead` 闊定義：`film_second_lead`／`tv_lead`／`tv_second_lead`／`music_lead`／`ad_lead`／`variety_host_lead` scale 或「主角／男主／女主／主演／主唱／擔正」字串都計）。全檔 9 處 `leadByMedium` 核實過：玩家面冇任何畫面直接讀佢（讀取點只得 gaps `ctx.leadByMedium` L18201＋稱號頁 `lad.leadByMedium` L39176，兩者都由 `lead229.byMedium` 餵）；作品牆唔顯示擔正數。但佢以 `S.careerStats95` 存入存檔，喺 `ending_final.json` 以 `careerStats.leadByMedium` 暴露第二個版本（15），同結局頁 13 衝突。
- ＋2 兇手（v528 全程 85 單逐單雙定義分類鎖定，其餘 83 單兩定義一致）：
  - `gig_1992_rec_111`《銅鑼灣》MV 男主角（scale `mtv`，roleLabel「MV 男主角」）——闊定義靠「男主」字串計，窄定義 `mtv` 唔係擔正 scale，唔計。
  - `gig_1992_ad_110`《櫥窗少年》廣告主角（scale `ad_print`，roleLabel「廣告主角」）——闊定義靠「主角」字串計，窄定義 `ad_print` 唔係擔正 scale，唔計。
- 唔係時序／種子 bug：兩個計數器同一呼叫點、同一時機寫入（`end95AddWrap`＋`end229AddWrap`，wrap 結算 `wrapHistory` unshift 之前），分叉純粹係定義唔同。

## 改動（index.html 淨 +30 行，5,851,368 → 5,854,090 字節，頭房剩 72,825）

單一來源原則：`leadByMedium` 一律＝SPEC 2.9 窄定義，`leadStats229Of` 做唯一真相來源。

1. `end95ClassifyWrap`（L17373–17379）：`out.lead` 改讀 `end229IsLead(gig)`（`end229IsLead` 未定義嗰陣跌返 `end95IsLead`，保舊抽取環境）。`end95IsLead` 本身唔郁——頒獎提名 `awards188IsLead`（L40460）仍用佢做「做過主角」判準（MV 男主角／廣告主角可以爭最佳男主角提名，唔係 SPEC 2.9 擔正語義），頒獎行為零變。
2. `end95DeriveStats`（L17421–17427）＋`end392SelDeriveStats`（L17783–17788）：gig 喺 `GIGS` 搵唔到嗰陣，跟 `end229DeriveLeadStats` 同款兜底（wrap 條目本身嘅 `roleScale`／`roleLabel` 衍生窄定義），唔再寫死 `lead:false`。背景：`GIGS` 按年同步，載入回填嗰陣舊年 gig 未必喺 `GIGS` 入面；真 `wrapHistory` 條目本身有齊 `roleScale`／`roleLabel`／`title`，兜底收得返。
3. `careerStats95Of`（L17445–17453）：讀取嗰陣以 `leadStats229Of(s)` 覆寫 `leadByMedium`，舊檔存檔嘅闊定義遺留值唔再讀；其餘欄位（`total`／`byMedium`／`tvLongLeads`／片種／幕後）照舊讀存檔值。`tvLongLeads` 快照本身讀 `lead229.byMedium.tv`（L18207），`stats95.tvLongLeads` 無讀者，收窄 `lead` 唔影響任何顯示／判定數字。
4. v20a229 頭註解（L17489–17492）：「唔讀 careerStats95.leadByMedium」舊句改寫——自此同窄定義，兩計數器同源一致。
5. 紅線無掂：E1 五媒介擔正門檻、頒獎贏線 0.875、金額、SAVE key、年份 source、`STAT_MAX` 全部唔郁。`END95_LEAD_SCALES`／`END95_STRONG_LEAD` 留返畀 `end95IsLead`（頒獎用），無死 code 新增。

## 驗證

- Node 探針（`qa361` 抽取模式，真函數＋`content/gigs_new.json`，`/tmp/f2probe/probe_f2_node.js`）：**26／26 PASS**。
  - 探針 A（5 窄擔正＋2 闊-only＋1 對照，8 單）：derive／寫入／舊檔覆寫／自選計數器／結局頁 `endingThreeYear528` 全部＝{film 1, tv 1, music 1, variety 1, ad 1}＝5 次；舊闊定義同一輸入會計 7 次。
  - 探針 B（v528 真玩 85 單重播）：殺青 85（11／37／8／24／5）、兩計數器同為 13（1／4／2／5／1）、`tvLongLeads` 仍 4；舊闊定義同一輸入會計 15（唱片 3、廣告 2）。
  - 頒獎不變：`awards188IsLead` 兩單 extra 仍 true、對照仍 false。
  - 缺 gig 兜底：合成 `tv_lead_long` 男主角 wrap 兩計數器同計 tv 1。
- Playwright 播種探針（`/tmp/f2probe/probe_f2_browser.py`，`localStorage` slot 1 寫 8 單 `wrapHistory` → 繼續 → 讀 live `S`，viewport 390×844，proxy 18081，`pageErr 0`）：`S.careerStats95.leadByMedium`＝`S.leadStats229.byMedium`＝{1,1,1,1,1}，`byMedium`＝{2,1,2,1,2}＝8 部。附帶發現：載入嗰陣 1991 年 gig 唔喺年同步 `GIGS` 入面，靠新兜底先數得返——舊 code 嗰個位會漏計。
- Suite：初跑 452／19——其中 8 項係本票淨 +30 行引起嘅行號釘漂移（gift185／rom159／rom176／tang152／tang171／tang173／text125／travel114），其餘 11 項經 `git stash` 對照證實係基線已有（見下）。`qa529/resync529_f2.py` 單次 difflib 掃描起 old→new 行號 dict，全部釘行逐字核實純漂移後重寫（總行數 59427→59457，DEF 53784→53814，COUNT／FREE 集合各 +30 等）；8 項逐個覆驗 PASS。**重跑全套：460／11**，11 項同基線完全相同（slot50_logic、wrap38_logic、flash51_static、slot50_static、soft_tip_111_restore、start53_static、weave43／44／49_static、wf5_87_static、wrap38_static——s111 標記／work86 路徑等舊問題，唔喺本票範圍）。
- `qa296/derive296.json` suite 再生嗰陣已還原，唔入 commit。

## 殘留／注意

- 舊檔 `S.careerStats95.leadByMedium` 原始存值本身唔會被重寫（讀取嗰陣先覆寫）；日後若有新讀者繞過 `careerStats95Of` 直接讀 `S.careerStats95.leadByMedium`，會再見到舊闊值——新 code 一律經 `careerStats95Of`／`leadStats229Of`。
- F3（作品牆 57 vs 殺青 74 vs 拍攝簿 88）唔係本票範圍，唔郁。
