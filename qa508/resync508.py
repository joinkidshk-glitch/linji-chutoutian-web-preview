#!/usr/bin/env python3
"""v508 resync：index.html 淨 +4 行（v507 56838 → v508 56842）。
插入點（git diff -U0 核實）：
  +1 @新 L839（.awd62-caption .keep452 規則：頒獎字幕 keep452）
  +2 @新 L9517–9518（.e375-sub488 padding-bottom 9px＋.e375-grp span.e375-sub488 規則）
  +1 @新 L40974（rem508 const：頒獎剩餘未揭曉數）
其餘 hunk 全部同行改寫，淨 0：paper-hint493 paper-on 對比、ff-note508 標題加粗、
成衣店籤 HTML left 78→68、E1 傳聞「輪到你」、favorLine 兩層寫法、hint468 按 DOM 分提示、
快進 note 空行＋cls、MAP403 成衣店錨點 78→68、paper hint 文字、wf4 註解、
phase419 入圍拍次改空值、caption 入圍名單前綴＋剩餘數、gig_1990_tv_110 角色名（gigs_new.json）。
釘行按 difflib 映射重寫，內容逐字核實純漂移。只改非註解行（行首可選空白＋# 開頭者唔郁，歷史標籤保留）。
另：總行數鏈追加 ＋v508 +4，== 56838 → == 56842。
ux68 成衣店籤係有意改動（錨點＋HTML left 78→68，探針量度右緣讓出飛機左緣約 5px，三視口無碰撞），
spec 由 ('78','7','+','44') 改 ('68','7','+','44')，唔係漂移。
tang173 L5356 行（lines[5499]）今輪有漂移（v507 第一插入點喺 L8825 之後，今輪第一插入點喺 L839 之前），
按 difflib 映射 5500→5501，內容逐字核實。
"""
import difflib, os, re, subprocess

ROOT = "/home/hatch/workspace/linji-work508"
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("old lines", len(OLD), "new lines", len(NEW), "net", len(NEW) - len(OLD))
assert len(OLD) - 1 == 56838, f"old \\n count must be 56838, got {len(OLD)-1}"
assert len(NEW) - 1 == 56842, f"new \\n count must be 56842, got {len(NEW)-1}"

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

NOTE = "# v508 resync：index.html 淨 +4 行（v507 56838 → v508 56842）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa508/resync508.py。"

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
for o, frag in [(33109, "v20a159 ROM159 Phase 1"), (12350, "rom159GainAllowed(k)"),
                (34035, "COMMIT48_NODES.CMT_lan_commit"), (14766, "rom159PrepareNode(node)"),
                (19722, "rom159ApplyGiftOverrides()"), (33890, "function rom159SoMeetGate")]:
    verify_pin(o, map1(o), frag)
verify_pin(33137, map1(33137), "全佳")
print("rom159 pins verified")

# ---- 2. rom176：line(1-based) ----
patch_code_lines(ROOT + "/tests/test_rom176_static.py", [
    (r"\bline\((\d+)\)", lambda v: map1(v)),
])
for o, frag in [(10492, 'lan:{ id:"lan", name:"藍若曦"'), (19720, "GIFT_REACT = giftReact"),
                (49198, "v20a176 ROM176"), (49557, "function rom176ApplyGiftOverrides()"),
                (51271, "function addLocTalkGiftActs(add, L, npcId)"), (51463, "rom176TryIntercept(id)")]:
    verify_pin(o, map1(o), frag)
print("rom176 pins verified")

# ---- 3. tang152：lines()[0-based]（normaliseTangStub152 兩釘） ----
patch_code_lines(ROOT + "/tests/test_tang152_static.py", [
    (r"lines\(\)\[(\d+)\]", lambda v: map0(v)),
])
verify_pin(19650, map1(19650), "function normaliseTangStub152(pack){")
verify_pin(19775, map1(19775), "try{ normaliseTangStub152(rom2);")
print("tang152 pins verified")

# ---- 4. text125：ls[0-based]（三釘；error-string 診斷數字按 v506 慣例唔郁） ----
patch_code_lines(ROOT + "/tests/test_text125_static.py", [
    (r"\bls\[(\d+)\]", lambda v: map0(v)),
])
verify_pin(15354, map1(15354))
verify_pin(15496, map1(15496))
verify_pin(21587, map1(21587))
print("text125 pins verified")

# ---- 5. travel114：FREE／COUNT 集＋DEF／WRAPPER ----
p = ROOT + "/tests/test_travel114_static.py"
src = open(p, encoding="utf-8").read()
m = re.search(r"FREE_LINES = \{([^}]*)\}", src)
nums = [int(x) for x in m.group(1).split(",")]
newnums = [map1(n) for n in nums]
for n in newnums:
    # map1 已斷言 OLD 舊行與 NEW 新行內容逐字相同（純漂移）；呢度只核實新行係 FREE 類呼叫點
    assert "travelFree:true" in NEW[n - 1] or "openLoc" in NEW[n - 1], f"travel114 FREE line {n}: {NEW[n-1][:120]!r}"
src = src[:m.start(1)] + ", ".join(str(n) for n in newnums) + src[m.end(1):]
m2 = re.search(r"COUNT_LINES = \{([^}]*)\}", src)
cnums = [map1(int(x)) for x in m2.group(1).split(",")]
for n in cnums:
    assert "openLoc" in NEW[n - 1], f"travel114 COUNT line {n}"
