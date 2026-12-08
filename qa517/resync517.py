#!/usr/bin/env python3
"""v517 resync：index.html 淨 +2 行（v516 56924 → v517 56926）。
插入點（git diff -U0 HEAD 核實，舊行 1-based）：
  +2 @舊 L9563 後（L9564 mt32 虛線框 margin-top:32px／L9565 fix1 balance）
淨：+2。段 shift（舊 1-based → 新）：
  ≤9563 ＋0；≥9564 ＋2。
釘行按 difflib 映射重寫，內容逐字核實純漂移；手算段 shift 作交叉核對。
只改非註解行（行首可選空白＋# 開頭者唔郁，歷史標籤保留）。
總行數鏈追加 ＋v517 +2，== 56924 → == 56926（鏈首「總行數 54752」係歷史標籤，
resync516 起已滯後，唔郁；== 字面先係 operative 斷言，事後跑測試核實）。
注意：腳本唔可重跑（第二次會雙重移位）；中途失敗要 git checkout -- tests/ 還原測試檔再重跑一次。
本輪 tests/ 除 resync 外無其他改動（git status 淨 index.html＋qa296/derive296.json）。
"""
import difflib, os, re, subprocess

ROOT = "/home/hatch/workspace/linji-work517"
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("old lines", len(OLD) - 1, "new lines", len(NEW) - 1, "net", len(NEW) - len(OLD))
assert len(OLD) - 1 == 56924, f"old \\n count must be 56924, got {len(OLD)-1}"
assert len(NEW) - 1 == 56926, f"new \\n count must be 56926, got {len(NEW)-1}"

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
# 段 shift 交叉核對：插入點前後各一錨（舊 1-based L9563 後 +2）
assert map1(9563) == 9563 and map1(9564) == 9566, "9563 插入點映射唔啱"
assert map1(9562) == 9562, f"L9562 應唔郁，map 得 {map1(9562)}"
assert map1(51492) == 51494, f"openLoc DEF 應 +2，map 得 {map1(51492)}"
verify_pin(51492, 51494, "function openLoc(id, opts){")
assert map1(37195) == 37197, f"WRAPPER 應 +2，map 得 {map1(37195)}"
verify_pin(37195, 37197, "openLoc: function(id, opts){ openLoc(id, opts); }")

# rom159：6 個 line_has 釘（1-based）＋全佳行（0-based idx_lines[33208]）
ROM159 = [(33181, "v20a159 ROM159 Phase 1"), (12389, "rom159GainAllowed(k)"),
          (34107, "COMMIT48_NODES.CMT_lan_commit"), (14805, "rom159PrepareNode(node)"),
          (19768, "rom159ApplyGiftOverrides()"), (33962, "function rom159SoMeetGate")]
ROM159_NEW = {}
for o, frag in ROM159:
    n = map1(o)
    verify_pin(o, n, frag)
    ROM159_NEW[o] = n
assert map0(33208) == 33210, f"全佳行 0-based 應 33208→33210，map 得 {map0(33208)}"
assert OLD[33208] == NEW[33210] and "查實" in NEW[33210], "全佳行內容唔同"
assert "\n".join(NEW).count("全佳") == 1, "全佳應只出現 1 次"
print("rom159:", [o for o, _ in ROM159], "->", [ROM159_NEW[o] for o, _ in ROM159], "全佳 0-based 33208->33210")

# rom176：6 個 line() 釘（1-based）
ROM176 = [(10532, '  lan:{ id:"lan", name:"藍若曦"'), (19766, "GIFT_REACT = giftReact"),
          (49272, "/* ===== v20a176 ROM176"), (49631, "function rom176ApplyGiftOverrides()"),
          (51345, "function addLocTalkGiftActs(add, L, npcId)"), (51537, "rom176TryIntercept(id)")]
ROM176_NEW = {}
for o, frag in ROM176:
    n = map1(o)
    verify_pin(o, n, frag)
    ROM176_NEW[o] = n
assert "rom176ApplyGiftOverrides()" in NEW[19768 - 1], "載入點新行欠呼叫注入"
print("rom176:", [o for o, _ in ROM176], "->", [ROM176_NEW[o] for o, _ in ROM176])

