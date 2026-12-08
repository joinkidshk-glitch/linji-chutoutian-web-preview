#!/usr/bin/env python3
"""v516 resync：index.html 淨 +9 行（v515 56915 → v516 56924）。
插入點（git diff -U0 HEAD 核實，舊行 1-based）：
  +1 @舊 L5782 後（F9 ending375-sheet 隱藏 home-awi 人像卡）
  +1 @舊 L5929 後（F6 有印章鎖定通告 pills 底距 10px）
  +3 @舊 L9944 後（F7 通告欄提示行 2 行＋G2 order:-1 1 行）
  +1 @舊 L52382 後（G6 cafe_cha 682 底距 +6 行）
  +2 @舊 L52401（F5 locpanel465AlignActs 改寫，1 行變 3 行，內容有改）
  +1 @舊 L53215 後（F7 doScout board-more516 note 行）
淨：1＋1＋3＋1＋2＋1＝+9。段 shift（舊 1-based → 新）：
  ≤5782 ＋0；5783–5929 ＋1；5930–9944 ＋2；9945–52382 ＋5；
  52383–52401 ＋6；52402–53215 ＋8；≥53216 ＋9。
釘行按 difflib 映射重寫，內容逐字核實純漂移；手算段 shift 作交叉核對。
只改非註解行（行首可選空白＋# 開頭者唔郁，歷史標籤保留）。
總行數鏈追加 ＋v516 +9，== 56915 → == 56924。
注意：腳本唔可重跑（第二次會雙重移位）；中途失敗要 git checkout -- tests/ 還原測試檔再重跑一次。
還原後必須逐檔核實非 resync 嘅測試改動仲喺度（v516 輪內改動）：
  tests/test_awards207_static.py、tests/test_awards211_static.py（F4 帽 749px）、
  tests/test_story179_logic.js（F2「何生信任」L52,55）。
"""
import difflib, os, re, subprocess

ROOT = "/home/hatch/workspace/linji-work516"
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("old lines", len(OLD) - 1, "new lines", len(NEW) - 1, "net", len(NEW) - len(OLD))
assert len(OLD) - 1 == 56915, f"old \\n count must be 56915, got {len(OLD)-1}"
assert len(NEW) - 1 == 56924, f"new \\n count must be 56924, got {len(NEW)-1}"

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
# 段 shift 交叉核對：插入點前後各一錨
assert map1(5782) == 5782 and map1(5783) == 5784, "5782 插入點映射唔啱"
assert map1(5929) == 5930 and map1(5930) == 5932, "5929 插入點映射唔啱"
assert map1(9944) == 9946 and map1(9945) == 9950, "9944 插入點映射唔啱"
assert map1(52382) == 52387 and map1(52383) == 52389, "52382 插入點映射唔啱"
assert map1(53215) == 53223 and map1(53216) == 53225, "53215 插入點映射唔啱"
assert map1(51487) == 51492, f"openLoc DEF 應 +5，map 得 {map1(51487)}"
verify_pin(51487, 51492, "function openLoc(id, opts){")
assert map1(5513) == 5513, f"L5356 應唔郁，map 得 {map1(5513)}"
verify_pin(5513, 5513, "loc-acts-more171::after")

# rom159：6 個 line_has 釘（1-based）＋全佳行（0-based idx_lines[33203]）
ROM159 = [(33176, "v20a159 ROM159 Phase 1"), (12384, "rom159GainAllowed(k)"),
          (34102, "COMMIT48_NODES.CMT_lan_commit"), (14800, "rom159PrepareNode(node)"),
          (19763, "rom159ApplyGiftOverrides()"), (33957, "function rom159SoMeetGate")]
ROM159_NEW = {}
for o, frag in ROM159:
    n = map1(o)
    verify_pin(o, n, frag)
    ROM159_NEW[o] = n
assert map0(33203) == 33208, f"全佳行 0-based 應 33203→33208，map 得 {map0(33203)}"
assert OLD[33203] == NEW[33208] and "查實" in NEW[33208], "全佳行內容唔同"
assert "\n".join(NEW).count("全佳") == 1, "全佳應只出現 1 次"
print("rom159:", ROM159, "->", [ROM159_NEW[o] for o, _ in ROM159], "全佳 0-based 33203->33208")

# rom176：6 個 line() 釘（1-based）
ROM176 = [(10527, '  lan:{ id:"lan", name:"藍若曦"'), (19761, "GIFT_REACT = giftReact"),
          (49267, "/* ===== v20a176 ROM176"), (49626, "function rom176ApplyGiftOverrides()"),
          (51340, "function addLocTalkGiftActs(add, L, npcId)"), (51532, "rom176TryIntercept(id)")]
ROM176_NEW = {}
for o, frag in ROM176:
    n = map1(o)
    verify_pin(o, n, frag)
    ROM176_NEW[o] = n
