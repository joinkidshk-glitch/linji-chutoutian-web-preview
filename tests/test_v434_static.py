# -*- coding: utf-8 -*-
"""v434 UI35 靜態釘：板頭瘦身、要求欄自然句、手帳捲動範圍＋鎖定訊息整合。"""
import io, sys
html = io.open("index.html", encoding="utf-8").read()
fails = []
def ok(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: fails.append(name)

ok('板頭無解說句（v524 D：計數＋排序入口）', '推介通告置頂' not in html and 'counts524' in html)
ok('篩選全可報名拆段', '均可報名' in html)  # v438 UI39：指涉講明係所顯示嗰批
ok('板卡門檻一行（v524 D：現值／要求，鎖定寫尚欠）', '尚欠 ${b.need-b.cur}（${b.cur}／${b.need}）' in html and '${b.label} ${b.cur}／${b.need}' in html and '你有${b.cur}' not in html)
ok('詳情要求自然句', '目前 ${cur}／要求 ${need}' in html and '還差 ${need-cur}' in html)
ok('通告捲動提示（v493：常駐提示退役，卡頭本身係線索）', 'board-scrollhint433' not in html and '向上滑動查看其餘通告' not in html)
ok('手帳捲動範圍點名週日（v476：入口可撳）', '查看週日與" + selDay468 + "詳情 ›' in html and '查看週日與活動選項 ›' in html and 'sunHidden434' in html)
ok('鎖定週訊息只講下一步（v440 去重，狀態由印章交代）', '結算後可再編排下週行程。' in html and '本週行程已定；' not in html)
ok('鎖定日點名', '檔期已定，只可查閱；其餘日子可編輯' in html)
ok('摘要唔重複檔期已定', '拍攝檔期已定｜目前安排' not in html)
ok('四欄活動名唔拆行', '.plan-main{ font-size:.8rem !important' in html)

print("TOTAL", "FAIL" if fails else "PASS", len(fails))
sys.exit(1 if fails else 0)
