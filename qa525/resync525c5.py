#!/usr/bin/env python3
"""v525 C5 resync：index.html 淨 +49 行（58164→58213；確認成本：confirmSpendDay
成本參數＋三呼叫點＋傾談兩處 helper＋試鏡確認定性行）。
插入點（舊行號，淨增）：試鏡確認 bodyHtml 同行 +0 @24818／C5 helpers＋47
@26682／confirmSpendDay 預設正文 +3 @26692／doRest 尾掣 +0 −1 行 @54886。
其後釘行：≤26681 唔郁；26682–54885 各 +50；≥54886 各 +49。
釘行按 difflib 映射重寫，內容逐字核實純漂移；ok() 名入面嘅 L 號係歷史標籤，
唔郁（總行數／DEF 行名嘅數字本身就係期望值，要跟住改）。
用法：python3 qa525/resync525c5.py（OLD 攞 HEAD=v525 C4，assert 總行數 58164）。"""
import difflib
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(OLD) - 1 == 58164, len(OLD) - 1
assert len(NEW) - 1 == 58213, len(NEW) - 1

_sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for _tag, _i1, _i2, _j1, _j2 in _sm.get_opcodes():
    if _tag == "equal":
        for _k in range(_i2 - _i1):
            _map[_i1 + _k] = _j1 + _k


def map_line(old_1based):
    n = _map.get(old_1based - 1)
    assert n is not None, f"line {old_1based} not in equal blocks"
    assert OLD[old_1based - 1] == NEW[n], f"line {old_1based} content changed"
    return n + 1


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def write(path, src):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(src)


def patch(path, subs, note):
    src = read(path)
    if src.split("\n")[0].startswith("# v525 C5 resync"):
        print(f"skip {path}（已註記）")
        return
    for old, new, n in subs:
        c = src.count(old)
        assert c == n, f"{path}: {old[:70]!r} count={c} expect={n}"
        src = src.replace(old, new)
    lines = src.split("\n")
    lines.insert(0, note)
    write(path, "\n".join(lines))
    print(f"patched {path}")


NOTE = "# v525 C5 resync：index.html 淨 +49 行（58164→58213）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa525/resync525c5.py。"

# ---------- rom159：3 個 line_has 釘行＋全佳行 ----------
rom159_pins = [
    (34030, "v20a159 ROM159 Phase 1"),
    (34956, "COMMIT48_NODES.CMT_lan_commit"),
    (34811, "function rom159SoMeetGate"),
]
rom159_subs = []
for old, frag in rom159_pins:
    new = map_line(old)
    assert frag in OLD[old - 1], f"rom159 pin {old} frag missing"
    rom159_subs.append((f"line_has({old}, ", f"line_has({new}, ", 1))
    print(f"rom159 {old} -> {new} ({frag[:40]})")
# 全佳行：idx_lines[34057]（0-based）＝舊 1-based 34058
old_qj = 34058
new_qj = map_line(old_qj)
assert "全佳" in OLD[old_qj - 1], "rom159 全佳行 frag missing"
rom159_subs.append((f"idx_lines[{old_qj - 1}]", f"idx_lines[{new_qj - 1}]", 1))
print(f"rom159 全佳 {old_qj} -> {new_qj}")
patch("tests/test_rom159_static.py", rom159_subs, NOTE)

# ---------- rom176：4 個 line() 釘行 ----------
rom176_pins = [
    (50499, "/* ===== v20a176 ROM176"),
    (50853, "function rom176ApplyGiftOverrides()"),
    (52565, "function addLocTalkGiftActs(add, L, npcId)"),
    (52776, "rom176TryIntercept(id)"),
]
rom176_subs = []
for old, frag in rom176_pins:
    new = map_line(old)
    assert frag in OLD[old - 1], f"rom176 pin {old} frag missing"
    rom176_subs.append((f"line({old})", f"line({new})", 1))
    print(f"rom176 {old} -> {new} ({frag[:40]})")
patch("tests/test_rom176_static.py", rom176_subs, NOTE)

# ---------- travel114：COUNT／FREE／DEF／WRAPPER ----------
count_old = [20503, 24770, 24875, 27890, 29386, 30510, 30513, 30544, 37354,
             56482, 56691, 56859, 56880]
free_old = [10649, 10650, 12251, 19300, 19301, 19313, 19314, 19325, 19326,
            19421, 33178, 34632, 34633, 34723, 37114, 37147, 50254, 50391,
            50490, 50695, 50735, 50810, 50812, 50815, 50842, 51651, 51672,
            52528, 52610, 52674, 52675, 53038, 53068, 53105, 53268, 53273,
            54428, 56223, 56357, 56358, 56395, 56396, 56425, 57439]
for old in count_old + free_old:
    new = map_line(old)
    assert "openLoc(" in OLD[old - 1], f"travel114 pin {old} not openLoc"
    print(f"travel114 {old} -> {new}")
count_new = [map_line(x) for x in count_old]
free_new = [map_line(x) for x in free_old]
def_new = map_line(52730)
assert "function openLoc(id, opts){" in OLD[52730 - 1]
wrap_new = map_line(38102)
print(f"travel114 DEF 52730 -> {def_new}, WRAPPER 38102 -> {wrap_new}")
travel_subs = [
    ("COUNT_LINES = {" + ", ".join(str(x) for x in count_old) + "}",
     "COUNT_LINES = {" + ", ".join(str(x) for x in count_new) + "}", 1),
    ("FREE_LINES = {" + ", ".join(str(x) for x in free_old) + "}",
     "FREE_LINES = {" + ", ".join(str(x) for x in free_new) + "}", 1),
    ("DEF_LINE = 52730", f"DEF_LINE = {def_new}", 1),
    ("WRAPPER_LINE = 38102", f"WRAPPER_LINE = {wrap_new}", 1),
]
patch("tests/test_travel114_static.py", travel_subs, NOTE)

# ---------- 總行數鏈：gift185／tang171／tang173（＋v525 C5 +49） ----------
total_subs = [
    ("總行數 58164（", "總行數 58213（", 1),
    ("＋v525 C4 +36）", "＋v525 C4 +36＋v525 C5 +49）", 1),
    ("== 58164", "== 58213", 1),
]
patch("tests/test_gift185_static.py", total_subs, NOTE)

# ---------- 總行數鏈＋openLoc DEF 鏈：tang171／tang173（同一 patch，免重複註記跳過） ----------
tang_subs = total_subs + [
    ("openLoc DEF 行 52730（", "openLoc DEF 行 52780（", 1),
    ("＋v525 C4 +5，travel114 釘行）", "＋v525 C4 +5＋v525 C5 +50，travel114 釘行）", 1),
    ("lines[52729]", "lines[52779]", 1),
]
patch("tests/test_tang171_static.py", tang_subs, NOTE)
patch("tests/test_tang173_static.py", tang_subs, NOTE)
print("resync525c5 done")
