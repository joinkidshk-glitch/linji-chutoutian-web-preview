#!/usr/bin/env python3
"""v536 resync: index.html 59685 -> 59826 lines (net +141, source diversion).

Pure-drift pins remapped via difflib HEAD->worktree; every mapped pin
verified byte-identical. Intentional-spec assertions updated by hand:
awards gate wording now states eligible-work counts (cameo excluded,
vocal floor for music) instead of the old year-based gap sentence;
tests updated to the new exact wording.
"""
import difflib
import re
import subprocess

ROOT = "/home/hatch/workspace/linji-work536"
old = subprocess.check_output(
    ["git", "-C", ROOT, "show", "HEAD:index.html"], text=True).splitlines()
new = open(ROOT + "/index.html", encoding="utf-8").read().splitlines()
assert len(old) == 59685, len(old)
assert len(new) == 59826, len(new)

sm = difflib.SequenceMatcher(a=old, b=new, autojunk=False)
mapping = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            mapping[i1 + k + 1] = j1 + k + 1

def map_pin(ln, what):
    assert ln in mapping, f"{what} pin {ln} not in equal block"
    nl = mapping[ln]
    assert old[ln - 1] == new[nl - 1], f"{what} pin {ln}->{nl} differs"
    return nl

def map_pin0(ln0, what):
    return map_pin(ln0 + 1, what) - 1

def sub_pairs(path, pairs, header=None):
    src = open(path, encoding="utf-8").read()
    if header and src.startswith(header):
        print(path, "already resynced, skip"); return
    for o, _n in pairs:
        assert src.count(o) >= 1, (path, o, src.count(o))
    table = dict(pairs)
    pat = re.compile("|".join(re.escape(o) for o, _ in pairs))
    src = pat.sub(lambda m: table[m.group(0)], src)
    if header:
        src = header + src
    open(path, "w", encoding="utf-8").write(src)
    print(path, pairs)

HDR = ("# v536 resync：index.html 淨 +141 行（59685→59826；回報來源分流）；"
       "釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa536/resync536.py。\n")
HDR_JS = ("// v536 resync：獎項閘句改合資格口徑（臨記級不計算／歌藝下限），"
          "逐字期望同步新措辭；見 qa536/resync536.py。\n")

# tang152: 0-indexed lines()[]
p = ROOT + "/tests/test_tang152_static.py"
sub_pairs(p, [(f"lines()[{o}]", f"lines()[{map_pin0(o, 'tang152')}]")
              for o in (20412, 20601)], HDR)

# rom159: line_has(1-indexed) + idx_lines[0-indexed]
p = ROOT + "/tests/test_rom159_static.py"
pairs = [(f"line_has({o},", f"line_has({map_pin(o, 'rom159')},")
         for o in (35035, 12472, 36059, 14929, 20549, 35914)]
pairs.append((f"idx_lines[{35062}]", f"idx_lines[{map_pin0(35062, 'rom159')}]"))
sub_pairs(p, pairs, HDR)

# rom176: line(1-indexed) pins (10557 before all insertions, still maps)
p = ROOT + "/tests/test_rom176_static.py"
pairs = [(f"line({o})", f"line({map_pin(o, 'rom176')})")
         for o in (10557, 20547, 51864, 52218, 53942, 54158)]
sub_pairs(p, pairs, HDR)

# text125: third anchor + error-string line number
p = ROOT + "/tests/test_text125_static.py"
n125 = map_pin0(22501, "text125")
sub_pairs(p, [("ls[22501]", f"ls[{n125}]"),
              ("applyFamilySafeToNode 第 22502 行冇 b.text 分支",
               f"applyFamilySafeToNode 第 {n125 + 1} 行冇 b.text 分支")], HDR)

# travel114: rebuild sets from HEAD pins
head_src = subprocess.check_output(
    ["git", "-C", ROOT, "show", "HEAD:tests/test_travel114_static.py"], text=True)
def parse_set(name, src):
    m = re.search(name + r" = \{([^}]*)\}", src)
    return [int(x) for x in m.group(1).split(",") if x.strip()]
count_new = sorted(map_pin(ln, "COUNT") for ln in parse_set("COUNT_LINES", head_src))
free_new = sorted(map_pin(ln, "FREE") for ln in parse_set("FREE_LINES", head_src))
def_old = int(re.search(r"DEF_LINE = (\d+)", head_src).group(1))
wrap_old = int(re.search(r"WRAPPER_LINE = (\d+)", head_src).group(1))
def_new, wrap_new = map_pin(def_old, "DEF"), map_pin(wrap_old, "WRAPPER")
assert "function openLoc(id, opts){" in new[def_new - 1]
p = ROOT + "/tests/test_travel114_static.py"
src = open(p, encoding="utf-8").read()
src = re.sub(r"COUNT_LINES = \{[^}]*\}",
             lambda m: "COUNT_LINES = {" + ", ".join(map(str, count_new)) + "}",
             src, count=1)
