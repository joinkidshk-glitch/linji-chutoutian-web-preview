#!/usr/bin/env python3
"""v513 resync b：index.html 淨 +5 行（v512 56896 → v513 56901）。
本輪完整版（resync513 只做到 F1–F10 嘅 +1，fix round 1／2 再加 +4，舊腳本唔可重跑故另開此版）。
插入／刪除點（git diff -U0 核實）：
  +1 @新 L8139（F10：board-menu429 靜態選單公式連結收窄規則）
  +1 @新 L9896（F9：rec_wanchai 簡介框 160px 規則）
  −1 @舊 L10727（F6：服裝店頂部提示句已刪）
  +0 其餘（F1／F2／F3／F4／F5／F7／F8 全部同行改寫，淨 0；F8 兩註解因 LOCFULL120 9000 字元窗已刪——見下）
另：F8 註解險些推爆 locfull120 測試——該測試用 9000 字元窗切 LOCFULL120 段，
兩註解共 74 字元將窗尾 nobg 規則「text-shadow:none」推出窗外（v512 餘 29 字元，v513 變 −45 字元），
已刪兩註解（NOTES 有記錄；v20a169 B2 註解本身已警告長註解會推走窗尾規則）。主檔現 5,628,274 字節，
poster85 新上限 5,726,915（F0），headroom 98,641 字節。
釘行按 difflib 映射重寫，內容逐字核實純漂移。只改非註解行（行首可選空白＋# 開頭者唔郁，歷史標籤保留）。
另：總行數鏈追加 ＋v513 +1，== 56896 → == 56897。
注意：兩步 patch 必須串聯（第二步要基於第一步嘅結果，唔好再用原行，否則第一步會被覆蓋——v505 初版即中此招）。
"""
import difflib, os, re, subprocess

ROOT = "/home/hatch/workspace/linji-work513"
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("old lines", len(OLD), "new lines", len(NEW), "net", len(NEW) - len(OLD))
assert len(OLD) - 1 == 56896, f"old \\n count must be 56896, got {len(OLD)-1}"
assert len(NEW) - 1 == 56901, f"new \\n count must be 56901, got {len(NEW)-1}"

_sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for tag, i1, i2, j1, j2 in _sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            _map[i1 + k] = j1 + k

def map0(o):
    n = _map.get(o)
    assert n is not None, f"line0 {o} has no difflib map (changed line): {OLD[o][:120]!r}"
    assert OLD[o] == NEW[n], f"line0 {o} drift-verify fail: OLD {OLD[o][:120]!r} NEW {NEW[n][:120]!r}"
    return n

def map1(o):
    return map0(o - 1) + 1

def verify_pin(old_n, new_n, expect=None):
    """old_n/new_n 皆 1-based；舊行內容須與新行內容逐字相同（純漂移）。"""
    o = OLD[old_n - 1]
    n = NEW[new_n - 1]
    assert o == n, f"pin {old_n}->{new_n} 內容唔同（非純漂移）：\nOLD {o[:160]!r}\nNEW {n[:160]!r}"
    if expect is not None:
        assert expect in n, f"pin {new_n} 欠錨點 {expect!r}：{n[:160]!r}"
    return new_n

NOTE = "# v513 resync b：index.html 淨 +5 行（v512 56896 → v513 56901）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa513/resync513b.py。"

def patch_code_lines(path, patterns):
    """patterns：[(regex, fn)]；只改非註解行；fn(old_num)->new_num（用 difflib map）。"""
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

# ---- 1. rom159：line_has(1-based)＋idx_lines[0-based] ----
patch_code_lines(ROOT + "/tests/test_rom159_static.py", [
    (r"line_has\((\d+),", lambda v: map1(v)),
    (r"idx_lines\[(\d+)\]", lambda v: map0(v)),
])
for o, frag in [(33165, "v20a159 ROM159 Phase 1"), (12373, "rom159GainAllowed(k)"),
                (34091, "COMMIT48_NODES.CMT_lan_commit"), (14789, "rom159PrepareNode(node)"),
                (19752, "rom159ApplyGiftOverrides()"), (33946, "function rom159SoMeetGate")]:
    verify_pin(o, map1(o), frag)
verify_pin(33193, map1(33193), "查實")  # idx_lines[33192] 係 0-based，1-based 行號係 33193
print("rom159 pins verified")

# ---- 2. rom176：line(1-based) ----
patch_code_lines(ROOT + "/tests/test_rom176_static.py", [
    (r"\bline\((\d+)\)", lambda v: map1(v)),
])
for o, frag in [(10515, 'lan:{ id:"lan", name:"藍若曦'), (19750, "GIFT_REACT = giftReact"),
                (49256, "v20a176 ROM176"), (49615, "function rom176ApplyGiftOverrides()"),
                (51329, "function addLocTalkGiftActs(add, L, npcId)"), (51521, "rom176TryIntercept(id)")]:
    verify_pin(o, map1(o), frag)
print("rom176 pins verified")

# ---- 3. tang152：lines()[0-based]（normaliseTangStub152 兩釘） ----
patch_code_lines(ROOT + "/tests/test_tang152_static.py", [
    (r"lines\(\)\[(\d+)\]", lambda v: map0(v)),
])
verify_pin(19680, map1(19680), "function normaliseTangStub152(pack){")
verify_pin(19805, map1(19805), "try{ normaliseTangStub152(rom2);")
print("tang152 pins verified")

