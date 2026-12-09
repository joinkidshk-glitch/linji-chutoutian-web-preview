#!/usr/bin/env python3
"""v522 resync：index.html 淨 +29 行（v521 56926 → v522 56955）。
插入點（git diff -U0 HEAD 核實，舊行 1-based）：
  L9564 同行替換（mt32→mt36，淨 0 行）
  +29 @舊 L29906 後（awd403FoldAndHint 收集段 border-aware＋迭代迴圈 effectiveTop／box clearance）
淨：+29。段 shift（舊 1-based → 新）：
  ≤29905 ＋0；≥29907 ＋29（舊 L29906 本身係被替換行，唔入 difflib equal 映射）。
釘行按 difflib 映射重寫，內容逐字核實純漂移；手算段 shift 作交叉核對。
只改非註解行（行首可選空白＋# 開頭者唔郁，歷史標籤保留）。
總行數鏈追加 ＋v522 +29，== 56926 → == 56955（鏈首「總行數 54752」係歷史標籤，
resync516 起已滯後，唔郁；== 字面先係 operative 斷言，事後跑測試核實）。
注意：腳本唔可重跑（第二次會雙重移位）；中途失敗要 git checkout -- tests/ 還原測試檔再重跑一次。
本輪 tests/ 除 resync 外無其他改動（git status 淨 index.html＋qa296/derive296.json＋NOTES）。
"""
import difflib, os, re, subprocess

ROOT = "/home/hatch/workspace/linji-work522"
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("old lines", len(OLD) - 1, "new lines", len(NEW) - 1, "net", len(NEW) - len(OLD))
assert len(OLD) - 1 == 56926, f"old \\n count must be 56926, got {len(OLD)-1}"
assert len(NEW) - 1 == 56955, f"new \\n count must be 56955, got {len(NEW)-1}"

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
# 段 shift 交叉核對：L9564 同行替換淨 0；插入點舊 L29906 後 +29
assert map1(9563) == 9563 and map1(9565) == 9565, "9563/9565 應唔郁"
assert map1(29905) == 29905, f"L29905 應唔郁，map 得 {map1(29905)}"
assert map1(51494) == 51523, f"openLoc DEF 應 +29，map 得 {map1(51494)}"
verify_pin(51494, 51523, "function openLoc(id, opts){")
assert map1(37197) == 37226, f"WRAPPER 應 +29，map 得 {map1(37197)}"
verify_pin(37197, 37226, "openLoc: function(id, opts){ openLoc(id, opts); }")

# rom159：6 個 line_has 釘（1-based）＋全佳行（0-based idx_lines[33210]）
ROM159 = [(33183, "v20a159 ROM159 Phase 1"), (12391, "rom159GainAllowed(k)"),
          (34109, "COMMIT48_NODES.CMT_lan_commit"), (14807, "rom159PrepareNode(node)"),
          (19770, "rom159ApplyGiftOverrides()"), (33964, "function rom159SoMeetGate")]
ROM159_NEW = {}
for o, frag in ROM159:
    n = map1(o)
    verify_pin(o, n, frag)
    ROM159_NEW[o] = n
assert map0(33210) == 33239, f"全佳行 0-based 應 33210→33239，map 得 {map0(33210)}"
assert OLD[33210] == NEW[33239] and "查實" in NEW[33239], "全佳行內容唔同"
assert "\n".join(NEW).count("全佳") == 1, "全佳應只出現 1 次"
print("rom159:", [o for o, _ in ROM159], "->", [ROM159_NEW[o] for o, _ in ROM159], "全佳 0-based 33210->33239")

# rom176：6 個 line() 釘（1-based）
ROM176 = [(10534, '  lan:{ id:"lan", name:"藍若曦"'), (19768, "GIFT_REACT = giftReact"),
          (49274, "/* ===== v20a176 ROM176"), (49633, "function rom176ApplyGiftOverrides()"),
          (51347, "function addLocTalkGiftActs(add, L, npcId)"), (51539, "rom176TryIntercept(id)")]
ROM176_NEW = {}
for o, frag in ROM176:
    n = map1(o)
    verify_pin(o, n, frag)
    ROM176_NEW[o] = n
assert "rom176ApplyGiftOverrides()" in NEW[19768 - 1], "載入點新行欠呼叫注入"
print("rom176:", [o for o, _ in ROM176], "->", [ROM176_NEW[o] for o, _ in ROM176])

