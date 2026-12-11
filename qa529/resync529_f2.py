#!/usr/bin/env python3
# v529 F2 resync：index.html 淨 +30 行（擔正計數統一：end95ClassifyWrap 改讀 SPEC 2.9 窄定義
# ＋兩處 derive 兜底＋careerStats95Of 讀取覆寫＋v20a229 註解更新；插入點舊 L17373／17415／
# 17432／17467–17468／17759，全部喺 L17370–L17790 之間）。
# 做法（單次掃描 dict 查表，唔逐對 re.sub）：difflib 一次過掃 HEAD:index.html → 現 index.html，
# 起 old→new 行號 dict；8 個受影響測試嘅釘行全部經 dict 查表重寫，逐行核實新舊行內容逐字相同
# （純漂移）；ok() 名入面嘅歷史行號標籤唔郁（總行數鏈同 openLoc DEF 行號除外——嗰啲係期望值，
# 按歷次 resync 慣例跟住郁）。
# 用法：python3 qa529/resync529_f2.py（喺 repo root 執行；先核實，全部 PASS 先寫檔）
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
pins['rom159_34788'] = check_pin(34788, 'v20a159 ROM159 Phase 1', 'rom159 block 頭')
pins['rom159_35799'] = check_pin(35799, 'COMMIT48_NODES.CMT_lan_commit', 'rom159 CMT_lan_commit')
pins['rom159_20462'] = check_pin(20462, 'rom159ApplyGiftOverrides()', 'rom159 載入覆寫呼叫')
pins['rom159_35654'] = check_pin(35654, 'function rom159SoMeetGate', 'rom159 rom159SoMeetGate')
pins['rom159_34816'] = check_pin(34816, '查實', 'rom159 全佳查實行')
pins['rom176_20460'] = check_pin(20460, 'GIFT_REACT = giftReact', 'rom176 載入點')
pins['rom176_51541'] = check_pin(51541, '/* ===== v20a176 ROM176', 'rom176 block 起點')
pins['rom176_51895'] = check_pin(51895, 'function rom176ApplyGiftOverrides()', 'rom176 ApplyGiftOverrides 定義')
pins['rom176_53619'] = check_pin(53619, 'function addLocTalkGiftActs(add, L, npcId)', 'rom176 addLocTalkGiftActs')
pins['rom176_53834'] = check_pin(53834, 'rom176TryIntercept(id)', 'rom176 openLoc 攔截')
pins['tang152_20326'] = check_pin(20326, 'function normaliseTangStub152(pack){', 'tang152 normaliseTangStub152 定義')
pins['tang152_20515'] = check_pin(20515, 'try{ normaliseTangStub152(rom2);', 'tang152 stub 呼叫')
pins['tang171_53784'] = check_pin(53784, 'function openLoc(id, opts){', 'tang171/173/travel114 openLoc DEF')
pins['text125_22412'] = check_pin(22412, 'if(typeof b.text === "string" && b.text){', 'text125 b.text 分支')
pins['travel114_38949'] = check_pin(38949, 'openLoc: function(id, opts){ openLoc(id, opts); }', 'travel114 wrapper')
# travel114 COUNT／FREE 全數逐行核實（舊行含 openLoc(；FREE 帶旗、COUNT 唔帶旗）
FREE_FLAGS = ('travelFree:true', 'encDone:true', 'forceRestore:true', 'wf4Done:true')
travel_free_old = [10813, 10814, 12443, 19846, 19847, 19859, 19860, 19871, 19872, 19967, 33936,
                   35241, 35444, 35445, 35554, 37959, 37992, 51296, 51433, 51532, 51737, 51777,
                   51852, 51854, 51857, 51884, 52693, 52714, 53582, 53664, 53728, 53729, 54096,
                   54126, 54163, 54327, 54332, 55540, 57404, 57545, 57546, 57583, 57584, 57636, 58679]
travel_count_old = [21049, 25398, 25516, 28607, 30116, 31240, 31243, 31274, 38199, 57693, 57931, 58099, 58120]
for ln in travel_free_old:
    check_pin(ln, 'openLoc(', f'travel114 FREE L{ln}')
    if ln in LINE_MAP and not any(f in NEW[LINE_MAP[ln] - 1] for f in FREE_FLAGS):
        fails.append(f'travel114 FREE L{ln} -> L{LINE_MAP[ln]} 冇免費旗')
for ln in travel_count_old:
    check_pin(ln, 'openLoc(', f'travel114 COUNT L{ln}')
    if ln in LINE_MAP and any(f in NEW[LINE_MAP[ln] - 1] for f in FREE_FLAGS):
        fails.append(f'travel114 COUNT L{ln} -> L{LINE_MAP[ln]} 唔應帶旗')
# 總行數
if len(OLD) - 1 != 59427 or len(NEW) - 1 != 59457:
    fails.append(f'總行數唔係 59427 -> 59457（old {len(OLD) - 1} / new {len(NEW) - 1}）')
