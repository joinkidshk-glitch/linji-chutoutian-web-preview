# NOTES_V20A526_E7 — 後期規模導航（作品牆／人脈／回憶剪報）

- 基線：HEAD `160cca13`（v526 E3 已入，suite 454／11）。
- 工作副本：`~/workspace/linji-work526-E7`，分支 `v526-E7`。只改 `index.html`＋11 個測試釘行＋新增 `qa526/resync526_E7.py`。唔改常駐 clone、唔 push／merge（落地由統籌做）。
- 主檔：5,774,637 字節（基線 5,765,197；＋9,440），上限 5,826,915，餘 52,278。總行數 58461→58548（淨 +87）。

## 改咗乜（全部呈現層，唔改數據／數值／門檻）

共用殼（捲動提示／摺位／漸隱／紙線）E1c 已修，呢票唔重做。共用 CSS 只加一處（`index.html` L747 後，`.works-nav526`／`.works-chip526`／`.people-grp526`／`.clip-nav526`／`.clip-year526`）。

### 1. 作品牆 — 媒介篩選＋排序（L21018–21046）
- 新狀態 `var worksWall526 = { type:"all", sort:"wrap" }`（L21018；預設全部＋殺青次序）。
- `worksWallHtml59`（L21019）牆頂加兩行掣：篩選（全部／電影／電視／唱片／廣告，附部數）＋排序（殺青次序／年份新→舊／年份舊→新／片名）。媒介用 `type` 字串包含判斷（電影／電視劇／綜藝／唱片通告／廣告）；排序用卡片已有 `year`／`work` 欄位，唔改數據。篩選／排序中標題加「（現顯示 N 部）」；篩到 0 部出提示行，唔留空牆。
- `renderWorksPane`（L21047）同一 `el.onclick` 委派接埋掣（`data-works526-filter`／`data-works526-sort`），撳掣改狀態再重 render；卡片撳開詳情原樣。
- 空牆分支一字唔郁；`worksWallEntries59`／`workCard59Html` 一字唔郁；空框 0 圖係資產問題（C8），本票唔做。

### 2. 人脈 — 按組分頁／收合（L56950–57021）
- `people72Html` 重組：9 行 NPCS 行本體（好感／下一步／前往掣／出沒提示／感情行）一字唔郁，只係分入四組 `<details>`：
  - 紅星（`enc79PeopleHtml`，17 位紅星）／女角（6 位 NPCS＋`rom159PeopleHtml`，預設展開）／何生與職員（何生＋張子駿）／對手・導師（高俊傑行＋`br89ArcStatusHtml`，內部 `<h3>對手・導師</h3>` 已抽走，唔重複標題）。
- 每組 summary 一行摘要：紅星「已見面 X／17 位」、女角「6 位 · 已見面 X 位 · 已鎖定 1 位」（有鎖定先出）、對手・導師「進行中 X 線 · 已埋單 Y 線」。計數全部 try 包住、typeof 守住（測試抽函數單獨行嗰陣 ENC79／BR89／rom159 唔在場，回落做無計數摘要）。
- `renderPeoplePane` 綁定（`.people-go`／`.rom159-call`）唔郁；空組有fallback 提示行，唔留空組。

### 3. 回憶剪報 — 按年份分組＋年份錨點跳轉（L44579–44670）
- `renderClippingsPane` 非空分支：卡片本體一字唔郁，抽做局部 `card526`；年份由 `dateLabel`（「1990年2月10日 星期六」口徑）抽 `(\d{4})年`，抽唔到先用 `publishDay`／`dayIndex` 經 `fmtNewspaperDate` 回推，最後先歸「未註明」。
- 頁頂年份掣（只出有剪報嘅年份，附張數）＋每組 `<section id="clip526-yYYYY">` 標題（年份 · N 張）；組內次序維持原有 rows 次序，年組升序（1990→1992，未註明最尾）。撳掣 `scrollIntoView({block:"start"})`（`box.onclick` 委派）；結局卡（`endingCard`）留喺最頂唔郁；空剪報分支一字唔郁。

## 錨點（新行號，對本副本）
- 作品牆：`worksWall526` L21018、`worksWallEntries59` L20972、`workCard59Html` L20998、`worksWallHtml59` L21019、`renderWorksPane` L21047。
- 人脈：`people72Html` L56950、`br89ArcStatusHtml` L57022、`enc79PeopleHtml` L51453、`rom159PeopleHtml` L34952。
- 剪報：`renderClippingsPane` L44579、`ensureNewspaperClippings` L42988（唔郁）。
- SPEC 行號對 `f74e5c3e`，E1–E3 已加行，實測漂移約 +59～+87（見上）。

