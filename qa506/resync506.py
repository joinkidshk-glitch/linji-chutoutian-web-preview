#!/usr/bin/env python3
"""v506 resync：index.html 淨 +19 行（v505 56817 → v506 56836）。
插入／刪除點（git diff -U0 核實）：
  +11 @舊 L9958 後（v506 集中修復 CSS block）
  舊 L10418 一行改寫（loc desc 民生唱片行→香江唱片），淨 0
  舊 L15766–15767 兩行 → 新六行（rom nextHtml 分行＋face506），淨 +4
  +1 @舊 L15789 後（rom_be_tail 選擇行註解）
  舊 L15792 一行改寫（rom_be_tail 選擇行分行），淨 0
  +1 @舊 L18403 後（e7Note506 const 定義）
  +1 @舊 L18411 後（e7Note506 引用）
  舊 L18418–18420 三行 → 新一行（inline E7 結算說明移走），淨 −2
  舊 L24193 一行改寫（stamina 行重構＋cn-stamina-main506 span），淨 0
  舊 L29087 一行 → 新兩行（paintBar sick506＋quota span），淨 +1
  舊 L51500 一行改寫（loc-desc setter esc59＋keep452 span），淨 0
  +1 @舊 L51559 後（loc-who multi toggle）
  +1 @舊 L51830 後（loc-who multi toggle——同上，兩處）
  舊 L52415 一行改寫（train35 partner keep452 span），淨 0
淨 +19（30 insertions − 11 deletions）。釘行按 difflib 映射重寫，內容逐字核實純漂移。
只改非註解行（行首可選空白＋# 開頭者唔郁，歷史標籤保留）。
另：ux68 loc-desc setter 字串更新（v506 setter 改 innerHTML＋esc59＋keep452 span，desc 仍由 L.desc 數據驅動，標題獨立設定——意圖不變，只係代碼形式改咗）；
總行數鏈追加 ＋v506 +19，== 56817 → == 56836。
"""
import difflib, os, re, subprocess

