#!/usr/bin/env python3
"""v482 resync：index.html 淨 +12 行（UI482 CSS 追加）；釘行全部按 difflib 映射重寫，
內容逐字核實純漂移。dayend189 期望文案已喺 test 直接更新（快進說明去重），唔經呢度。
紀律：travel114 兩個 set 用單次掃描 dict 查表；其餘逐處 replace assert 恰好一次；
ok() 名入面嘅 L 號係歷史標籤，唔郁。
用法：python3 qa482/resync482.py（OLD 攞 HEAD 9d1da29e）。"""
import difflib
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(NEW) - len(OLD) == 12, (len(OLD), len(NEW))

_sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for _tag, _i1, _i2, _j1, _j2 in _sm.get_opcodes():
    if _tag == "equal":
        for _k in range(_i2 - _i1):
            _map[_i1 + _k] = _j1 + _k


def map0(old0):
    """0-based index mapping with content verification."""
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
    if src.split("\n")[0].startswith(("# v482 resync", "// v482 resync")):
        print(f"skip {path}（已註記）")
        return
    for old, new, n in subs:
        c = src.count(old)
        assert c == n, f"{path}: {old[:70]!r} count={c} expect={n}"
        src = src.replace(old, new)
    lines = src.split("\n")
    lines.insert(0, note)
    write(path, "\n".join(lines))
    print(f"patched {path}")


NOTE = "# v482 resync：index.html 淨 +12 行（UI482 CSS）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa482/resync482.py。"

# text125: ls[...] 0-based pins
patch("tests/test_text125_static.py", [
    (f"ls[14947]", f"ls[{map0(14947)}]", 1),
    (f"ls[15089]", f"ls[{map0(15089)}]", 1),
    (f"ls[21076]", f"ls[{map0(21076)}]", 1),
], NOTE)

# gift185: newline count
patch("tests/test_gift185_static.py", [
    ("html.count('\\n') == 56208", "html.count('\\n') == 56220", 1),
], NOTE)

# rom159: line_has pins (1-based) + 全佳 idx_lines (0-based)
subs = []
for old1 in (32498, 11944, 33424, 14360, 19224, 33279):
    subs.append((f"line_has({old1},", f"line_has({map1(old1)},", 1))
subs.append((f"idx_lines[32525]", f"idx_lines[{map0(32525)}]", 1))
patch("tests/test_rom159_static.py", subs, NOTE)

# rom176: line(...) 1-based pins
subs = []
for old1 in (10086, 19222, 48565, 48924, 50638, 50830):
    subs.append((f"line({old1})", f"line({map1(old1)})", 2 if old1 == 19222 else 1))
patch("tests/test_rom176_static.py", subs, NOTE)

# tang152: lines()[...] 0-based pins
patch("tests/test_tang152_static.py", [
    (f"lines()[19151]", f"lines()[{map0(19151)}]", 1),
    (f"lines()[19276]", f"lines()[{map0(19276)}]", 1),
], NOTE)

# tang171/173: count + DEF lines[50784]
for f in ("tests/test_tang171_static.py", "tests/test_tang173_static.py"):
    patch(f, [
        ("src.count('\\n') == 56208", "src.count('\\n') == 56220", 1),
        (f"lines[50784]", f"lines[{map0(50784)}]", 1),
    ], NOTE)

# travel114: sets via single-pass dict + DEF/WRAPPER
path = "tests/test_travel114_static.py"
src = read(path)
if not src.split("\n")[0].startswith("# v482 resync"):
    def rewrite_set(src, name):
        m = re.search(name + r" = \{([^}]*)\}", src)
        assert m, name
        nums = [int(x) for x in re.findall(r"\d+", m.group(1))]
        table = {n: map1(n) for n in nums}
        body = re.sub(r"\d+", lambda mm: str(table[int(mm.group(0))]), m.group(1))
        return src[:m.start(1)] + body + src[m.end(1):]
    src = rewrite_set(src, "COUNT_LINES")
    src = rewrite_set(src, "FREE_LINES")
    src = src.replace("DEF_LINE = 50785", f"DEF_LINE = {map1(50785)}", 1)
    src = src.replace("WRAPPER_LINE = 36499", f"WRAPPER_LINE = {map1(36499)}", 1)
    lines = src.split("\n")
    lines.insert(0, NOTE)
    write(path, "\n".join(lines))
    print(f"patched {path}")
else:
    print(f"skip {path}（已註記）")

print("RESYNC482 DONE")
