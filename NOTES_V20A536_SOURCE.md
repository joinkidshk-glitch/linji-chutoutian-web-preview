# v536 回報來源分流＋SS／CK／AK 分流（D 混合第一步）

基線 main `64e8e86a`（v535，suite 462/11，headroom 42,733，主檔 59,685 行／5,884,182 bytes）。
本票只做第一步：唔做門檻×1.5、唔做懲罰層校準、唔改任何結局 dual 門檻數字、片酬唔郁。
贏線 0.875、E1 五媒介擔正閘、派合資格最佳／具體身份先過 SS、唔靠負標籤守門、
壓力一週一休／全日休息清零、SAVE key `starVolunteer_map_v19w`、年份 source 唔手改，全部維持。

主檔 59,685 → 59,826 行（淨 +141），5,884,182 → 5,899,313 bytes（+15,131），
headroom 42,733 → 27,602（cap 5,926,915 不變）。
Suite 463/11（新增 tests/test_v536_logic.js 一檔；11 項既有 FAIL 逐項同基線：
slot50 logic/static、wrap38 logic/static、flash51、soft_tip_111、start53、
weave43/44/49、wf5_87）。矩陣測試 33/33 PASS。`qa296/derive296.json` 已還原，唔入 commit。

## 1. 短通告 fame 重新定刻（單一真相源）

新常數表 `FAME536_W`（崗位份量權重）× 日數因子 `clamp(0.72 + 0.035×days, 0.78, 1)`，
`fame536Nominal = max(2, round(raw × scale))`。獲聘定值（兩處試鏡 roll＋人情免試鏡
favor158RedeemChannel）、通告卡預覽、試鏡詳情「作品聲望值約 X–Y」、殺青結算全部同源
（`fame536Nominal`／`fame536Range`）。popularity 由 scaled fame 衍生（0.7×）自動跟。
主線即派（grant229HireTerms）唔縮；片酬唔郁。

| 崗位 | 權重（改前 1） |
|---|---:|
| film_lead_big／tv_lead_long／music_lead／ad_lead／variety_host_lead | 1（擔正保留，只受日數因子微縮） |
| rec_album | 0.95 |
| film_support_main／tv_support_main | 0.90 |
| film_support_small | 0.72 |
| tv_cameo_short | 0.42 |
| mtv／variety_ep | 0.38 |
| variety_special | 0.36 |
| ad_av | 0.30 |
| ad_print | 0.26 |
| 未知 scale | 0.60 |

模擬表（全庫逐類；改後 fame/日對擔正電影 1.90/日倍率，目標約 2 倍內）：

| 類型/崗位 | 張數 | 改前名義均值 | 日數 | 改前 fame/日 | 改後名義均值 | 改後 fame/日 | 倍率(改後) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 廣告/ad_lead | 6 | 43.6 | 2.0 | 21.79 | 34.5 | 17.25 | 9.09x |
| 綜藝/variety_host_lead | 6 | 47.2 | 2.3 | 20.25 | 38.2 | 16.36 | 8.62x |
| 廣告/ad_av | 31 | 26.3 | 1.6 | 16.31 | 6.3 | 3.90 | 2.06x |
| 廣告/ad_print | 17 | 18.5 | 1.2 | 14.95 | 3.9 | 3.14 | 1.66x |
| 綜藝/variety_special | 8 | 27.4 | 2.0 | 13.69 | 7.9 | 3.94 | 2.08x |
| 唱片通告/mtv | 41 | 22.9 | 2.3 | 10.09 | 7.1 | 3.14 | 1.66x |
| 綜藝/variety_ep | 25 | 17.2 | 1.7 | 10.01 | 5.3 | 3.07 | 1.62x |
| 電視劇/tv_cameo_short | 61 | 18.2 | 2.9 | 6.27 | 6.3 | 2.18 | 1.15x |
| 電影/film_support_small | 40 | 20.5 | 4.2 | 4.88 | 12.9 | 3.08 | 1.62x |
| 唱片通告/music_lead | 6 | 38.3 | 9.2 | 4.18 | 38.0 | 4.15 | 2.19x |
| 電影/tv_cameo_short | 20 | 8.2 | 1.9 | 4.18 | 2.5 | 1.28 | 0.68x |
| 電視劇/film_support_small | 5 | 9.5 | 3.0 | 3.17 | 6.0 | 2.00 | 1.05x |
| 電影/film_support_main | 19 | 36.4 | 12.1 | 3.02 | 32.8 | 2.72 | 1.44x |
| 唱片通告/rec_album | 16 | 25.0 | 8.8 | 2.83 | 23.4 | 2.65 | 1.40x |
| 電視劇/tv_support_main | 13 | 37.0 | 13.5 | 2.73 | 33.3 | 2.46 | 1.30x |
| 電影/film_lead_big | 10 | 46.0 | 24.3 | 1.89 | 46.1 | 1.90 | 1.00x |
| 電視劇/tv_lead_long | 6 | 50.6 | 30.0 | 1.69 | 50.5 | 1.68 | 0.89x |