# ---- 4. text125：ls[0-based]（三釘；error-string 診斷數字按 v506 慣例唔郁） ----
patch_code_lines(ROOT + "/tests/test_text125_static.py", [
    (r"\bls\[(\d+)\]", lambda v: map0(v)),
])
verify_pin(15377, map1(15377))
verify_pin(15519, map1(15519))
verify_pin(21619, map1(21619))
print("text125 pins verified")

# ---- 5. travel114：FREE／COUNT 集＋DEF／WRAPPER ----
p = ROOT + "/tests/test_travel114_static.py"
src = open(p, encoding="utf-8").read()
m = re.search(r"FREE_LINES = \{([^}]*)\}", src)
nums = [int(x) for x in m.group(1).split(",")]
newnums = [map1(n) for n in nums]
for n in newnums:
    assert "travelFree:true" in NEW[n - 1] or "openLoc" in NEW[n - 1], f"travel114 FREE line {n}: {NEW[n-1][:120]!r}"
src = src[:m.start(1)] + ", ".join(str(n) for n in newnums) + src[m.end(1):]
m2 = re.search(r"COUNT_LINES = \{([^}]*)\}", src)
cnums = [map1(int(x)) for x in m2.group(1).split(",")]
for n in cnums:
    assert "openLoc" in NEW[n - 1], f"travel114 COUNT line {n}"
src = src[:m2.start(1)] + ", ".join(str(n) for n in cnums) + src[m2.end(1):]
assert "DEF_LINE = 51476" in src and "WRAPPER_LINE = 37179" in src
src = src.replace("DEF_LINE = 51476", f"DEF_LINE = {map1(51476)}").replace("WRAPPER_LINE = 37179", f"WRAPPER_LINE = {map1(37179)}")
assert OLD[51476 - 1] == NEW[map1(51476) - 1] and "function openLoc(id, opts){" in NEW[map1(51476) - 1]
assert OLD[37179 - 1] == NEW[map1(37179) - 1], f"WRAPPER 非純漂移：{NEW[map1(37179)-1][:120]!r}"
lines = src.split("\n")
lines.insert(0, NOTE)
open(p, "w", encoding="utf-8").write("\n".join(lines))
print("patched travel114 FREE", len(newnums), "COUNT", len(cnums), "DEF", map1(51476), "WRAPPER", map1(37179))

# ---- 6. 總行數＋openLoc DEF 釘（gift185／tang171／tang173） ----
for f in ("test_gift185_static.py", "test_tang171_static.py", "test_tang173_static.py"):
    p = os.path.join(ROOT, "tests", f)
    lines = open(p, encoding="utf-8").read().split("\n")
    hit_total = hit_chain = 0
    for li, ln in enumerate(lines):
        if re.match(r"\s*#", ln):
            continue
        cur = ln
        if "== 56896" in cur:
            cur = cur.replace("== 56896", "== 56901")
            hit_total += 1
        if "＋v512 +2）" in cur and ("總行數" in cur or "零行數漂移" in cur):
            cur = cur.replace("＋v512 +2）", "＋v512 +2＋v513 +5）")
            hit_chain += 1
        lines[li] = cur
    assert hit_total == 1 and hit_chain == 1, f"{f}: total {hit_total} chain {hit_chain}"
    lines.insert(0, NOTE)
    open(p, "w", encoding="utf-8").write("\n".join(lines))
    print("patched", f, "total+chain")
# openLoc DEF 釘（tang171／tang173：lines[51475] 0-based → 1-based 51476 → 新 map1(51476)）
# 第二步串聯：基於已 patch 嘅檔案再改，唔好重讀原檔。
for f in ("test_tang171_static.py", "test_tang173_static.py"):
    p = os.path.join(ROOT, "tests", f)
    src = open(p, "r", encoding="utf-8").read()
    assert "lines[51475]" in src, f
    src = src.replace("lines[51475]", f"lines[{map1(51476) - 1}]")
    open(p, "w", encoding="utf-8").write(src)
    print("patched", f, "DEF pin")
verify_pin(51476, map1(51476), "function openLoc(id, opts){")
# tang173 L5356 檢查用 lines[5509]（0-based；名入面 L5356 係歷史標籤，唔郁）——
# 1-based 5510 → 新行按 difflib 映射改寫（v513 插入點 8138／9895 皆在 5510 之後，故行號不變）。
p = ROOT + "/tests/test_tang173_static.py"
tlines = open(p, encoding="utf-8").read().split("\n")
hit = 0
for li, ln in enumerate(tlines):
    if re.match(r"\s*#", ln):
        continue
    if "lines[5509]" in ln:
        tlines[li] = ln.replace("lines[5509]", f"lines[{map1(5510) - 1}]")
        hit += 1
assert hit == 4, f"tang173 L5356 non-comment occurrences: {hit}"
open(p, "w", encoding="utf-8").write("\n".join(tlines))
verify_pin(5510, map1(5510), "loc-acts-more171::after")
print("tang173 L5356 pin verified")

print("RESYNC513B OK")