src = src[:m2.start(1)] + ", ".join(str(n) for n in cnums) + src[m2.end(1):]
assert "DEF_LINE = 51418" in src and "WRAPPER_LINE = 37122" in src
src = src.replace("DEF_LINE = 51418", f"DEF_LINE = {map1(51418)}").replace("WRAPPER_LINE = 37122", f"WRAPPER_LINE = {map1(37122)}")
assert OLD[51418 - 1] == NEW[map1(51418) - 1] and "function openLoc(id, opts){" in NEW[map1(51418) - 1]
assert OLD[37122 - 1] == NEW[map1(37122) - 1], f"WRAPPER 非純漂移：{NEW[map1(37122)-1][:120]!r}"
lines = src.split("\n")
lines.insert(0, NOTE)
open(p, "w", encoding="utf-8").write("\n".join(lines))
print("patched travel114 FREE", len(newnums), "COUNT", len(cnums), "DEF", map1(51418), "WRAPPER", map1(37122))

# ---- 6. 總行數＋openLoc DEF 釘（gift185／tang171／tang173） ----
# 注意：以下兩步必須串聯（第二步要基於第一步嘅結果，唔好再用原行 ln，否則第一步會被覆蓋——v505 初版即中此招）。
for f in ("test_gift185_static.py", "test_tang171_static.py", "test_tang173_static.py"):
    p = os.path.join(ROOT, "tests", f)
    lines = open(p, encoding="utf-8").read().split("\n")
    hit_total = hit_chain = 0
    for li, ln in enumerate(lines):
        if re.match(r"\s*#", ln):
            continue
        cur = ln
        if "== 56838" in cur:
            cur = cur.replace("== 56838", "== 56842")
            hit_total += 1
        if "＋v507 +2）" in cur and ("總行數" in cur or "零行數漂移" in cur):
            cur = cur.replace("＋v507 +2）", "＋v507 +2＋v508 +4）")
            hit_chain += 1
        lines[li] = cur
    assert hit_total == 1 and hit_chain == 1, f"{f}: total {hit_total} chain {hit_chain}"
    lines.insert(0, NOTE)
    open(p, "w", encoding="utf-8").write("\n".join(lines))
    print("patched", f, "total+chain")
# openLoc DEF 釘（tang171／tang173：lines[51417] 0-based → 1-based 51418 → 新 map1(51418)）
for f in ("test_tang171_static.py", "test_tang173_static.py"):
    p = os.path.join(ROOT, "tests", f)
    src = open(p, encoding="utf-8").read()
    assert "lines[51417]" in src, f
    src = src.replace("lines[51417]", f"lines[{map1(51418) - 1}]")
    open(p, "w", encoding="utf-8").write(src)
    print("patched", f, "DEF pin")
verify_pin(51418, map1(51418), "function openLoc(id, opts){")
# tang173 L5356 檢查用 lines[5499]（0-based；名入面 L5356 係歷史標籤，唔郁）——
# 今輪第一插入點喺 L839（舊 5500 行之前），5500→5501 有漂移，按 difflib 映射改寫。
p = ROOT + "/tests/test_tang173_static.py"
src = open(p, encoding="utf-8").read()
assert src.count("lines[5499]") == 8, f"tang173 L5356 occurrences: {src.count('lines[5499]')}"  # L254×2／L256×2／L257×2／L258×2，全部係 code，唔係註解
src = src.replace("lines[5499]", f"lines[{map1(5500) - 1}]")
open(p, "w", encoding="utf-8").write(src)
verify_pin(5500, map1(5500), "loc-acts-more171::after")
print("tang173 L5356 pin verified (drift +1)")

# ---- 7. ux68：成衣店籤有意改動（spec 78→68，探針量度核實） ----
p = ROOT + "/tests/test_ux68_static.py"
src = open(p, encoding="utf-8").read()
assert "'花園街成衣店': ('78', '7', '+', '44')" in src
# 實量核實：HTML 靜態 div 而家係 left:68%
import re as _re
_m = _re.search(r'<div class="mn68" style="left:([0-9.]+)%;top:calc\(7% \+ 44px\)">花園街成衣店</div>', NEW and "\n".join(NEW))
assert _m and _m.group(1) == "68", f"ux68 成衣店實量唔係 68%：{_m.group(1) if _m else None}"
src = src.replace("'花園街成衣店': ('78', '7', '+', '44'), '阿偉屋企': ('13', '8', '+', '34'),",
                  "    # v508 UI106：成衣店錨點＋HTML left 78→68（籤蓋飛機，探針量度右緣讓出飛機左緣約 5px，三視口無碰撞）\n    '花園街成衣店': ('68', '7', '+', '44'), '阿偉屋企': ('13', '8', '+', '34'),")
# 注意：註解唔可以放喺行中（# 之後同一行嘅 '阿偉屋企' 會被註解食走，spec 得返 16 項）；註解要獨立成行。
lines = src.split("\n")
lines.insert(0, NOTE)
open(p, "w", encoding="utf-8").write("\n".join(lines))
print("patched ux68 spec 78->68")

print("RESYNC508 OK")