else:
    print('  PIN 總行數：59427 -> 59457（淨 +30）')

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
ok &= replace_once(p, '總行數 59427（', '總行數 59457（', 'gift185 總行數名')
ok &= replace_once(p, '＋v528 J11 +0）\', html.count', '＋v528 J11 +0＋v529 F2 +30）\', html.count', 'gift185 總行數鏈')
ok &= replace_once(p, '== 59427)', '== 59457)', 'gift185 總行數比較')

# ---- tang171 / tang173：總行數＋openLoc DEF ----
for p in ['tests/test_tang171_static.py', 'tests/test_tang173_static.py']:
    tag = p.split('_')[1]
    ok &= replace_once(p, '總行數 59427（', '總行數 59457（', f'{tag} 總行數名')
    ok &= replace_once(p, '＋v528 J11 +0）\', src.count', '＋v528 J11 +0＋v529 F2 +30）\', src.count', f'{tag} 總行數鏈')
    ok &= replace_once(p, '== 59427)', '== 59457)', f'{tag} 總行數比較')
    ok &= replace_once(p, 'openLoc DEF 行 53784（', 'openLoc DEF 行 53814（', f'{tag} DEF 行名')
    ok &= replace_once(p, '＋v528 J11 +0，travel114 釘行）', '＋v528 J11 +0＋v529 F2 +30，travel114 釘行）', f'{tag} DEF 行鏈')
    ok &= replace_once(p, 'lines[53783]', 'lines[53813]', f'{tag} DEF 行碼')

# ---- tang152：0-indexed 20325→20355、20514→20544 ----
p = 'tests/test_tang152_static.py'
ok &= replace_once(p, 'lines()[20325]', 'lines()[20355]', 'tang152 定義釘')
ok &= replace_once(p, 'lines()[20514]', 'lines()[20544]', 'tang152 呼叫釘')

# ---- rom159：1-indexed line_has＋全佳索引 ----
p = 'tests/test_rom159_static.py'
for a, b, label in [(34788, 34818, 'rom159 block 頭'), (35799, 35829, 'rom159 CMT'),
                    (20462, 20492, 'rom159 載入呼叫'), (35654, 35684, 'rom159 SoMeetGate')]:
    ok &= replace_once(p, f'line_has({a},', f'line_has({b},', label)
ok &= replace_once(p, 'idx_lines[34815]', 'idx_lines[34845]', 'rom159 全佳行')

# ---- rom176：1-indexed line() ----
p = 'tests/test_rom176_static.py'
# 載入點：line(20460) 同一 ok() 入面出現 2 次（GIFT_REACT＋呼叫注入兩個條件），兩處一齊郁
s176 = open(p, encoding='utf-8').read()
if s176.count('line(20460)') != 2:
    print(f"  FAIL rom176 載入點: 片段出現 {s176.count('line(20460)')} 次（預期 2）")
    ok = False
else:
    open(p, 'w', encoding='utf-8').write(s176.replace('line(20460)', 'line(20490)'))
    print('  OK rom176 載入點（2 處一齊 20460→20490）')
for a, b, label in [(51541, 51571, 'rom176 block 起點'),
                    (51895, 51925, 'rom176 定義'), (53619, 53649, 'rom176 addLocTalkGiftActs'),
                    (53834, 53864, 'rom176 openLoc 攔截')]:
    ok &= replace_once(p, f'line({a})', f'line({b})', label)

# ---- text125：0-indexed ls[22411]→ls[22441]＋訊息行號 ----
p = 'tests/test_text125_static.py'
ok &= replace_once(p, 'ls[22411]', 'ls[22441]', 'text125 b.text 釘')
ok &= replace_once(p, '第 22412 行冇 b.text 分支', '第 22442 行冇 b.text 分支', 'text125 訊息行號')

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
    print('  OK travel114 COUNT／FREE 集合重寫（各 +30，內容逐字核實在上）')
src2 = src2.replace('DEF_LINE = 53784', 'DEF_LINE = 53814', 1)
src2 = src2.replace('WRAPPER_LINE = 38949', 'WRAPPER_LINE = 38979', 1)
if 'DEF_LINE = 53814' not in src2 or 'WRAPPER_LINE = 38979' not in src2:
    print('  FAIL travel114 DEF／WRAPPER 行號')
    ok = False
else:
    print('  OK travel114 DEF 53784→53814、WRAPPER 38949→38979')
open(p, 'w', encoding='utf-8').write(src2)

# ---- 追加 resync 註解（每檔釘行尾）----
for p, anchor in [
        ('tests/test_gift185_static.py', '＋v527 H1 +19：index.html 淨 +19 行（58738→58757）'),
        ('tests/test_tang171_static.py', '＋v527 H1 +19：index.html 淨 +19 行（58738→58757）'),
        ('tests/test_tang173_static.py', '＋v527 H1 +19：index.html 淨 +19 行（58738→58757）')]:
    s = open(p, encoding='utf-8').read()
    if anchor in s and 'v529 F2 resync' not in s:
        open(p, 'w', encoding='utf-8').write(
            s.replace(anchor, anchor + '  # v529 F2 resync：淨 +30 行，總行數 59427→59457', 1))
        print(f'  OK {p} 註解')

print('RESYNC ' + ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)