## 驗收（Playwright 實駕，390×844；後期存檔 day 1092、殺青 99、剪報 40、聲望 422）
- 腳本 `~/workspace/linji-player-ui-v526-2026-12-10/qa526_E7/accept_e7.py`（伺服 E7 副本 port 8917；8907 當時係另一平行工人嘅 probe server，唔郁佢）。
- 19／19 PASS（`accept_e7_results.json`）：作品牆 69 部（電影 10／電視 49／唱片 6／廣告 4），篩選電影→10 部且 10／10 `data-type` 含電影、標題「現顯示 10 部」；排序年份新→舊首 8 張全 1992；片名排序首 8 張一封遠方信→他鄉故事；廣告篩選 4 部；卡片詳情照開。人脈 4 組（紅星已見面 12／17、女角 6 位已見面 6 位已鎖定 1 位、何生與職員、對手・導師進行中 0 線已埋單 0 線），共 32 行（9 NPCS＋17 紅星＋6 感情線），紅星組展開 17 行，前往何生事務所掣在位。剪報分組 1991·10＋1992·30＝40，跳轉 1992／1990（合成一張 1990 剪報，只喺 live 頁，唔入存檔）sectionTop 約 342–343px（組頂貼住捲動容器頂）。截圖見 `qa526_E7/e7_*.png`。
- 玩家合理性判：篩選／排序掣喺牆頂一行睇晒，唔使捲 19.5 屏搵戲；人脈預設開女角（最常用），其餘收合唔搶位，組摘要未開都知有幾多；剪報跳轉後組題貼頂，唔使逐張捲。無隱藏內容換指標、無掏空畫面。 小註：排序非預設時標題寫「現顯示 69 部」（總數一樣），作用係話玩家而家唔係預設次序，可接受。
- 屏數重數：作品牆 69 部卡片牆 `scrollHeight` 12,489px（約 14.8 屏＠844px，連拍攝簿段；v522 49 部 19.5 屏係舊數，宜家 69 部但牆本身已可篩選／排序，唔再靠捲）；人脈 32 行分 4 組，預設只展開女角組。
- 兩次探針誤判（已證實唔係產品問題）：① `page.evaluate` 讀唔到 `worksWallEntries59`／`renderClippingsPane`——app 函數喺閉包，唔喺 `window`（`S` 先有）；驗收改由 DOM 計數核實。② 收合組內掣 `innerText` 係空字串（未渲染），改 `textContent` 核實。

## Suite＋resync
- 全套 suite：`qa526_E7/suite526_E7.txt`，TOTAL PASS 454 FAIL 11（同基線一致；見下）。
- 第一輪 442／23：12 項新增 FAIL 全部係釘行漂移／有意圖計數，逐項核實後寫 `qa526/resync526_E7.py`（單次掃描 dict 查表，difflib 映射＋內容逐字核實）：
  - rom159（6 釘＋全佳行）、rom176（6 釘）、travel114（COUNT／FREE／DEF 52937→52999／WRAPPER 38269→38304）、text125（ls[15230]→15240、ls[15387]→15397、ls[21855]→21890）、tang152（lines()[19838]→19848、lines()[20027]→20037）、tang171／tang173（總行數 58461→58548＋E7 +87；DEF +62；L5356 lines[5480]→5490，含 rfind 兩行）、gift185（總行數）。
  - v396／v397／v398 靜態掣數 111→114：有意圖改動（3 個掣模板字串，各含一個 `<button` 字面：作品牆篩選／排序 ×2＋剪報年份 ×1；運行時掣數係 9＋年份數，靜態計數只計模板字面）。
  - ui142 唔使改測試：E7 註解曾含 `worksWallHtml59` 字面，令測試 `split('worksWallHtml59')[1][:1500]` 錯位；已由 code 側改名「作品牆函數」，測試原樣通過。
- resync 後 12 項逐個重跑全部 PASS，再重跑全套：TOTAL PASS 454 FAIL 11（11 項同 E3／E2 完全相同：slot50_logic、wrap38_logic、flash51_static、slot50_static、soft_tip_111_restore、start53_static、weave43_static、weave44_static、weave49_static、wf5_87_static、wrap38_static）。
- `qa296/derive296.json` suite 重跑後已 `git checkout` 還原，唔入版。

## 紅線核實
- 唔改結局門檻／梯次、人情判定、頒獎 0.875、經濟數字、SAVE key、年份 source、content pack、v525 truth helper（只讀）、任何數值／門檻。`git diff --stat`：index.html ＋95／−8，11 個測試檔釘行，＋`qa526/resync526_E7.py`。

## 未覆蓋／留待
- 剪報 1990 組：真存檔 40 張全屬 1991–1992，1990 組只由合成剪報（live 頁）證實；1990 年真剪報要 1990 年殺青／見報存檔先有，未搵到。
- 作品牆 49 部舊屏數（v522）未逐屏重數新屏數：牆已可篩選／排序，屏數本身唔再係瓶頸；數字見上（scrollHeight 12,489px 連拍攝簿段）。
- 人脈「何生與職員」組只得 2 行（何生＋張子駿導演）：跟 SPEC 分組（何生與職員），張子駿歸呢組係行內人歸類，唔係職員編制；組名照 SPEC，唔改。
- 人脈分組預設只開女角：每次入頁重 render 會重置收合狀態（`<details>` 原生行為），可接受；唔做持久化（唔郁 SAVE）。
