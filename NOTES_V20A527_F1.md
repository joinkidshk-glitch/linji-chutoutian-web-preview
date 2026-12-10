# NOTES_V20A527_F1 — 紅印文案（信任層假陳述）

- 基線：main `38a03f96`（v526），主檔 5,791,244 字節／上限 5,826,915。
- 改動：只改 `index.html:54808` 一行兩枚印文＋4 檔測試釘句；候選池／排序／計法／門檻一字唔郁。

## 改了什麼

| 位置 | 舊 | 新 |
|---|---|---|
| `index.html:54808` 單一印 | `可報名中總片酬最高` | `合資格通告中總片酬最高` |
| `index.html:54808` 並列印 | `並列最高片酬` | `合資格並列最高片酬` |
| `tests/test_v524d_board.js:47` | 兩舊字串 | 兩新字串 |
| `tests/test_v392_ui_static.py:78` | 兩舊字串 | 兩新字串 |
| `tests/test_v426_static.py:13` | 單一舊字串 | 單一新字串 |
| `tests/test_v427_static.py:14` | 並列舊字串 | 並列新字串 |

- 揀「合資格」而唔係「非臨記」的原因：fame＜100 嗰陣全部可報名都合資格，「合資格通告中最高」＝全板最高，仍然真；fame≥100 嗰陣合資格＝非臨記，同樣真。「非臨記」寫法喺低聲望嗰陣會講錯（印落喺臨記卡上面嗰陣）。
- 主檔改後 5,791,339 字節（+95，當中字串 +18、行尾註解 +77），上限唔郁，餘 35,576 字節。
- 施工單／SPEC 話 `tests/test_v524d_board.js:47` 釘住字串——核實：該檔確實存在（早前一次 grep 搵唔到係因為工作副本 clone 中斷導致 268 檔缺失，已 `git restore .` 修復，之後 grep 到三檔測試釘住舊字串：v392／v426／v427，全部同步改埋，唔係淨係 v524d）。

## 候選池核實（改前讀 code）

- `board526SealEligible` L54724：fame≥100 嗰陣 category `臨記通告` 唔入候選；其餘照入。
- `doScout` L54796–54808：`maxPay524` 只計候選池；並列只計候選池；`topCard524` 係候選池首張。
- `gig_1992_tv_202`「啟德機場接機群演」：category `臨記通告`、pay `[588,700]` → `gigPayExact` 中位數 $644（L23915）、req 演技 60。
- `duty392_ad_b`「幕後職務：副導演助理——《香江歲月》」：category `幕後職務`、pay `[120,180]` → $150，合資格。

## Suite

- 全套 `qa131/run_suite.sh`（第二次跑，第一次跑嗰陣 v392／v426 仲係舊釘＋v392 有我手誤寫錯嘅 C 式註解，已修）：**TOTAL PASS 455 FAIL 11**，同 v526 基線完全一致。
- 11 項全部係穩定 pre-existing FAIL：slot50×2、wrap38×2、flash51、soft_tip_111、start53、weave43／44／49、wf5_87。零新增 FAIL。
- `qa296/derive296.json` 重跑後已還原，唔入版。
- `test_v524d_board.js` 單獨跑 13／13 PASS；v392／v426／v427 單獨跑全部 PASS。

## 零播種實駕（D-U6 今次已實駕，唔係引舊截圖）

- 方法：全新 profile、零播種，沿用 v522 全程真玩嘅 `driver_svv.py`（tape ctrl 強政策）serve 本工作副本，fresh 跑到 day 882；中途 runtime 重啟殺咗 driver（day 847）＋waiter，同一 profile resume 到 882。之後用 `check_board_f1.py`／`sweep_f1.py`（唯讀 state／DOM＋撳可見掣）驗板。
- 進程：day 882 fame 326（1992-06-01，夏）；N13（高爾夫球）喺到達嗰陣開咗，照 driver 政策玩完；N14 玩完 day 884 fame 334；金碟夜 day 883（入圍最佳男歌手，獎座歸陸柏言）；day 904 fame 343；day 922 fame 341。

### 九龍電視台板：$644 無印，六次一致

| day | 板面 | 結果 |
|---|---|---|
| 904、905、905、907、907、910 | 每次只得 1 張：`gig_1992_tv_202` $644（臨記級 tier 印，唔係紅印） | 無紅印，正確——唯一可報名係唔合資格嘅臨記卡，按規則「全部可報名都係臨記嗰陣無印」 |

- 證據：`~/workspace/linji-player-ui-v527-2026-12-10/f1/f1_board_1992summer_day0904.png`（同 `f1_board_tvb_kowloon_day0907.png`／`day0910.png`），`board_check.json`（PARTIAL——見下）。
- 點解 $150 卡一次都冇出現：`duty392_ad_b` 喺呢個 run 已經喺 day 669 殺青（`S.wrapHistory` 有紀錄，pay 145），`isGigConsumed` 令佢永遠唔再上板。E4 嗰個 run 未做呢單職務，所以先見到兩張同板。**$644／$150 同板對照喺呢個 run 唔可以重現，唔係 code 問題，係 run 歷史問題。**

### 新印文實機驗證：中環廣告板 day 922（FULL）

- 九龍電視台夏池喺呢個 run 已經被 driver 掃乾淨（夏通告提早 60 日上板，四、五月已接得七七八八），$644 以外無其他卡，所以轉掃其他地點板——同一 `doScout` code path。
- `ad_central` day 922（1992-07-11，夏，fame 341），5 張・可報名 5：
  - `gig_1992_ad_107`「聚沙成塔」**$546，紅印逐字「合資格通告中總片酬最高」**（最高片酬卡，合資格）
  - $336／$308／$172／$84 四張無紅印（只有 tier 印）
  - 舊字串全板零出現。
- 證據：`~/workspace/linji-player-ui-v527-2026-12-10/f1/f1_board_ad_central_day0922.png`（紅印清𥇦可讀）＋`sweep_check.json`（FULL）。

### 未驗證項

- 並列印「合資格並列最高片酬」未喺實機見過（實駕期間無出現同分並列）。佢同單一印同一行同一 code path，靜態由 `test_v524d_board.js` 釘住；如要實機見證，需要一個同分並列板，今波無遇到。
- $644／$150 同板對照：今 run 唔可以重現（見上，$150 職務已殺青）。要重現需要一個未做 `duty392_ad_b` 嘅新 run 或者舊檔。

## 實駕教訓（留畀下一票）

- 到訪次數係每日額度，抵達地點嗰刻扣——盲目 retry `enter_loc` 會燒晒額度；驗板要先讀頂欄 `#hud-travel431`（「今日還可到訪 N 次」），每個新日子最多一次入場機會。
- `travel114Remain`／`gigPayExact`／`board526SealEligible` 唔係 window global，evaluate 入面 `typeof` 會回 false；探針要由 DOM／原始數據計（pay 中位數、fame＋category）。
- 週一有編排閘（「須先編排行程」），週一驗板要由 driver 先做 week plan；星期二至日無此閘。
- 證據目錄：`~/workspace/linji-player-ui-v527-2026-12-10/f1/`（`suite527_F1.txt`、`board_check.json`、`sweep_check.json`、截圖、`drive/` 內 `driver_svv.py`／`driver_lib.py` 副本、`check_board_f1.py`、`sweep_f1.py`、`probe_*.py`、driver log）。
