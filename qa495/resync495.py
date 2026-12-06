# -*- coding: utf-8 -*-
"""v495 resync: index.html net +4 lines (56512->56516); pins remapped by anchor search, content verified pure drift."""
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

# total line count pins
for f in ['tests/test_gift185_static.py', 'tests/test_tang171_static.py', 'tests/test_tang173_static.py']:
    edit(f, [("== 56512", "== 56516"), ("＋v494 −4）", "＋v494 −4＋v495 +4）")])

# rom159 line_has pins (1-based)
pins159 = [(32792, "v20a159 ROM159 Phase 1"), (12110, "rom159GainAllowed(k)"), (33718, "COMMIT48_NODES.CMT_lan_commit"),
           (14526, "rom159PrepareNode(node)"), (19408, "rom159ApplyGiftOverrides()"), (33573, "function rom159SoMeetGate")]
edit('tests/test_rom159_static.py', [(f"line_has({o},", f"line_has({find_line(a, o)},") for o, a in pins159])
# rom159 全佳 pin: idx_lines[32819] (0-based) -> actual 全佳 comment line (0-based)
qj = find_line("「全佳 7 分」查實", 32824) - 1
edit('tests/test_rom159_static.py', [("idx_lines[32819]", f"idx_lines[{qj}]")])

# rom176 line() pins (1-based via line(n)=lines[n-1] assumed; verify by anchor)
pins176 = [(10252, 'lan:{ id:"lan", name:"藍若曦"'), (19406, "GIFT_REACT = giftReact"), (48873, "/* ===== v20a176 ROM176"),
           (49232, "function rom176ApplyGiftOverrides()"), (50946, "function addLocTalkGiftActs(add, L, npcId)"), (51138, "rom176TryIntercept(id)")]
edit('tests/test_rom176_static.py', [(f"line({o})", f"line({find_line(a, o)})") for o, a in pins176])
# rom176 second GIFT_REACT line() occurrence on same assertion line
edit('tests/test_rom176_static.py', [("'rom176ApplyGiftOverrides()' in line(19406)", f"'rom176ApplyGiftOverrides()' in line({find_line('GIFT_REACT = giftReact', 19406)})")])

# tang171/173 openLoc DEF lines[51092] (0-based)
def_idx = find_line("function openLoc(id, opts){", 51093) - 1
for f in ['tests/test_tang171_static.py', 'tests/test_tang173_static.py']:
    edit(f, [("lines[51092]", f"lines[{def_idx}]")])
# tang173 L5356 lines[5484] (0-based, 3 occurrences in code)
l5356 = find_line("loc-acts-more171::after", 5485) - 1
p = os.path.join(ROOT, 'tests/test_tang173_static.py')
s = io.open(p, encoding='utf-8').read()
assert s.count("lines[5484]") >= 3
s = s.replace("lines[5484]", f"lines[{l5356}]")
io.open(p, 'w', encoding='utf-8').write(s)
print('tang173 L5356 ->', l5356)

# tang152 pins: only the two code lines()[N] pins (historical comment numbers stay untouched)
p = os.path.join(ROOT, 'tests/test_tang152_static.py')
s = io.open(p, encoding='utf-8').read()
for old, frag in [(19335, "function normaliseTangStub152(pack){"), (19460, "try{ normaliseTangStub152(rom2);")]:
    new = find_line(frag, old + 1) - 1
    s = s.replace(f"lines()[{old}]", f"lines()[{new}]")
    print('tang152', old, '->', new, frag[:30])
io.open(p, 'w', encoding='utf-8').write(s)

# travel114: remap COUNT/FREE/DEF/WRAPPER by anchor 'openLoc(' nearest old line
p = os.path.join(ROOT, 'tests/test_travel114_static.py')
s = io.open(p, encoding='utf-8').read()
def remap_set(name, s):
    m = re.search(name + r" = \{([^}]*)\}", s)
    nums = [int(x) for x in re.findall(r"\d+", m.group(1))]
    newnums = []
    for o in nums:
        frag = OLD[o-1].strip()
        hits = [i+1 for i, l in enumerate(NEW) if l.strip() == frag]
        newnums.append(min(hits, key=lambda h: abs(h-o)) if hits else find_line("openLoc(", o))
    s = s[:m.start(1)] + ", ".join(str(x) for x in newnums) + s[m.end(1):]
    print(name, nums[:3], '->', newnums[:3], 'n=', len(newnums))
    return s
s = remap_set("COUNT_LINES", s)
s = remap_set("FREE_LINES", s)
s = re.sub(r"DEF_LINE = \d+", f"DEF_LINE = {find_line('function openLoc(id, opts){', 51093)}", s, count=1)
m = re.search(r"WRAPPER_LINE = (\d+)", s)
s = s[:m.start(1)] + str(find_line(OLD[int(m.group(1))-1].strip()[:40], int(m.group(1)))) + s[m.end(1):]
io.open(p, 'w', encoding='utf-8').write(s)

# text125 anchors ls[N] (0-based)
p = os.path.join(ROOT, 'tests/test_text125_static.py')
s = io.open(p, encoding='utf-8').read()
for old, frag in [(15113, '(typeof b.text === "string" && b.text ? [b.text] : [])'), (15255, '(typeof b.text === "string" && b.text ? [b.text] : [])'), (21271, 'if(typeof b.text === "string" && b.text){')]:
    new = find_line(frag, old+1) - 1
    s = s.replace(f"ls[{old}]", f"ls[{new}]")
    print('text125', old, '->', new)
io.open(p, 'w', encoding='utf-8').write(s)

# text pins for intended wording changes
edit('tests/test_loc96_static.py', [("買禮物", "查看禮物")])
for f in ['tests/test_text108_static.py', 'tests/test_ui105_static.py']:
    p = os.path.join(ROOT, f); s = io.open(p, encoding='utf-8').read()
    s = s.replace("就嚟到期", "即將到期"); io.open(p, 'w', encoding='utf-8').write(s); print(f, 'label OK')
edit('tests/test_weave42_logic.js', [("indexOf('片場口風')", "indexOf('片場消息')")])
edit('tests/test_wf4_203_logic.js', [("wf4_ev_day25: 'bg_c1_tea_restaurant.jpg'", "wf4_ev_day25: 'bg_wf4_dpd495.jpg'")])
edit('tests/test_ui134_wf4scene_static.py', [("table.get('wf4_ev_day25') == 'assets/story/locs/bg_c1_tea_restaurant.jpg?v=20a134'", "table.get('wf4_ev_day25') == 'assets/story/locs/bg_wf4_dpd495.jpg'")])
print('RESYNC495 DONE')