ROOT = "/home/hatch/workspace/linji-work506"
OLD = subprocess.run(["git", "show", "main:index.html"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("old lines", len(OLD), "new lines", len(NEW), "net", len(NEW) - len(OLD))
assert len(OLD) - 1 == 56817, f"old \\n count must be 56817, got {len(OLD)-1}"
assert len(NEW) - 1 == 56836, f"new \\n count must be 56836, got {len(NEW)-1}"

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

NOTE = "# v506 resync：index.html 淨 +19 行（v505 56817 → v506 56836）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa506/resync506.py。"
PAT = re.compile(r"(ls\[|lines\(\)\[|lines\[|idx_lines\[)(\d+)(\])|(line_has\(|line\(|DEF_LINE = |WRAPPER_LINE = )(\d+)")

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
for o, frag in [(33090, "v20a159 ROM159 Phase 1"), (12338, "rom159GainAllowed(k)"),
                (34016, "COMMIT48_NODES.CMT_lan_commit"), (14754, "rom159PrepareNode(node)"),
                (19704, "rom159ApplyGiftOverrides()"), (33871, "function rom159SoMeetGate")]:
    verify_pin(o, map1(o), frag)
print("rom159 pins verified")

# ---- 2. rom176：line(1-based) ----
patch_code_lines(ROOT + "/tests/test_rom176_static.py", [
    (r"\bline\((\d+)\)", lambda v: map1(v)),
])
for o, frag in [(10480, 'lan:{ id:"lan", name:"藍若曦"'), (19702, "GIFT_REACT = giftReact"),
                (49179, "v20a176 ROM176"), (49538, "function rom176ApplyGiftOverrides()"),
                (51252, "function addLocTalkGiftActs(add, L, npcId)"), (51444, "rom176TryIntercept(id)")]:
    verify_pin(o, map1(o), frag)
print("rom176 pins verified")

# ---- 3. tang152：lines()[0-based]（全部，含 HELD／normalise 兩釘） ----
patch_code_lines(ROOT + "/tests/test_tang152_static.py", [
    (r"lines\(\)\[(\d+)\]", lambda v: map0(v)),
])
verify_pin(19632, map1(19632), "function normaliseTangStub152(pack){")
verify_pin(19757, map1(19757), "try{ normaliseTangStub152(rom2);")
print("tang152 pins verified")

# ---- 4. text125：ls[0-based] ----
patch_code_lines(ROOT + "/tests/test_text125_static.py", [
    (r"\bls\[(\d+)\]", lambda v: map0(v)),
])
verify_pin(15342, map1(15342))
verify_pin(15484, map1(15484))
verify_pin(21569, map1(21569))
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
assert "DEF_LINE = 51399" in src and "WRAPPER_LINE = 37103" in src
src = src.replace("DEF_LINE = 51399", f"DEF_LINE = {map1(51399)}").replace("WRAPPER_LINE = 37103", f"WRAPPER_LINE = {map1(37103)}")
assert OLD[51399 - 1] == NEW[map1(51399) - 1] and "function openLoc(id, opts){" in NEW[map1(51399) - 1]
assert OLD[37103 - 1] == NEW[map1(37103) - 1], f"WRAPPER 非純漂移：{NEW[map1(37103)-1][:120]!r}"
lines = src.split("\n")
lines.insert(0, NOTE)
open(p, "w", encoding="utf-8").write("\n".join(lines))
print("patched travel114 FREE", len(newnums), "COUNT", len(cnums), "DEF", map1(51399), "WRAPPER", map1(37103))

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
        if "== 56817" in cur:
            cur = cur.replace("== 56817", "== 56836")
            hit_total += 1
        if "＋v505 +11）" in cur and ("總行數" in cur or "零行數漂移" in cur):
            cur = cur.replace("＋v505 +11）", "＋v505 +11＋v506 +19）")
            hit_chain += 1
        lines[li] = cur
    assert hit_total == 1 and hit_chain == 1, f"{f}: total {hit_total} chain {hit_chain}"
    lines.insert(0, NOTE)
    open(p, "w", encoding="utf-8").write("\n".join(lines))
    print("patched", f, "total+chain")
# openLoc DEF 釘（tang171／tang173：lines[51398] 0-based → 1-based 51399 → 新 51416）
for f in ("test_tang171_static.py", "test_tang173_static.py"):
    p = os.path.join(ROOT, "tests", f)
    src = open(p, encoding="utf-8").read()
    assert "lines[51398]" in src, f
    src = src.replace("lines[51398]", f"lines[{map1(51399) - 1}]")
    open(p, "w", encoding="utf-8").write(src)
    print("patched", f, "DEF pin")
verify_pin(51399, map1(51399), "function openLoc(id, opts){")
# tang173 L5356 檢查用 lines[5499]（0-based；名入面 L5356 係歷史標籤，唔郁）
p = os.path.join(ROOT, "tests", "test_tang173_static.py")
src = open(p, encoding="utf-8").read()
assert "lines[5499]" in src
src = src.replace("lines[5499]", f"lines[{map1(5500) - 1}]")
open(p, "w", encoding="utf-8").write(src)
verify_pin(5500, map1(5500), "loc-acts-more171::after")
print("patched tang173 L5356 pin")

# ---- 7. ux68：loc-desc setter 字串更新 ----
# v506 setter 由 textContent = L.desc 改為 innerHTML = esc59(L.desc).replace(香江唱片→keep452 span)；
# desc 仍由 L.desc 數據驅動（唔係 hardcode），標題仍獨立設定——測試意圖不變，只係代碼形式改咗。
p = os.path.join(ROOT, "tests", "test_ux68_static.py")
src = open(p, encoding="utf-8").read()
old_str = '\'document.getElementById("loc-desc").textContent = L.desc||""\' in src'
assert old_str in src, "ux68 setter string not found"
new_str = '\'document.getElementById("loc-desc").innerHTML = esc59(L.desc||"")\' in src'
src = src.replace(old_str, new_str)
lines = src.split("\n")
lines.insert(0, "# v506 resync：loc-desc setter 由 textContent 改 innerHTML＋esc59＋keep452 span（店名整組不拆行）；desc 仍由 L.desc 數據驅動，標題獨立設定，測試意圖不變。")
open(p, "w", encoding="utf-8").write("\n".join(lines))
print("patched test_ux68_static.py setter")

print("RESYNC506 OK")
