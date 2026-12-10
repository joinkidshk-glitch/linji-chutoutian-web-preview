#!/usr/bin/env python3
"""v525 C2 resync：index.html 淨 +353 行（57689→58042；週結算紙＋限期可行性 helper＋
書名號去重＋五個呈現點＋獲聘／編排檢查）。釘行按 difflib 映射重寫，內容逐字核實純漂移；
ok() 名入面嘅 L 號係歷史標籤，唔郁。主檔上限沿 v513 機制重訂（舊上限＋100,000）。
用法：python3 qa525/resync525c2.py（OLD 攞 HEAD=v525 C1，assert 總行數 57689）。"""
import difflib
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(OLD) - 1 == 57689, len(OLD) - 1
assert len(NEW) - 1 == 58042, len(NEW) - 1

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
    if src.split("\n")[0].startswith("# v525 C2 resync"):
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


NOTE = "# v525 C2 resync：index.html 淨 +353 行（57689→58042）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa525/resync525c2.py。"

# ---------- rom159：6 個 line_has 釘行＋全佳行 ----------
rom159_pins = [
    (33620, "v20a159 ROM159 Phase 1"),
    (12275, "rom159GainAllowed(k)"),
    (34546, "COMMIT48_NODES.CMT_lan_commit"),
    (14705, "rom159PrepareNode(node)"),
    (19916, "rom159ApplyGiftOverrides()"),
    (34401, "function rom159SoMeetGate"),
]
rom159_subs = []
rom159_map = {}
for old, frag in rom159_pins:
    new = map_line(old)
    assert frag in OLD[old - 1], f"rom159 pin {old} frag missing"
    rom159_map[old] = new
    if new != old:
        rom159_subs.append((f"line_has({old},", f"line_has({new},", 1))
old_quanjia = 33648  # 1-based；測試用 0-based idx_lines[33647] 指同一行
new_quanjia = map_line(old_quanjia)
assert "全佳" in OLD[old_quanjia - 1] and "查實" in OLD[old_quanjia - 1]
rom159_map[old_quanjia] = new_quanjia
if new_quanjia != old_quanjia:
    rom159_subs.append((f"idx_lines[{old_quanjia - 1}]", f"idx_lines[{new_quanjia - 1}]", 1))
print("rom159 map:", rom159_map)
patch("tests/test_rom159_static.py", rom159_subs, NOTE)

# ---------- rom176：4 個 line() 釘行 ----------
rom176_pins = [
    (50083, "startswith", "/* ===== v20a176 ROM176"),
    (50437, "startswith", "function rom176ApplyGiftOverrides()"),
    (52149, "startswith", "function addLocTalkGiftActs(add, L, npcId)"),
    (52360, "in", "rom176TryIntercept(id)"),
]
rom176_subs = []
rom176_map = {}
for old, kind, frag in rom176_pins:
    new = map_line(old)
    if kind == "startswith":
        assert OLD[old - 1].startswith(frag), f"rom176 pin {old}"
    else:
        assert frag in OLD[old - 1], f"rom176 pin {old}"
    rom176_map[old] = new
    if new != old:
        rom176_subs.append((f"line({old})", f"line({new})", 1))
print("rom176 map:", rom176_map)
patch("tests/test_rom176_static.py", rom176_subs, NOTE)

# ---------- travel114：COUNT／FREE／DEF／WRAPPER ----------
def _current_set(src, name):
    m = re.search(name + r" = \{(.*?)\}", src, re.S)
    assert m, name
    return [int(x) for x in re.findall(r"(\d+)", m.group(1))]

t114 = read("tests/test_travel114_static.py")
old_count = _current_set(t114, "COUNT_LINES")
old_free = _current_set(t114, "FREE_LINES")
new_count = sorted(map_line(n) for n in old_count)
new_free = sorted(map_line(n) for n in old_free)
# 逐行核實：FREE 行帶免費旗、COUNT 行唔帶旗、全部係 openLoc( 行
FREE_FLAGS = ("travelFree:true", "encDone:true", "forceRestore:true", "wf4Done:true")
for n in new_free:
    assert "openLoc(" in NEW[n - 1] and any(f in NEW[n - 1] for f in FREE_FLAGS), f"travel FREE {n}: {NEW[n-1][:80]}"
for n in new_count:
    assert "openLoc(" in NEW[n - 1] and not any(f in NEW[n - 1] for f in FREE_FLAGS), f"travel COUNT {n}: {NEW[n-1][:80]}"
