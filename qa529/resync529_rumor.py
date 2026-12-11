#!/usr/bin/env python3
# v529 RUMOR resync：index.html 淨 +5 行（.paper-rumor CSS ＋1＠舊 L4421／
# rumorHtml529 定義 ＋3＠舊 L45230 附近／maincol 插入 ＋1；尾句 hash 定版＋剪報卡同行改，淨 0 行）。
# 做法（單次掃描 dict 查表，唔逐對 re.sub）：difflib 一次過掃 HEAD:index.html → 現 index.html，
# 起 old→new 行號 dict；全部受影響測試嘅釘行經 dict 查表重寫，逐行核實新舊行內容逐字相同
# （純漂移）；ok() 名入面嘅歷史行號標籤唔郁（總行數鏈同 openLoc DEF 行號除外——嗰啲係期望值，
# 按歷次 resync 慣例跟住郁）。
# 用法：python3 qa529/resync529_rumor.py（喺 repo root 執行；先核實，全部 PASS 先寫檔）
import difflib
import re
import subprocess
import sys

ROOT = '.'
OLD = subprocess.check_output(['git', 'show', 'HEAD:index.html'], text=True).split('\n')
NEW = open('index.html', encoding='utf-8').read().split('\n')

# ---- 單次掃描：old 1-indexed 行號 → new 1-indexed 行號（只限 equal 區）----
sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
LINE_MAP = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        for k in range(i2 - i1):
            LINE_MAP[i1 + 1 + k] = j1 + 1 + k
print(f'old {len(OLD)} lines, new {len(NEW)} lines, mapped equal lines: {len(LINE_MAP)}')

fails = []


def check_pin(old1, frag, label):
    """核實：old 行喺 dict 入面；新舊行內容逐字相同；新行含指定片段。"""
    if old1 not in LINE_MAP:
        fails.append(f'{label}: old L{old1} 唔喺 equal 區（唔係純漂移）')
        return None
    new1 = LINE_MAP[old1]
    if OLD[old1 - 1] != NEW[new1 - 1]:
        fails.append(f'{label}: old L{old1} vs new L{new1} 內容唔同：{OLD[old1 - 1][:80]!r} vs {NEW[new1 - 1][:80]!r}')
        return None
    if frag and frag not in NEW[new1 - 1]:
        fails.append(f'{label}: new L{new1} 冇片段 {frag!r}：{NEW[new1 - 1][:120]!r}')
        return None
    print(f'  PIN {label}: old L{old1} -> new L{new1} 內容逐字相同')
    return new1


# ---- 全部釘行先核實（舊 1-indexed 行號；0-indexed 嘅測試索引要 +1）----
print('== 核實釘行（difflib 映射＋內容逐字） ==')
pins = {}
pins['rom159_34818'] = check_pin(34818, 'v20a159 ROM159 Phase 1', 'rom159 block 頭')
pins['rom159_35829'] = check_pin(35829, 'COMMIT48_NODES.CMT_lan_commit', 'rom159 CMT_lan_commit')
pins['rom159_20492'] = check_pin(20492, 'rom159ApplyGiftOverrides()', 'rom159 載入覆寫呼叫')
pins['rom159_35684'] = check_pin(35684, 'function rom159SoMeetGate', 'rom159 rom159SoMeetGate')
pins['rom159_34846'] = check_pin(34846, '查實', 'rom159 全佳查實行')
pins['rom159_12467'] = check_pin(12467, 'rom159GainAllowed(k)', 'rom159 bumpRel 凍結鉤')
pins['rom159_14924'] = check_pin(14924, 'rom159PrepareNode(node)', 'rom159 StoryPlay 預備鉤')
pins['rom176_10552'] = check_pin(10552, 'lan:{ id:"lan"', 'rom176 NPCS lan 條目')
pins['rom176_20490'] = check_pin(20490, 'GIFT_REACT = giftReact', 'rom176 載入點')
pins['rom176_51622'] = check_pin(51622, '/* ===== v20a176 ROM176', 'rom176 block 起點')
pins['rom176_51976'] = check_pin(51976, 'function rom176ApplyGiftOverrides()', 'rom176 ApplyGiftOverrides 定義')
pins['rom176_53700'] = check_pin(53700, 'function addLocTalkGiftActs(add, L, npcId)', 'rom176 addLocTalkGiftActs')
pins['rom176_53915'] = check_pin(53915, 'rom176TryIntercept(id)', 'rom176 openLoc 攔截')
pins['tang152_20356'] = check_pin(20356, 'function normaliseTangStub152(pack){', 'tang152 normaliseTangStub152 定義')
pins['tang152_20545'] = check_pin(20545, 'try{ normaliseTangStub152(rom2);', 'tang152 stub 呼叫')
pins['tang171_53865'] = check_pin(53865, 'function openLoc(id, opts){', 'tang171/173/travel114 openLoc DEF')
pins['text125_22442'] = check_pin(22442, 'if(typeof b.text === "string" && b.text){', 'text125 b.text 分支')
pins['travel114_38979'] = check_pin(38979, 'openLoc: function(id, opts){ openLoc(id, opts); }', 'travel114 wrapper')
# travel114 COUNT／FREE 全數逐行核實（舊行含 openLoc(；FREE 帶旗、COUNT 唔帶旗）
FREE_FLAGS = ('travelFree:true', 'encDone:true', 'forceRestore:true', 'wf4Done:true')
travel_free_old = [10813, 10814, 12443, 19876, 19877, 19889, 19890, 19901, 19902, 19997, 33966,
                   35271, 35474, 35475, 35584, 37989, 38022, 51377, 51514, 51613, 51818, 51858,
                   51933, 51935, 51938, 51965, 52774, 52795, 53663, 53745, 53809, 53810, 54177,
                   54207, 54244, 54408, 54413, 55621, 57485, 57626, 57627, 57664, 57665, 57717, 58760]
