#!/usr/bin/env python3
"""v526 E7 resync：index.html 淨 +87 行（58461→58548；共用導航 CSS ＋10／作品牆
篩選＋排序 ＋27／人脈分組 ＋29／剪報年份分組＋跳轉 ＋29，舊行 −8）。
釘行按 difflib 映射重寫，內容逐字核實純漂移；掣數 111→114 係有意圖改動
（作品牆篩選／排序掣模板 ×2＋剪報年份掣模板 ×1，各含一個 <button 字面；
ui142 另由 code 側修：worksWallHtml59 字面由 E7 註解移走，唔改測試）。
單次掃描 dict 查表做替換（唔逐對 re.sub，防重疊 pair 食錨點）。
用法：python3 qa526/resync526_E7.py（OLD 攞 HEAD=160cca13，assert 總行數 58461）。
唔可重跑（patch 會跳過已註記 E7 檔案）。"""
import difflib
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(OLD) - 1 == 58461, len(OLD) - 1
assert len(NEW) - 1 == 58548, len(NEW) - 1

_sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for _tag, _i1, _i2, _j1, _j2 in _sm.get_opcodes():
    if _tag == "equal":
        for _k in range(_i2 - _i1):
            _map[_i1 + _k] = _j1 + _k


def map1(old_1based):
    """1-based 行號映射，斷言舊新行逐字相同。"""
    n = _map.get(old_1based - 1)
    assert n is not None, f"line {old_1based} not in equal blocks"
    assert OLD[old_1based - 1] == NEW[n], f"line {old_1based} content changed"
    return n + 1


def map0(old_0based):
    """0-based 索引映射，斷言舊新行逐字相同。"""
    n = _map.get(old_0based)
    assert n is not None, f"idx {old_0based} not in equal blocks"
    assert OLD[old_0based] == NEW[n], f"idx {old_0based} content changed"
    return n


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def write(path, src):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(src)


def patch(path, subs, note):
    """subs：(old, new, expected_count)；單次掃描 dict 查表，一次過替換。"""
    src = read(path)
    if src.split("\n")[0].startswith("# v526 E7 resync"):
        print(f"skip {path}（已註記 E7）")
        return
    table = {}
    for old, new, n in subs:
        c = src.count(old)
        assert c == n, f"{path}: {old[:70]!r} count={c} expect={n}"
        assert old not in table, f"{path}: duplicate key {old[:40]!r}"
        table[old] = new
    # 最長鍵先，避免某鍵係另一鍵前綴嗰陣短鍵先食
    pat = re.compile("|".join(re.escape(k) for k in
                              sorted(table, key=len, reverse=True)))
    src2 = pat.sub(lambda m: table[m.group(0)], src)
    assert src2 != src, f"{path}: no change applied"
    lines = src2.split("\n")
    lines.insert(0, note)
    write(path, "\n".join(lines))
    print(f"patched {path}")


NOTE = ("# v526 E7 resync：index.html 淨 +87 行（58461→58548；共用導航 CSS ＋10／作品牆"
        "篩選＋排序 ＋27／人脈分組 ＋29／剪報年份分組＋跳轉 ＋29，舊行 −8）；釘行按 difflib"
        " 映射重寫，內容逐字核實純漂移；掣數 111→114 係有意圖改動（作品牆篩選／排序掣模板"
        " ×2＋剪報年份掣模板 ×1）；見 qa526/resync526_E7.py。")

# ---------- rom159：6 個 line_has 釘行＋全佳行 ----------
rom159_pins = [
    (34195, "v20a159 ROM159 Phase 1"),
    (12315, "rom159GainAllowed(k)"),
    (35121, "COMMIT48_NODES.CMT_lan_commit"),
    (14745, "rom159PrepareNode(node)"),
    (19975, "rom159ApplyGiftOverrides()"),
    (34976, "function rom159SoMeetGate"),
]
rom159_subs = []
for old, frag in rom159_pins:
    new = map1(old)
    assert frag in OLD[old - 1], f"rom159 pin {old} frag missing"
    print(f"rom159 {old} -> {new} ({frag[:40]})")
    if new != old:
        rom159_subs.append((f"line_has({old},", f"line_has({new},", 1))
