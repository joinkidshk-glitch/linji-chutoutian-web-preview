# -*- coding: utf-8 -*-
"""v498 resync pass2: net +42 (56549->56591); pins remapped by anchor search / openLoc scan, pure drift."""
import io, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEW = io.open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read().split('\n')
def find_line(frag, near=None):
    hits = [i+1 for i, l in enumerate(NEW) if frag in l]
    if not hits: raise SystemExit(f'ANCHOR NOT FOUND: {frag[:60]}')
    if near is None: return hits[0]
    return min(hits, key=lambda h: abs(h-near))
def edit(path, pairs):
    p = os.path.join(ROOT, path); s = io.open(p, encoding='utf-8').read()
    for old, new in pairs:
        assert old in s, f'{path}: NOT FOUND {old[:70]}'
        s = s.replace(old, new, 1); print(path, 'OK', old[:50])
    io.open(p, 'w', encoding='utf-8').write(s)
for f in ['tests/test_gift185_static.py', 'tests/test_tang171_static.py', 'tests/test_tang173_static.py']:
    edit(f, [("== 56589", "== 56591"), ("＋v498 +40）", "＋v498 +42）")])
# rom159: current pins are pass1 values; remap by anchor
s = io.open(os.path.join(ROOT,'tests/test_rom159_static.py'), encoding='utf-8').read()
pins = re.findall(r'line_has\((\d+), "([^"]+)"\)', s)
for o, frag in pins:
    n = find_line(frag, int(o))
    s = s.replace(f'line_has({o},', f'line_has({n},', 1); print('rom159', o, '->', n, frag[:30])
m = re.search(r'idx_lines\[(\d+)\]', s); o = int(m.group(1)); n = find_line("「全佳 7 分」查實", o+1) - 1
s = s.replace(f'idx_lines[{o}]', f'idx_lines[{n}]', 1); print('rom159 idx', o, '->', n)
io.open(os.path.join(ROOT,'tests/test_rom159_static.py'), 'w', encoding='utf-8').write(s)
# rom176
s = io.open(os.path.join(ROOT,'tests/test_rom176_static.py'), encoding='utf-8').read()
for frag in ['lan:{ id:"lan", name:"藍若曦"', 'GIFT_REACT = giftReact', '/* ===== v20a176 ROM176', 'function rom176ApplyGiftOverrides()', 'function addLocTalkGiftActs(add, L, npcId)', 'rom176TryIntercept(id)']:
    ms = list(re.finditer(r'line\((\d+)\)[^\n]*' + re.escape(frag[:20]), s))
    # simpler: replace each line(N) whose following text contains frag start
    for m in re.finditer(r'line\((\d+)\)', s):
        pass
# do rom176 by explicit current values from file
pairs176 = [(10289+39, 'lan:{ id:"lan", name:"藍若曦"')]
cur = {}
for m in re.finditer(r"ok\('釘：([^']+)',\s*line\((\d+)\)", s):
    cur[m.group(1)] = int(m.group(2))
print('rom176 cur', cur)
fragmap = {'NPCS lan 條目 L6152':'lan:{ id:"lan", name:"藍若曦"', 'ROM176 block 起點 L48876':'/* ===== v20a176 ROM176', 'rom176ApplyGiftOverrides 定義 L49235':'function rom176ApplyGiftOverrides()', 'addLocTalkGiftActs L50949':'function addLocTalkGiftActs(add, L, npcId)', 'openLoc rom176 攔截 L51141':'rom176TryIntercept(id)'}
for name, o in cur.items():
    if name in fragmap:
        n = find_line(fragmap[name], o); s = s.replace(f'line({o})', f'line({n})', 1); print('rom176', name, o, '->', n)
