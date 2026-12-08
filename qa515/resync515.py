#!/usr/bin/env python3
"""v515 resync：index.html 淨 +13 行（v514 56902 → v515 56915）。
插入點（git diff -U0 HEAD 核實，舊行 1-based）：
  +2 @舊 L6292 後（day-res mask 規則）
  +3 @舊 L9232 後（nb-fade440 規則）
  +1 @舊 L9983 後（ending410 home-tabs 規則）
  +4 @舊 L52372–52373（locpanel118AnchorOwner 2 行變 6 行，內容有改）
  +3 @舊 L53235 後（doScout 規則）
淨：2＋3＋1＋4＋3＝+13。段 shift（舊 1-based → 新）：
  ≤6292 ＋0；6293–9232 ＋2；9233–9983 ＋5；9984–52371 ＋6；
  52372–52373 內容改寫（唔係純漂移，區內無釘）；52374–53235 ＋10；≥53236 ＋13。
釘行按 difflib 映射重寫，內容逐字核實純漂移；手算段 shift 作交叉核對。
只改非註解行（行首可選空白＋# 開頭者唔郁，歷史標籤保留）。
總行數鏈追加 ＋v515 +13，== 56902 → == 56915。
注意：腳本唔可重跑（第二次會雙重移位）；中途失敗要 git checkout -- tests/ 還原測試檔再重跑一次。
還原後必須逐檔核實非 resync 嘅測試改動仲喺度（v515 輪內改動）：
  tests/test_locpanel118_logic.js、tests/test_locpanel118_static.py（F6）、
  tests/test_locfull120_logic.js（tuck-6 同步）、tests/test_costume265_static.py（fix2-1）。
"""
import difflib, os, re, subprocess

ROOT = "/home/hatch/workspace/linji-work515"
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("old lines", len(OLD) - 1, "new lines", len(NEW) - 1, "net", len(NEW) - len(OLD))
assert len(OLD) - 1 == 56902, f"old \\n count must be 56902, got {len(OLD)-1}"
assert len(NEW) - 1 == 56915, f"new \\n count must be 56915, got {len(NEW)-1}"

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
assert map1(6292) == 6292 and map1(6293) == 6295, "6292 插入點映射唔啱"
assert map1(9232) == 9234 and map1(9233) == 9238, "9232 插入點映射唔啱"
assert map1(9983) == 9988 and map1(9984) == 9990, "9983 插入點映射唔啱"
assert map1(52371) == 52377 and map1(52374) == 52384, "52372 改寫區映射唔啱"
assert map1(53235) == 53245 and map1(53236) == 53249, "53235 插入點映射唔啱"
assert map1(51481) == 51487, f"openLoc DEF 應 +6，map 得 {map1(51481)}"
verify_pin(51481, 51487, "function openLoc(id, opts){")
assert map1(5513) == 5513, f"L5356 應唔郁，map 得 {map1(5513)}"
verify_pin(5513, 5513, "loc-acts-more171::after")

# rom159：6 個 line_has 釘（1-based）＋全佳行（0-based idx_lines[33197]）
ROM159 = [(33170, "v20a159 ROM159 Phase 1"), (12378, "rom159GainAllowed(k)"),
          (34096, "COMMIT48_NODES.CMT_lan_commit"), (14794, "rom159PrepareNode(node)"),
          (19757, "rom159ApplyGiftOverrides()"), (33951, "function rom159SoMeetGate")]
ROM159_NEW = {}
for o, frag in ROM159:
    n = map1(o)
    verify_pin(o, n, frag)
    ROM159_NEW[o] = n
assert map0(33197) == 33203, f"全佳行 0-based 應 33197→33203，map 得 {map0(33197)}"
assert OLD[33197] == NEW[33203] and "查實" in NEW[33203], "全佳行內容唔同"
assert "\n".join(NEW).count("全佳") == 1, "全佳應只出現 1 次"
print("rom159:", ROM159, "->", [ROM159_NEW[o] for o, _ in ROM159], "全佳 0-based 33197->33203")