assert "rom176ApplyGiftOverrides()" in NEW[19766 - 1], "載入點新行欠呼叫注入"
print("rom176:", [o for o, _ in ROM176], "->", [ROM176_NEW[o] for o, _ in ROM176])

# tang152：2 個 lines() 釘（0-based）
assert map0(19690) == 19695, f"tang152 函數行 0-based 應 19690→19695，map 得 {map0(19690)}"
assert NEW[19695].startswith("function normaliseTangStub152(pack){"), f"tang152 函數行內容唔啱：{NEW[19695][:100]!r}"
assert map0(19815) == 19820, f"tang152 呼叫行 0-based 應 19815→19820，map 得 {map0(19815)}"
assert NEW[19820].strip().startswith("try{ normaliseTangStub152(rom2);"), f"tang152 呼叫行內容唔啱：{NEW[19820][:100]!r}"
print("tang152: 0-based 19690->19695, 19815->19820")

# text125：3 個 ls[] 釘（0-based）
FB = '(typeof b.text === "string" && b.text ? [b.text] : [])'
assert map0(15387) == 15392, f"currentLine 0-based 應 15387→15392，map 得 {map0(15387)}"
assert FB in NEW[15392], "currentLine 新行欠 fallback"
assert map0(15529) == 15534, f"advance 0-based 應 15529→15534，map 得 {map0(15529)}"
assert FB in NEW[15534], "advance 新行欠 fallback"
assert map0(21629) == 21634, f"applyFamilySafe 0-based 應 21629→21634，map 得 {map0(21629)}"
assert 'if(typeof b.text === "string" && b.text){' in NEW[21634], "applyFamilySafe 新行欠 b.text 分支"
print("text125: 0-based 15387->15392, 15529->15534, 21629->21634")

# travel114：DEF_LINE 51487→51492、WRAPPER_LINE 37190→37195（皆 ＋5，純漂移）＋
# FREE_LINES／COUNT_LINES 全部 1-based 釘
FREE_OLD = [10758, 10759, 12360, 19211, 19212, 19224, 19225, 19236, 19237, 19332, 32324, 33778, 33779, 33869, 36254, 36287, 49032, 49161, 49258, 49466, 49510, 49516, 49583, 49585, 49588, 49615, 50426, 50447, 51303, 51385, 51449, 51450, 51814, 51844, 51881, 52040, 52045, 53213, 54330, 54951, 55073, 55074, 55111, 55112, 55141, 56190]
COUNT_OLD = [20348, 24394, 24499, 27178, 28569, 29691, 29694, 29725, 36483, 55198, 55407, 55575, 55596]
FREE_FLAGS = ("travelFree:true", "encDone:true", "forceRestore:true", "wf4Done:true")
FREE_NEW = [map1(v) for v in FREE_OLD]
COUNT_NEW = [map1(v) for v in COUNT_OLD]
for o, n in zip(FREE_OLD, FREE_NEW):
    assert OLD[o - 1] == NEW[n - 1], f"FREE pin {o}->{n} 內容唔同"
    assert any(f in NEW[n - 1] for f in FREE_FLAGS), f"FREE pin {n} 新行欠旗"
for o, n in zip(COUNT_OLD, COUNT_NEW):
    assert OLD[o - 1] == NEW[n - 1], f"COUNT pin {o}->{n} 內容唔同"
    assert not any(f in NEW[n - 1] for f in FREE_FLAGS), f"COUNT pin {n} 新行帶旗"
print("travel114 FREE moved:", sorted(set(zip(FREE_OLD, FREE_NEW)) - set((v, v) for v in FREE_OLD)))
print("travel114 COUNT moved:", sorted(set(zip(COUNT_OLD, COUNT_NEW)) - set((v, v) for v in COUNT_OLD)))
# 手算交叉核對：≤52382 ＋5；52402–53215 ＋8；≥53216 ＋9
for o, n in zip(FREE_OLD, FREE_NEW):
    exp = o + (5 if o <= 52382 else 8 if o <= 53215 else 9)
    assert n == exp, f"FREE {o} 手算 {exp} ≠ difflib {n}"
for o, n in zip(COUNT_OLD, COUNT_NEW):
    exp = o + (5 if o <= 52382 else 9)
    assert n == exp, f"COUNT {o} 手算 {exp} ≠ difflib {n}"
assert map1(37190) == 37195, f"WRAPPER 應 +5，map 得 {map1(37190)}"
verify_pin(37190, 37195, "openLoc: function(id, opts){ openLoc(id, opts); }")
# DEF_LINE／WRAPPER_LINE 係常數，見下面 travel114 patch 段

NOTE = "# v516 resync：index.html 淨 +9 行（v515 56915 → v516 56924）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa516/resync516.py。"