**例外（刻意保留，唔係漏縮）**：ad_lead 17.25/日（9.09x）、variety_host_lead 16.36/日
（8.62x）——權重 1 只受日數因子微縮（名義 43.6→34.5、47.2→38.2）。全庫各 6 張
高級／稀有擔正通告，宗數稀少唔係農場，按 brief「擔正保留唔縮或微縮」保留。
music_lead 2.19x 略超 2 倍，同屬擔正保留。短通告農場類（ad_print／ad_av／mtv／
variety_ep／special／cameo／support_small）全部收窄至 1.15–2.08x。

## 2. 報紙 fame 入遞減帶

commitMorningPaper 正 fameDelta 經 `calib60FameGain`（負值不縮），入帶唔取消：
日常 +1、獎項 +5/+2/+1 同理。實際入帳存 `edition.fameAppliedActual536`；
剪報 fameDelta 存名義值不變，報紙顯示仍係名義「聲望 +N」，實際經遞減帶＋bank 入帳
（顯示與實際差異只喺高 fame 帶出現，屬已知偏差，唔做隱性修正——入帶本身係 brief 定案）。

## 3. 拍攝逐日能力入遞減帶

非殺青拍攝日 daily 由直加改行 `applyGain60`（綜藝逐日 fame/popularity 直加通道包括）；
stress 等負面／非縮放鍵行為不變；殺青日原本已合併入帶，唔雙重縮放。

## 4. 參評資格按作品份量

只改入池資格，贏線 0.875／計分公式唔郁。

- 剔除（臨記級）：`tv_cameo_short`、`ad_print`、`variety_ep`、`photobook`、`*_extra_day`。
- 演技獎入池：擔正五類＋`rec_album`＋`film/tv_support_main`＋`film_support_small`
  ＋`ad_av`＋`variety_special`；未知 scale 跌返舊口徑唔閘（舊檔兜底）。
- 歌手／新人獎：唱片通告＋scale ∈ {rec_album, music_lead, mtv}＋vocal ≥ 40
  （新人再加首年，既有規則）。
- 主持獎：`variety_host_lead`／`variety_special`（單集主持唔入）。
- 接線：awards188CatEligible 三分支、countYearMediumWraps（hist＋psr 兩路，
  psr 經 work59GigLookup 查 scale，查唔到唔閘）、awards62YearWorks 計分桶過濾。
- 資格事前可見：請柬／季前提示閘句改合資格口徑（「還差 N 部合資格 X 作品先夠入圍
  （近兩年合資格作品現在 a/b 部；臨記級作品不計算）」）、角色閘句改「未做過合資格的
  主角／配角級作品（臨記級作品不計算），入圍不到演員獎」、音樂 vocal 差額句；
  獎項頁下一屆段加歌藝資格行＋合資格作品尚差行。相關測試逐字期望同步新措辭
  （意圖性改動，見 qa536/resync536.py）。

## 5. 唱片 vocal 脫鉤修復

`VOCAL536_FLOOR = 40`：rec_album／music_lead 嘅 req.vocal 喺 normalizeGigRecord
載入層單點抬至 40（取大、冪等、content JSON 唔郁）；試鏡閘／成功率／通告卡要求格／
差額全部讀同一 req 自動同步。MTV req 不變（入口保留；實測「新人單曲主唱」scale
係 mtv、req 30，屬入口設計唔係漏抬）。

數字理由：開局 vocal 14；訓練模擬（含 ATTR 遞減帶同 bank）Lv1 五堂→32、8 堂→40、
10 堂→45。下限 40 令開局＋少少訓練唔夠、專心練歌藝約 8 堂可達；唱片擔正仍可達，
E1 五媒介擔正閘唔郁。音樂獎參評／計分資格同步讀 vocal ≥ 40（見第 4 項）。

## 6. SS／CK／AK 分流

- **SS 拆 lead 上限**：SS 條件 dual≥300／fame≥60／credit≥55／負標籤≤1 維持，
  本身無 explicit lead cap；舊 21–29 窗係 ID（lead≤20）＋CR（lead≥30）夾出嚟，
  拆窗靠 CR 持續條件。ID lead≤20 優先、具體身份照優先過 SS、唔靠負標籤。
