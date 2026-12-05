# v430 UI32 resync：index.html 淨 +12 行（53997→54009）；行號釘按 difflib 映射重寫，內容逐字核實純漂移；見 qa430/resync430.py。
# -*- coding: utf-8 -*-
# v427 UI29 static checks: board density, detail section grouping, confirm
# whitespace/hierarchy, common B-screen fixes.
import pathlib, sys
html = pathlib.Path('index.html').read_text(encoding='utf-8')
fails = []
def ok(name, cond):
    if not cond: fails.append(name)

# 1 board density: zero locked count hidden, priority wording unambiguous
ok('零值未達標唔列', '${locked108.length?`<span class="bc-seg417">未達標 ${locked108.length} 張</span>`:""}' in html)
ok('篩選零值未達標唔列', '${lockedF392.length?`<span class="bc-seg417">未達標 ${lockedF392.length}</span>`:""}' in html)
ok('推介措辭講明置頂例外（v472）', '推介通告置頂，其餘按' in html)  # v434 UI35：板頭瘦身，前綴刪走，「總」字保留
ok('卡尾指示留邊', '.gig-teaser .gt-more416{ margin-left:auto; margin-right:10px;' in html)

# 2 detail: sign-fee note in full-width basis, period label disambiguated
ok('簽約金附註入腳註', html.count('簽約金佔片酬三成，獲聘後即收') == 1)
ok('三欄唔再掛附註', 'cn-money-note425">佔' not in html)
ok('餘額不可拆行', '<span class="nowrap426">餘額殺青後收取</span>' in html)
ok('製作檔期標籤', '<span class="k">製作檔期</span>' in html and '<span class="k">通告期間</span>' not in html)
ok('段間距收緊', '.cn-summary .cn-sec424{ margin:3px 0 1px; padding-top:3px; }' in html)

# 3 confirm whitespace + hierarchy
ok('確認框留白', '#app #mask.audition-confirm426 .modal{ padding:22px 20px 18px !important; }' in html)
ok('確認掣間距', '#app #mask.audition-confirm426 #modal-btns{ gap:12px !important; margin-top:18px !important; }' in html)
ok('確認掣高48', '#app #mask.audition-confirm426 #modal-btns button{ min-height:48px !important; }' in html)
ok('取消退次掣', '#app #mask.audition-confirm426 #modal-btns button.g{ border:1px solid rgba(60,40,20,.28) !important; box-shadow:none !important; }' in html)

# 4 common B-screen fixes
ok('印章下緣留白', '#nb-actions:has(#btn-confirm-plan.is-locked){ padding-top:10px;' in html)
ok('作品牆刪綠剔', '${iconHtml112("✅")} ${h.title' not in html and 'clip-stamp375' in html)
ok('地點面板底部留白', '#loc-sheet.sheet .acts, #app #loc-sheet.sheet .acts{ padding-bottom:20px !important; }' in html)
ok('成衣店捲動提示', '向上滑動查看其餘內容' in html and '#clothing-shop265-list{ padding-bottom:16px; }' in html)
ok('標題姓名不拆行', '#app #v-start .start52 .start-intro strong{ white-space:nowrap;' in html)
ok('頒獎空態下移', '#awards-list .awd62-empty{ margin-top:5dvh; }' in html)

print('---')
print('PASS' if not fails else 'FAIL: ' + '; '.join(fails))
sys.exit(1 if fails else 0)
