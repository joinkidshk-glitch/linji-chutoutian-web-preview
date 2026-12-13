#!/usr/bin/env python3
"""v535 resync: index.html 59582 -> 59685 lines (net +103, five P1 fixes).

Pure-drift pins remapped via difflib HEAD->worktree; every mapped pin
verified byte-identical. Intentional-spec assertions updated by hand
(button count 117->118 paintBar forced-day template; keepScene397:true
10->13 WF4 P1-4; spent118 freeBefore535; rom176 red-star wording;
v527g3 snapshot shim for sp-mode-choices strip + paper snapshot).
travel114 sets rebuilt from HEAD pins (worktree copy had a +93 mapping,
superseded: actual net +103, pins were 10 lines short).
"""
import difflib
import re
import subprocess

ROOT = "/home/hatch/workspace/linji-work535"
old = subprocess.check_output(
    ["git", "-C", ROOT, "show", "HEAD:index.html"], text=True).splitlines()
new = open(ROOT + "/index.html", encoding="utf-8").read().splitlines()
assert len(old) == 59582, len(old)
assert len(new) == 59685, len(new)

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

HDR = ("# v535 resync：index.html 淨 +103 行（59582→59685；五項 P1）；"
       "釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa535/resync535.py。\n")

# tang152: 0-indexed lines()[]
p = ROOT + "/tests/test_tang152_static.py"
sub_pairs(p, [(f"lines()[{o}]", f"lines()[{map_pin0(o, 'tang152')}]")
              for o in (20382, 20571)], HDR)

# rom159: line_has(1-indexed) + idx_lines[0-indexed]
p = ROOT + "/tests/test_rom159_static.py"
pairs = [(f"line_has({o},", f"line_has({map_pin(o, 'rom159')},")
         for o in (34940, 35965, 20519, 35820)]
pairs.append((f"idx_lines[{34967}]", f"idx_lines[{map_pin0(34967, 'rom159')}]"))
sub_pairs(p, pairs, HDR)

# rom176: line(1-indexed) pins + intentional red-star wording (P1-3 書面語)
p = ROOT + "/tests/test_rom176_static.py"
pairs = [(f"line({o})", f"line({map_pin(o, 'rom176')})")
         for o in (20517, 51762, 52116, 53840, 54055)]
pairs.append(("ok('紅星段新文案', '撞到嗰陣可以傾偈、送禮。' in html)",
              "ok('紅星段新文案', '遇見時可以傾談、送禮。' in html)"
              "  # v535 P1-3 書面語：撞到嗰陣可以傾偈→遇見時可以傾談"))
sub_pairs(p, pairs, HDR)

# text125: only third anchor drifted (+30 snapshot block); fix stale label too
p = ROOT + "/tests/test_text125_static.py"
sub_pairs(p, [(f"ls[{22471}]", f"ls[{map_pin0(22471, 'text125')}]"),
              ("applyFamilySafeToNode 第 22451 行冇 b.text 分支",
               f"applyFamilySafeToNode 第 {map_pin0(22471, 'text125') + 1} 行冇 b.text 分支")], HDR)

# travel114: rebuild sets from HEAD pins (worktree +93 mapping superseded)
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
assert "# v535 resync：index.html 淨 +93 行" in src
src = src.replace(
    "# v535 resync：index.html 淨 +93 行（五項 P1）；COUNT／FREE／DEF／WRAPPER 按 difflib 映射重寫，釘行內容逐字核實純漂移；saveQ 斷言同步 freeBefore535 寫法。",
    "# v535 resync：index.html 淨 +103 行（五項 P1；先前 +93 映射作廢，按 HEAD 釘行 difflib 重映射，見 qa535/resync535.py）；COUNT／FREE／DEF／WRAPPER 釘行內容逐字核實純漂移；saveQ 斷言同步 freeBefore535 寫法。", 1)
open(p, "w", encoding="utf-8").write(src)
print(p, "COUNT", count_new, "FREE", free_new, "DEF", def_new, "WRAP", wrap_new)

# total-lines / DEF chains (DEF shift +102: one insertion lands after DEF)
assert def_new - def_old == 102
for name in ("test_gift185_static.py", "test_tang171_static.py",
             "test_tang173_static.py"):
    p = ROOT + "/tests/" + name
    src = open(p, encoding="utf-8").read()
    assert src.count("59582") == 3, (name, src.count("59582"))
    src = src.replace("總行數 59582（", "總行數 59685（", 1)
    src = src.replace("＋v533 +30＋v534 +32）", "＋v533 +30＋v534 +32＋v535 +103）", 1)
    src = src.replace("== 59582", "== 59685", 1)
    if "openLoc DEF 行 54005（" in src:
        src = src.replace("openLoc DEF 行 54005（",
                          f"openLoc DEF 行 {def_new}（", 1)
        src = src.replace("＋v533 +96＋v534 +32，travel114 釘行）",
                          "＋v533 +96＋v534 +32＋v535 +102，travel114 釘行）", 1)
        assert "lines[54004]" in src  # DEF guard index (0-based DEF-1)
        src = src.replace("'function openLoc(id, opts){' in lines[54004]",
                          f"'function openLoc(id, opts){{' in lines[{def_new - 1}]", 1)
    open(p, "w", encoding="utf-8").write(HDR + src)
    print(p, "total/DEF updated")

