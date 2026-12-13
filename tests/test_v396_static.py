# v535 resync：index.html 淨 +103 行（59582→59685；五項 P1）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa535/resync535.py。
# v526 final resync：掣數 111→115（E6 +1 boardNextSteps526 trainBtn526 去訓練掣；E7 +3 作品牆篩選 chip526／排序 sort526／剪報年份 nav526 模板；E7 分支算式 111＋3＝114 漏咗已合併嘅 E6 +1，合併後實數 115）；見 qa526_final_resync/resync526_final.py。
# v526 E7 resync：index.html 淨 +87 行（58461→58548；共用導航 CSS ＋10／作品牆篩選＋排序 ＋27／人脈分組 ＋29／剪報年份分組＋跳轉 ＋29，舊行 −8）；釘行按 difflib 映射重寫，內容逐字核實純漂移；掣數 111→114 係有意圖改動（作品牆篩選／排序掣模板 ×2＋剪報年份掣模板 ×1）；見 qa526/resync526_E7.py。
# v433 UI34 resync：index.html 淨 +66 行（54053→54119）；行號釘按 difflib 映射重寫，內容逐字核實純漂移；見 qa433/resync433.py。
# v415 resync：通告欄 lead 算式運算符加空格（呈現修復）；見 qa415/resync415.py。
# v406：選單刪「返回」列，靜態 <button 111→110（有意圖改動）。
# v402 resync：setUnderlyingInert 教學豁免收窄到只限 TUT_MAP（!tut→!tutMap，有意圖改動，任務 6③⑤；聚光目標 pin 只喺 TUT_MAP 步先要留低，TUT_BOARD／結算卡要 scene 卸載；見 qa402/resync402.py。
# v398 resync：排序＋媒介合成一個「整理」掣，靜態 <button −1（112→111）；見 qa398/resync398.py。
# v396：第四輪 UI 檢視頭五項必修 — 靜態測試（釘字串／接線／禁區守門）。
# 用法：python3 tests/test_v396_static.py [repo-root]
import os
import re
import sys

root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..")
src = open(os.path.join(root, "index.html"), encoding="utf-8").read()
fails = []
total = [0]


def ok(msg, cond):
    total[0] += 1
    if cond:
        print("PASS " + msg)
    else:
        fails.append(msg)
        print("FAIL " + msg)


def seg(start, end):
    b = src.index(start)
    e = src.index(end, b)
    return src[b:e]


# 禮品店／買衫店區塊（gift185／reconfirm236 同款切法）
seg_gift = seg('function openGiftShop(shopId, L){', 'function openGiftPick(')
seg_ward = seg('function openClothingShop265(L){', 'function renderWardrobe265(){')


# ---- (1) 35c 頒獎結果卡：390px 下正文改單欄（只限結果卡，晨報唔郁） ----
ok("v396 35c 結果卡有 awd-result396 專屬 class",
   'paper-sheet awd-result396' in src)
ok("v396 35c 專屬 CSS：body2 單欄",
   ".paper-sheet.awd-result396 .np214-body2{ column-count:1; column-rule:none; }" in src)
ok("v396 35c 專屬 CSS：相片＋圖說成組、取消繞排",
   ".paper-sheet.awd-result396 .np214-photowrap{ float:none; width:min(240px,100%); margin:4px auto; }" in src)
ok("v396 35c 專屬 CSS：第二版掣改 static（隨正文捲動，唔再遮正文）",
   ".paper-sheet.awd-result396 .np214-switchrow{ position:static; background:transparent; }" in src)
ok("v396 35c 小檔案抽成共用 factboxHtml214",
   "factboxHtml214" in src)
ok("v396 35c 小檔案喺第二版用全闊格",
   "np214-factbox np214-factbox-wide" in src)