# tang152／text125：釘行喺插入點之前，應唔郁（sanity，唔 patch）
for o, frag in [(19697, "function normaliseTangStub152(pack){"), (19822, "try{ normaliseTangStub152(rom2);")]:
    assert map0(o) == o, f"tang152 0-based {o} 應唔郁"
for o in (15394, 15536, 21636):
    assert map0(o) == o, f"text125 0-based {o} 應唔郁"
print("tang152/text125: pins unchanged (before insertion point)")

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
# 手算交叉核對：釘 <29906 唔郁，≥29906 一律 ＋29
for o, n in zip(FREE_OLD + COUNT_OLD, FREE_NEW + COUNT_NEW):
    want = o if o < 29906 else o + 29
    assert n == want, f"pin {o} 手算 {want} ≠ difflib {n}"
print("travel114 段 shift 交叉核對：<29906 唔郁，≥29906 ＋29")

NOTE = "# v522 resync：index.html 淨 +29 行（v521 56926 → v522 56955，awd403FoldAndHint border-aware＋L9564 mt36）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa522/resync522.py。"

def patch_count_chain(path, count_src):
    """總行數鏈：== 56926 → == 56955，鏈尾追加 ＋v522 +29。只改含 count 斷言嗰行。
    注意：鏈首「總行數 54752」係歷史標籤（resync516 起已滯後），唔郁；== 字面先係 operative 斷言，事後跑測試核實。"""
    lines = open(path, encoding="utf-8").read().split("\n")
    changed = 0
    for li, ln in enumerate(lines):
        if count_src in ln and "== 56926" in ln:
            assert "＋v517 +2）" in ln, f"{path}:{li+1} 鏈尾唔係 v517 +2：{ln[-80:]}"
            assert ln.count("＋v517 +2）") == 1, f"{path}:{li+1} 鏈尾出現多次"
            lines[li] = ln.replace("== 56926", "== 56955").replace("＋v517 +2）", "＋v517 +2＋v522 +29）")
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

# tang171／tang173：openLoc DEF lines[51493] → lines[51522]（0-based；count 鏈已加 NOTE，呢度唔再加）
for name in ("test_tang171_static.py", "test_tang173_static.py"):
    p = ROOT + "/tests/" + name
    text = open(p, encoding="utf-8").read()
    assert text.count("lines[51493]") == 1, f"{name}: lines[51493] 出現 {text.count('lines[51493]')} 次（預期 1）"
    text = text.replace("lines[51493]", "lines[51522]")
    open(p, "w", encoding="utf-8").write(text)
    print("patched", name, "DEF lines[51493]->lines[51522]")

# rom159：3 個 line_has 釘（1-based，ok 名歷史標籤唔郁；其餘 3 個喺插入點之前唔郁）＋全佳行（0-based）
patch_pairs(ROOT + "/tests/test_rom159_static.py", [
    ("line_has(33183,", "line_has(33212,", 1),
    ("line_has(34109,", "line_has(34138,", 1),
    ("line_has(33964,", "line_has(33993,", 1),
    ("idx_lines[33210]", "idx_lines[33239]", 1),
])

# rom176：4 個 line() 釘（1-based，ok 名歷史標籤唔郁；其餘 2 個喺插入點之前唔郁）
patch_pairs(ROOT + "/tests/test_rom176_static.py", [
    ("line(49274)", "line(49303)", 1),
    ("line(49633)", "line(49662)", 1),
    ("line(51347)", "line(51376)", 1),
    ("line(51539)", "line(51568)", 1),
])

# travel114：DEF_LINE／WRAPPER_LINE 常數＋FREE_LINES／COUNT_LINES 集合重寫（保持升序）
p = ROOT + "/tests/test_travel114_static.py"
text = open(p, encoding="utf-8").read()
assert "DEF_LINE = 51494" in text and "WRAPPER_LINE = 37197" in text, "DEF/WRAPPER 常數唔 match"
text = text.replace("DEF_LINE = 51494", "DEF_LINE = 51523", 1).replace("WRAPPER_LINE = 37197", "WRAPPER_LINE = 37226", 1)
print("patched travel114 DEF_LINE 51494->51523, WRAPPER_LINE 37197->37226")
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

print("RESYNC522 OK")
