#!/usr/bin/env python3
"""v527 G4 resync：index.html 淨 +96 行（v526 58738 → v527 G4 58834）。
git diff -U0 38a03f96..HEAD 核實（舊行 1-based）：
  +8  舊 L14702 後（警告句 const，StoryPlay IIFE 外頂層）
  +21 舊 L15584 後（storyChoiceConsequence236 條件分支）
  +31 舊 L34652 後（helper rom159WouldLock527）
  +7  舊 L34974 後（約會好回應：確認框前置）＋ 舊 L34977–34981 五行換 11 行（淨 +6）
  +22 舊 L56929 後（送禮確認：預測落數＋警告）＋ +1 舊 L56933 後
段 shift 交叉核對：舊 <=14702 +0；14703–15584 +8；15585–34652 +29；
34653–34974 +60；34975–34976 +67；34977–34981 係被替換行，唔應有釘；
34982–56929 +73；56930–56933 +95；>=56934 +96。
全部釘先用 difflib equal-opcode 映射，逐處斷言舊行內容與新行內容逐字相同
（純漂移）及錨點／旗標，先核實晒先寫檔；任何一處唔係純漂移即停。
寫檔用單次掃描 dict 查表：每個檔一條 alternation regex（長 token 優先）掃一次，
callback 查 dict；token 互不重疊，唔逐對 re.sub，唔會撞值或食錨點。
歷史標籤（ok 名入面舊行號、鏈首「總行數 58738」、註解入面舊 lines[N]）唔郁，
只改 operative 釘；總行數鏈追加 ＋v527 G4 +96，== 58738 → == 58834。
注意：腳本唔可重跑（第二次會雙重移位）；中途失敗要還原 tests/ 六檔再重跑一次。
附註（派工摘要勘誤，已 difflib 實測）：
  rom159 line_has(14782) 係會郁（14782→14790，+8，喺第一插入點之後）；
  tang173 lines[5490]（CSS 行）唔郁（喺第一插入點之前）；
  rom176 五處 line() 釘同 travel114 FREE／COUNT 集摘要無列出，一併 resync。
"""
import difflib, os, re, subprocess

