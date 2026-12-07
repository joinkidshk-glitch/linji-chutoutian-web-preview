#!/usr/bin/env python3
"""v509 resync：index.html 淨 +31 行（v508 56843 → v509 56874）。
插入點（git diff -U0 核實）：
  +6 @新 L3532–3537（日結底漸隱 CSS 2 行＋自繪捲動指示條 CSS 4 行）
  +2 @新 L9515–9516（.map-me363 任何遮罩下隱藏規則）
  +3 @新 L9901–9903（prestart／quota-locked 收 has-board pin 金光）
  +2 @新 L20561–20562（doneHead418 按組映射，1 行變 3 行）
  +18 @新 L30107–30124（upd493b 自繪捲動指示條 JS）
其餘 hunk 全部同行改寫，淨 0：會場籤行高 14→13、38 措辭刪「今次與你互動的」＋刪逗號、
402 正文刪「試鏡完畢，」、43f 刪「來電內容：」、45c「醫生證明註明」→「醫生證明上寫着」、
CK 傳聞「要係真係拍成」→「真係拍得成嘅話」、人情零值「已還清」→「已償還」、
ID 傳聞語序、rom 綠卡刪 <br>＋balance、E7 backoff 只改 capture 腳本（唔入 index.html）。
釘行按 difflib 映射重寫，內容逐字核實純漂移。只改非註解行（行首可選空白＋# 開頭者唔郁，歷史標籤保留）。
另：總行數鏈追加 ＋v509 +31，== 56843 → == 56874。
注意：以下兩步必須串聯（第二步要基於第一步嘅結果，唔好再用原行 ln，否則第一步會被覆蓋——v505 初版即中此招）。
"""
import difflib, os, re, subprocess

ROOT = "/home/hatch/workspace/linji-work509"
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("old lines", len(OLD), "new lines", len(NEW), "net", len(NEW) - len(OLD))
assert len(OLD) - 1 == 56843, f"old \\n count must be 56843, got {len(OLD)-1}"
assert len(NEW) - 1 == 56874, f"new \\n count must be 56874, got {len(NEW)-1}"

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

NOTE = "# v509 resync：index.html 淨 +31 行（v508 56843 → v509 56874）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa509/resync509.py。"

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
for o, frag in [(33113, "v20a159 ROM159 Phase 1"), (12354, "rom159GainAllowed(k)"),
                (34039, "COMMIT48_NODES.CMT_lan_commit"), (14770, "rom159PrepareNode(node)"),
                (19726, "rom159ApplyGiftOverrides()"), (33894, "function rom159SoMeetGate")]:
    verify_pin(o, map1(o), frag)
verify_pin(33141, map1(33141), "全佳")
print("rom159 pins verified")

# ---- 2. rom176：line(1-based) ----
patch_code_lines(ROOT + "/tests/test_rom176_static.py", [
    (r"\bline\((\d+)\)", lambda v: map1(v)),
])
for o, frag in [(10496, 'lan:{ id:"lan", name:"藍若曦"'), (19724, "GIFT_REACT = giftReact"),
                (49203, "v20a176 ROM176"), (49562, "function rom176ApplyGiftOverrides()"),
                (51276, "function addLocTalkGiftActs(add, L, npcId)"), (51468, "rom176TryIntercept(id)")]:
    verify_pin(o, map1(o), frag)
print("rom176 pins verified")

# ---- 3. tang152：lines()[0-based]（normaliseTangStub152 兩釘） ----
patch_code_lines(ROOT + "/tests/test_tang152_static.py", [
    (r"lines\(\)\[(\d+)\]", lambda v: map0(v)),
])
verify_pin(19654, map1(19654), "function normaliseTangStub152(pack){")
verify_pin(19779, map1(19779), "try{ normaliseTangStub152(rom2);")
print("tang152 pins verified")

# ---- 4. text125：ls[0-based]（三釘；error-string 診斷數字按 v506 慣例唔郁） ----
patch_code_lines(ROOT + "/tests/test_text125_static.py", [
    (r"\bls\[(\d+)\]", lambda v: map0(v)),
])
verify_pin(15358, map1(15358))
verify_pin(15500, map1(15500))
verify_pin(21591, map1(21591))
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
assert "DEF_LINE = 51423" in src and "WRAPPER_LINE = 37126" in src
src = src.replace("DEF_LINE = 51423", f"DEF_LINE = {map1(51423)}").replace("WRAPPER_LINE = 37126", f"WRAPPER_LINE = {map1(37126)}")
assert OLD[51423 - 1] == NEW[map1(51423) - 1] and "function openLoc(id, opts){" in NEW[map1(51423) - 1]
assert OLD[37126 - 1] == NEW[map1(37126) - 1], f"WRAPPER 非純漂移：{NEW[map1(37126)-1][:120]!r}"
lines = src.split("\n")
lines.insert(0, NOTE)
open(p, "w", encoding="utf-8").write("\n".join(lines))
print("patched travel114 FREE", len(newnums), "COUNT", len(cnums), "DEF", map1(51423), "WRAPPER", map1(37126))

# ---- 6. 總行數＋openLoc DEF 釘（gift185／tang171／tang173） ----
for f in ("test_gift185_static.py", "test_tang171_static.py", "test_tang173_static.py"):
    p = os.path.join(ROOT, "tests", f)
    lines = open(p, encoding="utf-8").read().split("\n")
    hit_total = hit_chain = 0
    for li, ln in enumerate(lines):
        if re.match(r"\s*#", ln):
            continue
        cur = ln
        if "== 56843" in cur:
            cur = cur.replace("== 56843", "== 56874")
            hit_total += 1
        if "＋v508 +4＋v508fix +1）" in cur and ("總行數" in cur or "零行數漂移" in cur):
            cur = cur.replace("＋v508 +4＋v508fix +1）", "＋v508 +4＋v508fix +1＋v509 +31）")
            hit_chain += 1
        lines[li] = cur
    assert hit_total == 1 and hit_chain == 1, f"{f}: total {hit_total} chain {hit_chain}"
    lines.insert(0, NOTE)
    open(p, "w", encoding="utf-8").write("\n".join(lines))
    print("patched", f, "total+chain")
# openLoc DEF 釘（tang171／tang173：lines[51422] 0-based → 1-based 51423 → 新 map1(51423)）
for f in ("test_tang171_static.py", "test_tang173_static.py"):
    p = os.path.join(ROOT, "tests", f)
    src = open(p, encoding="utf-8").read()
    assert "lines[51422]" in src, f
    src = src.replace("lines[51422]", f"lines[{map1(51423) - 1}]")
    open(p, "w", encoding="utf-8").write(src)
    print("patched", f, "DEF pin")
verify_pin(51423, map1(51423), "function openLoc(id, opts){")
# tang173 L5356 檢查用 lines[5500]（0-based；名入面 L5356 係歷史標籤，唔郁）——
# 今輪第一插入點喺 L3532（舊 5501 行之前），5501→新行有漂移，按 difflib 映射改寫。
p = ROOT + "/tests/test_tang173_static.py"
src = open(p, encoding="utf-8").read()
assert src.count("lines[5500]") == 8, f"tang173 L5356 occurrences: {src.count('lines[5500]')}"
src = src.replace("lines[5500]", f"lines[{map1(5501) - 1}]")
open(p, "w", encoding="utf-8").write(src)
verify_pin(5501, map1(5501), "loc-acts-more171::after")
print("tang173 L5356 pin verified")

print("RESYNC509 OK")
