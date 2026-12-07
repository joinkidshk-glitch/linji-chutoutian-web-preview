#!/usr/bin/env python3
"""v508 fix-round resync：index.html 淨 +1 行（第一輪 resync 後 56842 → 現時 56843）。
唯一淨插入點（git diff -U0 核實）：+1 @新 L9116（cost-note476 加深加粗規則，fix round）。
其餘 fix-round 改動全部同行改寫，淨 0：favorLine 零筆次行刪→還原（同行）、
trainHint「報名即佔用今日行程」（同行）、rumor .sub margin 6→10px（同行）、
E1 傳聞註解、wf4 註解、.e375-sub488 span 規則刪→還原（淨 0）。
所以釘行映射好簡單：56842 態數值 N，N<=9115 不變，N>=9116 加 1。
0-based 索引同理：idx<=9114 不變，idx>=9115 加 1。
內容逐字核實：移位後新行須含預期錨點（純漂移），否則斷言停低。
總行數鏈追加 ＋v508fix +1，== 56842 → == 56843。
"""
import os, re

ROOT = "/home/hatch/workspace/linji-work508"
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("new lines", len(NEW) - 1)
assert len(NEW) - 1 == 56843, f"new \\n count must be 56843, got {len(NEW)-1}"

def shift1(v):
    """1-based 56842 態行號 → 現時行號。"""
    return v + 1 if v >= 9116 else v

def shift0(v):
    """0-based 56842 態索引 → 現時索引。"""
    return v + 1 if v >= 9115 else v

NOTE = "# v508 fix-round resync：index.html 淨 +1 行（56842 → 56843，唯一插入點 L9116 cost-note 規則）；釘行 N>=9116 加 1，N<=9115 不變，內容逐字核實純漂移；見 qa508/resync508b.py。"

def patch_code_lines(path, patterns):
    lines = open(path, encoding="utf-8").read().split("\n")
    changed = 0
    for li, ln in enumerate(lines):
        if re.match(r"\s*#", ln):
            continue
        out = ln
        for pat, fn in patterns:
            def sub(m):
                nonlocal changed
                v = int(m.group(1))
                nv = fn(v)
                changed += 1
                return m.group(0).replace(m.group(1), str(nv))
            out = re.sub(pat, sub, out)
        lines[li] = out
    lines.insert(0, NOTE)
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    print("patched", path, "pins:", changed)

def verify_line(n1, frag):
    ln = NEW[n1 - 1]
    assert frag in ln, f"line {n1} 欠錨點 {frag!r}：{ln[:160]!r}"
    return n1

# ---- 1. rom159 ----
patch_code_lines(ROOT + "/tests/test_rom159_static.py", [
    (r"line_has\((\d+),", lambda v: shift1(v)),
    (r"idx_lines\[(\d+)\]", lambda v: shift0(v)),
])
for n, frag in [(33113, "v20a159 ROM159 Phase 1"), (12354, "rom159GainAllowed(k)"),
                (34039, "COMMIT48_NODES.CMT_lan_commit"), (14770, "rom159PrepareNode(node)"),
                (19726, "rom159ApplyGiftOverrides()"), (33894, "function rom159SoMeetGate")]:
    verify_line(n, frag)
verify_line(33141, "全佳")
print("rom159 pins verified")

# ---- 2. rom176 ----
patch_code_lines(ROOT + "/tests/test_rom176_static.py", [
    (r"\bline\((\d+)\)", lambda v: shift1(v)),
])
for n, frag in [(10496, 'lan:{ id:"lan", name:"藍若曦'), (19724, "GIFT_REACT = giftReact"),
                (49203, "v20a176 ROM176"), (49562, "function rom176ApplyGiftOverrides()"),
                (51276, "function addLocTalkGiftActs(add, L, npcId)"), (51468, "rom176TryIntercept(id)")]:
    verify_line(n, frag)
print("rom176 pins verified")

# ---- 3. tang152 ----
patch_code_lines(ROOT + "/tests/test_tang152_static.py", [
    (r"lines\(\)\[(\d+)\]", lambda v: shift0(v)),
])
verify_line(19654, "function normaliseTangStub152(pack){")
verify_line(19779, "try{ normaliseTangStub152(rom2);")
print("tang152 pins verified")

# ---- 4. text125 ----
patch_code_lines(ROOT + "/tests/test_text125_static.py", [
    (r"\bls\[(\d+)\]", lambda v: shift0(v)),
])
verify_line(15358, "FALLBACK")
verify_line(15500, "FALLBACK")
verify_line(21591, 'if(typeof b.text === "string" && b.text){')
print("text125 pins verified")

# ---- 5. travel114 ----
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

# ---- 6. 總行數＋openLoc DEF 釘（gift185／tang171／tang173） ----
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
print("RESYNC508B OK")
