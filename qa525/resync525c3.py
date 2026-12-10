#!/usr/bin/env python3
"""v525 C3 resync：index.html 淨 +86 行（58042→58128；todayFact525 單一來源＋病假掣
＋快進說明＋週結尚餘日數＋試鏡掣改「前往試鏡」）。釘行按 difflib 映射重寫，內容逐字
核實純漂移；ok() 名入面嘅 L 號係歷史標籤，唔郁（總行數／DEF 行名嘅數字本身就係
期望值，要跟住改）。
插入點（舊行號，淨增）：weekSettleHtml525 +10 @26268／afterDayModal degraded +3
@26784／todayFact525＋dayEndSickLabel525＋nextDayLabel202 +52 @28084／
storyResultDestLine202 +5 @28114／dayEndContinueButtons +6 @28128＋+4 @28139／
resolvePlannedDay degraded +3 @28735／presentRestSleepDayEnd degraded +3 @54591。
用法：python3 qa525/resync525c3.py（OLD 攞 HEAD=v525 C2，assert 總行數 58042）。"""
import difflib
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(OLD) - 1 == 58042, len(OLD) - 1
assert len(NEW) - 1 == 58128, len(NEW) - 1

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
    if src.split("\n")[0].startswith("# v525 C3 resync"):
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


NOTE = "# v525 C3 resync：index.html 淨 +86 行（58042→58128）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa525/resync525c3.py。"

# ---------- rom159：3 個 line_has 釘行（＋83）＋全佳行（＋83） ----------
rom159_pins = [
    (33942, "v20a159 ROM159 Phase 1"),
    (34868, "COMMIT48_NODES.CMT_lan_commit"),
    (34723, "function rom159SoMeetGate"),
]
rom159_subs = []
rom159_map = {}
for old, frag in rom159_pins:
    new = map_line(old)
    assert frag in OLD[old - 1], f"rom159 pin {old} frag missing"
    rom159_map[old] = new
    if new != old:
        rom159_subs.append((f"line_has({old},", f"line_has({new},", 1))
old_quanjia = 33970  # 1-based；測試用 0-based idx_lines[33969] 指同一行
new_quanjia = map_line(old_quanjia)
assert "全佳" in OLD[old_quanjia - 1] and "查實" in OLD[old_quanjia - 1]
rom159_map[old_quanjia] = new_quanjia
if new_quanjia != old_quanjia:
    rom159_subs.append((f"idx_lines[{old_quanjia - 1}]", f"idx_lines[{new_quanjia - 1}]", 1))
print("rom159 map:", rom159_map)
patch("tests/test_rom159_static.py", rom159_subs, NOTE)

# ---------- rom176：4 個 line() 釘行（＋83） ----------
rom176_pins = [
    (50411, "v20a176 ROM176"),
    (50765, "function rom176ApplyGiftOverrides()"),
    (52477, "function addLocTalkGiftActs(add, L, npcId)"),
    (52688, "rom176TryIntercept(id)"),
]
rom176_subs = []
rom176_map = {}
for old, frag in rom176_pins:
    new = map_line(old)
    assert frag in OLD[old - 1], f"rom176 pin {old} frag missing"
    rom176_map[old] = new
    if new != old:
        rom176_subs.append((f"line({old})", f"line({new})", 1))
print("rom176 map:", rom176_map)
patch("tests/test_rom176_static.py", rom176_subs, NOTE)

# ---------- gift185：總行數 58042→58128 ----------
patch("tests/test_gift185_static.py", [
    ("ok('總行數 58042（", "ok('總行數 58128（", 1),
    ("＋v525 C2 +353）', html.count(\"\\n\") == 58042)",
     "＋v525 C2 +353＋v525 C3 +86）', html.count(\"\\n\") == 58128)", 1),
], NOTE)

# ---------- tang171／tang173：總行數＋openLoc DEF 釘行 ----------
for path in ("tests/test_tang171_static.py", "tests/test_tang173_static.py"):
    old_def, frag = 52642, "function openLoc(id, opts){"
    new_def = map_line(old_def)
    assert frag in OLD[old_def - 1], f"{path} DEF pin frag missing"
    print(f"{path} DEF map: {old_def} -> {new_def}")
    patch(path, [
        ("ok('零行數漂移：總行數 58042（", "ok('零行數漂移：總行數 58128（", 1),
        ("＋v525 C2 +353）', src.count('\\n') == 58042)",
         "＋v525 C2 +353＋v525 C3 +86）', src.count('\\n') == 58128)", 1),
        (f"ok('零行數漂移：openLoc DEF 行 {old_def}（",
         f"ok('零行數漂移：openLoc DEF 行 {new_def}（", 1),
        ("＋v525 C2 +328，travel114 釘行）",
         f"＋v525 C2 +328＋v525 C3 +{new_def - old_def}，travel114 釘行）", 1),
        (f"lines[{old_def - 1}]", f"lines[{new_def - 1}]", 1),
    ], NOTE)

# ---------- travel114：FREE／COUNT 清單＋DEF／WRAPPER 釘行 ----------
travel_src = read("tests/test_travel114_static.py")
m_free = re.search(r"FREE_LINES = \{([^}]*)\}", travel_src)
m_count = re.search(r"COUNT_LINES = \{([^}]*)\}", travel_src)
old_free = sorted(int(x) for x in m_free.group(1).replace(",", " ").split())
old_count = sorted(int(x) for x in m_count.group(1).replace(",", " ").split())
new_free, new_count = {}, {}
for old in old_free:
    new = map_line(old)
    assert any(f in OLD[old - 1] for f in ("travelFree:true", "encDone:true", "forceRestore:true", "wf4Done:true")), f"travel114 FREE {old} not flagged"
    new_free[old] = new
for old in old_count:
    new = map_line(old)
    new_count[old] = new
print("travel114 FREE map:", new_free)
print("travel114 COUNT map:", new_count)
# DEF／WRAPPER
old_def, old_wrap = 52642, 38014
new_def = map_line(old_def)
new_wrap = map_line(old_wrap)
assert "function openLoc(id, opts){" in OLD[old_def - 1]
assert "openLoc: function(id, opts){ openLoc(id, opts); }" in OLD[old_wrap - 1]
print(f"travel114 DEF map: {old_def} -> {new_def}; WRAPPER map: {old_wrap} -> {new_wrap}")
# 整行重寫 FREE／COUNT 集合（避免尾項逗號問題），再改 DEF／WRAPPER
free_line_old = m_free.group(0)
free_line_new = "FREE_LINES = {" + ", ".join(str(new_free[o]) for o in old_free) + "}"
count_line_old = m_count.group(0)
count_line_new = "COUNT_LINES = {" + ", ".join(str(new_count[o]) for o in old_count) + "}"
travel_subs = [(free_line_old, free_line_new, 1), (count_line_old, count_line_new, 1),
               (f"DEF_LINE = {old_def}", f"DEF_LINE = {new_def}", 1),
               (f"WRAPPER_LINE = {old_wrap}", f"WRAPPER_LINE = {new_wrap}", 1)]
patch("tests/test_travel114_static.py", travel_subs, NOTE)

print("C3 resync done")
