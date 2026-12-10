#!/usr/bin/env python3
"""v525 A1 resync：index.html 56751 -> 57053（淨 +302；A1 storyNodeTruth 五態＋
進度幕號序／合併第 6 幕／揭曉統一規則，commit 247f9c4d）。
全部 operative 釘行 difflib equal 映射、逐處斷言舊新行逐字相同（純漂移）；
單次掃描 dict 查表寫檔。歷史標籤唔郁。唔可重跑。"""
import difflib, os, re, subprocess
ROOT = "/home/hatch/workspace/linji-work525"
OLD = subprocess.run(["git", "show", "e900ef44:index.html"], cwd=ROOT,
                     capture_output=True, text=True, check=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("old", len(OLD) - 1, "new", len(NEW) - 1, "net", len(NEW) - len(OLD))
assert len(OLD) - 1 == 56751 and len(NEW) - 1 == 57053
sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            _map[i1 + k] = j1 + k
print("opcodes:", [(t, i2 - i1, j2 - j1) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != "equal"][:20])
print("n_replace_opcodes:", sum(1 for t, *_ in sm.get_opcodes() if t != "equal"))


def map0(o):
    n = _map.get(o)
    assert n is not None, f"0-based {o} no map: {OLD[o][:120]!r}"
    assert OLD[o] == NEW[n], f"{o}->{n} 內容唔同：舊 {OLD[o][:120]!r} 新 {NEW[n][:120]!r}"
    return n


def map1(o):
    return map0(o - 1) + 1


NOTE = ("# v525 A1 resync：index.html 淨 +302 行（56751→57053，storyNodeTruth 五態＋"
        "進度幕號序／合併第 6 幕／揭曉統一規則）；釘行 difflib 映射逐字核實；見 qa525/resync525a1.py。")


def read(name):
    return open(os.path.join(ROOT, "tests", name), encoding="utf-8").read()


def patch(name, mapping):
    p = os.path.join(ROOT, "tests", name)
    t = read(name)
    mapping = {k: v for k, v in mapping.items() if k != v[0]}
    for old, (new, want) in mapping.items():
        assert t.count(old) == want, (name, old, t.count(old), want)
    toks = list(mapping)
    for a in toks:
        for b in toks:
            assert a == b or a not in b, (name, a, b)
    if toks:
        pat = re.compile("|".join(re.escape(x) for x in sorted(toks, key=len, reverse=True)))
        t = pat.sub(lambda m: mapping[m.group(0)][0], t)
    open(p, "w", encoding="utf-8").write(NOTE + "\n" + t)
    print(name, {k: v[0] for k, v in mapping.items() if len(k) < 70})


CHAIN = {"＋v525D +14）": ("＋v525D +14＋v525 A1 +302）", 1),
         "== 56751": ("== 57053", 1)}
CHAIN_DEF = {"＋v525D +14，travel114": ("＋v525D +14＋v525 A1 +302，travel114", 1)}

# gift185：只有總行數鏈
patch("test_gift185_static.py", dict(CHAIN))

# tang171：總行數鏈＋DEF 標籤鏈尾＋openLoc DEF lines[51379]
t = read("test_tang171_static.py")
m = dict(CHAIN)
m.update(CHAIN_DEF)
for o in sorted(set(int(x) for x in re.findall(r"'function openLoc\(id, opts\)\{' in lines\[(\d+)\]", t))):
    m[f"lines[{o}]"] = (f"lines[{map0(o)}]", t.count(f"lines[{o}]"))
patch("test_tang171_static.py", m)

# tang173：總行數鏈＋DEF 標籤鏈尾＋openLoc DEF lines[51379]＋loc-acts-more171 lines[5466]
t = read("test_tang173_static.py")
m = dict(CHAIN)
m.update(CHAIN_DEF)
for o in sorted(set(int(x) for x in re.findall(r"'function openLoc\(id, opts\)\{' in lines\[(\d+)\]", t))):
    m[f"lines[{o}]"] = (f"lines[{map0(o)}]", t.count(f"lines[{o}]"))
for o in sorted(set(int(x) for x in re.findall(r"loc-acts-more171::after' in lines\[(\d+)\]", t))):
    m[f"lines[{o}]"] = (f"lines[{map0(o)}]", t.count(f"lines[{o}]"))
patch("test_tang173_static.py", m)

# tang152：lines()[19591] 函數定義＋lines()[19716] stub 呼叫（0-based）。
# 只掃非 # 開頭嘅行——檔頭歷史註解入面嘅 lines()[...] 係舊輪數字，唔郁。
t = read("test_tang152_static.py")
code = "\n".join(ln for ln in t.split("\n") if not ln.startswith("#"))
vals = sorted(set(int(x) for x in re.findall(r"lines\(\)\[(\d+)\]", code)))
patch("test_tang152_static.py",
      {f"lines()[{o}]": (f"lines()[{map0(o)}]", t.count(f"lines()[{o}]")) for o in vals})

# text125：ls[15287]／ls[15429]／ls[21523]（0-based）。
# 只掃非 # 開頭嘅行——檔頭歷史註解入面嘅 ls[...] 係舊輪數字，唔郁。
t = read("test_text125_static.py")
code = "\n".join(ln for ln in t.split("\n") if not ln.startswith("#"))
vals = sorted(set(int(x) for x in re.findall(r"(?<!\w)ls\[(\d+)\]", code) if int(x) > 1000))
patch("test_text125_static.py",
      {f"ls[{o}]": (f"ls[{map0(o)}]", t.count(f"ls[{o}]")) for o in vals})

# rom159：line_has 1-based 6 釘＋idx_lines[33075] 全佳行（0-based）
t = read("test_rom159_static.py")
m = {f"line_has({o},": (f"line_has({map1(int(o))},", 1)
     for o in re.findall(r"line_has\((\d+),", t)}
for o in re.findall(r"idx_lines\[(\d+)\]", t):
    if int(o) > 1000:
        m[f"idx_lines[{o}]"] = (f"idx_lines[{map0(int(o))}]", t.count(f"idx_lines[{o}]"))
patch("test_rom159_static.py", m)

# rom176：line(n) 1-based 6 釘
t = read("test_rom176_static.py")
vals = sorted(set(int(x) for x in re.findall(r"(?<!\w)line\((\d+)\)", t) if int(x) > 1000))
patch("test_rom176_static.py",
      {f"line({o})": (f"line({map1(o)})", t.count(f"line({o})")) for o in vals})

# travel114：FREE／COUNT 按 difflib 映射＋新檔掃描雙重核實；DEF／WRAPPER 按映射
t = read("test_travel114_static.py")
FREE = [int(v) for v in re.search(r"FREE_LINES = \{([^}]*)\}", t).group(1).split(",")]
COUNT = [int(v) for v in re.search(r"COUNT_LINES = \{([^}]*)\}", t).group(1).split(",")]
FLAGS = ("travelFree:true", "encDone:true", "forceRestore:true", "wf4Done:true")
d = int(re.search(r"DEF_LINE = (\d+)", t).group(1))
w = int(re.search(r"WRAPPER_LINE = (\d+)", t).group(1))
dn = map1(d)
wn = map1(w)
# difflib 映射舊 FREE／COUNT（逐行內容斷言在 map1 入面）
mapped_free = sorted(map1(v) for v in FREE)
mapped_count = sorted(map1(v) for v in COUNT)
# 新檔獨立掃描重算（同 resync524e 逻辑）
src = "\n".join(NEW)
st = src.find("function runSoftP0Checks(){")
dep = 0
jj = src.find("{", st)
for k in range(jj, len(src)):
    if src[k] == "{":
        dep += 1
    elif src[k] == "}":
        dep -= 1
        if dep == 0:
            jj = k
            break
TS, TE = src[:st].count("\n") + 1, src[:jj].count("\n") + 1
FN = []
CN = []
for ln, line in enumerate(NEW, 1):
    if "openLoc(" not in line or ln in (dn, wn) or TS <= ln <= TE or "back176" in line:
        continue
    (FN if any(f in line for f in FLAGS) else CN).append(ln)
print("travel old free/count", len(FREE), len(COUNT), "mapped", len(mapped_free),
      len(mapped_count), "rescanned", len(FN), len(CN), "DEF", d, "->", dn,
      "WRAPPER", w, "->", wn)
assert mapped_free == FN, ("FREE 映射≠重掃", set(mapped_free) ^ set(FN))
assert mapped_count == CN, ("COUNT 映射≠重掃", set(mapped_count) ^ set(CN))
patch("test_travel114_static.py", {
    "FREE_LINES = {" + ", ".join(str(v) for v in FREE) + "}":
        ("FREE_LINES = {" + ", ".join(str(v) for v in FN) + "}", 1),
    "COUNT_LINES = {" + ", ".join(str(v) for v in COUNT) + "}":
        ("COUNT_LINES = {" + ", ".join(str(v) for v in CN) + "}", 1),
    f"DEF_LINE = {d}": (f"DEF_LINE = {dn}", 1),
    f"WRAPPER_LINE = {w}": (f"WRAPPER_LINE = {wn}", 1)})
print("RESYNC525A1 OK")
