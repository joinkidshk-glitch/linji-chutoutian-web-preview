# -*- coding: utf-8 -*-
"""v438 UI39 靜態釘：日薪對比、級別去重、第四卡露出、詳情尾行、資格色彩、片酬密度、媒介分組、指涉、提示、自由日分別、活動截斷、級別留白。"""
import sys
src = open('index.html', encoding='utf-8').read()
fails = []
def ok(name, cond):
    if not cond:
        fails.append(name)
    print(('PASS ' if cond else 'FAIL ') + name)

ok('預期日薪對比回升', '.gig-teaser .gt-exp416{ font-size:.84rem; font-weight:750; color:#4f3b24;' in src)
ok('級別印章降裝飾', '.gig-teaser .g-seal{ height:22px; right:14px; opacity:.68;' in src)
ok('級別小字再內縮', '.gig-teaser .g-seal-cap436{ top:32px; right:16px;' in src)
ok('第四卡露出收緊', '#mask.board-tall392 .gig-teaser{ margin-bottom:4px; padding-top:6px; padding-bottom:6px; }' in src)
ok('資格正面色', 'data-board-state="ready"]{ color:#1e6b3a; border-color:#2e5d3a;' in src)
ok('片酬條款收短', '簽約金佔片酬三成，獲聘後即收' in src and '獲聘後以合約為準' in src)
ok('媒介分組拉開', '.board-media-group437{ gap:8px;' in src)
ok('均可報名指涉', '這 ${readyF392.length} 張均可報名' in src)
ok('提示降重', '.plan-scroll-hint418{ color:#6b4e2e; font-size:12px; font-weight:650;' in src)
ok('提示入鏡收起', 'targetVisible438' in src and 'hint.hidden = !more420 || targetVisible438' in src)
ok('自由行動日分別', '本週未排自由行動日（可外出）' in src and '日（可外出）' in src)
ok('活動卡收緊', '#home-pane-plan .act-item{ padding:7px 10px; }' in src)

print('FAILURES: ' + ' | '.join(fails) if fails else 'ALL PASS')
sys.exit(1 if fails else 0)
