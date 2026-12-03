# -*- coding: utf-8 -*-
"""v434 UI35 靜態釘：板頭瘦身、要求欄自然句、手帳捲動範圍＋鎖定訊息整合。"""
import io, sys
html = io.open("index.html", encoding="utf-8").read()
fails = []
def ok(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: fails.append(name)

ok('板頭優先次序短句（v472：推介通告置頂）', '推介通告置頂，其餘按${sortLabel425}排序' in html)
ok('篩選全可報名拆段', '均可報名' in html)  # v438 UI39：指涉講明係所顯示嗰批
ok('板卡要求自然句', '要求 ${b.need}' in html and '目前 ${b.cur}' in html and '還差 ${b.need-b.cur}' in html and '你有${b.cur}' not in html)
ok('詳情要求自然句', '目前 ${cur}／要求 ${need}' in html and '還差 ${need-cur}' in html)
ok('通告捲動提示（v472：續讀提示加返，舊 board-scrollhint433 仍刪）', 'board-scrollhint433' not in html and 'board-scroll-hint472' in html and '向下捲動查看更多通告 ↓' in html)
ok('手帳捲動範圍點名週日（v471：目標在下方才提示）', '向下捲動查看週日與" + selDay468 + "詳情 ↓' in html and '向下捲動查看週日與活動選項 ↓' in html and 'sunHidden434' in html)
ok('鎖定週訊息只講下一步（v440 去重，狀態由印章交代）', '結算後可再編排下週行程。' in html and '本週行程已定；' not in html)
ok('鎖定日點名', '檔期已定，只可查閱；其餘日子可編輯' in html)
ok('摘要唔重複檔期已定', '拍攝檔期已定｜目前安排' not in html)
ok('四欄活動名唔拆行', '.plan-main{ font-size:.8rem !important' in html)

print("TOTAL", "FAIL" if fails else "PASS", len(fails))
sys.exit(1 if fails else 0)