travel_count_old = [21079, 25428, 25546, 28637, 30146, 31270, 31273, 31304, 38229, 57774, 58012, 58180, 58201]
for ln in travel_free_old:
    check_pin(ln, 'openLoc(', f'travel114 FREE L{ln}')
    if ln in LINE_MAP and not any(f in NEW[LINE_MAP[ln] - 1] for f in FREE_FLAGS):
        fails.append(f'travel114 FREE L{ln} -> L{LINE_MAP[ln]} 冇免費旗')
for ln in travel_count_old:
    check_pin(ln, 'openLoc(', f'travel114 COUNT L{ln}')
    if ln in LINE_MAP and any(f in NEW[LINE_MAP[ln] - 1] for f in FREE_FLAGS):
        fails.append(f'travel114 COUNT L{ln} -> L{LINE_MAP[ln]} 唔應帶旗')
# 總行數
if len(OLD) - 1 != 59508 or len(NEW) - 1 != 59513:
    fails.append(f'總行數唔係 59508 -> 59513（old {len(OLD) - 1} / new {len(NEW) - 1}）')
else:
    print('  PIN 總行數：59508 -> 59513（淨 +5）')

if fails:
    print('RESYNC ABORT：以下核實失敗，唔寫檔')
    for f in fails:
        print('  FAIL', f)
    sys.exit(1)
print('== 全部釘行核實 PASS，開始寫檔 ==')


def replace_once(path, old, new, label):
    src = open(path, encoding='utf-8').read()
    n = src.count(old)
    if n != 1:
        print(f'  FAIL {label}: 片段出現 {n} 次（預期 1）：{old[:80]!r}')
        return False
    open(path, 'w', encoding='utf-8').write(src.replace(old, new))
    print(f'  OK {label}')
    return True


ok = True

# ---- gift185：總行數 ----
p = 'tests/test_gift185_static.py'
ok &= replace_once(p, '總行數 59508（', '總行數 59513（', 'gift185 總行數名')
ok &= replace_once(p, '＋v529 F1 +51）\', html.count', '＋v529 F1 +51＋v529 RUMOR +5）\', html.count', 'gift185 總行數鏈')
ok &= replace_once(p, '== 59508)', '== 59513)', 'gift185 總行數比較')

# ---- tang171 / tang173：總行數＋openLoc DEF ----
for p in ['tests/test_tang171_static.py', 'tests/test_tang173_static.py']:
    tag = p.split('_')[1]
    ok &= replace_once(p, '總行數 59508（', '總行數 59513（', f'{tag} 總行數名')
    ok &= replace_once(p, '＋v529 F1 +51）\', src.count', '＋v529 F1 +51＋v529 RUMOR +5）\', src.count', f'{tag} 總行數鏈')
    ok &= replace_once(p, '== 59508)', '== 59513)', f'{tag} 總行數比較')
    ok &= replace_once(p, 'openLoc DEF 行 53865（', 'openLoc DEF 行 53870（', f'{tag} DEF 行名')
    ok &= replace_once(p, '＋v529 F1 +51，travel114 釘行）', '＋v529 F1 +51＋v529 RUMOR +5，travel114 釘行）', f'{tag} DEF 行鏈')
    ok &= replace_once(p, 'lines[53864]', 'lines[53869]', f'{tag} DEF 行碼')

# ---- tang152：0-indexed 20355→新值、20544→新值（經 LINE_MAP，1-indexed 減 1）----
p = 'tests/test_tang152_static.py'
ok &= replace_once(p, 'lines()[20355]', f'lines()[{LINE_MAP[20356] - 1}]', 'tang152 定義釘')
ok &= replace_once(p, 'lines()[20544]', f'lines()[{LINE_MAP[20545] - 1}]', 'tang152 呼叫釘')

# ---- rom159：1-indexed line_has＋全佳索引 ----
p = 'tests/test_rom159_static.py'
for a, label in [(34818, 'rom159 block 頭'), (35829, 'rom159 CMT'),
                 (12467, 'rom159 bumpRel'), (14924, 'rom159 StoryPlay'),
                 (20492, 'rom159 載入呼叫'), (35684, 'rom159 SoMeetGate')]:
    ok &= replace_once(p, f'line_has({a},', f'line_has({LINE_MAP[a]},', label)
