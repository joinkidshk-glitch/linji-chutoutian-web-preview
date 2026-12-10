# v525 C3（P1-41）今日事實：todayFact525 單一來源＋病假掣＋快進說明＋週結尚餘日數。
#   用法：python3 tests/test_dayend525_c3_static.py [path-to-index.html]
import sys, os
html = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'index.html'), encoding='utf-8').read()
fails = []
def ok(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond: fails.append(name)
def seg(a, b):
    i = html.index(a)
    j = html.index(b, i) if b else len(html)
    return html[i:j] if i >= 0 else ''

fn_fact = seg('function todayFact525(){', 'function dayEndSickLabel525(){')
fn_dayend = seg('function dayEndContinueButtons(', 'function flushWeekAccelSummary(')
fn_settle = seg('function weekSettleHtml525(summary){', 'function weekSettleRescueBtns525(')

ok('todayFact525 exists and returns sick/shoot/job/rest/map/schedule kinds',
   'function todayFact525(){' in html
   and "kind:\"sick\"" in fn_fact and "kind:\"shoot\"" in fn_fact and "kind:\"job\"" in fn_fact
   and "kind:\"rest\"" in fn_fact and "kind:\"map\"" in fn_fact and "kind:\"schedule\"" in fn_fact)
ok('sick button labels by what will happen (處理病假安排／休養並過日)',
   '"處理病假安排"' in fn_fact and '"休養並過日"' in fn_fact
   and 'needsTreat ? "處理病假安排" : "休養並過日"' in fn_fact)
ok('sick fact reads hosp96Treated + last day + _weekAccel (same gates as hosp96TreatGate)',
   'hosp96Treated' in fn_fact and 'lastDay' in fn_fact and '_weekAccel' in fn_fact)
ok('nextDayLabel202 reads todayFact525 first (single source with the button)',
   'todayFact525()' in seg('function nextDayLabel202(){', 'function dayEndNextLine202('))
ok('dayEndContinueButtons sick branch runs before forced/map branches and keeps goRunSchedule',
   'const sick525' in fn_dayend and 'if(sick525){' in fn_dayend
   and 'btns.push({label:fact525.buttonLabel, role:"p", on:goRunSchedule});' in fn_dayend)
ok('job button renamed 開始工作 -> 前往試鏡 (no player-facing 開始工作 left)',
   '"前往試鏡"' in fn_dayend and '"開始工作"' not in html)
ok('sick accel note rewritten (no 已排定行程照常進行 for sick days)',
   '病假日照常休養，拍攝告假日會停下。' in fn_dayend)
ok('degraded catch branches share the sick label (3 call sites)',
   html.count('dayEndSickLabel525()') >= 4 and 'sickLbl525' in html)
ok('rest-sleep remap knows the new labels (前往試鏡＋病假兩掣 -> goSchedule)',
   'lab.indexOf("前往試鏡")>=0' in html and 'lab.indexOf("處理病假安排")>=0' in html
   and 'lab.indexOf("休養並過日")>=0' in html)
ok('story dest line sick does not say 繼續執行今日行程',
   '關閉之後：" + f525.buttonLabel' in html)
ok('week settle paper states remaining sick days on sick cross-week',
   '病假尚餘 ${f525.remaining} 日' in fn_settle)

if fails:
    print('FAILURES: ' + ' | '.join(fails))
    sys.exit(1)
print('ALL PASS')
