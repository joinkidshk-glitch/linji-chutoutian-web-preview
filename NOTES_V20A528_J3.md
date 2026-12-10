# NOTES_V20A528_J3 — 作品牆誠實文案（W2）＋ poster59Path 接檔案路徑（W1）＋拍攝簿預設收合（W3）

基線：main `14703643`（v527，suite 457／11）。分支 `v528-j3`，工作副本 `~/workspace/linji-work528-j3`（clone 式，唔合併、唔 push）。

## 改動一覽（主檔 index.html，唔郁上限常數）

### W1 — `poster59Path` 接檔案路徑（L21252）
- 舊：無條件 `return ""`（v20a229 B3 stub，D-12 之前）。
- 新：有效字串 id → `"assets/posters/poster-" + gigId + ".webp"`；空／非字串／全空白 → `""`。
- 檔名約定跟 brief 字面公式 `poster-<gigId>.webp`（gigId 原樣，唔剝 `gig_` 前綴）。
  注意：已刪嘅 v20a85 `poster85File` 係剝前綴版（`poster-1990_film_101.webp`），而家唔跟嗰版；
  P-A 出圖批落檔要用而家呢個約定（`poster-gig_1990_film_101.webp`）。
- 「缺檔回 `""`」嘅落實方式：同步函數喺頁面入面 stat 唔到磁碟，所以缺檔（檔未出）
  靠顯示層 `onerror` 降級（brief 寫明沿用嘅機制），唔係函數回空。函數只對無效 id 回空。
  磁碟實存今日係 0／203（探針證實），文案亦按此寫誠實版，唔扮有圖。
- 59 張舊檔（`assets/posters/poster-1988_*.webp`）用舊庫 id，203 部新 id 零對應，
  零引用，唔計入覆蓋，唔頂數。圖檔本身唔入本票，唔出圖。
- 頭註解同步修正 U-A10：新庫係 203 部（舊註「141 張」過時）。

### W1 附帶 — 補齊 `onerror` 降級（核實結果：唔補會出破圖）
`poster59Path` 一翻非空，以下 8 處原本無 `onerror` 嘅海報 `<img>` 會喺檔未齊之前
出破圖框（stub 時代全部行唔到，問題未曝光；U-A8 glamour 空 `src` 亦係同一簇）。
全部只加同一個現成屬性，唔改呼叫點邏輯：
- `wrapPoster59Html`（殺青 notes）：`onerror="this.remove()"`（caption 行保留）。
- 頒獎卡列 media（`cardsInnerHtmlFor208`）：`onerror="this.remove()"`。
- glamour 全屏海報：`onerror="this.remove()"`（panel 留獎盃 cap，1800ms beat 照播）。
- 請柬細海報（`awards63InviteBitHtml`）：`onerror="this.remove()"`。
- 殺青／頒獎報紙相 `photoFigure214`：`onerror="this.closest('figure').remove()"`
  （成個 figure 連圖說一齊撤，唔留空相框；`.np214-photo` 有框有底色，淨刪 img 會留空框）。
- 晨報頭版相 `headImg`（L44902）：同上，`closest('figure').remove()`。
- 短訊小圖 ×2（L44954／L44977）：`onerror="this.remove()"`（短訊文字保留）。
- 本來已有 `onerror` 嘅作品牆卡（`workCard59Html`）唔郁。

### W2 — 作品牆非空態誠實文案（`worksWallHtml59`）
- 舊句（已刪）：「有作品圖的殺青製作會收錄在這裡。早期做臨記，海報只有明星的樣子；
  做到主角那日，圖中就會有阿偉一份。」——同現實相反（家下全部無圖，唔係「早期」問題）。
