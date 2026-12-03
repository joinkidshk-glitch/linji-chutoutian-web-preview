# -*- coding: utf-8 -*-
"""v436 UI37 靜態釘：印章級別說明、底部印章降重、捲動提示校準、片酬重量、板頭瘦身、鎖定文案、紅印純狀態、日格線描圖示、導覽主次、檔期層級。"""
import sys
src = open('index.html', encoding='utf-8').read()
fails = []
def ok(name, cond):
    if not cond:
        fails.append(name)
    print(('PASS ' if cond else 'FAIL ') + name)

ok('印章級別就地說明（完整級別名）',
   'g-seal-cap436' in src and '級別：' in src and '臨記級' in src and '初級' in src)
ok('底部印章右下小印（148px）',
   '#nb-actions #btn-confirm-plan.is-locked{ flex:0 0 auto; width:148px;' in src
   and 'justify-content:flex-end; } /* v436 UI37' in src)
ok('手帳捲動提示加強（800／#7a3b12）',
   'color:#7a3b12; border:0; border-radius:0; font-size:13px; font-weight:800;' in src)
ok('通告續讀提示（v472：新提示 board-scroll-hint472，舊 433 仍刪）', 'board-scroll-hint472' in src and '向下捲動查看更多通告 ↓' in src and 'board-scrollhint433' not in src)
ok('片酬重量對齊（推介總片酬900、預期日薪600）',
   '.gt-pay404{ font-size:1.05rem !important; font-weight:900 !important; color:#7c1d12 !important; }' in src
   and '.gig-teaser .gt-exp416{ font-weight:600; color:#6b5a44; }' in src)
ok('篩選板頭瘦身（解除篩選入狀態行、媒介純文字）',
   'background:transparent; border:0; box-shadow:none; white-space:nowrap; } /* v436 UI37' in src
   and '均可報名' in src)
ok('外出日文案（已排／未排）',
   '本週未排自由行動日' in src and '本週已排自由行動日' in src and '本週外出機會剩' not in src)
ok('詳情紅印純狀態（符合試鏡資格）',
   '符合試鏡資格' in src and '✓ 條件已達標' in src and '✓ 條件已達標，可報名試鏡' not in src)
ok('日格統一線描圖示（唔再用影片貼紙）',
   'nbStickerHtml362(nbStickerKind362(planDraft[i]))' not in src)
ok('導覽主次（子分頁去底線、進度去框）',
   '#v-home .home-subtabs .home-tab.on{ box-shadow:none !important; }' in src
   and '#home-subtabs .hsub-group[data-hsubgroup="plan"] .prog389-badge{ background:transparent !important; border:0 !important;' in src)
ok('檔期層級（主行900、次要600）',
   '.cn-summary .cn-sched425 .cn-sched-main426 .v{ font-weight:900; color:#241a10; }' in src
   and '.cn-summary .cn-sched425 .cn-sched-sub426 .v{ font-weight:600;' in src)

print('FAILURES: ' + ' | '.join(fails) if fails else 'ALL PASS')
sys.exit(1 if fails else 0)
