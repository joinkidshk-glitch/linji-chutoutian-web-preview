#!/usr/bin/env python3
"""v523 resync：index.html 淨 +10 行（v522 bf060833 56955 → v523 56965）。
git diff -U0 bf060833..HEAD 核實（舊行 1-based）：
  票 C：L10547、L10554-10565、L22938、L22973、L22975 同行替換，淨 0
  票 A：舊 L26705 一行換 11 行，淨 +10
  票 B：舊 L35878、L50406、L50413 同行替換，淨 0
段 shift 交叉核對：舊 <=26704 +0；舊 >=26706 +10（舊 L26705 本身被替換，唔應有釘）。
全部釘先用 difflib equal-opcode 映射，逐處斷言舊行內容與新行內容逐字相同
（純漂移）及錨點／旗標，先核實晒先寫檔；任何一處唔係純漂移即停。
寫檔用單次掃描 dict 查表：每個檔一條 alternation regex（長 token 優先）掃一次，
callback 查 dict；token 互不重疊，唔逐對 re.sub，唔會撞值或食錨點。
歷史標籤（ok 名入面舊行號、鏈首「總行數 54752」、註解）唔郁，只改 operative 釘；
總行數鏈追加 ＋v523 +10，== 56955 → == 56965。
注意：腳本唔可重跑（第二次會雙重移位）；中途失敗要還原 tests/ 六檔再重跑一次。
"""
import difflib, os, re, subprocess

