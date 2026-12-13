# v533 第一波：感情同地點排隊搶鎖陷阱修復

用戶 2026-12-13 批准按建議次序開修復票，第一波先修感情排隊陷阱。
基線 v532 main `e80f808d`（內容 `3762b940`）。證據：`~/workspace/linji-playtest-v532-2026-12-11/REPORT.md` 及各感情線 SUMMARY。

## 根因（live code 核實，修正試玩報告兩點）

- 待處理清單唯一來源 `StoryOC.listOpen({player:true})`，隊列次序＝pack 寫入次序
  （主線→林周→藍徐→葉蘇），唔係開閘先後——徐／葉長期隊尾嘅根源。
- 地點面板唔係只出隊首一張，係最多兩張（tip 第一卡＋v423 第二卡），
  第三張起不可見、不可揀；卡只有節點標題，感情節點冇 playerHint，
  副行清空，結果唔標女角名、唔標階段。
- 地圖 pin 只畫「劇」標記，aria 只講「· 劇情」，玩家唔知邊位、幾多宗；
  手帳感情「下一步」只有鎖定尾段，未鎖定一律冇。
- 排他鎖／commit 本身冇問題：`bumpRel` 唯一 rel 入口，揀邊位只升邊位；
  問題純粹係撳之前不可辨識＋不可跳過。

## 改法

1. 共用 helper `romance533PendingRows()`（`romance451PickByRank` 之後）：
   包 `listOpen`，逐 row 補 who／girlName（查 `ROM159_WOMEN`）／stage
   （初遇／心事／抉擇／收尾／赴約）／lane／locId／rank，rank 升序、同級原序。
   面板、pin、手帳三處共用同一份清單，口徑一致。
2. 地點面板刪 tip 第一卡＋fallback＋第二卡三段揀選邏輯，改 loop 出齊
   同地點所有待處理劇情卡，副行標「感情線 · 女角名 · 階段」
   （主線／人物線照分類）；dispatch 不變 `StoryPlay.start(id)`；
   commit 卡仍由 `commit48ActionsAt` 出並以 id 去重；已完成灰卡保留。
3. Pin：tip 加 `count`／`names`（commit 合併計入），aria 講明宗數同名字；
   地名紙籤加「劇N」金徽（count>1 先出）；舊存檔冇 count／names 防禦式處理。
4. 手帳：已相識女角有 pending 出「下一步：前往「地點」——〈標題〉（階段）」；
   鎖定尾段 `romance422TailClue` 優先，唔出兩句；未相識唔出下一步，唔預告。
5. `romance422SyncTailOffers`：commit 旗只擋 crisis offer，ending 照主動寫 offer
   （蘇芷茵 ending 全程未出現嘅同族問題）。
6. 取捨：meet 卡標全名只限已 offer 節點（玩家已入過該地點、條件已齊），
   係辨識必需，同人脈頁開局全劇透性質唔同；唔加角色背景介紹。
   人脈頁未相識遮名屬第三波 UI P1，今波冇做。

冇改：感情門檻、節點內容、對白、結局判定、頒獎贏線 0.875、金額、
SAVE key `starVolunteer_map_v19w`、年份 source、rel5 鎖／rel6 commit／
鎖後不可轉／BE 不解鎖／HE＝正式情侶。

## 數字

- 主檔 59,520 行／5,861,817 字節 → 59,550 行／5,865,332 字節
  （+30 行／+3,515 字節，headroom 61,583／上限 5,926,915）。
- Suite 460 PASS／11 FAIL，FAIL 名單同基線逐項相同
  （slot50 logic/static、wrap38 logic/static、flash51、soft_tip_111、
  start53、weave43、weave44、weave49、wf5_87），零新增。
  證據 `~/workspace/linji-work533-evidence/suite533_final.txt`。
- `test_rom451_logic.js` 地點卡／mapTip 斷言按新規格改寫（出齊＋標名），
  係規格變更唔係遷就；行號釘 resync：rom159／rom176／tang152／text125
  （實作員 difflib 映射）＋gift185／tang171／tang173／travel114
  （`qa533/resync533.py`，帳本追加 v533 +30、openLoc DEF +96；
  travel114 FREE 刪舊面板三處 travelFree 呼叫、加返 loop 內一處）。
- 相關既有測試 23 個逐個 PASS（rom451、rom159、menu72、rom183、weave48、
  enc79、story172、locpanel118、map159、story165、ux68、kwan151、ui137、
  locfull120 等）。

## 驗收

- 播種場景（申報）：星河電視台五位 meet 同時 open，面板五卡出齊標名標階段，
  直接撳非隊首徐寶珊入節點，溫暖選擇後 rel_xu 1→2，其餘四位維持 1、蘇 0，
  無搶鎖；pin aria「等5宗」、地名籤「劇5」徽；手帳四位下一步指啱；
  390×844／430×707／430×932 首屏五卡全見、無遮擋裁切。
  證據 `~/workspace/linji-work533-evidence/`（01–07 截圖＋result533.json）。
- 零播種真玩：徐寶珊全鏈（受影響最深一線）全新 profile、教學行足、
  只撳可見 UI。meet day 474 星河電視台面板一次出齊四卡
  （林／周／藍／徐），直接撳第 4 張徐卡，唔使清隊；揀前其他女角 rel
  全未建立，揀後只 rel_xu 1，冇升錯人、冇搶鎖（v532 同線要先行五個
  其他女角節點、藍冷淡仍升 rel 3）。全程其他女角感情卡一張冇撳。
  鎖定 day 511（lockedWho=xu）→ crisis day 887 → commit day 978
  （中環廣告正式情侶）→ ending＋N17 day 1069。
  結局 E3 製片老闆・留下來的人，感情 commit；聲望／信用／雙軌
  414／516／930，錢 $61,917，殺青 114，獎 7 勝，病倒 0，pageErr 0。
  證據 `~/workspace/linji-work533-evidence/rom_xu_verify/`（SUMMARY＋1,029 張截圖）。

## 玩家合理性

入地點一眼知邊幾位等緊、揀邊位就升邊位，唔再靠 pack 次序搶鎖；
卡副行以分類＋名＋階段取代 playerHint，標題本身仍交代內容。
代價：星河電視台後期要事組卡數增加，要捲動；首屏第一張完整卡仍清楚，
觸控目標 ≥80px 高，紙面風格一致，屬可接受。

## 未做／跟進

- 人脈頁未相識女角全劇透（第三波 UI P1）。
- commit 卡位置維持既有版面（唔嚴格跟 rank 插位），今波冇郁。
- 入場先寫 offer 嘅節點 pin 喺入場前唔計，屬既有 offer 時序。
- 手帳鎖定尾段下一步今局靠 pin＋面板行完，未獨立截圖驗證 TailClue 文案
  （播種場景已驗未鎖定下一步；TailClue 本身係既有邏輯）。
- 第二波 E4／E0／ID 可達性、第三波 UI P1 五項、平衡決策包依次跟進。
