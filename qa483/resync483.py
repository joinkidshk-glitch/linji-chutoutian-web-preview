#!/usr/bin/env python3
"""v483 resync: index.html net +24 lines (UI483 CSS + rel preview); pins remapped via difflib, content verified pure drift. mask146 background expectation updated directly in test (scrim deepened .55->.68 intentional)."""
import difflib
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(NEW) - len(OLD) == 24, (len(OLD), len(NEW))

_sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for _tag, _i1, _i2, _j1, _j2 in _sm.get_opcodes():
    if _tag == "equal":
        for _k in range(_i2 - _i1):
            _map[_i1 + _k] = _j1 + _k


def map0(old0):
    n = _map.get(old0)
    assert n is not None, f"line0 {old0} not in equal blocks"
    assert OLD[old0] == NEW[n], f"line0 {old0} content changed"
    return n


def map1(old1):
    return map0(old1 - 1) + 1


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def write(path, src):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(src)


def patch(path, subs, note):
    src = read(path)
    if src.split("\n")[0].startswith(("# v483 resync", "// v483 resync")):
        print(f"skip {path}")
        return
    for old, new, n in subs:
        c = src.count(old)
        assert c == n, f"{path}: {old[:70]!r} count={c} expect={n}"
        src = src.replace(old, new)
    lines = src.split("\n")
    lines.insert(0, note)
    write(path, "\n".join(lines))
    print(f"patched {path}")


NOTE = "# v483 resync: index.html net +24 lines (UI483 CSS); pins remapped via difflib, content verified pure drift; see qa483/resync483.py."

patch("tests/test_text125_static.py", [
    ("ls[14960]", f"ls[{map0(14960)}]", 1),
    ("ls[15102]", f"ls[{map0(15102)}]", 1),
    ("ls[21089]", f"ls[{map0(21089)}]", 1),
], NOTE)

patch("tests/test_gift185_static.py", [
    ("html.count('\\n') == 56221", "html.count('\\n') == 56245", 1),
], NOTE)

subs = []
for old1 in (32511, 11957, 33437, 14373, 19237, 33292):
    subs.append((f"line_has({old1},", f"line_has({map1(old1)},", 1))
subs.append(("idx_lines[32538]", f"idx_lines[{map0(32538)}]", 1))
patch("tests/test_rom159_static.py", subs, NOTE)

subs = []
for old1 in (10099, 19235, 48578, 48937, 50651, 50843):
    subs.append((f"line({old1})", f"line({map1(old1)})", 2 if old1 == 19235 else 1))
patch("tests/test_rom176_static.py", subs, NOTE)

patch("tests/test_tang152_static.py", [
    ("lines()[19164]", f"lines()[{map0(19164)}]", 1),
    ("lines()[19289]", f"lines()[{map0(19289)}]", 1),
], NOTE)

for f in ("tests/test_tang171_static.py", "tests/test_tang173_static.py"):
    patch(f, [
        ("src.count('\\n') == 56221", "src.count('\\n') == 56245", 1),
        ("lines[50797]", f"lines[{map0(50797)}]", 1),
    ], NOTE)

path = "tests/test_travel114_static.py"
src = read(path)
if not src.split("\n")[0].startswith("# v483 resync"):
    def rewrite_set(src, name):
        m = re.search(name + r" = \{([^}]*)\}", src)
        assert m, name
        nums = [int(x) for x in re.findall(r"\d+", m.group(1))]
        table = {n: map1(n) for n in nums}
        body = re.sub(r"\d+", lambda mm: str(table[int(mm.group(0))]), m.group(1))
        return src[:m.start(1)] + body + src[m.end(1):]
    src = rewrite_set(src, "COUNT_LINES")
    src = rewrite_set(src, "FREE_LINES")
    src = src.replace("DEF_LINE = 50798", f"DEF_LINE = {map1(50798)}", 1)
    src = src.replace("WRAPPER_LINE = 36512", f"WRAPPER_LINE = {map1(36512)}", 1)
    lines = src.split("\n")
    lines.insert(0, NOTE)
    write(path, "\n".join(lines))
    print(f"patched {path}")
else:
    print(f"skip {path}")

print("RESYNC483 DONE")