# GIFT_REACT line appears twice with same number
m = re.search(r"'GIFT_REACT = giftReact' in line\((\d+)\)", s); o = int(m.group(1)); n = find_line('GIFT_REACT = giftReact', o)
s = s.replace(f'line({o})', f'line({n})'); print('rom176 gift', o, '->', n)
io.open(os.path.join(ROOT,'tests/test_rom176_static.py'), 'w', encoding='utf-8').write(s)
# tang171/173 openLoc def
def_idx = find_line("function openLoc(id, opts){", 51170) - 1
for f in ['tests/test_tang171_static.py', 'tests/test_tang173_static.py']:
    s = io.open(os.path.join(ROOT,f), encoding='utf-8').read()
    m = re.search(r"'function openLoc\(id, opts\)\{' in lines\[(\d+)\]", s); o = m.group(1)
    s = s.replace(f"lines[{o}]", f"lines[{def_idx}]", 1); io.open(os.path.join(ROOT,f), 'w', encoding='utf-8').write(s); print(f, 'openLoc', o, '->', def_idx)
# tang152
s = io.open(os.path.join(ROOT,'tests/test_tang152_static.py'), encoding='utf-8').read()
for frag in ["function normaliseTangStub152(pack){", "try{ normaliseTangStub152(rom2);"]:
    m = re.search(r"lines\(\)\[(\d+)\][^\n]*" + re.escape(frag[:25]), s)
    o = int(m.group(1)); n = find_line(frag, o+1) - 1
    s = s.replace(f"lines()[{o}]", f"lines()[{n}]", 1); print('tang152', o, '->', n)
io.open(os.path.join(ROOT,'tests/test_tang152_static.py'), 'w', encoding='utf-8').write(s)
# text125
s = io.open(os.path.join(ROOT,'tests/test_text125_static.py'), encoding='utf-8').read()
for m in list(re.finditer(r'ls\[(\d+)\]', s)):
    o = int(m.group(1))
    if o < 10000: continue
    frag = 'if(typeof b.text === "string" && b.text){' if o > 20000 else '(typeof b.text === "string" && b.text ? [b.text] : [])'
    n = find_line(frag, o+1) - 1
    s = s.replace(f"ls[{o}]", f"ls[{n}]", 1); print('text125', o, '->', n)
io.open(os.path.join(ROOT,'tests/test_text125_static.py'), 'w', encoding='utf-8').write(s)
# travel114 recompute by scan
src = '\n'.join(NEW)
def fn_range(pat):
    st = src.find(pat); d, j = 0, src.find('{', st)
    for k in range(j, len(src)):
        if src[k] == '{': d += 1
        elif src[k] == '}':
            d -= 1
            if d == 0: j = k; break
    return (src[:st].count('\n')+1, src[:j].count('\n')+1)
TS, TE = fn_range('function runSoftP0Checks(){')
FREE_FLAGS = ("travelFree:true", "encDone:true", "forceRestore:true", "wf4Done:true")
free, count, defl, wrapl = [], [], None, None
for ln, line in enumerate(NEW, 1):
    if 'openLoc(' not in line: continue
    if 'function openLoc(id, opts){' in line: defl = ln; continue
    if 'openLoc: function(id, opts){ openLoc(id, opts); }' in line: wrapl = ln; continue
    if TS <= ln <= TE: continue
    if 'back176' in line and not any(f in line for f in FREE_FLAGS): continue
    if any(f in line for f in FREE_FLAGS): free.append(ln)
    else: count.append(ln)
print('travel free', len(free), 'count', len(count), 'def', defl, 'wrap', wrapl)
assert len(free) == 46 and len(count) == 13, (len(free), len(count))
s = io.open(os.path.join(ROOT,'tests/test_travel114_static.py'), encoding='utf-8').read()
s = re.sub(r'COUNT_LINES = \{[^}]*\}', 'COUNT_LINES = {' + ', '.join(str(x) for x in count) + '}', s, count=1)
s = re.sub(r'FREE_LINES = \{[^}]*\}', 'FREE_LINES = {' + ', '.join(str(x) for x in free) + '}', s, count=1)
s = re.sub(r'DEF_LINE = \d+', f'DEF_LINE = {defl}', s, count=1)
s = re.sub(r'WRAPPER_LINE = \d+', f'WRAPPER_LINE = {wrapl}', s, count=1)
io.open(os.path.join(ROOT,'tests/test_travel114_static.py'), 'w', encoding='utf-8').write(s)
print('RESYNC498B DONE')