src = re.sub(r"FREE_LINES = \{[^}]*\}",
             lambda m: "FREE_LINES = {" + ", ".join(map(str, free_new)) + "}",
             src, count=1)
src = re.sub(r"DEF_LINE = \d+", lambda m: f"DEF_LINE = {def_new}", src, count=1)
src = re.sub(r"WRAPPER_LINE = \d+", lambda m: f"WRAPPER_LINE = {wrap_new}", src, count=1)
open(p, "w", encoding="utf-8").write(HDR + src)
print(p, "COUNT", count_new, "FREE", free_new, "DEF", def_new, "WRAP", wrap_new)

# total-lines / DEF chains
for name in ("test_gift185_static.py", "test_tang171_static.py",
             "test_tang173_static.py"):
    p = ROOT + "/tests/" + name
    src = open(p, encoding="utf-8").read()
    assert src.count("59685") >= 2, (name, src.count("59685"))
    src = src.replace("總行數 59685（", "總行數 59826（", 1)
    src = src.replace("＋v533 +30＋v534 +32＋v535 +103）",
                      "＋v533 +30＋v534 +32＋v535 +103＋v536 +141）", 1)
    src = src.replace("== 59685", "== 59826", 1)
    if "openLoc DEF 行 54107（" in src:
        src = src.replace("openLoc DEF 行 54107（",
                          f"openLoc DEF 行 {def_new}（", 1)
        src = src.replace("＋v533 +96＋v534 +32＋v535 +102，travel114 釘行）",
                          f"＋v533 +96＋v534 +32＋v535 +102＋v536 +{def_new - def_old}，travel114 釘行）", 1)
        assert "lines[54106]" in src, name
        src = src.replace("'function openLoc(id, opts){' in lines[54106]",
                          f"'function openLoc(id, opts){{' in lines[{def_new - 1}]", 1)
    open(p, "w", encoding="utf-8").write(HDR + src)
    print(p, "total/DEF updated")

# --- intentional-spec updates: awards gate wording (eligible-work basis) ---
# awards62: gap sentence now says eligible works
p = ROOT + "/tests/test_awards62_logic.js"
sub_pairs(p, [("ok('請柬門檻行：新人出差額', /還差 2 部電視作品/.test(gateLow));",
               "ok('請柬門檻行：新人出差額（v536 合資格口徑）', /還差 2 部合資格電視作品先夠入圍（近兩年合資格作品現在 0\\/2 部；臨記級作品不計算）/.test(gateLow));")],
          HDR_JS)

# awards188 logic + static: role-gate sentence now says eligible lead/support
p = ROOT + "/tests/test_awards188_logic.js"
sub_pairs(p, [("ok('端到端：請柬門檻行講明角色閘原因', /未做過主角／配角級作品/.test(gateLow));",
               "ok('端到端：請柬門檻行講明角色閘原因（v536 合資格口徑）', /未做過合資格的主角／配角級作品（臨記級作品不計算），入圍不到演員獎/.test(gateLow));")],
          HDR_JS)
p = ROOT + "/tests/test_awards188_static.py"
sub_pairs(p, [("'未做過主角／配角級作品' in gate_fn",
               "'未做過合資格的主角／配角級作品（臨記級作品不計算），入圍不到演員獎' in gate_fn")],
          HDR)

# awards192 logic + static: film/tv gate sentence new wording
p = ROOT + "/tests/test_awards192_logic.js"
sub_pairs(p, [("ok('N2：電影版閘句逐字不變', gateFilm.indexOf('嗰年未做過主角／配角級作品，入圍唔到演員獎') >= 0);",
               "ok('N2：電影版閘句（v536 合資格口徑）', gateFilm.indexOf('未做過合資格的主角／配角級作品（臨記級作品不計算），入圍不到演員獎') >= 0);"),
              ("ok('N2：電視版閘句逐字不變', gateTv.indexOf('嗰年未做過主角／配角級作品，入圍唔到演員獎') >= 0);",
               "ok('N2：電視版閘句（v536 合資格口徑）', gateTv.indexOf('未做過合資格的主角／配角級作品（臨記級作品不計算），入圍不到演員獎') >= 0);")],
          HDR_JS)
p = ROOT + "/tests/test_awards192_static.py"
sub_pairs(p, [("chk('N2：電影／電視版閘句仲在位', '嗰年未做過主角／配角級作品，入圍唔到演員獎' in gate_fn)",
               "chk('N2：電影／電視版閘句仲在位（v536 合資格口徑）', '未做過合資格的主角／配角級作品（臨記級作品不計算），入圍不到演員獎' in gate_fn)")],
          HDR)