# 測試約束不變：報紙 214／頒獎 186／192 釘嘅標記全部保留
for mark in ["np214-body2", "np214-sidebar", "np214AwardPhoto214", "np214-photowrap",
             'data-np214-page="1"', 'data-np214-page="2"', "np214-factbox"]:
    ok("v396 35c 保留舊標記 " + mark, mark in src)

# ---- (2) 通告欄峰值：預期日薪透明化＋類別統一＋篩選計數 ----
ok("v396 board392ExpDaily 存在：預期日薪＝片酬×成功率÷日數",
   "function board392ExpDaily(g){" in src
   and "(Number(p)||0) * pay / Math.max(1, Number(d)||1)" in src)
ok("v396 折算計法保留（v524 D：移出板頭，排序選單＋詳情先出；v526 E6b：label 改寫加「，估算」，算式／board392ExpDaily 唔郁）",
   "折算日酬 ＝ 片酬 × 獲聘機率 ÷ 日數" in src and "按獲聘機率折算（每拍攝日，估算）" in src)
ok("v396 通告欄篩選總數行出「篩選後 X（全部 N）」（v524 D：板頭計數一行）",
   '篩選後 ${readyF392.length+lockedF392.length} 張（全部 ${shown.length} 張）' in src)
ok("v396 通告欄身份行先出媒介（coarse396）再出角色／劇種（v524 D）",
   "const coarse396 = gigTypeCoarse(g);" in src
   and "gt524-idtext" in src and "gigRoleLabelText(g)" in src)
ok("v396 通告欄可接卡主數字係預計片酬（v524 D：折算移出卡面）",
   "預計片酬 <b>" in src and "預期日薪 $" not in src)
ok("v396 詳情折算計算有 typeof 守門（v524 D：卡面唔再計折算）",
   'typeof board392ExpDaily!=="function"' in src)
ok("v396 通告欄 6 粒排序／篩選掣保留（唔減功能）",
   "board-sort392" in src and "board-filter392" in src)

# ---- (3) 40／27／86 家族：日結卡日期標示＋淺遮罩真生效 ----
ok("v396 日結日期 helper 存在：settledDateObj396／fmtShortDate396／dayResDateLine396",
   "function settledDateObj396(){" in src
   and "function fmtShortDate396(d){" in src
   and "function dayResDateLine396(firstLabel, doneFull, ceremonyTonight){" in src)  # v525 A3：加第 3 參數（典禮日例外）)
ok("v396 日結日期標示：結算日同下一日分開標",
   "結算：" in src and "今日：" in src)
ok("v396 日結日期標示：完成日標籤",
   "完成日" in src)
ok("v396 40 號確認卡用 day-res 底部＋淺遮罩",
   "day-res-open" in src and "day-res" in src)
ok("v396 日結漸變補返 !important（#mask.on 嘅 .72 !important 一直蓋住佢）",
   "linear-gradient(180deg, rgba(0,0,0,.10) 0, rgba(0,0,0,.10) 48px, rgba(0,0,0,.42) 48px) !important" in src)
ok("v396 40 號卡日期用 dayResDateLine396（結算）",
   'dayResDateLine396("結算", null' in src)  # v525 A3：休息卡傳典禮夜例外
ok("v396 afterDayModal／afterDayRes 日期用 dayResDateLine396（完成日）",
   'dayResDateLine396("完成日", opts.dayDone,' in src
   and 'dayResDateLine396("完成日", dayDone,' in src)  # v525 A3：傳典禮夜例外

# ---- (5) Modal 開住時卸載背景地圖互動層 ----
ok("v396 背景卸載用 display:none（visibility:hidden 唔減 COUNT_JS）",
   "#app.ui-hide-under396 #v-map," in src
   and "display: none !important;" in src)
ok("v396 背景卸載覆蓋 v-map／v-home／v-start／loc-sheet／menubar／.menu／btn-confirm-plan",
   "#app.ui-hide-under396 #v-home," in src
   and "#app.ui-hide-under396 #loc-sheet," in src
   and "#app.ui-hide-under396 #btn-confirm-plan{" in src)
