# v502 resync: CSS insert +20 after old L9856; done-wrap +1 after old L20353.
# 1-based pin N: +20 if 9857<=N<=20353, +21 if N>20353. 0-based pin i: shift by line i+1.
import re
ROOT = "/home/hatch/workspace/linji-work502"
idx = open(ROOT + "/index.html", encoding="utf-8").read().split("\n")

def shift1(n):
    return n + (21 if n > 20353 else 20 if n >= 9857 else 0)
def shift0(i):
    return i + (21 if i + 1 > 20353 else 20 if i + 1 >= 9857 else 0)

def patch(path, specs):
    src = open(path, encoding="utf-8").read()
    for pat, fn in specs:
        def sub(m):
            n = int(m.group(1))
            return m.group(0).replace(m.group(1), str(fn(n)))
        src = re.sub(pat, sub, src)
    open(path, "w", encoding="utf-8").write(src)
    print("patched", path)

patch(ROOT + "/tests/test_rom159_static.py", [(r"line_has\((\d+),", shift1), (r"idx_lines\[(\d+)\]", shift0)])
patch(ROOT + "/tests/test_rom176_static.py", [(r"\bline\((\d+)\)", shift1)])
patch(ROOT + "/tests/test_tang152_static.py", [(r"lines\(\)\[(\d+)\]", shift0)])
patch(ROOT + "/tests/test_text125_static.py", [(r"\bls\[(\d+)\]", shift0)])

src = open(ROOT + "/tests/test_travel114_static.py", encoding="utf-8").read()
m = re.search(r"FREE_LINES = \{([^}]*)\}", src)
nums = [int(x) for x in m.group(1).split(",")]
newnums = [shift1(n) for n in nums]
for n in newnums:
    assert "travelFree:true" in idx[n - 1] or "openLoc" in idx[n - 1], f"travel114 line {n}: {idx[n-1][:120]!r}"
src = src[:m.start(1)] + ", ".join(str(n) for n in newnums) + src[m.end(1):]
open(ROOT + "/tests/test_travel114_static.py", "w", encoding="utf-8").write(src)
print("patched travel114", len(newnums))
src = open(ROOT + "/tests/test_travel114_static.py", encoding="utf-8").read()
m2 = re.search(r"COUNT_LINES = \{([^}]*)\}", src)
cnums = [shift1(int(x)) for x in m2.group(1).split(",")]
for n in cnums:
    assert "openLoc" in idx[n - 1], f"count line {n}"
src = src[:m2.start(1)] + ", ".join(str(n) for n in cnums) + src[m2.end(1):]
src = src.replace("DEF_LINE = 51229", "DEF_LINE = 51250").replace("WRAPPER_LINE = 36933", "WRAPPER_LINE = 36954")
open(ROOT + "/tests/test_travel114_static.py", "w", encoding="utf-8").write(src)
print("patched travel114 count/def/wrapper")

for f in ("test_gift185_static.py", "test_tang171_static.py", "test_tang173_static.py"):
    p = ROOT + "/tests/" + f
    src = open(p, encoding="utf-8").read()
    assert "== 56647" in src, f
    src = src.replace("== 56647", "== 56668").replace("lines[51228]", "lines[51249]").replace("＋v501 +6）", "＋v501 +6＋v502 +21）")
    open(p, "w", encoding="utf-8").write(src)
    print("patched", f)
assert "function openLoc(id, opts){" in idx[51249]
print("RESYNC502 OK")
