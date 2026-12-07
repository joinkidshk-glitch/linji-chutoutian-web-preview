# v505 resync：index.html 淨 +11 行（v504 56806 → v505 56817）。
# 插入點（git diff -U0 核實）：
#   +1 @舊 L118 後（.cn-stamina-row505 CSS）
#   +1 @舊 L8233 後（#home-pane-memory #memory-list min-height CSS）
#   +8 @舊 L9948 後（v505 集中修復 CSS block）
#   舊 L18319 一行 → 新兩行（話唔定行尾重罰 +8000＋else-if），其後 +1。
# 1-based 釘行 N 映射：N≤118 +0；119–8233 +1；8234–9948 +2；9949–18318 +10；≥18319 +11。
# 0-based 索引 i 映射 shift1(i+1)。只改非註解行（行首可選空白＋# 開頭者唔郁，歷史標籤保留）；
# 逐釘以 git show main:index.html 舊行內容對新行內容，逐字相同先算純漂移，否則 assert 停低。
# 另：content pack 豁免（E6 相片修復）＋r295 CTA 已於 index.html 還原（見下）。
import re, subprocess

ROOT = "/home/hatch/workspace/linji-work505"
old_txt = subprocess.run(["git", "show", "main:index.html"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
old = old_txt.split("\n")
new = open(ROOT + "/index.html", encoding="utf-8").read().split("\n")
assert old_txt.count("\n") == 56806, "old total must be 56806"
assert open(ROOT + "/index.html", encoding="utf-8").read().count("\n") == 56817, "new total must be 56817"

def shift1(n):
    if n <= 118:
        return 0
    if n <= 8233:
        return 1
    if n <= 9948:
        return 2
    if n <= 18318:
        return 10
    return 11

def shift0(i):
    return shift1(i + 1)

def verify_pin(old_n, new_n, expect=None):
    """old_n/new_n 皆 1-based；舊行內容須與新行內容逐字相同（純漂移）。"""
    o = old[old_n - 1]
    n = new[new_n - 1]
    assert o == n, f"pin {old_n}->{new_n} 內容唔同（非純漂移）：\nOLD {o[:160]!r}\nNEW {n[:160]!r}"
    if expect is not None:
        assert expect in n, f"pin {new_n} 欠錨點 {expect!r}：{n[:160]!r}"
    return new_n

def patch_code_lines(path, patterns):
    """patterns：[(regex, fn)]；只改非註解行；fn(old_num)->new_num。"""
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
                nv = v + fn(v)
                changed += 1
                return m.group(0).replace(m.group(1), str(nv))
            out = re.sub(pat, sub, out)
        lines[li] = out
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    print("patched", path, "pins:", changed)

# ---- 1. rom159：line_has(1-based)＋idx_lines[0-based] ----
patch_code_lines(ROOT + "/tests/test_rom159_static.py", [
    (r"line_has\((\d+),", lambda v: shift1(v)),
    (r"idx_lines\[(\d+)\]", lambda v: shift0(v)),
])
for o, frag in [(33079, "v20a159 ROM159 Phase 1"), (12328, "rom159GainAllowed(k)"),
                (34005, "COMMIT48_NODES.CMT_lan_commit"), (14744, "rom159PrepareNode(node)"),
                (19693, "rom159ApplyGiftOverrides()")]:
    verify_pin(o, o + shift1(o), frag)
verify_pin(33107, 33107 + shift1(33107))  # idx_lines[33106] 0-based → 1-based 33107

# ---- 2. rom176：line(1-based) ----
patch_code_lines(ROOT + "/tests/test_rom176_static.py", [
    (r"\bline\((\d+)\)", lambda v: shift1(v)),
])
for o, frag in [(10470, 'lan:{ id:"lan", name:"藍若曦"'), (19691, "GIFT_REACT = giftReact"),
                (49168, "v20a176 ROM176"), (49527, "function rom176ApplyGiftOverrides()"),
                (51241, "function addLocTalkGiftActs(add, L, npcId)"), (51433, "rom176TryIntercept(id)")]:
    verify_pin(o, o + shift1(o), frag)

# ---- 3. tang152：lines()[0-based]（全部，含 HELD／normalise 兩釘） ----
patch_code_lines(ROOT + "/tests/test_tang152_static.py", [
    (r"lines\(\)\[(\d+)\]", lambda v: shift0(v)),
])
verify_pin(19621, 19621 + shift1(19621), "function normaliseTangStub152(pack){")
verify_pin(19746, 19746 + shift1(19746), "try{ normaliseTangStub152(rom2);")

# ---- 4. text125：ls[0-based] ----
patch_code_lines(ROOT + "/tests/test_text125_static.py", [
    (r"\bls\[(\d+)\]", lambda v: shift0(v)),
])
verify_pin(15332, 15332 + shift1(15332))
verify_pin(15474, 15474 + shift1(15474))
verify_pin(21558, 21558 + shift1(21558))

# ---- 5. travel114：FREE／COUNT 集＋DEF／WRAPPER ----
p = ROOT + "/tests/test_travel114_static.py"
src = open(p, encoding="utf-8").read()
m = re.search(r"FREE_LINES = \{([^}]*)\}", src)
nums = [int(x) for x in m.group(1).split(",")]
newnums = [n + shift1(n) for n in nums]
for n in newnums:
    assert "travelFree:true" in new[n - 1] or "openLoc" in new[n - 1], f"travel114 FREE line {n}: {new[n-1][:120]!r}"
    assert old[n - shift1(n) - 1] == new[n - 1], f"travel114 FREE line {n} 非純漂移"
src = src[:m.start(1)] + ", ".join(str(n) for n in newnums) + src[m.end(1):]
m2 = re.search(r"COUNT_LINES = \{([^}]*)\}", src)
cnums = [int(x) + shift1(int(x)) for x in m2.group(1).split(",")]
for n in cnums:
    assert "openLoc" in new[n - 1], f"travel114 COUNT line {n}"
    assert old[n - shift1(n) - 1] == new[n - 1], f"travel114 COUNT line {n} 非純漂移"
src = src[:m2.start(1)] + ", ".join(str(n) for n in cnums) + src[m2.end(1):]
assert "DEF_LINE = 51388" in src and "WRAPPER_LINE = 37092" in src
src = src.replace("DEF_LINE = 51388", "DEF_LINE = 51399").replace("WRAPPER_LINE = 37092", "WRAPPER_LINE = 37103")
assert old[51388 - 1] == new[51399 - 1] and "function openLoc(id, opts){" in new[51399 - 1]
assert old[37092 - 1] == new[37103 - 1], f"WRAPPER 非純漂移：{new[37103-1][:120]!r}"
open(p, "w", encoding="utf-8").write(src)
print("patched travel114 FREE", len(newnums), "COUNT", len(cnums))

# ---- 6. 總行數＋openLoc DEF 釘＋tang173 L5356（gift185／tang171／tang173） ----
for f in ("test_gift185_static.py", "test_tang171_static.py", "test_tang173_static.py"):
    p = ROOT + "/tests/" + f
    lines = open(p, encoding="utf-8").read().split("\n")
    hit_total = hit_chain = 0
    for li, ln in enumerate(lines):
        if re.match(r"\s*#", ln):
            continue
        # 注意：以下兩步必須串聯（第二步要基於第一步嘅結果，唔好再用原行 ln，否則第一步會被覆蓋——v505 初版即中此招，== 56806 要事後補改）。
        cur = ln
        if '== 56806' in cur:
            cur = cur.replace("== 56806", "== 56817")
            hit_total += 1
        if "＋v503 +30）" in cur and ("總行數" in cur or "零行數漂移" in cur):
            cur = cur.replace("＋v503 +30）", "＋v503 +30＋v504 +108＋v505 +11）")
            hit_chain += 1
        lines[li] = cur
    assert hit_total == 1 and hit_chain == 1, f"{f}: total {hit_total} chain {hit_chain}"
    open(p, "w", encoding="utf-8").write("\n".join(lines))
    print("patched", f, "total+chain")
# openLoc DEF 釘（tang171／tang173：lines[51387] 0-based）
for f in ("test_tang171_static.py", "test_tang173_static.py"):
    p = ROOT + "/tests/" + f
    src = open(p, encoding="utf-8").read()
    assert "lines[51387]" in src, f
    src = src.replace("lines[51387]", "lines[51398]")
    open(p, "w", encoding="utf-8").write(src)
    print("patched", f, "DEF pin")
verify_pin(51388, 51399, "function openLoc(id, opts){")
# tang173 L5356 檢查用 lines[5498]（0-based；名入面 L5356 係歷史標籤，唔郁）
p = ROOT + "/tests/test_tang173_static.py"
src = open(p, encoding="utf-8").read()
assert "lines[5498]" in src
src = src.replace("lines[5498]", "lines[5499]")
open(p, "w", encoding="utf-8").write(src)
verify_pin(5499, 5500, "loc-acts-more171::after")
print("patched tang173 L5356 pin")

# ---- 7. content pack 豁免（E6 相片修復）：3 檔 ----
for f in ("test_aud91fix122_static.py", "test_aud91fix124_static.py", "test_newspaper214_award_static.py"):
    p = ROOT + "/tests/" + f
    src = open(p, encoding="utf-8").read()
    assert "_v468_allowed" in src and "_v505_allowed" not in src, f
    anchor = "    _v468_allowed = {'content/tutorial_zh_HK.json', 'content/SCHEMA_AWARDS_CEREMONY_v1.json', 'content/STUB_AWARDS_CEREMONY_v1.json'}"
    assert anchor in src, f
    add = anchor + "\n    # v505 豁免（UI103 剪報修復，已拍板）：E6 舞獅相片頂部白色空招牌改以樓宇外牆延續（相片像素問題，非 DOM 遮罩）；其餘 key byte-identical。\n    _v505_allowed = {'content/news_images_v82.json'}"
    src = src.replace(anchor, add)
    assert "| _v468_allowed" in src
    src = src.replace("| _v468_allowed", "| _v468_allowed | _v505_allowed")
    open(p, "w", encoding="utf-8").write(src)
    print("patched guard", f)

print("RESYNC505 OK")
