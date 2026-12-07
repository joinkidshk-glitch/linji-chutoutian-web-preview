#!/usr/bin/env python3
"""v512 resync：index.html 淨 +2 行（v511 56894 → v512 56896）。
插入點（git diff -U0 核實）：
  +2 @新 L5758–5759（F4：bust374 hug 兩規則）
  +1 @新 L30132（F1：atEndInd509 到底判斷行）
  −1 @舊 L8686（F2：board-head392 top 重複規則已刪——L8762 同 selector 同 !important 完全覆蓋，死規則）
  +0 其餘（F2／F3／F5／F6／F7／F8 全部同行改寫，淨 0；F2 註解精簡＋F4／F1 註解精簡不改行數）
另：poster85 字節上限險些爆滿——v512 註解精簡後主檔 5,626,871 字節，離上限 5,626,915 只差 44 字節；下輪極可能要重訂上限，見 NOTES。
釘行按 difflib 映射重寫，內容逐字核實純漂移。只改非註解行（行首可選空白＋# 開頭者唔郁，歷史標籤保留）。
另：總行數鏈追加 ＋v512 +2，== 56894 → == 56896。
注意：兩步 patch 必須串聯（第二步要基於第一步嘅結果，唔好再用原行，否則第一步會被覆蓋——v505 初版即中此招）。
"""
import difflib, os, re, subprocess

ROOT = "/home/hatch/workspace/linji-work512"
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("old lines", len(OLD), "new lines", len(NEW), "net", len(NEW) - len(OLD))
assert len(OLD) - 1 == 56894, f"old \\n count must be 56894, got {len(OLD)-1}"
assert len(NEW) - 1 == 56896, f"new \\n count must be 56896, got {len(NEW)-1}"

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

NOTE = "# v512 resync：index.html 淨 +2 行（v511 56894 → v512 56896）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa512/resync512.py。"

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
for o, frag in [(33163, "v20a159 ROM159 Phase 1"), (12372, "rom159GainAllowed(k)"),
                (34089, "COMMIT48_NODES.CMT_lan_commit"), (14788, "rom159PrepareNode(node)"),
                (19751, "rom159ApplyGiftOverrides()"), (33944, "function rom159SoMeetGate")]:
    verify_pin(o, map1(o), frag)
verify_pin(33191, map1(33191), "查實")
print("rom159 pins verified")

# ---- 2. rom176：line(1-based) ----
patch_code_lines(ROOT + "/tests/test_rom176_static.py", [
    (r"\bline\((\d+)\)", lambda v: map1(v)),
])
for o, frag in [(10514, 'lan:{ id:"lan", name:"藍若曦"'), (19749, "GIFT_REACT = giftReact"),
                (49254, "v20a176 ROM176"), (49613, "function rom176ApplyGiftOverrides()"),
                (51327, "function addLocTalkGiftActs(add, L, npcId)"), (51519, "rom176TryIntercept(id)")]:
    verify_pin(o, map1(o), frag)
print("rom176 pins verified")

# ---- 3. tang152：lines()[0-based]（normaliseTangStub152 兩釘） ----
patch_code_lines(ROOT + "/tests/test_tang152_static.py", [
    (r"lines\(\)\[(\d+)\]", lambda v: map0(v)),
])
verify_pin(19679, map1(19679), "function normaliseTangStub152(pack){")
verify_pin(19804, map1(19804), "try{ normaliseTangStub152(rom2);")
print("tang152 pins verified")

# ---- 4. text125：ls[0-based]（三釘；error-string 診斷數字按 v506 慣例唔郁） ----
patch_code_lines(ROOT + "/tests/test_text125_static.py", [
    (r"\bls\[(\d+)\]", lambda v: map0(v)),
])
verify_pin(15376, map1(15376))
verify_pin(15518, map1(15518))
verify_pin(21618, map1(21618))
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
assert "DEF_LINE = 51474" in src and "WRAPPER_LINE = 37177" in src
src = src.replace("DEF_LINE = 51474", f"DEF_LINE = {map1(51474)}").replace("WRAPPER_LINE = 37177", f"WRAPPER_LINE = {map1(37177)}")
assert OLD[51474 - 1] == NEW[map1(51474) - 1] and "function openLoc(id, opts){" in NEW[map1(51474) - 1]
assert OLD[37177 - 1] == NEW[map1(37177) - 1], f"WRAPPER 非純漂移：{NEW[map1(37177)-1][:120]!r}"
lines = src.split("\n")
lines.insert(0, NOTE)
open(p, "w", encoding="utf-8").write("\n".join(lines))
print("patched travel114 FREE", len(newnums), "COUNT", len(cnums), "DEF", map1(51474), "WRAPPER", map1(37177))

# ---- 6. 總行數＋openLoc DEF 釘（gift185／tang171／tang173） ----
for f in ("test_gift185_static.py", "test_tang171_static.py", "test_tang173_static.py"):
    p = os.path.join(ROOT, "tests", f)
    lines = open(p, encoding="utf-8").read().split("\n")
    hit_total = hit_chain = 0
    for li, ln in enumerate(lines):
        if re.match(r"\s*#", ln):
            continue
        cur = ln
        if "== 56894" in cur:
            cur = cur.replace("== 56894", "== 56896")
            hit_total += 1
        if "＋v511 +10）" in cur and ("總行數" in cur or "零行數漂移" in cur):
            cur = cur.replace("＋v511 +10）", "＋v511 +10＋v512 +2）")
            hit_chain += 1
        lines[li] = cur
    assert hit_total == 1 and hit_chain == 1, f"{f}: total {hit_total} chain {hit_chain}"
    lines.insert(0, NOTE)
    open(p, "w", encoding="utf-8").write("\n".join(lines))
    print("patched", f, "total+chain")
# openLoc DEF 釘（tang171／tang173：lines[51473] 0-based → 1-based 51474 → 新 map1(51474)）
# 第二步串聯：基於已 patch 嘅檔案再改，唔好重讀原檔。
for f in ("test_tang171_static.py", "test_tang173_static.py"):
    p = os.path.join(ROOT, "tests", f)
    src = open(p, encoding="utf-8").read()
    assert "lines[51473]" in src, f
    src = src.replace("lines[51473]", f"lines[{map1(51474) - 1}]")
    open(p, "w", encoding="utf-8").write(src)
    print("patched", f, "DEF pin")
verify_pin(51474, map1(51474), "function openLoc(id, opts){")
# tang173 L5356 檢查用 lines[5509]（0-based；名入面 L5356 係歷史標籤，唔郁）——
# 1-based 5510 → 新行按 difflib 映射改寫（v511 插入點 9462 在 5510 之後，故 v511 行號仍係 5510）。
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

print("RESYNC512 OK")