# rom176：6 個 line() 釘（1-based）
ROM176 = [(10521, '  lan:{ id:"lan", name:"藍若曦"'), (19755, "GIFT_REACT = giftReact"),
          (49261, "/* ===== v20a176 ROM176"), (49620, "function rom176ApplyGiftOverrides()"),
          (51334, "function addLocTalkGiftActs(add, L, npcId)"), (51526, "rom176TryIntercept(id)")]
ROM176_NEW = {}
for o, frag in ROM176:
    n = map1(o)
    verify_pin(o, n, frag)
    ROM176_NEW[o] = n
assert "rom176ApplyGiftOverrides()" in NEW[19761 - 1], "載入點新行欠呼叫注入"
print("rom176:", [o for o, _ in ROM176], "->", [ROM176_NEW[o] for o, _ in ROM176])

# tang152：2 個 lines() 釘（0-based）
assert map0(19684) == 19690, f"tang152 函數行 0-based 應 19684→19690，map 得 {map0(19684)}"
assert NEW[19690].startswith("function normaliseTangStub152(pack){"), f"tang152 函數行內容唔啱：{NEW[19690][:100]!r}"
assert map0(19809) == 19815, f"tang152 呼叫行 0-based 應 19809→19815，map 得 {map0(19809)}"
assert NEW[19815].strip().startswith("try{ normaliseTangStub152(rom2);"), f"tang152 呼叫行內容唔啱：{NEW[19815][:100]!r}"
print("tang152: 0-based 19684->19690, 19809->19815")

# text125：3 個 ls[] 釘（0-based）
FB = '(typeof b.text === "string" && b.text ? [b.text] : [])'
assert map0(15381) == 15387, f"currentLine 0-based 應 15381→15387，map 得 {map0(15381)}"
assert FB in NEW[15387], "currentLine 新行欠 fallback"
assert map0(15523) == 15529, f"advance 0-based 應 15523→15529，map 得 {map0(15523)}"
assert FB in NEW[15529], "advance 新行欠 fallback"
assert map0(21623) == 21629, f"applyFamilySafe 0-based 應 21623→21629，map 得 {map0(21623)}"
assert 'if(typeof b.text === "string" && b.text){' in NEW[21629], "applyFamilySafe 新行欠 b.text 分支"
print("text125: 0-based 15381->15387, 15523->15529, 21623->21629")

# travel114：DEF_LINE 51481→51487、WRAPPER_LINE 37184→37190（皆 ＋6，純漂移）＋
# FREE_LINES／COUNT_LINES 全部 1-based 釘
FREE_OLD = [10752, 10753, 12354, 19205, 19206, 19218, 19219, 19230, 19231, 19326, 32318, 33772, 33773, 33863, 36248, 36281, 49026, 49155, 49252, 49460, 49504, 49510, 49577, 49579, 49582, 49609, 50420, 50441, 51297, 51379, 51443, 51444, 51808, 51838, 51875, 52034, 52039, 53203, 54317, 54938, 55060, 55061, 55098, 55099, 55128, 56177]
COUNT_OLD = [20342, 24388, 24493, 27172, 28563, 29685, 29688, 29719, 36477, 55185, 55394, 55562, 55583]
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
# 手算交叉核對：≤52371 ＋6；53203 ＋10；≥53236 ＋13
for o, n in zip(FREE_OLD, FREE_NEW):
    exp = o + (6 if o <= 52371 else 10 if o <= 53235 else 13)
    assert n == exp, f"FREE {o} 手算 {exp} ≠ difflib {n}"
for o, n in zip(COUNT_OLD, COUNT_NEW):
    exp = o + (6 if o <= 52371 else 13)
    assert n == exp, f"COUNT {o} 手算 {exp} ≠ difflib {n}"
assert map1(37184) == 37190, f"WRAPPER 應 +6，map 得 {map1(37184)}"
verify_pin(37184, 37190, "openLoc: function(id, opts){ openLoc(id, opts); }")
# DEF_LINE／WRAPPER_LINE 係常數，見下面 travel114 patch 段

