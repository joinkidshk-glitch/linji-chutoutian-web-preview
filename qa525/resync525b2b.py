#!/usr/bin/env python3
"""v525 B2 resync 續：rom159／rom176／tang152／text125 行號釘（上一輪 suite 新 FAIL 4 檔，
全部純漂移）。difflib equal 映射、逐處斷言舊新行逐字相同；單次掃描 dict 查表寫檔。
歷史標籤（ok 名入面嘅 L 號）唔郁。唔可重跑。"""
import difflib, os, re, subprocess
ROOT = "/home/hatch/workspace/linji-work525"
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True, check=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(OLD) - 1 == 57453 and len(NEW) - 1 == 57659
sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            _map[i1 + k] = j1 + k


def map1(o):  # 1-based
    n = _map.get(o - 1)
    assert n is not None, f"1-based {o} no map: {OLD[o-1][:120]!r}"
    assert OLD[o - 1] == NEW[n], f"{o}->{n+1} 內容唔同：舊 {OLD[o-1][:120]!r} 新 {NEW[n][:120]!r}"
    return n + 1


def map0(o):  # 0-based
    n = _map.get(o)
    assert n is not None, f"0-based {o} no map: {OLD[o][:120]!r}"
    assert OLD[o] == NEW[n], f"{o}->{n} 內容唔同：舊 {OLD[o][:120]!r} 新 {NEW[n][:120]!r}"
    return n


NOTE = ("# v525 B2 resync：index.html 淨 +206 行（57453→57659）；釘行 difflib 映射逐字核實；"
        "見 qa525/resync525b2b.py。")

# rom159（1-based line_has）：33411／34337／19770／34192；全佳查實行 0-based 33438
r159 = {33411: map1(33411), 34337: map1(34337), 19770: map1(19770), 34192: map1(34192)}
r159_0 = map0(33438)
print("rom159", r159, "全佳 0-based", 33438, "->", r159_0)
assert "查實" in NEW[r159_0]
assert "v20a159 ROM159 Phase 1" in NEW[r159[33411] - 1]
assert "COMMIT48_NODES.CMT_lan_commit" in NEW[r159[34337] - 1]
assert "rom159ApplyGiftOverrides()" in NEW[r159[19770] - 1]
assert "function rom159SoMeetGate" in NEW[r159[34192] - 1]

# rom176（1-based line()）：19768／49851／50205／51917／52128
r176 = {19768: map1(19768), 49851: map1(49851), 50205: map1(50205), 51917: map1(51917), 52128: map1(52128)}
print("rom176", r176)
assert "GIFT_REACT = giftReact" in NEW[r176[19768] - 1] and "rom176ApplyGiftOverrides()" in NEW[r176[19768] - 1]
assert NEW[r176[49851] - 1].startswith("/* ===== v20a176 ROM176")
assert NEW[r176[50205] - 1].startswith("function rom176ApplyGiftOverrides()")
assert NEW[r176[51917] - 1].startswith("function addLocTalkGiftActs(add, L, npcId)")
assert "rom176TryIntercept(id)" in NEW[r176[52128] - 1]

# tang152（0-based lines()）：19697／19822
t152 = {19697: map0(19697), 19822: map0(19822)}
print("tang152", t152)
assert NEW[t152[19697]].startswith("function normaliseTangStub152(pack){")
assert NEW[t152[19822]].strip().startswith("try{ normaliseTangStub152(rom2);")

# text125（0-based ls[]）：21645
t125 = map0(21645)
print("text125 ls[21645] ->", t125)
assert 'if(typeof b.text === "string" && b.text){' in NEW[t125]


def read(name):
    return open(os.path.join(ROOT, "tests", name), encoding="utf-8").read()


def write(name, t):
    open(os.path.join(ROOT, "tests", name), "w", encoding="utf-8").write(t)
    print(name, "done")


def patch_single(name, mapping, note=True):
    """mapping: {old_str: (new_str, count)}；單次掃描 dict 查表。"""
    t = read(name)
    for old, (new, want) in mapping.items():
        assert t.count(old) == want, (name, old, t.count(old), want)
    toks = list(mapping)
    for a in toks:
        for b in toks:
            assert a == b or a not in b, (name, a, b)
    pat = re.compile("|".join(re.escape(x) for x in sorted(toks, key=len, reverse=True)))
    t = pat.sub(lambda m: mapping[m.group(0)][0], t)
    write(name, (NOTE + "\n" + t) if note else t)


# rom159：四個 line_has 數字＋全佳 idx_lines 索引
patch_single("test_rom159_static.py", {
    "line_has(33411,": (f"line_has({r159[33411]},", 1),
    "line_has(34337,": (f"line_has({r159[34337]},", 1),
    "line_has(19770,": (f"line_has({r159[19770]},", 1),
    "line_has(34192,": (f"line_has({r159[34192]},", 1),
    "idx_lines[33438]": (f"idx_lines[{r159_0}]", 1),
})
# rom176：五個 line() 數字
patch_single("test_rom176_static.py", {
    "line(19768)": (f"line({r176[19768]})", 2),
    "line(49851)": (f"line({r176[49851]})", 1),
    "line(50205)": (f"line({r176[50205]})", 1),
    "line(51917)": (f"line({r176[51917]})", 1),
    "line(52128)": (f"line({r176[52128]})", 1),
})
# tang152：兩個 lines() 索引
patch_single("test_tang152_static.py", {
    "lines()[19697]": (f"lines()[{t152[19697]}]", 1),
    "lines()[19822]": (f"lines()[{t152[19822]}]", 1),
})
# text125：ls[21645]＋len guard（+191 同段）
patch_single("test_text125_static.py", {
    "ls[21645]": (f"ls[{t125}]", 1),
    "len(ls) < 19031": ("len(ls) < 19222", 1),
})
print("RESYNC B2b OK")
