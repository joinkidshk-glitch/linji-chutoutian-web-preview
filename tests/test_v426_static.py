# v430 UI32 resync：index.html 淨 +12 行（53999→54011）；行號釘按 difflib 映射重寫，內容逐字核實純漂移；見 qa430/resync430.py。
# -*- coding: utf-8 -*-
# v426 UI28 static checks: board head priority, pay basis, schedule hierarchy,
# audition confirm receipt, notebook preselect/status wording.
import pathlib, sys
html = pathlib.Path('index.html').read_text(encoding='utf-8')
fails = []
def ok(name, cond):
    if not cond: fails.append(name)

# 1 board head: two-row grid, priority explicit, formula in menu, tighter bottom bar
ok('板頭兩行 grid', 'grid-template-areas:"sum ctl" "state state" !important' in html)
ok('推介優先次序明示（v472：推介通告置頂）', '推介通告置頂，其餘按' in html and '${sortLabel425}排序' in html)  # v434 UI35：板頭瘦身刪「可報名通告中，」前綴，優先次序照舊明示
ok('lead 唔再講推介置頂', '不耗日查看 · 推介置頂' not in html)
ok('公式入口入選單', 'board-menu-note426' in html and '未達標通告按條件差距總和由小至大排列' in html)
ok('板頭唔再掛公式 details', 'board-formula424"><summary>預期日薪如何計算</summary><span class="board-lead-formula415">預期日薪 ＝ 片酬 × 成功率 ÷ 日數</span></details>` : ""' not in html)
ok('底欄收緊', '#mask.board-tall392 #modal-btns{ margin-top:4px !important; padding-top:6px !important;' in html)

# 2 pay basis + sign fee
ok('片酬標籤預計片酬', '<span class="k">預計片酬</span>' in html)
ok('估算範圍', '估算範圍 $' in html)
ok('合約口徑腳註', '片酬按目前條件估算，獲聘後以合約為準' in html and '餘額殺青後收取' in html) # v427 UI29：簽約金附註移入全寬腳註
ok('簽約金計入總額', html.count('簽約金佔片酬三成，獲聘後即收') == 1 and 'cn-money-note425">佔' not in html) # v427 UI29：附註移腳註，三欄只留欄名與金額
ok('試鏡段唔重複簽約金句', '獲聘後才收取簽約金（片酬三成，計入片酬總額）' not in html)
ok('var-note 唔重複片酬口徑', '片酬為預計金額，實收按合約；餘額於殺青後收取' not in html)

# 3 schedule hierarchy + wording
ok('完成期限主行', 'cn-sched-main426' in html)
ok('上映次要行', 'cn-sched-sub426' in html)
ok('報名與試鏡', '報名與試鏡</div>' in html and '試鏡與接單' not in html)
ok('角色職位標籤刪', '<span class="k">角色職位</span>' not in html)
ok('每週唔重複日數', '不必每週做滿' in html and '實際只需通告' not in html)

# 4 confirm receipt
ok('確認等候結果（v472）', '請等候試鏡結果。</p><p>取消後日期不變，畫面會返回通告詳情' in html)
ok('確認唔再講進入試鏡', '並進入試鏡' not in html)
ok('主掣提交報名', 'confirmLabel:"確認報名"' in html)
ok('回條 class 掛鈎', 'audition-confirm426' in html and 'maskEl.classList.toggle("audition-confirm426"' in html)
ok('1 日不可拆行', 'nowrap426' in html)

# 5 schedule screen
ok('手帳唔再漸隱', '#notebook{ -webkit-mask-image:none !important; mask-image:none !important; }' in html)
ok('預選首個可編輯日', 'firstEditable426' in html)
ok('鎖定日查閱指示', '檔期已定，只可查閱；其餘日子可編輯' in html and 'weekdayName(planSelDay)' in html)  # v434 UI35：點名鎖定日＋其餘日子可編輯
ok('全週鎖定指示', '本週日期均已定，只可查閱行程' in html)
ok('查閱收起分類掣', '(editable && !selLocked && !(nbMon105 + planSelDay < S.dayIndex))' in html)
ok('未開拍狀態', '已排期，尚未開拍' in html)
ok('進行中狀態', '拍攝進行中' in html)
ok('已完成日數寫法', '已完成 ${sh.doneDays||0} 日／共 ${sh.totalDays} 日' in html)
ok('拍攝卡唔疊已安排', '!String(it.id).startsWith("shoot:")' in html)

# red lines
ok('SAVE key 不變', 'starVolunteer_map_v19w' in html)
ok('softRev s107 不變', 's107' in html)
ok('產品 ?v= v20a10 不變', 'v=20a10' in html)

print('---')
print('PASS' if not fails else 'FAIL: ' + '; '.join(fails))
sys.exit(1 if fails else 0)