def patch_count_chain(path, count_src):
    """總行數鏈：== 56915 → == 56924，鏈尾追加 ＋v516 +9。只改含 count 斷言嗰行。"""
    lines = open(path, encoding="utf-8").read().split("\n")
    changed = 0
    for li, ln in enumerate(lines):
        if count_src in ln and "== 56915" in ln:
            assert "＋v515 +13）" in ln, f"{path}:{li+1} 鏈尾唔係 v515 +13：{ln[-80:]}"
            assert ln.count("＋v515 +13）") == 1, f"{path}:{li+1} 鏈尾出現多次"
            lines[li] = ln.replace("== 56915", "== 56924").replace("＋v515 +13）", "＋v515 +13＋v516 +9）")
            changed += 1
    assert changed == 1, f"{path} count 斷言改咗 {changed} 行（預期 1）"
    lines.insert(0, NOTE)
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    print("patched", path, "count chain")

def patch_pairs(path, pairs):
    """單次掃描 dict 查表改行號對；pairs 為 (舊字串, 新字串)，逐對斷言出現次數。"""
    text = open(path, encoding="utf-8").read()
    for old, new in pairs:
        n = text.count(old)
        assert n >= 1, f"{path}: 搵唔到 {old!r}"
        text = text.replace(old, new)
        print(f"patched {path}: {old!r} x{n} -> {new!r}")
    text = NOTE + "\n" + text
    open(path, "w", encoding="utf-8").write(text)

patch_count_chain(ROOT + "/tests/test_gift185_static.py", 'html.count("\\n")')
patch_count_chain(ROOT + "/tests/test_tang171_static.py", "src.count('\\n')")
patch_count_chain(ROOT + "/tests/test_tang173_static.py", "src.count('\\n')")

# tang171／tang173：openLoc DEF lines[51486] → lines[51491]（0-based；L5356 lines[5512] 唔郁，唔改）
for name in ("test_tang171_static.py", "test_tang173_static.py"):
    p = ROOT + "/tests/" + name
    text = open(p, encoding="utf-8").read()
    assert text.count("lines[51486]") == 1, f"{name}: lines[51486] 出現 {text.count('lines[51486]')} 次（預期 1）"
    text = text.replace("lines[51486]", "lines[51491]")
    open(p, "w", encoding="utf-8").write(text)
    print("patched", name, "DEF lines[51486]->lines[51491]")

# rom159：6 個 line_has 釘（1-based，ok 名歷史標籤唔郁）＋全佳行（0-based）
patch_pairs(ROOT + "/tests/test_rom159_static.py", [
    ("line_has(33176,", "line_has(33181,"),
    ("line_has(12384,", "line_has(12389,"),
    ("line_has(34102,", "line_has(34107,"),
    ("line_has(14800,", "line_has(14805,"),
    ("line_has(19763,", "line_has(19768,"),
    ("line_has(33957,", "line_has(33962,"),
    ("idx_lines[33203]", "idx_lines[33208]"),
])

# rom176：6 個 line() 釘（1-based，ok 名歷史標籤唔郁；line(19761) 同行出現 2 次）
patch_pairs(ROOT + "/tests/test_rom176_static.py", [
    ('line(10527)', 'line(10532)'),
    ('line(19761)', 'line(19766)'),
    ('line(49267)', 'line(49272)'),
    ('line(49626)', 'line(49631)'),
    ('line(51340)', 'line(51345)'),
    ('line(51532)', 'line(51537)'),
])

# tang152：2 個 lines() 釘（0-based）
patch_pairs(ROOT + "/tests/test_tang152_static.py", [
    ("lines()[19690]", "lines()[19695]"),
    ("lines()[19815]", "lines()[19820]"),
])

# text125：3 個 ls[] 釘（0-based；len guard 係下限，唔郁）
patch_pairs(ROOT + "/tests/test_text125_static.py", [
    ("ls[15387]", "ls[15392]"),
    ("ls[15529]", "ls[15534]"),
    ("ls[21629]", "ls[21634]"),
])

# travel114：DEF_LINE／WRAPPER_LINE 常數＋FREE_LINES／COUNT_LINES 集合重寫（保持升序）
p = ROOT + "/tests/test_travel114_static.py"
text = open(p, encoding="utf-8").read()
assert "DEF_LINE = 51487" in text and "WRAPPER_LINE = 37190" in text, "DEF/WRAPPER 常數唔 match"
text = text.replace("DEF_LINE = 51487", "DEF_LINE = 51492", 1).replace("WRAPPER_LINE = 37190", "WRAPPER_LINE = 37195", 1)
print("patched travel114 DEF_LINE 51487->51492, WRAPPER_LINE 37190->37195")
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

print("RESYNC516 OK")
