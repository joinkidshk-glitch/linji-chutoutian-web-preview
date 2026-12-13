#!/usr/bin/env python3
"""v533 resync: index.html 59520 -> 59550 lines (net +30).

Romance queue fix: helper romance533PendingRows + pin count/names/badge +
handbook next-step + tail-offer release inserted before openLoc (DEF
53877 -> 53973, +96); location panel three-way pick logic replaced by a
loop (net -66 after DEF). Pins remapped via difflib old(HEAD)->new;
every mapped pin verified byte-identical. travel114 FREE pins
54189/54219/54256 were the three deleted panel travelFree calls; the
single replacement call is added from a fresh scan.
"""
import difflib
import re
import subprocess
import sys

ROOT = "/home/hatch/workspace/linji-work533"
old = subprocess.check_output(
    ["git", "-C", ROOT, "show", "HEAD:index.html"], text=True).splitlines()
new = open(ROOT + "/index.html", encoding="utf-8").read().splitlines()
assert len(old) == 59520, len(old)
assert len(new) == 59550, len(new)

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

# --- travel114 ---
path = ROOT + "/tests/test_travel114_static.py"
src = open(path, encoding="utf-8").read()

def parse_set(name):
    m = re.search(name + r" = \{([^}]*)\}", src)
    assert m, name
    return [int(x) for x in m.group(1).split(",") if x.strip()]

count_old = parse_set("COUNT_LINES")
free_old = parse_set("FREE_LINES")
count_new = sorted(map_pin(ln, "COUNT") for ln in count_old)
free_new, dropped = [], []
for ln in free_old:
    if ln in mapping:
        free_new.append(map_pin(ln, "FREE"))
    else:
        dropped.append(ln)
assert dropped == [54189, 54219, 54256], dropped
# fresh scan: every openLoc( line carrying a free flag must be pinned
FREE_FLAGS = ("travelFree:true", "encDone:true", "forceRestore:true", "wf4Done:true")
for ln, line in enumerate(new, 1):
    if "openLoc(" in line and any(f in line for f in FREE_FLAGS) \
            and "back176" not in line and ln not in free_new:
        free_new.append(ln)
        print("FREE added from scan:", ln, line.strip()[:80])
free_new = sorted(set(free_new))
def_old = int(re.search(r"DEF_LINE = (\d+)", src).group(1))
wrap_old = int(re.search(r"WRAPPER_LINE = (\d+)", src).group(1))
def_new = map_pin(def_old, "DEF")
wrap_new = map_pin(wrap_old, "WRAPPER")
assert "function openLoc(id, opts){" in new[def_new - 1]

src = re.sub(r"COUNT_LINES = \{[^}]*\}",
             "COUNT_LINES = {" + ", ".join(map(str, count_new)) + "}", src, count=1)
src = re.sub(r"FREE_LINES = \{[^}]*\}",
             "FREE_LINES = {" + ", ".join(map(str, free_new)) + "}", src, count=1)
src = re.sub(r"DEF_LINE = \d+", f"DEF_LINE = {def_new}", src, count=1)
src = re.sub(r"WRAPPER_LINE = \d+", f"WRAPPER_LINE = {wrap_new}", src, count=1)
header = ("# v533 resync：index.html 淨 +30 行（59520→59550；感情排隊修復：helper／pin／手帳下一步"
          "插入令 openLoc DEF 53877→53973，面板三段揀選改 loop 淨 −66）；COUNT／FREE／DEF／WRAPPER "
          "按 difflib 映射重寫，內容逐字核實純漂移；FREE 刪舊面板三處 travelFree 呼叫"
          "（54189／54219／54256），加返 loop 內一處；見 qa533/resync533.py。\n")
src = header + src
open(path, "w", encoding="utf-8").write(src)
print("travel114 COUNT", count_new)
print("travel114 FREE", free_new)
print("travel114 DEF", def_old, "->", def_new, "WRAPPER", wrap_old, "->", wrap_new)

# --- line-count ledgers: tang171 / tang173 / gift185 ---
for name in ("test_tang171_static.py", "test_tang173_static.py", "test_gift185_static.py"):
    p = ROOT + "/tests/" + name
    s = open(p, encoding="utf-8").read()
    assert s.count("總行數 59520（") == 1, name
    s = s.replace("總行數 59520（", "總行數 59550（")
    assert s.count("v530 E1CG +4）") == 1, name
    s = s.replace("v530 E1CG +4）", "v530 E1CG +4＋v533 +30）")
    s = s.replace("== 59520)", "== 59550)")
    if "openLoc DEF 行 53877" in s:
        assert s.count("openLoc DEF 行 53877") == 1, name
        s = s.replace("openLoc DEF 行 53877", "openLoc DEF 行 53973")
        assert s.count("v530 E1CG +4，travel114 釘行）") == 1, name
        s = s.replace("v530 E1CG +4，travel114 釘行）",
                      "v530 E1CG +4＋v533 +96，travel114 釘行）")
        assert s.count("lines[53876]") == 1, name
        s = s.replace("lines[53876]", "lines[53972]")
    open(p, "w", encoding="utf-8").write(s)
    print(name, "ledger updated")

# --- tang173 L5356 pin: old lines[5544] (1-indexed 5545) ---
p = ROOT + "/tests/test_tang173_static.py"
s = open(p, encoding="utf-8").read()
old_ln = 5545
assert "loc-acts-more171::after" in old[old_ln - 1] and "act-locked171" in old[old_ln - 1]
new_ln = map_pin(old_ln, "tang173 L5356")
assert s.count("lines[5544]") == 8, s.count("lines[5544]")
s = s.replace("lines[5544]", f"lines[{new_ln - 1}]")
open(p, "w", encoding="utf-8").write(s)
print("tang173 L5356 pin", old_ln, "->", new_ln)
print("OK")
