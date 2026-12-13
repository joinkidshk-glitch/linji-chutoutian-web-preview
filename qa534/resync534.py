#!/usr/bin/env python3
"""v534 resync: index.html 59550 -> 59582 lines (net +32).

E4/E0/ID reachability: sel-lead derive +9 @17810, ladder comment +3,
driftFinal/E4/ID/SS branch rewrite net +9, snapshot +1, drift helper
+11 @23665, display wording same-line. Pins remapped via difflib
old(HEAD)->new; every mapped pin verified byte-identical (pure drift).
Ladder-order static assertions (v393_static/v422_systems) updated to
the v534 order E4->CR->E2->ID->SS by hand, not by this script.
"""
import difflib
import re
import subprocess

ROOT = "/home/hatch/workspace/linji-work534"
old = subprocess.check_output(
    ["git", "-C", ROOT, "show", "HEAD:index.html"], text=True).splitlines()
new = open(ROOT + "/index.html", encoding="utf-8").read().splitlines()
assert len(old) == 59550, len(old)
assert len(new) == 59582, len(new)

sm = difflib.SequenceMatcher(a=old, b=new, autojunk=False)
mapping = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            mapping[i1 + k + 1] = j1 + k + 1  # 1-indexed old -> new

def map_pin(ln, what):
    assert ln in mapping, f"{what} pin {ln} not in equal block"
    nl = mapping[ln]
    assert old[ln - 1] == new[nl - 1], f"{what} pin {ln}->{nl} content differs"
    return nl

def map_pin0(ln0, what):
    return map_pin(ln0 + 1, what) - 1

def sub_pins(path, pairs, header):
    """pairs: list of (old_token, new_token) exact strings, single scan."""
    src = open(path, encoding="utf-8").read()
    for o, n in pairs:
        assert src.count(o) >= 1, (path, o, src.count(o))
    # single-scan dict replace to avoid overlap collisions
    table = dict(pairs)
    pat = re.compile("|".join(re.escape(o) for o, _ in pairs))
    src = pat.sub(lambda m: table[m.group(0)], src)
    open(path, "w", encoding="utf-8").write(header + src)
    print(path, pairs)

HDR = ("# v534 resync：index.html 淨 +32 行（59550→59582；E4／E0／ID 可達性）；"
       "釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa534/resync534.py。\n")

# tang152: 0-indexed lines()[]
p = ROOT + "/tests/test_tang152_static.py"
if "lines()[20361]" in open(p,encoding="utf-8").read():
    sub_pins(p, [(f"lines()[{o}]", f"lines()[{map_pin0(o,'tang152')}]")
                 for o in (20361, 20550)], HDR)

# rom159: line_has(1-indexed) + idx_lines[0-indexed]
p = ROOT + "/tests/test_rom159_static.py"
pairs = [(f"line_has({o},", f"line_has({map_pin(o,'rom159')},")
         for o in (34908, 12472, 35933, 14929, 20498, 35788)]
pairs.append((f"idx_lines[{34935}]", f"idx_lines[{map_pin0(34935,'rom159')}]"))
if "line_has(34908," in open(p,encoding="utf-8").read():
    sub_pins(p, pairs, HDR)

# rom176: line(1-indexed)
p = ROOT + "/tests/test_rom176_static.py"
sub_pins(p, [(f"line({o})", f"line({map_pin(o,'rom176')})")
             for o in (20496, 51730, 52084, 53808, 54023)], HDR)

# text125: ls[0-indexed]
p = ROOT + "/tests/test_text125_static.py"
sub_pins(p, [(f"ls[{22450}]", f"ls[{map_pin0(22450,'text125')}]")], HDR)

# travel114: sets + DEF/WRAPPER
p = ROOT + "/tests/test_travel114_static.py"
src = open(p, encoding="utf-8").read()
def parse_set(name):
    m = re.search(name + r" = \{([^}]*)\}", src)
    return [int(x) for x in m.group(1).split(",") if x.strip()]
count_new = sorted(map_pin(ln, "COUNT") for ln in parse_set("COUNT_LINES"))
free_new = sorted(map_pin(ln, "FREE") for ln in parse_set("FREE_LINES"))
def_old = int(re.search(r"DEF_LINE = (\d+)", src).group(1))
wrap_old = int(re.search(r"WRAPPER_LINE = (\d+)", src).group(1))
def_new, wrap_new = map_pin(def_old, "DEF"), map_pin(wrap_old, "WRAPPER")
assert "function openLoc(id, opts){" in new[def_new - 1]
src = re.sub(r"COUNT_LINES = \{[^}]*\}",
             "COUNT_LINES = {" + ", ".join(map(str, count_new)) + "}", src, count=1)
src = re.sub(r"FREE_LINES = \{[^}]*\}",
             "FREE_LINES = {" + ", ".join(map(str, free_new)) + "}", src, count=1)
src = re.sub(r"DEF_LINE = \d+", f"DEF_LINE = {def_new}", src, count=1)
src = re.sub(r"WRAPPER_LINE = \d+", f"WRAPPER_LINE = {wrap_new}", src, count=1)
open(p, "w", encoding="utf-8").write(HDR + src)
print(p, "DEF", def_old, "->", def_new, "WRAPPER", wrap_old, "->", wrap_new)

# total-lines / DEF label chains
for name in ("test_gift185_static.py", "test_tang171_static.py",
             "test_tang173_static.py"):
    p = ROOT + "/tests/" + name
    src = open(p, encoding="utf-8").read()
    assert "59550" in src
    src = src.replace("總行數 59550（", "總行數 59582（", 1)
    src = src.replace("＋v533 +30）", "＋v533 +30＋v534 +32）", 1)
    src = src.replace('html.count("\\n") == 59550', 'html.count("\\n") == 59582', 1)
    src = src.replace("== 59550", "== 59582", 1)
    if "openLoc DEF 行 53973（" in src:
        src = src.replace("openLoc DEF 行 53973（",
                          f"openLoc DEF 行 {def_new}（", 1)
        src = src.replace("＋v533 +96，travel114 釘行）",
                          "＋v533 +96＋v534 +32，travel114 釘行）", 1)
    open(p, "w", encoding="utf-8").write(HDR + src)
    print(p, "total/DEF updated")
print("resync534 done")