old_quanjia_0 = 34222
new_quanjia_0 = map0(old_quanjia_0)
assert "查實" in OLD[old_quanjia_0], "rom159 全佳行 frag missing"
print(f"rom159 全佳 0-based {old_quanjia_0} -> {new_quanjia_0}")
if new_quanjia_0 != old_quanjia_0:
    rom159_subs.append((f"idx_lines[{old_quanjia_0}]",
                         f"idx_lines[{new_quanjia_0}]", 1))
patch("tests/test_rom159_static.py", rom159_subs, NOTE)

# ---------- rom176：6 個 line() 釘行 ----------
rom176_pins = [
    (10458, 'lan:{ id:"lan", name:"藍若曦"'),
    (19973, "GIFT_REACT = giftReact"),
    (50694, "/* ===== v20a176 ROM176"),
    (51048, "function rom176ApplyGiftOverrides()"),
    (52772, "function addLocTalkGiftActs(add, L, npcId)"),
    (52987, "rom176TryIntercept(id)"),
]
rom176_subs = []
for old, frag in rom176_pins:
    new = map1(old)
    assert frag in OLD[old - 1], f"rom176 pin {old} frag missing"
    print(f"rom176 {old} -> {new} ({frag[:40]})")
    if new != old:
        # line(19973) 出現兩次（同一斷言兩個 in 檢查），其餘各一次
        rom176_subs.append((f"line({old})", f"line({new})", 2 if old == 19973 else 1))
patch("tests/test_rom176_static.py", rom176_subs, NOTE)

# ---------- travel114：COUNT／FREE／DEF／WRAPPER ----------
count_old = [20562, 24832, 24948, 28033, 29542, 30666, 30669, 30700, 37519,
             56756, 56965, 57133, 57154]
free_old = [10689, 10690, 12291, 19359, 19360, 19372, 19373, 19384, 19385,
            19480, 33343, 34797, 34798, 34888, 37279, 37312, 50449, 50586,
            50685, 50890, 50930, 51005, 51007, 51010, 51037, 51846, 51867,
            52735, 52817, 52881, 52882, 53249, 53279, 53316, 53479, 53484,
            54639, 56490, 56631, 56632, 56669, 56670, 56699, 57713]
for old in count_old + free_old:
    new = map1(old)
    assert "openLoc(" in OLD[old - 1], f"travel114 pin {old} not openLoc"
count_new = [map1(x) for x in count_old]
free_new = [map1(x) for x in free_old]
def_new = map1(52937)
assert "function openLoc(id, opts){" in OLD[52937 - 1]
wrap_new = map1(38269)
print(f"travel114 DEF 52937 -> {def_new}, WRAPPER 38269 -> {wrap_new}")
print(f"travel114 COUNT {count_old} -> {count_new}")
print(f"travel114 FREE {free_old} -> {free_new}")
travel_subs = [
    ("COUNT_LINES = {" + ", ".join(str(x) for x in count_old) + "}",
     "COUNT_LINES = {" + ", ".join(str(x) for x in count_new) + "}", 1),
    ("FREE_LINES = {" + ", ".join(str(x) for x in free_old) + "}",
     "FREE_LINES = {" + ", ".join(str(x) for x in free_new) + "}", 1),
    ("DEF_LINE = 52937", f"DEF_LINE = {def_new}", 1),
    ("WRAPPER_LINE = 38269", f"WRAPPER_LINE = {wrap_new}", 1),
]
patch("tests/test_travel114_static.py", travel_subs, NOTE)

# ---------- text125：ls[] 三錨 ----------
for old_0, frag in ((15230, "Array.isArray(b.lines)"), (15387, "Array.isArray(b.lines)"),
                    (21855, 'if(typeof b.text === "string" && b.text){')):
    new_0 = map0(old_0)
    assert frag in OLD[old_0], f"text125 pin {old_0} frag missing"
    print(f"text125 ls[{old_0}] -> ls[{new_0}]")
text125_subs = []
for old_0 in (15230, 15387, 21855):
    new_0 = map0(old_0)
    if new_0 != old_0:
        text125_subs.append((f"ls[{old_0}]", f"ls[{new_0}]", 1))
patch("tests/test_text125_static.py", text125_subs, NOTE)