NOTE = "# v515 resync：index.html 淨 +13 行（v514 56902 → v515 56915）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa515/resync515.py。"

def patch_count_chain(path, count_src):
    """總行數鏈：== 56902 → == 56915，鏈尾追加 ＋v515 +13。只改含 count 斷言嗰行。"""
    lines = open(path, encoding="utf-8").read().split("\n")
    changed = 0
    for li, ln in enumerate(lines):
        if count_src in ln and "== 56902" in ln:
            assert "＋v514 +1）" in ln, f"{path}:{li+1} 鏈尾唔係 v514 +1：{ln[-80:]}"
            assert ln.count("＋v514 +1）") == 1, f"{path}:{li+1} 鏈尾出現多次"
            lines[li] = ln.replace("== 56902", "== 56915").replace("＋v514 +1）", "＋v514 +1＋v515 +13）")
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

# tang171／tang173：openLoc DEF lines[51480] → lines[51486]（0-based；L5356 lines[5512] 唔郁，唔改）
for name in ("test_tang171_static.py", "test_tang173_static.py"):
    p = ROOT + "/tests/" + name
    text = open(p, encoding="utf-8").read()
    assert text.count("lines[51480]") == 1, f"{name}: lines[51480] 出現 {text.count('lines[51480]')} 次（預期 1）"
    text = text.replace("lines[51480]", "lines[51486]")
    open(p, "w", encoding="utf-8").write(text)
    print("patched", name, "DEF lines[51480]->lines[51486]")

# rom159：6 個 line_has 釘（1-based，ok 名歷史標籤唔郁）＋全佳行（0-based）
patch_pairs(ROOT + "/tests/test_rom159_static.py", [
    ("line_has(33170,", "line_has(33176,"),
    ("line_has(12378,", "line_has(12384,"),
    ("line_has(34096,", "line_has(34102,"),
    ("line_has(14794,", "line_has(14800,"),
    ("line_has(19757,", "line_has(19763,"),
    ("line_has(33951,", "line_has(33957,"),
    ("idx_lines[33197]", "idx_lines[33203]"),
])

# rom176：6 個 line() 釘（1-based，ok 名歷史標籤唔郁；line(19755) 同行出現 2 次）
patch_pairs(ROOT + "/tests/test_rom176_static.py", [
    ('line(10521)', 'line(10527)'),
    ('line(19755)', 'line(19761)'),
    ('line(49261)', 'line(49267)'),
    ('line(49620)', 'line(49626)'),
    ('line(51334)', 'line(51340)'),
    ('line(51526)', 'line(51532)'),
])

# tang152：2 個 lines() 釘（0-based）
patch_pairs(ROOT + "/tests/test_tang152_static.py", [
    ("lines()[19684]", "lines()[19690]"),
    ("lines()[19809]", "lines()[19815]"),
])

# text125：3 個 ls[] 釘（0-based；len guard 係下限，唔郁）
patch_pairs(ROOT + "/tests/test_text125_static.py", [
    ("ls[15381]", "ls[15387]"),
    ("ls[15523]", "ls[15529]"),
    ("ls[21623]", "ls[21629]"),
])

# travel114：DEF_LINE／WRAPPER_LINE 常數＋FREE_LINES／COUNT_LINES 集合重寫（保持升序）
p = ROOT + "/tests/test_travel114_static.py"
text = open(p, encoding="utf-8").read()
assert "DEF_LINE = 51481" in text and "WRAPPER_LINE = 37184" in text, "DEF/WRAPPER 常數唔 match"
text = text.replace("DEF_LINE = 51481", "DEF_LINE = 51487", 1).replace("WRAPPER_LINE = 37184", "WRAPPER_LINE = 37190", 1)
print("patched travel114 DEF_LINE 51481->51487, WRAPPER_LINE 37184->37190")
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

print("RESYNC515 OK")
