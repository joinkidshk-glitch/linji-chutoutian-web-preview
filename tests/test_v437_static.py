# -*- coding: utf-8 -*-
"""v437 UI38 靜態釘：級別小字內縮、板底捲動線索、片酬焦點、媒介分組、金額主次、肖像身分、檔期層級、外出日定義、印章收佔位、提示具體化、鎖定去重。"""
import sys
src = open('index.html', encoding='utf-8').read()
fails = []
def ok(name, cond):
    if not cond:
        fails.append(name)
    print(('PASS ' if cond else 'FAIL ') + name)

ok('級別小字內縮（右距 12px）', '.gig-teaser .g-seal-cap436{ right:12px; }' in src)
ok('板底捲動線索（清單底距 96px）', '#mask.board-tall392 .gig-board-list{ padding-bottom:96px !important; }' in src)
ok('普通卡片酬焦點（預期日薪降級）', '.gig-teaser .gt-exp416{ font-size:.78rem; font-weight:500;' in src)
ok('媒介＋解除篩選同組', 'board-media-group437' in src and src.count('board-media-group437') >= 3)
ok('詳情金額主次（預計片酬加大）', 'cn-sum-row:first-child .cn-money-main425{ font-size:1.18rem' in src)
ok('詳情肖像身分（通告發出人標籤）', 'cn-issuer-lab437">通告發出人' in src)
ok('檔期層級視覺化（次要行虛線分隔）', 'cn-sched-sub426{ border-top:1px dashed' in src)
ok('外出日定義（自由行動日）', '本週已排自由行動日 " + n423 + " 日' in src and '本週未排自由行動日' in src)
ok('底部印章再收佔位（118×30）', '#nb-actions #btn-confirm-plan.is-locked{ width:118px; height:30px;' in src)
ok('手帳提示具體化（當日詳情；v471 文案）', '"向下捲動查看" + selDay468 + "詳情 ↓"' in src)
ok('鎖定狀態去重（標題唔重複只可查閱）', '（只可查閱）`' not in src and '檔期已定 · 不可改' in src)

print('FAILURES: ' + ' | '.join(fails) if fails else 'ALL PASS')
sys.exit(1 if fails else 0)