ROOT = "/home/hatch/workspace/linji-work523"
OLD = subprocess.run(["git", "show", "bf060833:index.html"], cwd=ROOT,
                     capture_output=True, text=True, check=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("old lines", len(OLD) - 1, "new lines", len(NEW) - 1, "net", len(NEW) - len(OLD))
assert len(OLD) - 1 == 56955 and len(NEW) - 1 == 56965

_sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for tag, i1, i2, j1, j2 in _sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            _map[i1 + k] = j1 + k

def map0(o):
    n = _map.get(o)
    assert n is not None, f"line0 {o} has no difflib map (changed line): {OLD[o][:120]!r}"
    assert OLD[o] == NEW[n], f"line0 {o}->{n} 內容唔同（非純漂移）"
    return n

def map1(o):
    assert o != 26705, "舊 L26705 係被替換行，唔應有釘"
    n = map0(o - 1) + 1
    want = o if o <= 26704 else o + 10
    assert n == want, f"pin {o}: difflib {n} != 段 shift 手算 {want}"
    return n

def verify_pin(old_n, frag=None):
    n = map1(old_n)
    assert OLD[old_n - 1] == NEW[n - 1], f"pin {old_n}->{n} 內容唔同"
    if frag is not None:
        assert frag in NEW[n - 1], f"pin {n} 欠錨點 {frag!r}: {NEW[n-1][:160]!r}"
    return n

# ---- 預先核實全部釘（未核實晒唔寫檔）----
assert map1(26704) == 26704 and map1(26706) == 26716, "插入點邊界唔啱"
DEF_NEW = verify_pin(51523, "function openLoc(id, opts){")
WRAP_NEW = verify_pin(37226, "openLoc: function(id, opts){ openLoc(id, opts); }")
print(f"openLoc DEF 51523->{DEF_NEW}, WRAPPER 37226->{WRAP_NEW}")

ROM159 = [(33212, "v20a159 ROM159 Phase 1"), (12391, "rom159GainAllowed(k)"),
          (34138, "COMMIT48_NODES.CMT_lan_commit"), (14807, "rom159PrepareNode(node)"),
          (19770, "rom159ApplyGiftOverrides()"), (33993, "function rom159SoMeetGate")]
ROM159_NEW = {o: verify_pin(o, f) for o, f in ROM159}
QUAN_NEW = map0(33239)  # 全佳行 0-based
assert QUAN_NEW == 33249 and OLD[33239] == NEW[QUAN_NEW] and "查實" in NEW[QUAN_NEW]
assert "\n".join(NEW).count("全佳") == 1
print("rom159:", ROM159_NEW, "全佳 0-based 33239->", QUAN_NEW)

ROM176 = [(10534, '  lan:{ id:"lan", name:"藍若曦"'), (19768, "GIFT_REACT = giftReact"),
          (49303, "/* ===== v20a176 ROM176"), (49662, "function rom176ApplyGiftOverrides()"),
          (51376, "function addLocTalkGiftActs(add, L, npcId)"), (51568, "rom176TryIntercept(id)")]
ROM176_NEW = {o: verify_pin(o, f) for o, f in ROM176}
assert "rom176ApplyGiftOverrides()" in NEW[ROM176_NEW[19768] - 1]
print("rom176:", ROM176_NEW)

# 插入點之前嘅鄰近釘 sanity（tang152／text125／tang173 L5512 0-based），應唔郁
for o in (19697, 19822, 15394, 15536, 21636, 5512):
    assert map0(o) == o, f"0-based {o} 應唔郁"
print("tang152/text125/tang173-CSS pins unchanged")

_t114 = open(os.path.join(ROOT, "tests/test_travel114_static.py"), encoding="utf-8").read()
FREE_OLD = [int(v) for v in re.search(r"FREE_LINES = \{([^}]*)\}", _t114).group(1).split(",")]
COUNT_OLD = [int(v) for v in re.search(r"COUNT_LINES = \{([^}]*)\}", _t114).group(1).split(",")]
assert len(FREE_OLD) == 46 and len(COUNT_OLD) == 13
assert FREE_OLD == sorted(FREE_OLD) and COUNT_OLD == sorted(COUNT_OLD)
FREE_FLAGS = ("travelFree:true", "encDone:true", "forceRestore:true", "wf4Done:true")
FREE_NEW = [verify_pin(v) for v in FREE_OLD]
COUNT_NEW = [verify_pin(v) for v in COUNT_OLD]
for o, n in zip(FREE_OLD, FREE_NEW):
    assert any(f in NEW[n - 1] for f in FREE_FLAGS), f"FREE pin {o}->{n} 新行欠旗"
for o, n in zip(COUNT_OLD, COUNT_NEW):
    assert not any(f in NEW[n - 1] for f in FREE_FLAGS), f"COUNT pin {o}->{n} 新行帶旗"
print(f"travel114 FREE 46 處（移 {sum(n!=o for o,n in zip(FREE_OLD,FREE_NEW))}）、"
      f"COUNT 13 處（移 {sum(n!=o for o,n in zip(COUNT_OLD,COUNT_NEW))}），逐處逐字相同")

NOTE = "# v523 resync：index.html 淨 +10 行（v522 56955 → v523 56965，票 A 舊 L26705 一行換 11 行；票 B/C 同行替換淨 0）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa523/resync523.py。"

def patch_single_scan(path, mapping):
    """mapping: {舊 token: (新 token, 預期次數)}。單次掃描 dict 查表。"""
    text = open(path, encoding="utf-8").read()
    for old, (_, want) in mapping.items():
        assert text.count(old) == want, f"{path}: {old!r} 出現 {text.count(old)} 次（預期 {want}）"
    # token 互不重疊核實（冇一個係另一個子串）
    toks = list(mapping)
    for a in toks:
        for b in toks:
            assert a == b or a not in b, f"{path}: token 重疊 {a!r} / {b!r}"
    pat = re.compile("|".join(re.escape(t) for t in sorted(toks, key=len, reverse=True)))
    text = pat.sub(lambda m: mapping[m.group(0)][0], text)  # 唯一一次掃描
    open(path, "w", encoding="utf-8").write(NOTE + "\n" + text)
    print("patched", os.path.basename(path), {k: v[0] for k, v in mapping.items() if len(k) < 60},
          f"({len(mapping)} tokens)")

CHAIN = {"＋v522 +29）": ("＋v522 +29＋v523 +10）", 1), "== 56955": ("== 56965", 1)}
patch_single_scan(ROOT + "/tests/test_gift185_static.py", dict(CHAIN))
for name in ("test_tang171_static.py", "test_tang173_static.py"):
    m = dict(CHAIN)
    m["lines[51522]"] = (f"lines[{DEF_NEW - 1}]", 1)  # 0-based DEF
    patch_single_scan(ROOT + "/tests/" + name, m)

patch_single_scan(ROOT + "/tests/test_rom159_static.py", {
    f"line_has({o},": (f"line_has({ROM159_NEW[o]},", 1)
    for o in (33212, 34138, 33993)} | {"idx_lines[33239]": (f"idx_lines[{QUAN_NEW}]", 1)})

patch_single_scan(ROOT + "/tests/test_rom176_static.py", {
    f"line({o})": (f"line({ROM176_NEW[o]})", 1) for o in (49303, 49662, 51376, 51568)})

patch_single_scan(ROOT + "/tests/test_travel114_static.py", {
    "FREE_LINES = {" + ", ".join(str(v) for v in FREE_OLD) + "}":
        ("FREE_LINES = {" + ", ".join(str(v) for v in sorted(FREE_NEW)) + "}", 1),
    "COUNT_LINES = {" + ", ".join(str(v) for v in COUNT_OLD) + "}":
        ("COUNT_LINES = {" + ", ".join(str(v) for v in sorted(COUNT_NEW)) + "}", 1),
    "DEF_LINE = 51523": (f"DEF_LINE = {DEF_NEW}", 1),
    "WRAPPER_LINE = 37226": (f"WRAPPER_LINE = {WRAP_NEW}", 1),
})

print("RESYNC523 OK")
