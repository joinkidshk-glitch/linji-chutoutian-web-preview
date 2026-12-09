# -*- coding: utf-8 -*-
"""v435 UI36 靜態釘：印章縮細、提示籤降字重、門檻欄名、刪印章級別字、鎖定詳情只可查閱、掣名唔拆行。"""
import sys
src = open('index.html', encoding='utf-8').read()
fails = []
def ok(name, cond):
    if not cond:
        fails.append(name)
    print(('PASS ' if cond else 'FAIL ') + name)

ok('印章右下小印（v437 UI38：118px／30px 高／單框）',
   '#nb-actions #btn-confirm-plan.is-locked{ width:118px; height:30px;' in src
   and 'border:1.5px solid #c0452c !important' in src)
ok('提示籤加強（v436 UI37：800／#7a3b12）',
   '.plan-scroll-hint418{ width:max-content; max-width:88%; margin:0 auto; padding:0 6px; background:transparent; color:#7a3b12; border:0;' in src
   and 'font-weight:800; letter-spacing:.06em; line-height:1.25; pointer-events:none; }' in src)
ok('卡面無欄名（v524 D：直排通告紙，門檻一行自明）', 'gt-lab424' not in src and 'gt524-req' in src)
ok('印章下級別字已刪', 'gt-seal-lab430' not in src and 'sealLab430' not in src)
ok('鎖定狀態去重（v437 UI38：標題唔再重複只可查閱）', '（只可查閱）`' not in src and '檔期已定 · 不可改' in src)
ok('確定掣名唔拆行', 'letter-spacing:.14em; white-space:nowrap; }' in src)
ok('日格 padding 收窄（週日露出一角）', '#nb-days .day-row{ min-height:84px !important; padding:4px 8px !important; gap:2px !important;' in src)

print('FAILURES: ' + ' | '.join(fails) if fails else 'ALL PASS')
sys.exit(1 if fails else 0)