# --- intentional-spec updates ---
# button count 117->118: v535 P1-1 paintBar forced-day startToday template +1
for name in ("test_v396_static.py", "test_v397_static.py", "test_v398_static.py"):
    p = ROOT + "/tests/" + name
    src = open(p, encoding="utf-8").read()
    assert src.count("靜態 <button 總數 117") == 1, name
    assert src.count('src.count("<button") == 117') == 1, name
    src = src.replace("靜態 <button 總數 117", "靜態 <button 總數 118", 1)
    src = src.replace('src.count("<button") == 117',
                      'src.count("<button") == 118', 1)
    src = src.replace("總數 115→117\n",
                      "總數 115→117；v535 P1-1：paintBar 強制日 startToday 大掣模板 +1，總數 117→118\n", 1)
    open(p, "w", encoding="utf-8").write(HDR + src)
    print(p, "button 117->118")

p = ROOT + "/tests/test_j8_528_static.py"
sub_pairs(p, [("ok('B-S3：掣唔係 button（掣數維持 117）', html.count('<button') == 117)",
               "ok('B-S3：掣唔係 button（掣數維持 118）', html.count('<button') == 118)")], HDR)

# v398 keepScene family 10->13: v535 P1-4 WF4 event card three states
p = ROOT + "/tests/test_v398_static.py"
src = open(p, encoding="utf-8").read()
old_a = 'src.count("keepScene397:true") == 10)  # 7 新＋afterDayModal／presentRestSleepDayEnd 2 舊＋doAudition 1（v399）；presentStartScheduleConfirm45 已於 v404 隨確認閘刪除（11→10）'
assert src.count(old_a) == 1
src = src.replace(old_a,
    'src.count("keepScene397:true") == 13)  # 7 新＋afterDayModal／presentRestSleepDayEnd 2 舊＋doAudition 1（v399）；presentStartScheduleConfirm45 已於 v404 隨確認閘刪除（11→10）；v535 P1-4 WF4 事件卡三態 +3（10→13）', 1)
open(p, "w", encoding="utf-8").write(src)
print(p, "keepScene 10->13")

# locpanel118 spent118: v535 P1-5 free judged before spend (freeBefore535)
p = ROOT + "/tests/test_locpanel118_static.py"
sub_pairs(p, [('ck("openLoc 有 spent118（travel114IsFree 判斷，唔改數）",\n   "const spent118 = !(typeof travel114IsFree" in openloc)',
               'ck("openLoc 有 spent118（v535：扣次前 freeBefore535 判免費，唔改數）",\n   "const spent118 = !freeBefore535" in openloc\n   and "const freeBefore535 = (typeof travel114IsFree" in openloc)')], HDR)

# v527g3 snapshot shim: v535 P1-2 strips sp-mode-choices, sets style,
# queries #story-play-root -> .sp-stage (+ optional .sp-choices paper)
p = ROOT + "/tests/test_v527g3_confirm_split.js"
old_shim = """  const fakeClone = { outerHTML: '<div class="sp-stage">STAGE</div>', querySelectorAll: (sel)=>[] };
  const fakeStage = { cloneNode: ()=>fakeClone };
  const savedDoc = global.document;
  global.document = { querySelector: (sel)=> sel === '#story-play-root .sp-stage' ? fakeStage : null };
  ok('G3 snapshot 有舞台回 outerHTML', storyStageSceneHtml527().indexOf('sp-stage') >= 0);"""
new_shim = """  const removedCls = [];
  const fakeClone = { outerHTML: '<div class="sp-stage">STAGE</div>', style: {},
    classList: { remove: (c)=>removedCls.push(c) }, querySelectorAll: (sel)=>[] };
  const fakeStage = { cloneNode: ()=>fakeClone };
  const fakeRoot = { querySelector: (sel)=> sel === '.sp-stage' ? fakeStage : null };
  const savedDoc = global.document;
  global.document = { querySelector: (sel)=> sel === '#story-play-root' ? fakeRoot : null,
    getElementById: ()=>null };
  ok('G3 snapshot 有舞台回 outerHTML', storyStageSceneHtml527().indexOf('sp-stage') >= 0);
  ok('G3 snapshot 剝 sp-mode-choices（v535 P1-2 撕邊唔漏落確認掣）',
    removedCls.indexOf('sp-mode-choices') >= 0);"""
sub_pairs(p, [(old_shim, new_shim)],
          "// v535 resync：snapshot shim 同步 P1-2（剝 sp-mode-choices＋紙面快照）；見 qa535/resync535.py。\n")

print("resync535 done")
