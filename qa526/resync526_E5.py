#!/usr/bin/env python3
"""v526 E5 resync：index.html 淨 +4 行（58461→58465；能力頁口徑 B-14：
ledgerStatsParts 註解 2 行→6 行 @56790，文案兩處同行替換淨 0）。
釘行按 difflib 映射重寫，內容逐字核實純漂移；ok() 名入面嘅 L 號係歷史標籤，
唔郁（總行數／DEF 行名嘅數字本身就係期望值，要跟住改）。
單次掃描 dict 查表做替換（唔逐對 re.sub，防重疊 pair 食錨點）。
用法：python3 qa526/resync526_E5.py（OLD 攞 HEAD=160cca13，assert 總行數 58461）。
唔可重跑（patch 會跳過已註記 E5 檔案）。
"""
import difflib
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(OLD) - 1 == 58461, len(OLD) - 1
assert len(NEW) - 1 == 58465, len(NEW) - 1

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


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def write(path, src):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(src)


def patch(path, subs, note):
    """subs：(old, new, expected_count)；單次掃描 dict 查表，一次過替換。"""
    src = read(path)
    if src.split("\n")[0].startswith("# v526 E5 resync"):
        print(f"skip {path}（已註記 E5）")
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


NOTE = ("# v526 E5 resync：index.html 淨 +4 行（58461→58465；能力頁口徑 B-14："
        "ledgerStatsParts 註解 2 行→6 行 @56790，文案兩處同行替換淨 0）；"
        "釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa526/resync526_E5.py。")

# ---------- travel114：COUNT／FREE／DEF／WRAPPER ----------
# 插入點喺舊 L56790（註解加 4 行）；其前釘行唔郁，其後 4 個釘行各 +4。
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
changed = [(o, n) for o, n in zip(count_old + free_old, count_new + free_new)
           if o != n]
assert changed == [(56965, 56969), (57133, 57137), (57154, 57158),
                   (57713, 57717)], f"unexpected moves: {changed}"
def_new = map1(52937)
assert def_new == 52937, f"DEF moved 52937 -> {def_new}"
assert "function openLoc(id, opts){" in OLD[52937 - 1]
wrap_new = map1(38269)
assert wrap_new == 38269, f"WRAPPER moved 38269 -> {wrap_new}"
print(f"travel114 DEF 52937 unchanged, WRAPPER 38269 unchanged")
print(f"travel114 COUNT {count_old} -> {count_new}")
print(f"travel114 FREE {free_old} -> {free_new}")
travel_subs = [
    ("COUNT_LINES = {" + ", ".join(str(x) for x in count_old) + "}",
     "COUNT_LINES = {" + ", ".join(str(x) for x in count_new) + "}", 1),
    ("FREE_LINES = {" + ", ".join(str(x) for x in free_old) + "}",
     "FREE_LINES = {" + ", ".join(str(x) for x in free_new) + "}", 1),
]
patch("tests/test_travel114_static.py", travel_subs, NOTE)

# ---------- 總行數鏈：gift185／tang171／tang173（＋v526 E5 +4） ----------
# tang171／tang173 嘅 openLoc DEF 行 52937 喺插入點之前，核實唔郁，唔使改。
assert map1(52937) == 52937
total_subs = [
    ("總行數 58461（", "總行數 58465（", 1),
    ("＋v526 E3 +110）", "＋v526 E3 +110＋v526 E5 +4）", 1),
    ("== 58461", "== 58465", 1),
]
patch("tests/test_gift185_static.py", total_subs, NOTE)
patch("tests/test_tang171_static.py", total_subs, NOTE)
patch("tests/test_tang173_static.py", total_subs, NOTE)
print("resync526_E5 done")