ROOT = "/home/hatch/workspace/linji-work527-g4"
OLD = subprocess.run(["git", "show", "38a03f96:index.html"], cwd=ROOT,
                     capture_output=True, text=True, check=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("old lines", len(OLD) - 1, "new lines", len(NEW) - 1, "net", len(NEW) - len(OLD))
assert len(OLD) - 1 == 58738 and len(NEW) - 1 == 58834

_sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for tag, i1, i2, j1, j2 in _sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            _map[i1 + k] = j1 + k

def shift(o):
    """手算段 shift（舊行 1-based）。"""
    if o <= 14702: return 0
    if o <= 15584: return 8
    if o <= 34652: return 29
    if o <= 34974: return 60
    if o <= 34976: return 67
    if o <= 34981: raise AssertionError(f"舊 L{o} 係被替換行，唔應有釘")
    if o <= 56929: return 73
    if o <= 56933: return 95
    return 96

def map0(o):
    n = _map.get(o)
    assert n is not None, f"line0 {o} has no difflib map (changed line): {OLD[o][:120]!r}"
    assert OLD[o] == NEW[n], f"line0 {o}->{n} 內容唔同（非純漂移）"
    return n

def map1(o):
    n = map0(o - 1) + 1
    want = o + shift(o)
    assert n == want, f"pin {o}: difflib {n} != 段 shift 手算 {want}"
    return n

def verify_pin(old_n, frag=None):
    n = map1(old_n)
    assert OLD[old_n - 1] == NEW[n - 1], f"pin {old_n}->{n} 內容唔同"
    if frag is not None:
        assert frag in NEW[n - 1], f"pin {n} 欠錨點 {frag!r}: {NEW[n-1][:160]!r}"
    return n

# ---- 預先核實全部釘（未核實晒唔寫檔）----
assert map1(14702) == 14702 and map1(14703) == 14711 and map1(15584) == 15592 \
    and map1(15585) == 15614 and map1(34652) == 34681 and map1(34653) == 34713 \
    and map1(34974) == 35034 and map1(34975) == 35042 and map1(34982) == 35055 \
    and map1(56929) == 57002 and map1(56930) == 57025 and map1(56934) == 57030, "插入點邊界唔啱"
print("段邊界核實 OK")

ROM159 = [(14782, "rom159PrepareNode(node)"), (20012, "rom159ApplyGiftOverrides()"),
          (34272, "v20a159 ROM159 Phase 1"), (35053, "function rom159SoMeetGate"),
          (35198, "COMMIT48_NODES.CMT_lan_commit")]
ROM159_NEW = {o: verify_pin(o, f) for o, f in ROM159}
QUAN_NEW = map0(34299)  # 全佳行 0-based
assert QUAN_NEW == 34328 and OLD[34299] == NEW[QUAN_NEW] and "查實" in NEW[QUAN_NEW]
assert "\n".join(NEW).count("全佳") == 1
print("rom159:", ROM159_NEW, "全佳 0-based 34299->", QUAN_NEW)

ROM176 = [(20010, "GIFT_REACT = giftReact"), (50875, "/* ===== v20a176 ROM176"),
          (51229, "function rom176ApplyGiftOverrides()"),
          (52953, "function addLocTalkGiftActs(add, L, npcId)"),
          (53168, "rom176TryIntercept(id)")]
ROM176_NEW = {o: verify_pin(o, f) for o, f in ROM176}
print("rom176:", ROM176_NEW)

# tang171／173 openLoc DEF（0-based 53117 → 1-based 53118）
DEF_NEW = verify_pin(53118, "function openLoc(id, opts){")
print("openLoc DEF 53118->", DEF_NEW)
# 插入點之前嘅鄰近釘 sanity：rom159 bumpRel 12352、tang173 CSS lines[5490] 0-based，應唔郁
assert map0(12351) == 12351 and map0(5490) == 5490
print("rom159-12352 / tang173-CSS-5490 pins unchanged")

_t114 = open(os.path.join(ROOT, "tests/test_travel114_static.py"), encoding="utf-8").read()
FREE_OLD = [int(v) for v in re.search(r"FREE_LINES = \{([^}]*)\}", _t114).group(1).split(",")]
COUNT_OLD = [int(v) for v in re.search(r"COUNT_LINES = \{([^}]*)\}", _t114).group(1).split(",")]
assert len(FREE_OLD) == 44 and len(COUNT_OLD) == 13
assert FREE_OLD == sorted(FREE_OLD) and COUNT_OLD == sorted(COUNT_OLD)
FREE_FLAGS = ("travelFree:true", "encDone:true", "forceRestore:true", "wf4Done:true")
FREE_NEW = [verify_pin(v) for v in FREE_OLD]
COUNT_NEW = [verify_pin(v) for v in COUNT_OLD]
for o, n in zip(FREE_OLD, FREE_NEW):
    assert any(f in NEW[n - 1] for f in FREE_FLAGS), f"FREE pin {o}->{n} 新行欠旗"
for o, n in zip(COUNT_OLD, COUNT_NEW):
    assert not any(f in NEW[n - 1] for f in FREE_FLAGS), f"COUNT pin {o}->{n} 新行帶旗"
print(f"travel114 FREE 44 處（移 {sum(n!=o for o,n in zip(FREE_OLD,FREE_NEW))}）、"
      f"COUNT 13 處（移 {sum(n!=o for o,n in zip(COUNT_OLD,COUNT_NEW))}），逐處逐字相同")
DEF114_NEW = verify_pin(53118, "function openLoc(id, opts){")
assert DEF114_NEW == DEF_NEW
WRAP_NEW = verify_pin(38348, "openLoc: function(id, opts){ openLoc(id, opts); }")
print(f"travel114 DEF 53118->{DEF114_NEW}, WRAPPER 38348->{WRAP_NEW}")

NOTE = "# v527 G4 resync：index.html 淨 +96 行（58738→58834；+8 警告句 const／+21 劇情條件分支／+31 helper／+7＋6 約會／+22＋1 送禮）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa527/resync527_g4.py。"

def patch_single_scan(path, mapping):
    """mapping: {舊 token: (新 token, 預期次數)}。單次掃描 dict 查表。"""
    text = open(path, encoding="utf-8").read()
    for old, (_, want) in mapping.items():
        assert text.count(old) == want, f"{path}: {old!r} 出現 {text.count(old)} 次（預期 {want}）"
    toks = list(mapping)
    for a in toks:
        for b in toks:
            assert a == b or a not in b, f"{path}: token 重疊 {a!r} / {b!r}"
    pat = re.compile("|".join(re.escape(t) for t in sorted(toks, key=len, reverse=True)))
    text = pat.sub(lambda m: mapping[m.group(0)][0], text)  # 唯一一次掃描
    open(path, "w", encoding="utf-8").write(NOTE + "\n" + text)
    print("patched", os.path.basename(path), {k: v[0] for k, v in mapping.items() if len(k) < 60},
          f"({len(mapping)} tokens)")

CHAIN = {"＋v526 E8 +0）": ("＋v526 E8 +0＋v527 G4 +96）", 1), "== 58738": ("== 58834", 1)}
patch_single_scan(ROOT + "/tests/test_gift185_static.py", dict(CHAIN))
for name in ("test_tang171_static.py", "test_tang173_static.py"):
    m = dict(CHAIN)
    m["lines[53117]"] = (f"lines[{DEF_NEW - 1}]", 1)  # 0-based DEF
    patch_single_scan(ROOT + "/tests/" + name, m)

patch_single_scan(ROOT + "/tests/test_rom159_static.py", {
    f"line_has({o},": (f"line_has({ROM159_NEW[o]},", 1)
    for o in (14782, 20012, 34272, 35053, 35198)} | {"idx_lines[34299]": (f"idx_lines[{QUAN_NEW}]", 1)})

patch_single_scan(ROOT + "/tests/test_rom176_static.py", {
    "line(20010)": (f"line({ROM176_NEW[20010]})", 2)} | {
    f"line({o})": (f"line({ROM176_NEW[o]})", 1) for o in (50875, 51229, 52953, 53168)})

patch_single_scan(ROOT + "/tests/test_travel114_static.py", {
    "FREE_LINES = {" + ", ".join(str(v) for v in FREE_OLD) + "}":
        ("FREE_LINES = {" + ", ".join(str(v) for v in sorted(FREE_NEW)) + "}", 1),
    "COUNT_LINES = {" + ", ".join(str(v) for v in COUNT_OLD) + "}":
        ("COUNT_LINES = {" + ", ".join(str(v) for v in sorted(COUNT_NEW)) + "}", 1),
    "DEF_LINE = 53118": (f"DEF_LINE = {DEF114_NEW}", 1),
    "WRAPPER_LINE = 38348": (f"WRAPPER_LINE = {WRAP_NEW}", 1),
})

print("RESYNC527_G4 OK")