# awards200 logic + static: gap sentences (invite + season hint) new wording
p = ROOT + "/tests/test_awards200_logic.js"
sub_pairs(p, [
    ("const NEED200 = ['今年還差 ', '入場觀禮', '你競逐的獎項'];",
     "const NEED200 = ['部合資格', '入場觀禮', '你競逐的獎項'];"),
    ("gapAd.indexOf('今晚席位：觀禮。今年還差 1 部廣告作品先夠入圍（現在 0/1）。') >= 0);",
     "gapAd.indexOf('今晚席位：觀禮。還差 1 部合資格廣告作品先夠入圍（近兩年合資格作品現在 0/1 部；臨記級作品不計算）。') >= 0);"),
    ("gapFilm.indexOf('今年還差 1 部電影作品先夠入圍（現在 1/2）') >= 0);",
     "gapFilm.indexOf('還差 1 部合資格電影作品先夠入圍（近兩年合資格作品現在 1/2 部；臨記級作品不計算）') >= 0);"),
    ("noGap.indexOf('仲差') < 0 && noGap.indexOf('嗰年未做過主角／配角級作品，入圍唔到演員獎') >= 0);",
     "noGap.indexOf('仲差') < 0 && noGap.indexOf('未做過合資格的主角／配角級作品（臨記級作品不計算），入圍不到演員獎') >= 0);"),
    ("hintAd.indexOf('今季就係「維港街招・年度廣告賞」：今年還差 1 部廣告作品先夠入圍——近來接廣告通告要留神。') >= 0);",
     "hintAd.indexOf('今季就係「維港街招・年度廣告賞」：還差 1 部合資格廣告作品先夠入圍（臨記級作品不計算）——近來接廣告通告要留神。') >= 0);"),
    ("galInvite.indexOf('今年還差 1 部電影作品先夠入圍（現在 0/1）') >= 0);",
     "galInvite.indexOf('還差 1 部合資格電影作品先夠入圍（近兩年合資格作品現在 0/1 部；臨記級作品不計算）') >= 0);"),
], HDR_JS)
p = ROOT + "/tests/test_awards200_static.py"
sub_pairs(p, [
    ("NEED200 = ['今年還差 ', '入場觀禮', '你競逐的獎項']",
     "NEED200 = ['部合資格', '入場觀禮', '你競逐的獎項']"),
    ("chk('N1：邀請函閘句 gap 句加「今年」', '今年還差 \" + st.gapWorks' in gate_fn)",
     "chk('N1：邀請函閘句 gap 句（v536 合資格口徑）', '還差 \" + st.gapWorks + \" 部合資格\"' in gate_fn)"),
    ("chk('N1：季前提示 gap 句加「今年」', '今年還差 \" + sd.gapWorks' in hint_fn)",
     "chk('N1：季前提示 gap 句（v536 合資格口徑）', '還差 \" + sd.gapWorks + \" 部合資格\"' in hint_fn)"),
    ("chk('N1：兩邊 gap 句寫法一致（同一個「今年仲差 N 部 X 作品先夠入圍」句式）',\n    gate_fn.count('今年還差') == 1 and hint_fn.count('今年還差') == 1)",
     "chk('N1：兩邊 gap 句寫法一致（同一個「還差 N 部合資格 X 作品先夠入圍」句式）',\n    gate_fn.count('部合資格') >= 1 and hint_fn.count('部合資格') == 1)"),
    ("chk('N1：角色閘句「嗰年未做過主角／配角級作品」唔郁',\n    '嗰年未做過主角／配角級作品，入圍唔到演員獎' in gate_fn)",
     "chk('N1：角色閘句（v536 合資格口徑）',\n    '未做過合資格的主角／配角級作品（臨記級作品不計算），入圍不到演員獎' in gate_fn)"),
], HDR)

# awards213: stamped/old gate gap sentences
p = ROOT + "/tests/test_awards213_logic.js"
sub_pairs(p, [
    ("gateStamped.indexOf('6月1日席位：觀禮。今年還差 1 部唱片作品先夠入圍（現在 0/1）。') >= 0);",
     "gateStamped.indexOf('6月1日席位：觀禮。還差 1 部合資格唱片作品先夠入圍（近兩年合資格作品現在 0/1 部；臨記級作品不計算）。') >= 0);"),
    ("gateOld.indexOf('今晚席位：觀禮。今年還差 1 部唱片作品先夠入圍（現在 0/1）。') >= 0);",
     "gateOld.indexOf('今晚席位：觀禮。還差 1 部合資格唱片作品先夠入圍（近兩年合資格作品現在 0/1 部；臨記級作品不計算）。') >= 0);"),
], HDR_JS)

print("resync536 done (awards200_static pending manual)")