- **CR 持續**：`ENDING95_T.crSustainWeeks = 8`（約兩個月；真玩證據 SS 入窗後
  32–49 日衝穿，8 週＝56 日長過衝穿窗口，唔再靠一刻衝穿截走 SS）。
  `cr536WeekTick` 喺 settleWeek 開頭行：lead≥30 週結 +1（上限 52），
  跌穿每週衰減 2。判定加 `cr536SustainedOf` 條件；snapshot 加
  `cr536{lead,leadMin,weeks,needWeeks,sustained}`＋`ss536{...}`。
  稱號頁「信用領先」行顯示持續進度（現已持續 x/8 週，未達前以一線巨星計算），
  新增「一線巨星」行（門檻＋「此格不設信用領先上限」說明）。
- **CK／AK 自選口徑**：判定改讀 `sel95.genreIdentified/genreComedy/genreAction`
  （原 stats95 全作品）；shares474 comedy/action basis 改「以自選可辨識片種作品
  為分母（劇組指派不計算）」；強制（主線即派／支線即派）分子分母一齊剔除，
  同 v534 E4 自選口徑一致。derive stats（end95＋sel 兩處）gig 查唔到時用履歷
  `genreLabel` 衍生片種；wrapHistory 寫入加 `genreLabel` 欄。

## 舊存檔影響

- 存量數字唔縮水：新刻度只影響之後入帳（獲聘定值／報紙／逐日），舊 fame／credit
  原封不動。
- CR 遷移：fresh() 加 `crLead536:{weeks:0}`；normalizeSaveObj 舊檔無計數器時按現
  lead 初始化（≥30 → weeks 8 滿格，否則 0；冪等），唔令舊檔 CR 即刻失效；
  判定 `cr536SustainedOf` 無計數器時按現 lead≥30 計，唔追溯剝奪。
- CK／AK 舊檔：stored sel counter（careerStats392Sel）殺青時累加，較準；跨年
  derive 時舊履歷無 `genreLabel` 標記會漏計片種（新殺青起寫入標記，之後準確）。
  無 override stored sel counter genre，係已知兜底限制。
- vocal 下限喺載入層抬 req，舊檔已接嘅唱片通告 req 同步抬至 40（未殺青者
  要求變高，屬刻意——堵 vocal 低擔正鏈；存量 fame／作品唔受影響）。

## 驗收

- 矩陣 tests/test_v536_logic.js 33/33：ID lead+20 優先、SS lead 21/29/35/49
  （未持續）入格、CR lead 35/49 持續 8 週入 CR、7 週跌 SS、舊檔無計數器按現
  lead、E2 dual200 唔爛、CR tick 累計／衰減、CK 自選 6/6＋強制 10 稀釋唔封死、
  純強制喜劇唔入 CK、AK 同理（＋武師班 5 堂）、cameo 唔入池、support_main/small
  入池、歌手 vocal20 唔入／45 入、新人同資格、catEligible cameo-only 唔入圍／
  support 入圍、vocal 下限（rec 12→40、music_lead 45 不變、mtv 15 不變）、
  定刻數值（ad_print 18→4、tv_cameo 18→6、film_lead 46→46、support_main 36→32、
  range [3,5]）。
- Suite 463/11，11 FAIL 逐項同基線；行號釘 resync（qa536/resync536.py，difflib
  映射逐字核實純漂移）＋獎項閘句意圖性措辭更新。
- 播種截圖（390×844 dsf2，單屏播種申報，證據 ~/workspace/linji-v536-evidence/impl/）：
  shot1_ad_print_detail（作品聲望值約 4–6 新刻度）、shot2_rec_album_detail
  （配唱歌藝要求 40、還差 26）、shot3_titles_ladder（SS 無上限說明／CR 持續進度）、
  shot4_awards_eligibility（合資格作品尚差 2 部、臨記級不計算；cameo 履歷唔計數）。

## 未做事項（第二／三票）

- 第二票：結局門檻×1.5＋舊檔豁免。注意本票全套收緊後 hea 雙軌可能跌得深過
  D 目標 520–600（粗估 ~420 量級，未驗證，待四局零播種真玩）；門檻校準唔好同
  本票跌幅疊加，要以真玩數字為準。
- 第三票：懲罰層校準（弱勢懲罰／病倒等）。
- ad_lead／variety_host_lead fame/日例外保留（見第 1 項）；如真玩顯示廣告／主持
  擔正成新農場，第二票再議。
- 海報圖未出齊、頒獎典禮下半深色空位仍未入票（既有事項，唔屬本票）。
