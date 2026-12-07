#!/usr/bin/env python3
"""v508 fix-round resync 續：travel114＋總行數鏈＋DEF 釘（rom159／rom176／tang152／text125 已由 resync508b.py 修好並逐個 PASS，呢度只做剩低三項）。"""
import os, re

ROOT = "/home/hatch/workspace/linji-work508"
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(NEW) - 1 == 56843, f"new \\n count must be 56843, got {len(NEW)-1}"

def shift1(v):
    return v + 1 if v >= 9116 else v

NOTE = "# v508 fix-round resync：index.html 淨 +1 行（56842 → 56843，唯一插入點 L9116 cost-note 規則）；釘行 N>=9116 加 1，N<=9115 不變，內容逐字核實純漂移；見 qa508/resync508b.py。"

def verify_line(n1, frag):
    ln = NEW[n1 - 1]
    assert frag in ln, f"line {n1} 欠錨點 {frag!r}：{ln[:160]!r}"
    return n1

# ---- travel114 ----
p = ROOT + "/tests/test_travel114_static.py"
src = open(p, encoding="utf-8").read()
m = re.search(r"FREE_LINES = \{([^}]*)\}", src)
nums = [int(x) for x in m.group(1).split(",")]
newnums = [shift1(n) for n in nums]
for n in newnums:
    assert "travelFree:true" in NEW[n - 1] or "openLoc" in NEW[n - 1], f"travel114 FREE line {n}: {NEW[n-1][:120]!r}"
src = src[:m.start(1)] + ", ".join(str(n) for n in newnums) + src[m.end(1):]
m2 = re.search(r"COUNT_LINES = \{([^}]*)\}", src)
cnums = [shift1(int(x)) for x in m2.group(1).split(",")]
for n in cnums:
    assert "openLoc" in NEW[n - 1], f"travel114 COUNT line {n}"
src = src[:m2.start(1)] + ", ".join(str(n) for n in cnums) + src[m2.end(1):]
assert "DEF_LINE = 51422" in src and "WRAPPER_LINE = 37125" in src
src = src.replace("DEF_LINE = 51422", f"DEF_LINE = {shift1(51422)}").replace("WRAPPER_LINE = 37125", f"WRAPPER_LINE = {shift1(37125)}")
assert "function openLoc(id, opts){" in NEW[shift1(51422) - 1]
lines = src.split("\n")
lines.insert(0, NOTE)
open(p, "w", encoding="utf-8").write("\n".join(lines))
print("patched travel114 FREE", len(newnums), "COUNT", len(cnums), "DEF", shift1(51422), "WRAPPER", shift1(37125))

# ---- 總行數＋openLoc DEF 釘（gift185／tang171／tang173） ----
for f in ("test_gift185_static.py", "test_tang171_static.py", "test_tang173_static.py"):
    p = os.path.join(ROOT, "tests", f)
    lines = open(p, encoding="utf-8").read().split("\n")
    hit_total = hit_chain = 0
    for li, ln in enumerate(lines):
        if re.match(r"\s*#", ln):
            continue
        cur = ln
        if "== 56842" in cur:
            cur = cur.replace("== 56842", "== 56843")
            hit_total += 1
        if "＋v508 +4）" in cur and ("總行數" in cur or "零行數漂移" in cur):
            cur = cur.replace("＋v508 +4）", "＋v508 +4＋v508fix +1）")
            hit_chain += 1
        lines[li] = cur
    assert hit_total == 1 and hit_chain == 1, f"{f}: total {hit_total} chain {hit_chain}"
    lines.insert(0, NOTE)
    open(p, "w", encoding="utf-8").write("\n".join(lines))
    print("patched", f, "total+chain")
for f in ("test_tang171_static.py", "test_tang173_static.py"):
    p = os.path.join(ROOT, "tests", f)
    src = open(p, encoding="utf-8").read()
    assert "lines[51421]" in src, f
    src = src.replace("lines[51421]", f"lines[{shift1(51422) - 1}]")
    open(p, "w", encoding="utf-8").write(src)
    print("patched", f, "DEF pin")
verify_line(shift1(51422), "function openLoc(id, opts){")
print("RESYNC508C OK")
