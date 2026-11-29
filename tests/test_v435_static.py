# -*- coding: utf-8 -*-
"""v435 UI36 靜態釘：印章縮細、提示籤降字重、門檻欄名、刪印章級別字、鎖定詳情只可查閱、掣名唔拆行。"""
import sys
src = open('index.html', encoding='utf-8').read()
fails = []
def ok(name, cond):
    if not cond:
        fails.append(name)
    print(('PASS ' if cond else 'FAIL ') + name)

ok('印章縮細（19px／44px 高／2px double）',
   '#nb-actions #btn-confirm-plan.is-locked{ flex:1 1 auto; width:auto; height:44px;' in src
   and 'font-size:19px' in src and 'border:2px double #c0452c !important' in src)
ok('提示籤降字重去框（400／border:0）',
   '.plan-scroll-hint418{ width:max-content; max-width:88%; margin:0 auto; padding:0 6px; background:transparent; color:#8a7350; border:0;' in src
   and 'font-weight:400; line-height:1.25; pointer-events:none; }' in src)
ok('要求欄欄名改「門檻」', 'gt-lab424">門檻' in src and 'gt-lab424">要求' not in src)
ok('印章下級別字已刪', 'gt-seal-lab430' not in src and 'sealLab430' not in src)
ok('鎖定日詳情標題補「只可查閱」', '（只可查閱）`' in src)
ok('確定掣名唔拆行', 'letter-spacing:.14em; white-space:nowrap; }' in src)
ok('日格 padding 收窄（週日露出一角）', '#nb-days .day-row{ min-height:84px !important; padding:4px 8px !important; gap:2px !important;' in src)

print('FAILURES: ' + ' | '.join(fails) if fails else 'ALL PASS')
sys.exit(1 if fails else 0)