# tang152：2 個 lines() 釘（0-based）
assert map0(19695) == 19697, f"tang152 函數行 0-based 應 19695→19697，map 得 {map0(19695)}"
assert NEW[19697].startswith("function normaliseTangStub152(pack){"), f"tang152 函數行內容唔啱：{NEW[19697][:100]!r}"
assert map0(19820) == 19822, f"tang152 呼叫行 0-based 應 19820→19822，map 得 {map0(19820)}"
assert NEW[19822].strip().startswith("try{ normaliseTangStub152(rom2);"), f"tang152 呼叫行內容唔啱：{NEW[19822][:100]!r}"
print("tang152: 0-based 19695->19697, 19820->19822")

# text125：3 個 ls[] 釘（0-based）
FB = '(typeof b.text === "string" && b.text ? [b.text] : [])'
assert map0(15392) == 15394, f"currentLine 0-based 應 15392→15394，map 得 {map0(15392)}"
assert FB in NEW[15394], "currentLine 新行欠 fallback"
assert map0(15534) == 15536, f"advance 0-based 應 15534→15536，map 得 {map0(15534)}"
assert FB in NEW[15536], "advance 新行欠 fallback"
assert map0(21634) == 21636, f"applyFamilySafe 0-based 應 21634→21636，map 得 {map0(21634)}"
assert 'if(typeof b.text === "string" && b.text){' in NEW[21636], "applyFamilySafe 新行欠 b.text 分支"
print("text125: 0-based 15392->15394, 15534->15536, 21634->21636")

# travel114：FREE_LINES／COUNT_LINES 全部 1-based 釘（由測試檔原文解析，唔手抄）
_t114 = open(os.path.join(ROOT, "tests/test_travel114_static.py"), encoding="utf-8").read()
FREE_OLD = [int(v) for v in re.search(r"FREE_LINES = \{([^}]*)\}", _t114).group(1).split(",")]
COUNT_OLD = [int(v) for v in re.search(r"COUNT_LINES = \{([^}]*)\}", _t114).group(1).split(",")]
assert len(FREE_OLD) == 46 and len(COUNT_OLD) == 13, f"FREE {len(FREE_OLD)}／COUNT {len(COUNT_OLD)} 數唔啱"
assert FREE_OLD == sorted(FREE_OLD) and COUNT_OLD == sorted(COUNT_OLD), "FREE／COUNT 應升序"
FREE_FLAGS = ("travelFree:true", "encDone:true", "forceRestore:true", "wf4Done:true")
FREE_NEW = [map1(v) for v in FREE_OLD]
COUNT_NEW = [map1(v) for v in COUNT_OLD]
for o, n in zip(FREE_OLD, FREE_NEW):
    assert OLD[o - 1] == NEW[n - 1], f"FREE pin {o}->{n} 內容唔同"
    assert any(f in NEW[n - 1] for f in FREE_FLAGS), f"FREE pin {n} 新行欠旗"
for o, n in zip(COUNT_OLD, COUNT_NEW):
    assert OLD[o - 1] == NEW[n - 1], f"COUNT pin {o}->{n} 內容唔同"
    assert not any(f in NEW[n - 1] for f in FREE_FLAGS), f"COUNT pin {n} 新行帶旗"
print("travel114 FREE moved:", sorted(set(zip(FREE_OLD, FREE_NEW)) - set((v, v) for v in FREE_OLD))[:5], "... 共", len(FREE_OLD), "處")
print("travel114 COUNT moved:", sorted(set(zip(COUNT_OLD, COUNT_NEW)) - set((v, v) for v in COUNT_OLD))[:5], "... 共", len(COUNT_OLD), "處")
# 手算交叉核對：全部釘 ≥9564，一律 ＋2
for o, n in zip(FREE_OLD + COUNT_OLD, FREE_NEW + COUNT_NEW):
    assert n == o + 2, f"pin {o} 手算 {o+2} ≠ difflib {n}"
print("travel114 段 shift 交叉核對：全部 ＋2")

NOTE = "# v517 resync：index.html 淨 +2 行（v516 56924 → v517 56926，L9564 mt32＋L9565 fix1 balance）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa517/resync517.py。"

def patch_count_chain(path, count_src):
    """總行數鏈：== 56924 → == 56926，鏈尾追加 ＋v517 +2。只改含 count 斷言嗰行。
    注意：鏈首「總行數 54752」係歷史標籤（resync516 起已滯後），唔郁；== 字面事後跑測試核實。"""
    lines = open(path, encoding="utf-8").read().split("\n")
    changed = 0
    for li, ln in enumerate(lines):
        if count_src in ln and "== 56924" in ln:
            assert "＋v516 +9）" in ln, f"{path}:{li+1} 鏈尾唔係 v516 +9：{ln[-80:]}"
            assert ln.count("＋v516 +9）") == 1, f"{path}:{li+1} 鏈尾出現多次"
            lines[li] = ln.replace("== 56924", "== 56926").replace("＋v516 +9）", "＋v516 +9＋v517 +2）")
            changed += 1
    assert changed == 1, f"{path} count 斷言改咗 {changed} 行（預期 1）"
    lines.insert(0, NOTE)
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    print("patched", path, "count chain")

