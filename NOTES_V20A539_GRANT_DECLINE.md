# v539 即派擔正婉拒權（電視擔正審計票 A）

基線：main `4bf8742d`（v538）。審計：`~/workspace/linji-tvlead-audit-2026-12-15/REPORT.md`。
主檔 59,839→59,881 行（+42）、5,900,326→5,904,321 字節（+3,995），headroom 22,594（上限 5,926,915）。

## 改動

1. **即派擔正派發前確認**（`grant229ConfirmLead539`／`grant229Decline539`）：
   grant229 三表（CHOICE 44＋ENC79 74＋DRAFT 2＝120 行）入面窄定義擔正
   （`end229IsLead`）恰 12 行——電視 4（齊鎮海 tv_111／tv_114／tv_111(1992)／tv_112）、
   唱片主唱 4（rec_107／rec_110／rec_105×2）、廣告主角 4（ad_109／ad_111／ad_107／ad_201）——
   晨鏈派發前先出何生來電確認 modal：作品／類型／崗位／拍攝日數／合約同簽約金、
   「劇組指派的擔正，不是自選試鏡」標示、E4 口徑句（指派擔正不計算在靠曝光入格資格內，
   但記入履歷與作品佔比）。
   - 「接受指派」先行原獲聘流程（簽約金入帳、scheduleShoot、confirmPlaceShoot 排位、
     獲聘 modal），同舊一致。
   - 「婉拒」唔獲聘、唔入簽約金、唔違約、唔扣好感／錢／信用；標
     `grant229_declined_<gigId>`＋delivered，一生一次唔再派。劇情好感／旗標已喺
     抉擇嗰刻結算，婉拒唔追溯懲罰。
   - dismiss（撳 modal 外）唔當婉拒：queue 押後一日，翌朝晨鏈再問，唔卡死。
   - 非擔正即派維持直接獲聘，唔加摩擦。
2. **口徑以實際獲聘通道為準**（`isForcedGig392`）：新增旗
   `grant229_hired_`（grant 真獲聘先標，含非擔正）、`grant229_declined_`、
   `grant229_self_`（記錄／派發嗰刻已自選獲聘、殺青、等消息或已預約試鏡）。
   hired→強制；declined／self→唔算強制；舊檔無新旗跌返 delivered／recorded，
   已獲聘即派唔受影響。修 tv_114 雙通道：自選先殺青後 grant 記錄唔再追溯
   標記強制；grant 先到接受照算強制。
3. **稱號頁「擔正組合」行加口徑註**：「包括劇組指派的擔正；靠曝光入格的資格
   則不計算指派擔正，見下行。」同曝光行自選口徑分清。

唔做票 B（E1／TK／FK／SK 改自選口徑與否，等用戶表態）。門檻、頒獎贏線 0.875、
E1 五媒介閘、SAVE key、年份 source、金額全部不變。舊檔 queue 內待派擔正
照新流程出確認；已獲聘者不變。

## 驗收

- 矩陣 `tests/test_v539_logic.js`（副本 `qa539/`）**71/71**：三表 120 行分類、
  12 行擔正逐張確認未獲聘未入帳＋婉拒零懲罰唔重派唔算強制、接受 shoot＋
  簽約金三成＋hired 旗、非擔正直接獲聘無確認、dismiss 押後翌日再呈現、
  tv_114 雙通道三態、舊檔兼容四態、舊檔 queue 照新流程、稱號註／文案／SAVE key。
- 全套 suite `qa539/suite539_final.txt`：**465 PASS／11 FAIL**（基線 464/11＋新矩陣），
  11 FAIL 逐項同基線（slot50 logic/static、wrap38 logic/static、flash51、
  soft_tip_111、start53、weave43/44/49、wf5_87）。釘行漂移經 `qa539/resync539.py`
  difflib 映射逐字核實純漂移（gift185／rom159／rom176／tang152／tang171／
  tang173／text125／travel114 八檔）。`qa296/derive296.json` 已還原唔入版。
- 零播種真玩 **PASS**（證據 `~/workspace/linji-v539-evidence/SUMMARY.md`）：全新 profile
  day 0→84；day 53 駱家聲「好話」即派《白頭相守》大碟主唱（rec_110）確認 modal
  撳接受，簽約金 +$458 入帳、shoot 入行程、day 70 殺青；day 71 齊鎮海
  chai_fear「守口」，day 72 即派《我係打工仔》男主角（tv_111，26 日）確認 modal
  撳婉拒——shoots 空、money delta 0、違約信用 0、齊 fav 20 不變、無重派；
  day 73 通告欄報名獲聘 day 80 殺青，day 81 再巧遇齊 fav 20→22。pageErr 0
  （console 19 條全係海報 404 已知缺圖）。