ok("v396 setUnderlyingInert 同步開關 ui-hide-under396",
   'app.classList.toggle("ui-hide-under396", !!(on && !scene && !tutMap))' in src)
ok("v396 教學聚光燈（mask.tut-on）豁免卸載",
   'mask.classList.contains("tut-on")' in src)
ok("v396 禮品／買衫行改做 div（唔係掣，唔計入掣數）",
   '<div class="act' in seg_gift and '<button type="button" class="act' not in seg_gift
   and '<div class="act' in seg_ward and '<button type="button" class="act' not in seg_ward)
ok("v396 商店行唔再有 <button ... data-buy／data-buy265",
   '<button type="button" class="act' not in seg_gift
   and '<button type="button" class="act' not in seg_ward)
ok("v396 商店揀中行用 act-sel396 金框",
   "act-sel396" in src)
ok("v396 商店單一購買掣 shop-buy396＋stay:true（唔關窗）",
   'cls:"shop-buy396", stay:true' in src)
ok("v396 未揀就撳購買出 toast、唔關窗",
   'toast("請先選擇一件禮物")' in src and 'toast("請先選擇一件服裝")' in src)
ok("v396 買衫流程不變：confirmChoice236＋buyCostume265(id)",
   'confirmChoice236({' in seg_ward and 'buyCostume265(id)' in seg_ward)
ok("v396 禮品流程不變：confirmChoice236＋GiftShop.buyItem(shopId, id)",
   'confirmChoice236({' in seg_gift and 'GiftShop.buyItem(shopId, id)' in seg_gift)
ok("v396 禮品店唔用 gift-pick-name（gift185 禁區）",
   '<span class="gift-pick-name">' not in seg_gift
   and src.count('gift-pick-name') == 2)  # 只剩 CSS＋openGiftPick 各一處

# ---- 靜態 <button 總數：v392 係 112，v396 係 110（兩間商店嘅行模板由 button 轉 div；
# 每間得一個模板字串，所以靜態只減 2；實駕掣數禮品 37→2、買衫 33→2）。
# v397 係 112（＋2 板下拉掣＋1 工具掣＋1 約人 picker 模板－1 選單過一日－1 未開放掣；
# 可見掣數每屏都跌，見實駕 counts397.json） ----
ok("v398 靜態 <button 總數 118（v425 UI27：解除篩選掣 ×2 模板）（v407 刪切層掣 −1）（v406：選單刪「返回」列 −1）（v397：112）",
   src.count("<button") == 118)  # v524 D：解除篩選模板 ×2 合一（分層／細板共用 filterTag524）−1；v525 B4：無選項紙面 fallback <button> 刪 −1，總數 112→111；v526 E7：作品牆篩選／排序掣模板 ×2＋剪報年份掣模板 ×1，總數 111→115（v526 E6 +1：boardNextSteps526 trainBtn526「下一步」去訓練掣模板；v526 E7 +3：作品牆篩選 chip526／排序 sort526／剪報年份 nav526 模板；E7 分支 111＋3＝114 漏咗已合併嘅 E6 +1，合併後實數 115）；v528 J7：得獎掣模板 wonChip528＋跳格掣模板 skipmine528 各 +1，總數 115→117；v535 P1-1：paintBar 強制日 startToday 大掣模板 +1，總數 117→118

# ---- 唔郁嘅嘢：SAVE／softRev／?v= ----
ok("v396 SAVE key 不變 starVolunteer_map_v19w", "starVolunteer_map_v19w" in src)
ok("v396 softRev 不變 s107", 'SOFT_REV = "s107"' in src)
ok("v396 產品 ?v= 不變 20a10", '"20a10"' in src)

print()
if fails:
    print("FAILURES: %d" % len(fails))
    for f in fails:
        print(" - " + f)
    sys.exit(1)
print("ALL PASS (%d checks)" % total[0])
