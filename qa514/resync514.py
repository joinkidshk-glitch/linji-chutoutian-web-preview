#!/usr/bin/env python3
"""v514 resync：index.html 淨 +1 行（v513 56901 → v514 56902）。
插入／刪除點（git diff -U0 核實）：
  −1 @舊 L467（F10：刪死規則 L467 結局 82dvh）
  +1 @新 L9271（F4：board-sum 公式句降淡規則，舊 L9272 一行變兩行）
  +1 @新 L51705（F15：劇情卡 hint 加「不另計到訪」）
淨：−1＋1＋1＝+1。difflib 映射（0-based）：
  舊 1..466 → 同行；舊 467 已刪；舊 468..9271 → −1；
  舊 9272 → 新 9271／9272（同行改寫＋新增一行）；舊 9273..51704 → 同行；
  舊 51705.. → ＋1。
釘行按 difflib 映射重寫，內容逐字核實純漂移。只改非註解行（行首可選空白＋# 開頭者唔郁，歷史標籤保留）。
總行數鏈追加 ＋v514 +1，== 56901 → == 56902。
注意：腳本唔可重跑（第二次會雙重移位）；中途失敗要 git checkout -- 還原測試檔再重跑一次。
"""
import difflib, os, re, subprocess

ROOT = "/home/hatch/workspace/linji-work514"
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("old lines", len(OLD) - 1, "new lines", len(NEW) - 1, "net", len(NEW) - len(OLD))
assert len(OLD) - 1 == 56901, f"old \\n count must be 56901, got {len(OLD)-1}"
assert len(NEW) - 1 == 56902, f"new \\n count must be 56902, got {len(NEW)-1}"

_sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for tag, i1, i2, j1, j2 in _sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            _map[i1 + k] = j1 + k

def map0(o):
    """0-based 舊行 → 0-based 新行；內容逐字相同先算純漂移。"""
    n = _map.get(o)
    assert n is not None, f"line0 {o} has no difflib map (changed line): {OLD[o][:120]!r}"
    assert OLD[o] == NEW[n], f"line0 {o} drift-verify fail: OLD {OLD[o][:120]!r} NEW {NEW[n][:120]!r}"
    return n

def map1(o):
    """1-based 舊行 → 1-based 新行。"""
    return map0(o - 1) + 1

def verify_pin(old_n, new_n, expect=None):
    """old_n/new_n 皆 1-based；舊行內容須與新行內容逐字相同（純漂移）。"""
    o = OLD[old_n - 1]
    n = NEW[new_n - 1]
    assert o == n, f"pin {old_n}->{new_n} 內容唔同（非純漂移）：\nOLD {o[:160]!r}\nNEW {n[:160]!r}"
    if expect is not None:
        assert expect in n, f"pin {new_n} 欠錨點 {expect!r}：{n[:160]!r}"
    return new_n

# ---- 預先核實全部釘（任何一處唔係純漂移即停，唔寫檔）----
# tang173：openLoc DEF（1-based 51481）＋L5356（0-based lines[5513]＝1-based 5514）
assert map1(51481) == 51481, f"openLoc DEF 應唔郁，map 得 {map1(51481)}"
verify_pin(51481, 51481, "function openLoc(id, opts){")
assert map1(5514) == 5513, f"L5356 應 −1，map 得 {map1(5514)}"
verify_pin(5514, 5513, "loc-acts-more171::after")
# travel114：FREE_LINES＋COUNT_LINES 全部 1-based 釘
FREE_OLD = [10752, 10753, 12354, 19205, 19206, 19218, 19219, 19230, 19231, 19326, 32318, 33772, 33773, 33863, 36248, 36281, 49026, 49155, 49252, 49460, 49504, 49510, 49577, 49579, 49582, 49609, 50420, 50441, 51297, 51379, 51443, 51444, 51807, 51837, 51874, 52033, 52038, 53202, 54316, 54937, 55059, 55060, 55097, 55098, 55127, 56176]
COUNT_OLD = [20342, 24388, 24493, 27172, 28563, 29685, 29688, 29719, 36477, 55184, 55393, 55561, 55582]
FREE_FLAGS = ("travelFree:true", "encDone:true", "forceRestore:true", "wf4Done:true")
FREE_NEW = [map1(v) for v in FREE_OLD]
COUNT_NEW = [map1(v) for v in COUNT_OLD]
for o, n in zip(FREE_OLD, FREE_NEW):
    assert OLD[o - 1] == NEW[n - 1], f"FREE pin {o}->{n} 內容唔同"
    assert any(f in NEW[n - 1] for f in FREE_FLAGS), f"FREE pin {n} 新行欠旗"