ok &= replace_once(p, 'idx_lines[34845]', f'idx_lines[{LINE_MAP[34846] - 1}]', 'rom159 全佳行')

# ---- rom176：1-indexed line() ----
p = 'tests/test_rom176_static.py'
# 載入點：line(20490) 同一 ok() 入面出現 2 次（GIFT_REACT＋呼叫注入兩個條件），兩處一齊郁
s176 = open(p, encoding='utf-8').read()
if s176.count('line(20490)') != 2:
    print(f"  FAIL rom176 載入點: 片段出現 {s176.count('line(20490)')} 次（預期 2）")
    ok = False
else:
    open(p, 'w', encoding='utf-8').write(s176.replace('line(20490)', f'line({LINE_MAP[20490]})'))
    print('  OK rom176 載入點（2 處一齊 20490→%d）' % LINE_MAP[20490])
for a, label in [(10552, 'rom176 NPCS lan'), (51622, 'rom176 block 起點'),
                 (51976, 'rom176 定義'), (53700, 'rom176 addLocTalkGiftActs'),
                 (53915, 'rom176 openLoc 攔截')]:
    ok &= replace_once(p, f'line({a})', f'line({LINE_MAP[a]})', label)

# ---- text125：0-indexed ls[22441]→新值＋訊息行號 ----
p = 'tests/test_text125_static.py'
ok &= replace_once(p, 'ls[22441]', f'ls[{LINE_MAP[22442] - 1}]', 'text125 b.text 釘')
ok &= replace_once(p, '第 22442 行冇 b.text 分支', f'第 {LINE_MAP[22442]} 行冇 b.text 分支', 'text125 訊息行號')

# ---- travel114：COUNT／FREE／DEF／WRAPPER 結構重寫 ----
p = 'tests/test_travel114_static.py'
src = open(p, encoding='utf-8').read()


def remap_set(m, name):
    global ok
    old = sorted(int(x) for x in m.group(1).split(','))
    new = sorted(LINE_MAP[x] for x in old)
    if len(set(new)) != len(new):
        print(f'  FAIL travel114 {name}：映射後重複')
        ok = False
        return m.group(0)
    return m.group(0).replace(m.group(1), ', '.join(str(x) for x in new))


src2, n1 = re.subn(r'COUNT_LINES = \{([0-9, ]+)\}',
                   lambda m: remap_set(m, 'COUNT'), src, count=1)
src2, n2 = re.subn(r'FREE_LINES = \{([0-9, ]+)\}',
                   lambda m: remap_set(m, 'FREE'), src2, count=1)
if n1 != 1 or n2 != 1:
    print(f'  FAIL travel114 集合行唔係各 1 處（COUNT {n1}／FREE {n2}）')
    ok = False
else:
    print('  OK travel114 COUNT／FREE 集合重寫（內容逐字核實在上）')
src2 = src2.replace('DEF_LINE = 53865', f'DEF_LINE = {LINE_MAP[53865]}', 1)
src2 = src2.replace('WRAPPER_LINE = 38979', f'WRAPPER_LINE = {LINE_MAP[38979]}', 1)
if f'DEF_LINE = {LINE_MAP[53865]}' not in src2 or f'WRAPPER_LINE = {LINE_MAP[38979]}' not in src2:
    print('  FAIL travel114 DEF／WRAPPER 行號')
    ok = False
else:
    print(f'  OK travel114 DEF 53865→{LINE_MAP[53865]}、WRAPPER 38979→{LINE_MAP[38979]}')
open(p, 'w', encoding='utf-8').write(src2)

# ---- 追加 resync 註解（每檔釘行尾）----
for p, anchor in [
        ('tests/test_gift185_static.py', '＋v527 H1 +19：index.html 淨 +19 行（58738→58757）'),
        ('tests/test_tang171_static.py', '＋v527 H1 +19：index.html 淨 +19 行（58738→58757）'),
        ('tests/test_tang173_static.py', '＋v527 H1 +19：index.html 淨 +19 行（58738→58757）')]:
    s = open(p, encoding='utf-8').read()
    if anchor in s and 'v529 RUMOR resync' not in s:
        open(p, 'w', encoding='utf-8').write(
            s.replace(anchor, anchor + '  # v529 RUMOR resync：淨 +5 行，總行數 59508→59513', 1))
        print(f'  OK {p} 註解')

print('RESYNC ' + ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)

# ---- round 2（resync 後 suite 捉到兩處漏網，difflib 再核實，內容逐字相同純漂移）----
# tang173 L5356 釘（CSS 長行，舊 1-indexed L5541 → 新 L5542；0-indexed lines[5540]→[5541]，
# 同一 ok() 組 8 處一齊郁）；text125 currentLine／advance fallback 錨點（舊 L15419→15420、
# 舊 L15736→15737；0-indexed ls[15418]→[15419]、ls[15735]→[15736]，報錯字串行號一併更新）。
# b.text 錨點（舊 L22442→22443）round 1 已郁。兩檔重跑皆 PASS。
