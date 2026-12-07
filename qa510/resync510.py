#!/usr/bin/env python3
"""v510 resync：index.html 淨 +10 行（v509 56874 → v510 56884）。
插入點（git diff -U0 核實）：
  +1 @新 L3563（指示條 CSS：寬 5→6px 拆行？實為 #mask .scroll-ind509 規則改寫＋新增 board 顯示規則行）
  +2 @新 L3608（小插曲 .gold 規則新增）
  +1 @新 L3625（ff-note508 規則新增）
  +1 @新 L5780、+1 @新 L5788（05 地圖壓暗規則？實為兩處新增行）
  -1 @新 L9799（刪 board ::after 橫帶）
  +1 @新 L9918（訓練片外框貼圖改寫）
  +1 @新 L18451（人情零值合併一行改寫）
  +4 @新 L30102–30105（upd493b F1：boardTall guard＋hint 判空）
  +2 @新 L30113（指示條 board 條件）
  +3 @新 L30127（F6 offsetParent 定位）
  +1 @新 L35858（何生 hint 第三行）
  +1 @新 L50003（便箋 \\n\\n → \\n）
其餘 hunk 全部同行改寫，淨 0。
釘行按 difflib 映射重寫，內容逐字核實純漂移。只改非註解行（行首可選空白＋# 開頭者唔郁，歷史標籤保留）。
另：總行數鏈追加 ＋v510 +10，== 56874 → == 56884。
注意：以下兩步必須串聯（第二步要基於第一步嘅結果，唔好再用原行 ln，否則第一步會被覆蓋——v505 初版即中此招）。
"""
import difflib, os, re, subprocess

ROOT = "/home/hatch/workspace/linji-work510"
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("old lines", len(OLD), "new lines", len(NEW), "net", len(NEW) - len(OLD))
assert len(OLD) - 1 == 56874, f"old \\n count must be 56874, got {len(OLD)-1}"
assert len(NEW) - 1 == 56884, f"new \\n count must be 56884, got {len(NEW)-1}"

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

NOTE = "# v510 resync：index.html 淨 +10 行（v509 56874 → v510 56884）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa510/resync510.py。"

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
for o, frag in [(33144, "v20a159 ROM159 Phase 1"), (12365, "rom159GainAllowed(k)"),
                (34070, "COMMIT48_NODES.CMT_lan_commit"), (14781, "rom159PrepareNode(node)"),
                (19737, "rom159ApplyGiftOverrides()"), (33925, "function rom159SoMeetGate")]:
    verify_pin(o, map1(o), frag)
verify_pin(33172, map1(33172), "全佳")
print("rom159 pins verified")

# ---- 2. rom176：line(1-based) ----
patch_code_lines(ROOT + "/tests/test_rom176_static.py", [
    (r"\bline\((\d+)\)", lambda v: map1(v)),
])
for o, frag in [(10507, 'lan:{ id:"lan", name:"藍若曦"'), (19735, "GIFT_REACT = giftReact"),
                (49234, "v20a176 ROM176"), (49593, "function rom176ApplyGiftOverrides()"),
                (51307, "function addLocTalkGiftActs(add, L, npcId)"), (51499, "rom176TryIntercept(id)")]:
    verify_pin(o, map1(o), frag)
print("rom176 pins verified")

# ---- 3. tang152：lines()[0-based]（normaliseTangStub152 兩釘） ----
patch_code_lines(ROOT + "/tests/test_tang152_static.py", [
    (r"lines\(\)\[(\d+)\]", lambda v: map0(v)),
])
verify_pin(19665, map1(19665), "function normaliseTangStub152(pack){")
verify_pin(19790, map1(19790), "try{ normaliseTangStub152(rom2);")
print("tang152 pins verified")

# ---- 4. text125：ls[0-based]（三釘；error-string 診斷數字按 v506 慣例唔郁） ----
patch_code_lines(ROOT + "/tests/test_text125_static.py", [
    (r"\bls\[(\d+)\]", lambda v: map0(v)),
])
verify_pin(15369, map1(15369))
verify_pin(15511, map1(15511))
verify_pin(21604, map1(21604))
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
assert "DEF_LINE = 51454" in src and "WRAPPER_LINE = 37157" in src
src = src.replace("DEF_LINE = 51454", f"DEF_LINE = {map1(51454)}").replace("WRAPPER_LINE = 37157", f"WRAPPER_LINE = {map1(37157)}")
assert OLD[51454 - 1] == NEW[map1(51454) - 1] and "function openLoc(id, opts){" in NEW[map1(51454) - 1]
assert OLD[37157 - 1] == NEW[map1(37157) - 1], f"WRAPPER 非純漂移：{NEW[map1(37157)-1][:120]!r}"
lines = src.split("\n")
lines.insert(0, NOTE)
open(p, "w", encoding="utf-8").write("\n".join(lines))
print("patched travel114 FREE", len(newnums), "COUNT", len(cnums), "DEF", map1(51454), "WRAPPER", map1(37157))

# ---- 6. 總行數＋openLoc DEF 釘（gift185／tang171／tang173） ----
for f in ("test_gift185_static.py", "test_tang171_static.py", "test_tang173_static.py"):
    p = os.path.join(ROOT, "tests", f)
    lines = open(p, encoding="utf-8").read().split("\n")
    hit_total = hit_chain = 0
    for li, ln in enumerate(lines):
        if re.match(r"\s*#", ln):
            continue
        cur = ln
        if "== 56874" in cur:
            cur = cur.replace("== 56874", "== 56884")
            hit_total += 1
        if "＋v509 +31）" in cur and ("總行數" in cur or "零行數漂移" in cur):
            cur = cur.replace("＋v509 +31）", "＋v509 +31＋v510 +10）")
            hit_chain += 1
        lines[li] = cur
    assert hit_total == 1 and hit_chain == 1, f"{f}: total {hit_total} chain {hit_chain}"
    lines.insert(0, NOTE)
    open(p, "w", encoding="utf-8").write("\n".join(lines))
    print("patched", f, "total+chain")
# openLoc DEF 釘（tang171／tang173：lines[51453] 0-based → 1-based 51454 → 新 map1(51454)）
for f in ("test_tang171_static.py", "test_tang173_static.py"):
    p = os.path.join(ROOT, "tests", f)
    src = open(p, "w", encoding="utf-8").read() if False else open(p, encoding="utf-8").read()
    assert "lines[51453]" in src, f
    src = src.replace("lines[51453]", f"lines[{map1(51454) - 1}]")
    open(p, "w", encoding="utf-8").write(src)
    print("patched", f, "DEF pin")
verify_pin(51454, map1(51454), "function openLoc(id, opts){")
# tang173 L5356 檢查用 lines[5506]（0-based；名入面 L5356 係歷史標籤，唔郁）——
# 1-based 5507 → 新行按 difflib 映射改寫。
p = ROOT + "/tests/test_tang173_static.py"
src = open(p, encoding="utf-8").read()
assert src.count("lines[5506]") == 3, f"tang173 L5356 occurrences: {src.count('lines[5506]')}"
src = src.replace("lines[5506]", f"lines[{map1(5507) - 1}]")
open(p, "w", encoding="utf-8").write(src)
verify_pin(5507, map1(5507), "loc-acts-more171::after")
print("tang173 L5356 pin verified")

print("RESYNC510 OK")
