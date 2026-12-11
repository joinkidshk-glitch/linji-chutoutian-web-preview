#!/usr/bin/env python3
"""v530 E1CG resync：index.html 淨 +4 行（E1 結局 CG：CSS ＋3 @舊 L4357／
E1 return ＋1 @舊 L18378）。difflib 對位核實：全檔只得兩個 hunk（insert 3 行、
replace 1 行→2 行），其餘逐行相同，純漂移。8 個行號釘測試按映射重寫。
用法：python3 qa530/resync530.py（喺工作副本執行；對照常駐 clone main）。
冪等：重跑會跳過已換好嘅項。"""
import difflib, re

OLD = '/home/hatch/workspace/linji-repo/index.html'
NEW = '/home/hatch/workspace/linji-work530/index.html'
old = open(OLD, encoding='utf-8').read().splitlines()
new = open(NEW, encoding='utf-8').read().splitlines()
assert len(old) == 59516, len(old)
assert len(new) == 59520, len(new)

sm = difflib.SequenceMatcher(a=old, b=new, autojunk=False)
mapping = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        for k in range(i2 - i1):
            mapping[i1 + k + 1] = j1 + k + 1
    else:
        print('DIFF', tag, 'old L%d-%d' % (i1 + 1, i2), 'new L%d-%d' % (j1 + 1, j2))
assert len(mapping) == len(old) - 1  # 只有舊 L18374 一行被換走（1→2 行）
assert old[18373 - 1].strip().startswith('return awardP525')

def map1(n):
    """舊 1-based 行號 -> 新 1-based 行號（純漂移行先有映射）。"""
    assert n in mapping, 'old L%d 無映射（非純漂移）' % n
    return mapping[n]

def verify(n, frag=None):
    m = map1(n)
    assert old[n - 1] == new[m - 1], 'L%d 內容唔同：%r vs %r' % (n, old[n - 1][:60], new[m - 1][:60])
    if frag:
        assert frag in old[n - 1], 'L%d 無錨 %r' % (n, frag)
    return m

def rep(path, old_s, new_s, must=1):
    p = 'tests/' + path
    s = open(p, encoding='utf-8').read()
    n = s.count(old_s)
    if n == 0 and s.count(new_s) >= 1:
        print('  %s：%r 已換好，跳過' % (path, old_s[:50]))
        return
    assert n == must, '%s：%r 出現 %d 次（預期 %d）' % (p, old_s[:50], n, must)
    open(p, 'w', encoding='utf-8').write(s.replace(old_s, new_s))
    print('  %s：%r -> %r' % (path, old_s[:60], new_s[:60]))

def header(path, note):
    p = 'tests/' + path
    s = open(p, encoding='utf-8').read()
    if 'v530 E1CG resync' in s:
        print('  %s：header 已在，跳過' % path)
        return
    open(p, 'w', encoding='utf-8').write('# v530 E1CG resync：index.html 淨 +4 行（E1 結局 CG：CSS ＋3 @舊 L4357／E1 return ＋1 @舊 L18378）；' + note + '；見 qa530/resync530.py。\n' + s)

# ---------- travel114：COUNT／FREE／DEF／WRAPPER ----------
print('travel114：')
p = 'tests/test_travel114_static.py'
s = open(p, encoding='utf-8').read()
if 'DEF_LINE = 53877' in s:
    print('  travel114 已換好，跳過')
