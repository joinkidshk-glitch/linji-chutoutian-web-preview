# v568 動畫版唱片封面批量 21 張（2026-12-21）

用戶定案動畫版程度（跟 `cover-text-pilot3b.jpg`，唔推半寫實 pilot3c）：棚拍構圖偏置貼邊、素色棚布柔光、muted 色、書法／宋體排字入圖（歌手名大字直排＋專輯名＋STEREO 細字，快歌 4 張加特價貼紙）、零圖形裝飾零咪、平塗面孔同錨相似、衫跟專輯換、1:1 720×720。Nano Banana 3 帶錨（沈／韓用原本設計錨＋fullbody base，其餘 fullbody base）。

範圍：v567 12 張加字改版＋審計明確場面圖 9 張（`poster-rec-audit30-2026-12-21.md`）重做；邊界 9／合格 12 未入批。gigId／singer／專輯名逐張對 `content/gigs_new.json` 核實。兩處 singer 欄同封面面孔出入，封面字跟面孔（跟 v567 既定）：`gig_1990_rec_106` singer=null、posterBrief 有陸柏言，封面陸柏言；`gig_1992_rec_111` singer=luk_baakyin 但 v567 面孔係阿偉（MV 男主角），封面陳偉翔。阿偉主唱封面名用全名陳偉翔。

## 21 張

- gig_1990_rec_101 沈映雪《雨夜心聲》／gig_1990_rec_102 韓秀婷《熱力舞》／gig_1990_rec_106 陸柏言《節拍飛揚》／gig_1990_rec_107 陳偉翔《燃燒青春》／gig_1990_rec_115 駱家聲《風中勁草》／gig_1991_rec_102 沈映雪《鄉謠》／gig_1991_rec_104 韓秀婷《快歌飛揚》／gig_1991_rec_113 駱家聲《午夜快車》／gig_1991_rec_208 沈映雪《冬夜戀曲》／gig_1992_rec_111 陳偉翔《銅鑼灣》／gig_1992_rec_112 駱家聲《追風少年》／gig_1992_rec_206 韓秀婷《夏日舞曲》（v567 12 張）
- gig_1990_rec_108 蘇芷茵《月夜影》／gig_1990_rec_110 陳偉翔《白頭相守》／gig_1991_rec_103 蘇芷茵《心底的聲音》／gig_1991_rec_106 藍若曦《並肩前行》／gig_1992_rec_101 藍若曦《返鄉路》／gig_1992_rec_102 陳偉翔《硬漢柔情》／gig_1992_rec_103 蘇芷茵《齊心同行》／gig_1992_rec_107 韓秀婷《霓虹舞影》／gig_1992_rec_110 藍若曦《黃昏之約》（審計 9 張）

## Proofread

逐字查歌手名＋專輯名＋STEREO／特價：21/21 全啱零偽字。首出 6 張出咗直條（1024×4096，非方形）重出（加方形畫布＋大特寫構圖），重出後逐字再查全啱；其餘 15 張首出合格。面孔髮型記認同錨相似（沈齊肩捲髮 bob＋珍珠耳環、韓短層次 bob、駱長捲髮、藍馬尾黃蝴蝶結、蘇長直髮），衫逐張跟專輯換，零咪零裝飾圖形零場面。

## Code

圖中已有字，app 唔再排底帶標題免重複：`posterBand540` 加第 4 參 gig568＋`POSTER_TEXT568` 21 張清單，命中回空字串；三個顯示位傳入——作品牆／手帳 `e.gigId`、頒獎卡 `c.poster`（由路徑抽 gigId）、請柬 `pack.repGigId63`。只跳呢 21 張，其他媒介同其餘唱片照舊排帶。殺青小圖旁邊 caption 非底帶，照留。同步 `tests/test_v540_poster_static.py` 斷言（簽名＋三位傳參＋清單 21 張）。

## 驗證

- suite `qa131/run_suite.sh`：見 commit message；derive296 如被再生已還原唔入版。
- headroom：見回報（index.html +681 bytes）。
- Pages byte-identical＋Playwright 作品牆抽查唔重複標題：見回報。
- 新圖拼圖（只顯示新圖，大字標籤）：`linji-consistency-audit-2026-12-21/poster-rec21-new.jpg`。