- 新句按 `poster59Path` 非空比例分兩態（讀牆內 entries 嘅 `e.poster`，唔寫死）：
  - 0 部有路徑：「作品圖繪製中，殺青作品先以片名卡留位。點擊片名卡可查看作品詳情。」
  - >0 部有路徑：「作品圖繪製中，有圖的製作會出真海報，未有圖的先以片名卡留位。點擊海報卡可查看作品詳情。」
  - 兩句都唔承諾「做到主角就有圖」，亦唔寫有圖部數（路徑數 ≠ 磁碟實存，唔可以扮覆蓋率）。
- 空牆文案唔郁（條件式未來句，唔係假陳述；見下「刻意唔做」）。
- `renderWorksPane`／v526 E7 篩選＋排序（`worksWall526`）唔郁。

### W3 — 拍攝簿預設收合（`renderWorksPane`）
- 舊：`worksWallHtml59() + jobsHtml` 上下疊兩份清單。
- 新：拍攝簿包入 `<details class="works-jobs528">`，`<summary>` 只留「拍攝簿（N 部）」一行，
  預設收合，撳開先展開。N＝拍攝簿列數（殺青＋待試鏡＋拍攝中＋等消息＋試鏡消息留底，
  喺 `renderWorksPane` 即場由 S 計，唔寫死）。
- 展開狀態用 `worksJobsOpen528`（放 `worksWall526` 隔籬，預設 `false`），`ontoggle` 同步，
  篩選／排序重 render 唔會彈返收合。
- `jobs72SectionHtml` 本體唔郁（`test_aud91_static.py` 照驗佢）；只係喺 render 嗰陣剝走
  重複嘅 `<h3>拍攝簿</h3>`（summary 已經係標題）。
- CSS：`.works-jobs528`／`summary`／`▸`／`▾` 四行，跟 `.works-note59` 後面，
  沿 v526 `people-grp526>summary` 原生 details 做法。

## 測試檔同步（舊約束寫死咗 stub，新約束由本票定）
J3 明確推翻「poster59Path 一律回空」舊約束，以下四檔按新約束改，唔係靜默撳 suite 綠燈：
- `tests/test_poster59_logic.js`：段三／段五／段六改新約束（有效 id 回檔案路徑；
  無效 id 回空；牆 entries 帶路徑；wrap helper 回含路徑 HTML；「冇 data URI 海報」保留）。
- `tests/test_poster85_static.py`：B3 刪除契約保留（POSTER85_IDS／poster85File／POSTER59_DATA
  繼續唔存在、唔 base64），stub 斷言改做 J3 接線斷言（路徑公式＋無效 id 回空）。
- `tests/test_asset_integrity525.js` §4：舊「寫死回空被偵測到」豁免改做 J3 驗收——
  實 eval `poster59Path` 行 203 部，斷言全部非空（呢檔本身寫明「將來修好嗰陣」要咁驗）。
  注意：呢個斷言驗接線，唔驗磁碟實存；實存 0／203 係 P-A 出圖批嘅事，見探針。
- `tests/test_awards63_logic.js` L81：「D-12 之前 fellows 全部冇海報」改做
  fellows poster 全部係 `assets/posters/poster-<gigId>.webp`。
- 其餘 stub 住 `poster59Path` 嘅 awards 測試（178／181／187／190／200／204／208／212／213／525_A2）
  用自帶 stub，唔受主檔改動影響，唔郁。

## 驗收證據
- 靜態探針（`/tmp/probe_j3.js`，跑法 `node /tmp/probe_j3.js <repo>`）：
  改前：203 部非空 0／203，磁碟實存 0／203；改後：203 部非空 203／203，
  磁碟實存 0／203（檔未出，P-A 待辦）；無效輸入（`""`／null／undefined／數字／全空白）全部回 `""`，唔 crash。
  舊 59 檔對應 203 部新 id 者 0 張。
