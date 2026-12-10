#!/usr/bin/env python3
"""v525 B2 resync：index.html 57453 -> 57659（淨 +206；B2 人情呈現快照＋gaps／傳聞閘＋
L18262 debug 句＋B1 遺留硬編碼典禮場面，工作副本 HEAD 0fbcd62d 之上）。
全部 operative 釘行 difflib equal 映射、逐處斷言舊新行逐字相同（純漂移）；
單次掃描 dict 查表寫檔。歷史標籤唔郁。唔可重跑。"""
import difflib, os, re, subprocess
ROOT = "/home/hatch/workspace/linji-work525"
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True, check=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("old", len(OLD) - 1, "new", len(NEW) - 1, "net", len(NEW) - len(OLD))
assert len(OLD) - 1 == 57453 and len(NEW) - 1 == 57659
sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            _map[i1 + k] = j1 + k
print("non-equal opcodes:", [(t, i2 - i1, j2 - j1) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != "equal"])


def map0(o):
    n = _map.get(o)
    assert n is not None, f"0-based {o} no map: {OLD[o][:120]!r}"
    assert OLD[o] == NEW[n], f"{o}->{n} 內容唔同：舊 {OLD[o][:120]!r} 新 {NEW[n][:120]!r}"
    return n


def map1(o):
    return map0(o - 1) + 1


NOTE = ("# v525 B2 resync：index.html 淨 +206 行（57453→57659，favorDisplay＋gaps／傳聞閘＋"
        "L18262＋B1 遺留場面閘）；釘行 difflib 映射逐字核實；見 qa525/resync525b2.py。")

# ---- travel114 pins ----
COUNT = [20355, 24572, 24677, 27378, 28769, 29891, 29894, 29925, 36718, 55768, 55977, 56145, 56166]
FREE = [10649, 10650, 12251, 19218, 19219, 19231, 19232, 19243, 19244, 19339, 32559, 34013,
        34014, 34104, 36489, 36522, 49606, 49743, 49842, 50047, 50087, 50162, 50164, 50167,
        50194, 51003, 51024, 51880, 51962, 52026, 52027, 52390, 52420, 52457, 52620, 52625,
        53780, 55521, 55643, 55644, 55681, 55682, 55711, 56728]
DEF = 52082
WRAP = 37466
new_count = sorted(map1(x) for x in COUNT)
new_free = sorted(map1(x) for x in FREE)
new_def = map1(DEF)
new_wrap = map1(WRAP)
print("COUNT", list(zip(COUNT, new_count)))
print("FREE", list(zip(FREE, new_free)))
print("DEF", DEF, "->", new_def, "WRAP", WRAP, "->", new_wrap)
assert NEW[new_def - 1].strip().startswith("function openLoc(id, opts){")
assert "openLoc: function(id, opts){ openLoc(id, opts); }" in NEW[new_wrap - 1]
for x in new_free:
    assert "openLoc(" in NEW[x - 1], x
for x in new_count:
    assert "openLoc(" in NEW[x - 1], x

p = os.path.join(ROOT, "tests", "test_travel114_static.py")
t = open(p, encoding="utf-8").read()
t = re.sub(r"COUNT_LINES = \{[^}]*\}[^\n]*",
           "COUNT_LINES = {%s}  # v525 B2 resync：difflib 映射，內容逐字相同，純漂移" % ", ".join(str(x) for x in new_count), t, count=1)
t = re.sub(r"FREE_LINES = \{[^}]*\}[^\n]*",
           "FREE_LINES = {%s}  # v525 B2 resync：difflib 映射，內容逐字相同，純漂移" % ", ".join(str(x) for x in new_free), t, count=1)
t = re.sub(r"DEF_LINE = \d+[^\n]*",
           "DEF_LINE = %d  # v525 B2 resync：淨 +206 行，內容逐字相同，純漂移" % new_def, t, count=1)
t = re.sub(r"WRAPPER_LINE = \d+[^\n]*",
           "WRAPPER_LINE = %d  # v525 B2 resync：淨 +206 行，內容逐字相同，純漂移" % new_wrap, t, count=1)
open(p, "w", encoding="utf-8").write(NOTE + "\n" + t)
print("travel114 done")


def patch_chain(name):
    p = os.path.join(ROOT, "tests", name)
    t = open(p, encoding="utf-8").read()
    assert t.count("57453") == 2, (name, t.count("57453"))
    assert t.count("52082") == 1, (name, t.count("52082"))
    t = t.replace("總行數 57453", "總行數 57659")
    t = t.replace("== 57453", "== 57659")
    t = t.replace("行 52082", "行 %d" % new_def)
    assert t.count("＋v525 B1 +101）") == 1, name
    t = t.replace("＋v525 B1 +101）", "＋v525 B1 +101＋v525 B2 +206）")
    assert t.count("＋v525 B1 +101，travel114") == 1, name
    t = t.replace("＋v525 B1 +101，travel114", "＋v525 B1 +101＋v525 B2 +206，travel114")
    open(p, "w", encoding="utf-8").write(NOTE + "\n" + t)
    print(name, "done")


patch_chain("test_tang171_static.py")
patch_chain("test_tang173_static.py")

p = os.path.join(ROOT, "tests", "test_gift185_static.py")
t = open(p, encoding="utf-8").read()
assert t.count("57453") == 2, t.count("57453")
t = t.replace("總行數 57453", "總行數 57659")
t = t.replace("== 57453", "== 57659")
assert t.count("＋v525 B1 +101）") == 1
t = t.replace("＋v525 B1 +101）", "＋v525 B1 +101＋v525 B2 +206）")
open(p, "w", encoding="utf-8").write(NOTE + "\n" + t)
print("gift185 done")
print("RESYNC OK")