old_def, old_wrap = 52314, 37686
new_def, new_wrap = map_line(old_def), map_line(old_wrap)
assert "function openLoc(id, opts){" in OLD[old_def - 1]
assert "openLoc: function(id, opts){ openLoc(id, opts); }" in OLD[old_wrap - 1]
print(f"travel114 map: COUNT {old_count} -> {new_count}")
print(f"travel114 map: FREE {old_free} -> {new_free}")
print(f"travel114 map: DEF {old_def}->{new_def} WRAPPER {old_wrap}->{new_wrap}")
t114_subs = [
    ("COUNT_LINES = {" + ", ".join(str(x) for x in old_count) + "}",
     "COUNT_LINES = {" + ", ".join(str(x) for x in new_count) + "}", 1),
    ("FREE_LINES = {" + ", ".join(str(x) for x in old_free) + "}",
     "FREE_LINES = {" + ", ".join(str(x) for x in new_free) + "}", 1),
    (f"DEF_LINE = {old_def}", f"DEF_LINE = {new_def}", 1),
    (f"WRAPPER_LINE = {old_wrap}", f"WRAPPER_LINE = {new_wrap}", 1),
]
patch("tests/test_travel114_static.py", t114_subs, NOTE)

# ---------- tang171／tang173：總行數＋openLoc DEF ----------
for path in ("tests/test_tang171_static.py", "tests/test_tang173_static.py"):
    src = read(path)
    assert "總行數 57689" in src and "src.count('\\n') == 57689" in src
    assert "openLoc DEF 行 52314" in src and "lines[52313]" in src
    subs = [
        ("總行數 57689（", "總行數 58042（", 1),
        ("＋v525 C1 +73）', src.count('\\n') == 57689)",
         "＋v525 C1 +73＋v525 C2 +353）', src.count('\\n') == 58042)", 1),
        ("openLoc DEF 行 52314（", "openLoc DEF 行 52644（", 1),
        ("＋v525 C1 +69，travel114 釘行）",
         "＋v525 C1 +69＋v525 C2 +330，travel114 釘行）", 1),
        ("lines[52313]", "lines[52643]", 1),
    ]
    patch(path, subs, NOTE)

# ---------- gift185：總行數 ----------
src = read("tests/test_gift185_static.py")
assert "總行數 57689" in src and 'html.count("\\n") == 57689' in src
patch("tests/test_gift185_static.py", [
    ("總行數 57689（", "總行數 58042（", 1),
    ("＋v525 C1 +73）', html.count(\"\\n\") == 57689)",
     "＋v525 C1 +73＋v525 C2 +353）', html.count(\"\\n\") == 58042)", 1),
], NOTE)

# ---------- 主檔上限：沿 v513 機制重訂（舊上限＋100,000 → 5,826,915） ----------
# C2 自然增長 +27,524 字節（週結算紙＋可行性系統＋書名號去重）；現檔 5,730,704，舊上限已無 headroom。
p85 = read("tests/test_poster85_static.py")
assert "size < 5726915" in p85
patch("tests/test_poster85_static.py", [
    ("ok('主檔冇脹大（上限 v513 重訂為 5,726,915，見檔頭 F0）', size < 5726915)",
     "ok('主檔冇脹大（上限 v525 C2 重訂為 5,826,915，沿 v513 機制：舊上限＋100,000）', size < 5826915)", 1),
], "# v525 C2：上限重訂——主檔已 5,730,704 字節（C2 週結算紙＋可行性系統＋書名號去重自然增長 +27,524），舊上限 5,726,915 已無 headroom，重訂為 5,826,915（舊上限＋100,000，沿 v513 機制）。")

ux = read("tests/test_ux68_static.py")
assert "len(src.encode('utf-8')) < 5726915" in ux
patch("tests/test_ux68_static.py", [
    ("ok('主檔總量 < 5,726,915 bytes（v513 F0：上限同 poster85 重訂，見 NOTES_V20A513_UI111.md；",
     "ok('主檔總量 < 5,826,915 bytes（v525 C2：上限沿 v513 機制重訂，舊上限＋100,000；v513 F0 見 NOTES_V20A513_UI111.md；", 1),
    ("有意增長至 5586915）', len(src.encode('utf-8')) < 5726915)",
     "有意增長至 5586915；v525 C2 週結算紙＋可行性系統＋書名號去重有意增長至 5730704）', len(src.encode('utf-8')) < 5826915)", 1),
], "# v525 C2：主檔上限沿 v513 機制重訂為 5,826,915（舊上限＋100,000）。")

print("resync525c2 done")