def patch_pairs(path, pairs):
    """單次掃描 dict 查表改行號對；pairs 為 (舊字串, 新字串, 預期出現次數)。
    逐對斷言出現次數，唔用逐對 re.sub（重疊 pair 會食錨點）。"""
    text = open(path, encoding="utf-8").read()
    for old, new, want in pairs:
        n = text.count(old)
        assert n == want, f"{path}: {old!r} 出現 {n} 次（預期 {want}）"
        text = text.replace(old, new)
        print(f"patched {path}: {old!r} x{n} -> {new!r}")
    text = NOTE + "\n" + text
    open(path, "w", encoding="utf-8").write(text)

patch_count_chain(ROOT + "/tests/test_gift185_static.py", 'html.count("\\n")')
patch_count_chain(ROOT + "/tests/test_tang171_static.py", "src.count('\\n')")
patch_count_chain(ROOT + "/tests/test_tang173_static.py", "src.count('\\n')")

# tang171／tang173：openLoc DEF lines[51491] → lines[51493]（0-based；count 鏈已加 NOTE，呢度唔再加）
for name in ("test_tang171_static.py", "test_tang173_static.py"):
    p = ROOT + "/tests/" + name
    text = open(p, encoding="utf-8").read()
    assert text.count("lines[51491]") == 1, f"{name}: lines[51491] 出現 {text.count('lines[51491]')} 次（預期 1）"
    text = text.replace("lines[51491]", "lines[51493]")
    open(p, "w", encoding="utf-8").write(text)
    print("patched", name, "DEF lines[51491]->lines[51493]")

# rom159：6 個 line_has 釘（1-based，ok 名歷史標籤唔郁）＋全佳行（0-based）
patch_pairs(ROOT + "/tests/test_rom159_static.py", [
    ("line_has(33181,", "line_has(33183,", 1),
    ("line_has(12389,", "line_has(12391,", 1),
    ("line_has(34107,", "line_has(34109,", 1),
    ("line_has(14805,", "line_has(14807,", 1),
    ("line_has(19768,", "line_has(19770,", 1),
    ("line_has(33962,", "line_has(33964,", 1),
    ("idx_lines[33208]", "idx_lines[33210]", 1),
])

# rom176：6 個 line() 釘（1-based，ok 名歷史標籤唔郁；line(19766) 同行出現 2 次）
patch_pairs(ROOT + "/tests/test_rom176_static.py", [
    ("line(10532)", "line(10534)", 1),
    ("line(19766)", "line(19768)", 2),
    ("line(49272)", "line(49274)", 1),
    ("line(49631)", "line(49633)", 1),
    ("line(51345)", "line(51347)", 1),
    ("line(51537)", "line(51539)", 1),
])

# tang152：2 個 lines() 釘（0-based）
patch_pairs(ROOT + "/tests/test_tang152_static.py", [
    ("lines()[19695]", "lines()[19697]", 1),
    ("lines()[19820]", "lines()[19822]", 1),
])

# text125：3 個 ls[] 釘（0-based；len guard 係下限，唔郁）
patch_pairs(ROOT + "/tests/test_text125_static.py", [
    ("ls[15392]", "ls[15394]", 1),
    ("ls[15534]", "ls[15536]", 1),
    ("ls[21634]", "ls[21636]", 1),
])

# travel114：DEF_LINE／WRAPPER_LINE 常數＋FREE_LINES／COUNT_LINES 集合重寫（保持升序）
p = ROOT + "/tests/test_travel114_static.py"
text = open(p, encoding="utf-8").read()
assert "DEF_LINE = 51492" in text and "WRAPPER_LINE = 37195" in text, "DEF/WRAPPER 常數唔 match"
text = text.replace("DEF_LINE = 51492", "DEF_LINE = 51494", 1).replace("WRAPPER_LINE = 37195", "WRAPPER_LINE = 37197", 1)
print("patched travel114 DEF_LINE 51492->51494, WRAPPER_LINE 37195->37197")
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

print("RESYNC517 OK")