- 零播種真玩定點（Playwright，見下截圖）：殺青 3 部後開作品牆——3 張 CSS 卡＋誠實說明，
  無「做到主角就有圖」字句；拍攝簿預設一行，撳開先展開；390×844＋390×682 兩 viewport。
  修咗實駕腳本兩樣再重跑（`/tmp/drive_j3.py`：破圖判定收窄到海報位
  `#works-list img, .wrap-poster59 img, .awd63-glamour img, .awd63-card img, .awd63-invite-poster, .np214-photo img, .np214-short-img`，
  唔再全頁掃——舊全頁掃誤報 pre-existing `loc-owner-img118` 佔位圖 `src=null`；
  「繼續」改 DOM click，唔再 locator click hang）：**J3 VERDICT: ALL PASS**（exit 0），
  截圖 `qa528-j3/shots/j3b_01_wall_844.png`／`j3b_02_logbook_open_844.png`／`j3b_03_wall_682.png`
  （新檔名，唔覆蓋舊 link）。牆上註腳實測係 >0 態：「作品圖繪製中，有圖的製作會出真海報，
  未有圖的先以片名卡留位。點擊海報卡可查看作品詳情。」；破圖 0；拍攝簿預設收合「拍攝簿（3 部）」，
  撳開展開，矮屏同樣成立。
- Suite：`qa131/run_suite.sh` 全套，**TOTAL PASS 452 FAIL 16**（`/tmp/suite_j3_final_out.txt`）。
  16 項 FAIL＝baseline 11 項穩定 pre-existing 全數在內（slot50_logic／wrap38_logic／
  flash51_static／slot50_static／soft_tip_111_restore／start53_static／weave43_static／
  weave44_static／weave49_static／wf5_87_static／wrap38_static），另加 5 項
  home272／hub77／jan67／kwan151／ladder95——呢 5 項逐個直接跑全部 PASS，
  係 suite 波動（v151 教訓：同一 repo 連續跑失敗項每次唔同、全部係 .py，逐個直接跑全部 PASS；
  今次 6 個 sibling 同時跑 suite，1.5 CPU 共享），唔係回歸。11 項 resync 修復檔喺全套入面全部 PASS。
  `qa296/derive296.json` 重跑後已還原，唔入版。
- 行號 resync（`qa528-j3/resync528_j3.py`）：主檔淨 +24 行令 11 檔測試釘行漂移，
  base main `14703643` vs 現版 difflib 對位，80 個錨點零 mismatch、內容逐字相同先寫；
  寫檔單次掃描 dict 查表（唔逐對 re.sub）。漂移區間：舊行 <747：+0；747–21240：+6；
  21241–21252：+7；21253–21375：+9；21376–21400：+11；21401–21411：+17；≥21412：+24。
  另 3 檔舊約束按 J3 改：gig229 A9（stub 斷言→接線斷言）、newspaper214 B08／B09／B10／D01–D05
  （`imgKey` 而家係 `np214_poster_<id>`，`np214WrapPoster214` 回 `{key, src}`，
  key 註冊入 `NEWS82_IMGS`；無效 id 先回 null）、menu72（檢查窗口 900→2000，
  renderWorksPane 加咗 `<details>` 令導航綁定推後）。
  附註：text125 第 22249 行錨點實際係 +24 區（→22273），唔係 +6；rom159 另有兩釘
  （`rom159SoMeetGate` 35458→35482、「全佳」查實註解 idx 34642→34666）喺首輪 resync
  之後先捉到，已補。

## 刻意唔做
- 唔郁上限常數（H0 票另行處理；本票主檔 +2,716 字節：5,822,367 → 5,825,083，
  59,166 → 59,190 行，仍低於舊上限 5,826,915，剩 1,832 字節）。
- 唔改結局門檻、頒獎贏線 0.875、金額、SAVE key、年份 source。
- 空牆文案唔郁；`jobs72SectionHtml`／E7 篩選排序／`renderWorksPane` 委派邏輯唔郁。
- 唔出圖、唔逐張硬編、唔 base64。
- 唔合併、唔 push、唔改常駐 clone main、唔改 MEMORY.md。