for o, n in zip(COUNT_OLD, COUNT_NEW):
    assert OLD[o - 1] == NEW[n - 1], f"COUNT pin {o}->{n} 內容唔同"
    assert not any(f in NEW[n - 1] for f in FREE_FLAGS), f"COUNT pin {n} 新行帶旗"
print("FREE moved:", sorted(set(zip(FREE_OLD, FREE_NEW)) - set((v, v) for v in FREE_OLD)))
print("COUNT moved:", sorted(set(zip(COUNT_OLD, COUNT_NEW)) - set((v, v) for v in COUNT_OLD)))
# DEF／WRAPPER 唔郁
assert map1(51481) == 51481 and map1(37184) == 37184

NOTE = "# v514 resync：index.html 淨 +1 行（v513 56901 → v514 56902）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa514/resync514.py。"

def patch_count_chain(path, count_src):
    """總行數鏈：== 56901 → == 56902，鏈尾追加 ＋v514 +1。只改含 count 斷言嗰行。"""
    lines = open(path, encoding="utf-8").read().split("\n")
    changed = 0
    for li, ln in enumerate(lines):
        if count_src in ln and "== 56901" in ln:
            assert "＋v513 +5）" in ln, f"{path}:{li+1} 鏈尾唔係 v513 +5：{ln[-80:]}"
            lines[li] = ln.replace("== 56901", "== 56902").replace("＋v513 +5）", "＋v513 +5＋v514 +1）")
            changed += 1
    assert changed == 1, f"{path} count 斷言改咗 {changed} 行（預期 1）"
    lines.insert(0, NOTE)
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    print("patched", path, "count chain")

patch_count_chain(ROOT + "/tests/test_gift185_static.py", 'html.count("\\n")')
patch_count_chain(ROOT + "/tests/test_tang171_static.py", "src.count('\\n')")
patch_count_chain(ROOT + "/tests/test_tang173_static.py", "src.count('\\n')")

# tang173：L5356 lines[5513] → lines[5512]（0-based；DEF lines[51480] 唔郁，唔改）
p = ROOT + "/tests/test_tang173_static.py"
lines = open(p, encoding="utf-8").read().split("\n")
n = 0
for li, ln in enumerate(lines):
    if "lines[5513]" in ln:
        lines[li] = ln.replace("lines[5513]", "lines[5512]")
        n += 1
assert n == 4, f"tang173 lines[5513] 改咗 {n} 行（預期 4：同行斷言 1 行＋註解平衡斷言 3 行）"
open(p, "w", encoding="utf-8").write("\n".join(lines))
print("patched tang173 L5356 lines[5513]->lines[5512] (4 行)")

# travel114：FREE_LINES／COUNT_LINES 集合重寫（保持升序）
p = ROOT + "/tests/test_travel114_static.py"
text = open(p, encoding="utf-8").read()
old_free = "FREE_LINES = {" + ", ".join(str(v) for v in FREE_OLD) + "}"
new_free = "FREE_LINES = {" + ", ".join(str(v) for v in sorted(FREE_NEW)) + "}"
assert old_free in text, "FREE_LINES 字面唔 match"
text = text.replace(old_free, new_free, 1)
old_count = "COUNT_LINES = {" + ", ".join(str(v) for v in COUNT_OLD) + "}"
new_count = "COUNT_LINES = {" + ", ".join(str(v) for v in sorted(COUNT_NEW)) + "}"
assert old_count in text, "COUNT_LINES 字面唔 match"
text = text.replace(old_count, new_count, 1)
text = NOTE + "\n" + text
open(p, "w", encoding="utf-8").write(text)
print("patched travel114 FREE_LINES/COUNT_LINES")

print("RESYNC514 OK")
