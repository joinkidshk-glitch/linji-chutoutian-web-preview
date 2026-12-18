# v540 海報顯示框跟媒介＋標題帶排字＋試點 10 張入 repo

基線：main `cedaa863`（v539）。用戶 2026-12-18 批准（比例表＋框跟媒介）。
審計：`~/workspace/linji-poster-aspect-2026-12-18/REPORT.md`、
`~/workspace/linji-poster-refs-2026-12-18/REPORT.md`。
主檔 59,881→59,914 行（+33）、5,904,321→5,909,587 字節（+5,266），
headroom 17,328（上限 5,926,915）。

## 改動

1. **廣告試點按 3:4 重出**（Gemini，風格錨唯一參照，底 18% 無字標題帶）：
   《穩健同行》gig_1991_ad_110、《春風得意》gig_1992_ad_112，960×1280，
   阿偉主角大面、經理融入背景無方框邊、無後期高塔。原圖存
   `~/workspace/linji-poster-pilot-v2-2026-12-18/poster-<gigId>-v2-34.png`。
2. **框跟媒介、唔裁圖**（`posterAr540` 分流，入參 gig.type 或 pack.medium）：
   電影／電視／綜藝 2:3、唱片 1:1、廣告 3:4；`object-fit:contain`。
   - 作品牆 `.work-media59`（原固定 3:4 cover）：grid 頂對齊、卡高跟媒介自然走
     （原 v495 height:100% 齊底，混排比例下矮卡內會留大空位，改收藏架式不齊底）。
   - 頒獎提名卡 `.awd63-media540`（原後段覆寫 4/5）：同一獎項同媒介卡列齊高；
     CSS 卡墊底，缺圖跌返 CSS 卡面（原 v528 缺檔刪 img 留空框，一併補返）。
     舊 `.awd63-card img` 3/4／4/5 `!important` 覆寫已刪。
   - 請柬 `.awd63-invite-poster`（原固定 84×126 cover）：84px 闊、比例跟媒介。
   - glamour／殺青圖／報紙相原本 contain／跟原圖，零改動。
3. **標題帶排字**（`posterBand540`，圖底帶無字、app 疊深色實帶＋金字，
   唔靠圖帶底色，任何海報都讀到）：
   - 作品牆：片名＋陣容行（主演／主唱／代言／主持，castLine 數據）兩行；
     唱片正方形改單行細帶（兩行佔三成高遮面），單行唔用書名號騰位。
   - 頒獎卡：片名＋提名人單行細帶；未揭曉一齊收起唔洩露片名。
   - 請柬：84px 細位只排片名一行（主演細字讀唔到唔排，旁邊 rep 行有交代）。
   - 缺圖連標題帶一齊撤走（`onerror=parentNode.remove()`），降級 CSS 卡
     本身有片名，唔重複出字。卡下片名／陣容 caption 照留（194 張未出圖，
     缺圖係常態，caption 係降級時唯一陣容資訊；批量齊圖後可再議收起）。
   - 試點入面 3 張舊圖標題帶喺頂（film_112／tv_113／variety_105），底帶照疊，
     頂部空帶留作海報留白；批量規格已統一底帶，唔為試點加特例 code。
4. **廣告代言人口徑修正**（`work59CastLineOf`／詳情代言人行）：玩家佔 leadM 格
   （廣告主角）就係代言人，leadF 拍檔唔搶行——原先 leadF 優先，海報主角阿偉
   但底帶／作品牆寫女角名（《穩健同行》寫鍾楚凝），實駕捉到即修。
5. **試點 10 張入 repo** `assets/posters/poster-<gigId>.webp`（720px 闊、
   q82，13.5–123.6KB，合共約 672KB）：電影 2、電視 2、綜藝 2（2:3）、
   唱片 2（正方形版）、廣告 2（新 3:4 版）。舊 59 張 `poster-1988_*.webp`
   零 code 引用（只剩歷史 NOTES 提及）已刪。死 CSS `.cn-poster59` 已刪。

唔改 SAVE key／softRev／?v=／數據／門檻。頒獎舞台高度實測：電影卡列底
668px、廣告 655px、唱片 629px（390×844），唔頂爆。

## 驗收

- 新矩陣 `tests/test_v540_poster_static.py` 27/27：三位比例分流、contain、
  標題帶三位、缺圖連帶撤、未揭曉收起、死 CSS 刪、試點 10 張比例＋<200KB、
  舊 59 張刪、SAVE key。更新既有：awards64（框跟媒介）、newspaper214 S09
  （59→試點 10）、poster59（onerror parentNode）、cast252（代言人口徑）。
- 全套 suite `qa540/suite540_final.txt`：見該檔 TOTAL（基線 465/11＋新矩陣，
  11 FAIL 逐項同基線）。釘行漂移經 `qa540/resync540.py` difflib 映射逐字
  核實純漂移（gift185／rom159／rom176／tang152／tang171／tang173／text125／
  travel114 八檔；tang173 L5356 釘 <10000 手動映射）。`qa296/derive296.json`
  已還原唔入版。
- 播種真玩（證據 `~/workspace/linji-v540-evidence/SUMMARY.md`）：存檔播種
  10 試點＋1 缺圖作品，作品牆五媒介框比例實測 0.672–0.673／1.0／0.755、
  底帶片名＋陣容齊、缺圖跌 CSS 卡無孤字；請柬三媒介 86×86／87×128／87×114
  片名帶讀到；頒獎典禮三媒介卡列比例 1.0／0.667／0.75、底帶單行讀到、
  對手缺圖 CSS 卡墊底。pageerror 0（console 404 全係對手／缺圖海報已知缺圖）。