# ---------- tang152：normaliseTangStub152 兩釘 ----------
tang152_pins = [
    (19838, "function normaliseTangStub152(pack){", "startswith"),
    (20027, "try{ normaliseTangStub152(rom2);", "stripstartswith"),
]
tang152_subs = []
for old_0, frag, _kind in tang152_pins:
    new_0 = map0(old_0)
    if _kind == "startswith":
        assert OLD[old_0].startswith(frag), f"tang152 pin {old_0} frag missing"
    else:
        assert OLD[old_0].strip().startswith(frag), f"tang152 pin {old_0} frag missing"
    print(f"tang152 lines()[{old_0}] -> lines()[{new_0}]")
    if new_0 != old_0:
        tang152_subs.append((f"lines()[{old_0}]", f"lines()[{new_0}]", 1))
patch("tests/test_tang152_static.py", tang152_subs, NOTE)

# ---------- 總行數鏈：gift185／tang171／tang173（＋v526 E7 +87） ----------
total_subs = [
    ("總行數 58461（", "總行數 58548（", 1),
    ("＋v526 E3 +110）", "＋v526 E3 +110＋v526 E7 +87）", 1),
    ("== 58461", "== 58548", 1),
]
patch("tests/test_gift185_static.py", total_subs, NOTE)

# ---------- 總行數鏈＋openLoc DEF 鏈：tang171／tang173 ----------
def_new_0 = def_new - 1  # lines[52936] 0-based
def_drift = def_new - 52937
print(f"tang DEF drift +{def_drift} (52937 -> {def_new})")
tang_subs = total_subs + [
    ("openLoc DEF 行 52937（", f"openLoc DEF 行 {def_new}（", 1),
    ("＋v526 E3 +48，travel114 釘行）",
     f"＋v526 E3 +48＋v526 E7 +{def_drift}，travel114 釘行）", 1),
    ("lines[52936]", f"lines[{def_new_0}]", 1),
]
patch("tests/test_tang171_static.py", tang_subs, NOTE)
# tang173 另有 L5356 釘行 lines[5480] 0-based：喺 CSS 插入點（舊 L747）之後，＋11
old_5356_0 = 5480
new_5356_0 = map0(old_5356_0)
assert "loc-acts-more171::after" in OLD[old_5356_0]
print(f"tang173 L5356 0-based {old_5356_0} -> {new_5356_0}")
tang173_subs = tang_subs + [
    # lines[5480] 全檔出現 8 次（其餘 4 次係歷史註解，唔郁）；只改兩處斷言行（282 行 2 處＋284 行 2 處）
    ("'loc-acts-more171::after' in lines[5480] and 'act-locked171' in lines[5480]",
     f"'loc-acts-more171::after' in lines[{new_5356_0}] and 'act-locked171' in lines[{new_5356_0}]", 1),
    ("lines[5480].count('/*') == lines[5480].count('*/')",
     f"lines[{new_5356_0}].count('/*') == lines[{new_5356_0}].count('*/')", 1),
    # 註解平衡檢查 rfind 兩行同樣指 L5356 行（各 2 處）
    ("lines[5480].rfind('/*', 0, lines[5480].find('#app #loc-sheet.sheet .act.act-locked171{ background'))",
     f"lines[{new_5356_0}].rfind('/*', 0, lines[{new_5356_0}].find('#app #loc-sheet.sheet .act.act-locked171{{ background'))", 1),
    ("lines[5480].rfind('*/', 0, lines[5480].find('#app #loc-sheet.sheet .act.act-locked171{ background'))",
     f"lines[{new_5356_0}].rfind('*/', 0, lines[{new_5356_0}].find('#app #loc-sheet.sheet .act.act-locked171{{ background'))", 1),
]
patch("tests/test_tang173_static.py", tang173_subs, NOTE)

# ---------- 靜態掣數：v396／v397／v398（111→114，有意圖改動） ----------
for path in ("tests/test_v396_static.py", "tests/test_v397_static.py",
             "tests/test_v398_static.py"):
    btn_subs = [
        ('<button 總數 111', '<button 總數 114', 1),
        ('src.count("<button") == 111', 'src.count("<button") == 114', 1),
        ('總數 112→111', '總數 112→111；v526 E7：作品牆篩選／排序掣模板 ×2＋剪報年份掣模板 ×1，總數 111→114', 1),
    ]
    patch(path, btn_subs, NOTE)
print("resync526_E7 done")
