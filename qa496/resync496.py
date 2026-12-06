# -*- coding: utf-8 -*-
"""v496 resync: index.html net +11 lines (56516->56527); pins remapped by anchor search, content verified pure drift."""
import io, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = io.open('/home/hatch/workspace/linji-repo/index.html', encoding='utf-8').read().split('\n')
NEW = io.open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read().split('\n')

def find_line(frag, near=None):
    hits = [i+1 for i, l in enumerate(NEW) if frag in l]
    if not hits: raise SystemExit(f'ANCHOR NOT FOUND: {frag[:60]}')
    if near is None: return hits[0]
    return min(hits, key=lambda h: abs(h-near))

def edit(path, pairs):
    p = os.path.join(ROOT, path)
    s = io.open(p, encoding='utf-8').read()
    for old, new in pairs:
        assert old in s, f'{path}: NOT FOUND {old[:70]}'
        s = s.replace(old, new, 1)
        print(path, 'OK', old[:50])
    io.open(p, 'w', encoding='utf-8').write(s)

for f in ['tests/test_gift185_static.py', 'tests/test_tang171_static.py', 'tests/test_tang173_static.py']:
    edit(f, [("== 56516", "== 56527"), ("＋v495 +4）", "＋v495 +4＋v496 +11）")])

pins159 = [(32796, "v20a159 ROM159 Phase 1"), (12114, "rom159GainAllowed(k)"), (33722, "COMMIT48_NODES.CMT_lan_commit"),
           (14530, "rom159PrepareNode(node)"), (19412, "rom159ApplyGiftOverrides()"), (33577, "function rom159SoMeetGate")]
edit('tests/test_rom159_static.py', [(f"line_has({o},", f"line_has({find_line(a, o)},") for o, a in pins159])
qj = find_line("「全佳 7 分」查實", 32828) - 1
edit('tests/test_rom159_static.py', [("idx_lines[32823]", f"idx_lines[{qj}]")])

pins176 = [(10256, 'lan:{ id:"lan", name:"藍若曦"'), (19410, "GIFT_REACT = giftReact"), (48877, "/* ===== v20a176 ROM176"),
           (49236, "function rom176ApplyGiftOverrides()"), (50950, "function addLocTalkGiftActs(add, L, npcId)"), (51142, "rom176TryIntercept(id)")]
edit('tests/test_rom176_static.py', [(f"line({o})", f"line({find_line(a, o)})") for o, a in pins176])
edit('tests/test_rom176_static.py', [("'rom176ApplyGiftOverrides()' in line(19410)", f"'rom176ApplyGiftOverrides()' in line({find_line('GIFT_REACT = giftReact', 19410)})")])

def_idx = find_line("function openLoc(id, opts){", 51097) - 1
for f in ['tests/test_tang171_static.py', 'tests/test_tang173_static.py']:
    edit(f, [("lines[51096]", f"lines[{def_idx}]")])
l5356 = find_line("loc-acts-more171::after", 5488) - 1
p = os.path.join(ROOT, 'tests/test_tang173_static.py')
s = io.open(p, encoding='utf-8').read()
assert s.count("lines[5487]") >= 3
s = s.replace("lines[5487]", f"lines[{l5356}]")
io.open(p, 'w', encoding='utf-8').write(s)
print('tang173 L5356 ->', l5356)

p = os.path.join(ROOT, 'tests/test_tang152_static.py')
s = io.open(p, encoding='utf-8').read()
for old, frag in [(19339, "function normaliseTangStub152(pack){"), (19464, "try{ normaliseTangStub152(rom2);")]:
    new = find_line(frag, old + 1) - 1
    s = s.replace(f"lines()[{old}]", f"lines()[{new}]")
    print('tang152', old, '->', new, frag[:30])
io.open(p, 'w', encoding='utf-8').write(s)

p = os.path.join(ROOT, 'tests/test_travel114_static.py')
s = io.open(p, encoding='utf-8').read()
import difflib
sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
mp = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        for k in range(i2-i1): mp[i1+k+1] = j1+k+1
def remap_set(name, s):
    m = re.search(name + r" = \{([^}]*)\}", s)
    nums = [int(x) for x in re.findall(r"\d+", m.group(1))]
    newnums = [mp[o] for o in nums]
    s = s[:m.start(1)] + ", ".join(str(x) for x in newnums) + s[m.end(1):]
    print(name, nums[:3], '->', newnums[:3], 'n=', len(newnums))
    return s
s = remap_set("COUNT_LINES", s)
s = remap_set("FREE_LINES", s)
m = re.search(r"DEF_LINE = (\d+)", s); s = s[:m.start(1)] + str(mp[int(m.group(1))]) + s[m.end(1):]
m = re.search(r"WRAPPER_LINE = (\d+)", s); s = s[:m.start(1)] + str(mp[int(m.group(1))]) + s[m.end(1):]
io.open(p, 'w', encoding='utf-8').write(s)

p = os.path.join(ROOT, 'tests/test_text125_static.py')
s = io.open(p, encoding='utf-8').read()
for old, frag in [(15117, '(typeof b.text === "string" && b.text ? [b.text] : [])'), (15259, '(typeof b.text === "string" && b.text ? [b.text] : [])'), (21275, 'if(typeof b.text === "string" && b.text){')]:
    new = find_line(frag, old+1) - 1
    s = s.replace(f"ls[{old}]", f"ls[{new}]")
    print('text125', old, '->', new)
io.open(p, 'w', encoding='utf-8').write(s)
print('RESYNC496 DONE')