else:
    def remap_set(name):
        global s
        m = re.search(name + r' = \{([^}]*)\}', s)
        nums = [int(x) for x in m.group(1).split(',') if x.strip()]
        newnums = []
        for n in nums:
            mn = map1(n)
            assert old[n - 1] == new[mn - 1]
            assert 'openLoc(' in old[n - 1], 'L%d 無 openLoc(' % n
            newnums.append(mn)
        s = s[:m.start(1)] + ', '.join(str(x) for x in newnums) + s[m.end(1):]
        print('  %s：%d 處 %s -> %s' % (name, len(nums), nums[:3], newnums[:3]))
    remap_set('COUNT_LINES')
    remap_set('FREE_LINES')
    for n in [10814, 10815, 12444]:
        assert map1(n) == n + 3
    for n in [19877, 19878, 19890, 19891, 19902, 19903, 19998]:
        assert map1(n) == n + 4
    d = map1(53873); assert d == 53877 and 'function openLoc(id, opts){' in new[d - 1]
    w = map1(38983); assert w == 38987 and 'openLoc: function(id, opts){ openLoc(id, opts); }' in new[w - 1]
    s = s.replace('DEF_LINE = 53873', 'DEF_LINE = 53877', 1)
    s = s.replace('WRAPPER_LINE = 38983', 'WRAPPER_LINE = 38987', 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('  DEF_LINE 53873->53877；WRAPPER_LINE 38983->38987')
header('test_travel114_static.py', 'COUNT／FREE／DEF／WRAPPER 按 difflib 映射重寫，內容逐行核實純漂移；openLoc( 呼叫點總數不變')

# ---------- text125：ls[] 0-based ----------
print('text125：')
for o, frag in [(15420, '(typeof b.text'), (15737, '(typeof b.text'), (22446, 'if(typeof b.text')]:
    m = verify(o, frag); print('  L%d -> L%d' % (o, m))
rep('test_text125_static.py', 'ls[15419]', 'ls[15422]')
rep('test_text125_static.py', 'ls[15736]', 'ls[15739]')
rep('test_text125_static.py', 'ls[22445]', 'ls[22449]')
rep('test_text125_static.py', 'currentLine 第 15420 行', 'currentLine 第 15423 行')
rep('test_text125_static.py', 'advance 第 15737 行', 'advance 第 15740 行')
rep('test_text125_static.py', 'applyFamilySafeToNode 第 22446 行', 'applyFamilySafeToNode 第 22450 行')
header('test_text125_static.py', '三釘各按 difflib 映射重寫（15420→15423、15737→15740、22446→22450），內容逐字核實純漂移')

# ---------- tang152：lines()[] 0-based ----------
print('tang152：')
for o0, frag in [(20356, 'function normaliseTangStub152(pack){'), (20545, 'try{ normaliseTangStub152(rom2);')]:
    m = verify(o0 + 1, frag); print('  lines()[%d] (L%d) -> L%d 即 lines()[%d]' % (o0, o0 + 1, m, m - 1))
rep('test_tang152_static.py', 'lines()[20356]', 'lines()[20360]')
rep('test_tang152_static.py', 'lines()[20545]', 'lines()[20549]')
header('test_tang152_static.py', 'normaliseTangStub152 兩釘按 difflib 映射重寫（lines()[20356]→[20360]、[20545]→[20549]），內容逐字核實純漂移')

# ---------- rom159：line_has 1-based＋全佳行 ----------
print('rom159：')
for o, frag in [(34822, 'v20a159 ROM159 Phase 1'), (12468, 'rom159GainAllowed(k)'),
                (35833, 'COMMIT48_NODES.CMT_lan_commit'), (14925, 'rom159PrepareNode(node)'),
                (20493, 'rom159ApplyGiftOverrides()'), (35688, 'function rom159SoMeetGate'),
                (34850, '查實')]:
    m = verify(o, frag); print('  L%d -> L%d' % (o, m))
rep('test_rom159_static.py', 'line_has(34822,', 'line_has(34826,')
rep('test_rom159_static.py', 'line_has(12468,', 'line_has(12471,')
rep('test_rom159_static.py', 'line_has(35833,', 'line_has(35837,')
rep('test_rom159_static.py', 'line_has(14925,', 'line_has(14928,')
rep('test_rom159_static.py', 'line_has(20493,', 'line_has(20497,')
rep('test_rom159_static.py', 'line_has(35688,', 'line_has(35692,')
rep('test_rom159_static.py', 'idx_lines[34849]', 'idx_lines[34853]')
header('test_rom159_static.py', '6 個 line_has 釘行＋全佳行按 difflib 映射重寫，內容逐字核實純漂移')

# ---------- rom176：line() 1-based ----------
print('rom176：')
for o, frag in [(10553, 'lan:{ id:"lan"'), (20491, 'GIFT_REACT = giftReact'),
                (51630, 'v20a176 ROM176'), (51984, 'function rom176ApplyGiftOverrides()'),
                (53708, 'function addLocTalkGiftActs(add, L, npcId)'), (53923, 'rom176TryIntercept(id)')]:
    m = verify(o, frag); print('  L%d -> L%d' % (o, m))
rep('test_rom176_static.py', 'line(10553)', 'line(10556)')
rep('test_rom176_static.py', "'GIFT_REACT = giftReact' in line(20491)", "'GIFT_REACT = giftReact' in line(20495)")
rep('test_rom176_static.py', "'rom176ApplyGiftOverrides()' in line(20491)", "'rom176ApplyGiftOverrides()' in line(20495)")
rep('test_rom176_static.py', 'line(51630)', 'line(51634)')
rep('test_rom176_static.py', 'line(51984)', 'line(51988)')
rep('test_rom176_static.py', 'line(53708)', 'line(53712)')
rep('test_rom176_static.py', 'line(53923)', 'line(53927)')
header('test_rom176_static.py', '6 個釘行按 difflib 映射重寫，內容逐字核實純漂移；ok() 名入面嘅 L 號係歷史標籤，唔郁')

# ---------- tang171／tang173／gift185：總行數＋openLoc DEF 算式鏈 ----------
print('chains：')
for f in ['test_tang171_static.py', 'test_tang173_static.py', 'test_gift185_static.py']:
    rep(f, '總行數 59516（', '總行數 59520（')
    rep(f, '＋v529 RUMOR +5）', '＋v529 RUMOR +5＋v530 E1CG +4）')
    rep(f, '== 59516', '== 59520')
    print('  %s：總行數 59516->59520，鏈尾 ＋v530 E1CG +4' % f)
for f in ['test_tang171_static.py', 'test_tang173_static.py']:
    rep(f, 'openLoc DEF 行 53873（', 'openLoc DEF 行 53877（')
    rep(f, '＋v529 RUMOR +5，travel114 釘行）', '＋v529 RUMOR +5＋v530 E1CG +4，travel114 釘行）')
    rep(f, 'lines[53872]', 'lines[53876]')
    print('  %s：openLoc DEF 53873->53877' % f)
# tang173 L5356 釘：lines[5541]（0-based，1-based L5542，CSS 插入點之後 ＋3）
m = verify(5542, 'loc-acts-more171::after'); assert m == 5545
rep('test_tang173_static.py', 'lines[5541]', 'lines[5544]', must=8)
print('  tang173：L5356 釘 lines[5541]->lines[5544]（8 處）')
for f in ['test_tang171_static.py', 'test_tang173_static.py', 'test_gift185_static.py']:
    header(f, '總行數／openLoc DEF 算式鏈 ＋v530 E1CG +4，difflib 對位核實純漂移')
print('RESYNC530 OK：全部錨點內容逐字相同，純漂移')
