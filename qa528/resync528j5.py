# v528 J5 resync：index.html 淨 +23 行（59166→59189）
# 插入點（舊行號＝v527 main）：
#   A showResult B-R1 收束紙偵測＋CLOSE528：+4 行 @舊 L16032 後
#   B endingRomanceScene410 前收束句註解：+2 行 @舊 L18492 前
#   C rom528CommitNotice helper＋rom159FlushNotices 簽名：+17 行 @舊 L35052 前
# 釘行按段 shift：舊行 <16032 唔郁；16032–35051 各 +6；>=35052 各 +23。
# 另：travel114 FREE_LINES 加新免費呼叫點 L35068（rom528CommitNotice「去搵佢」
#   openLoc(clue.loc, {travelFree:true})）。
# 全部釘行先按內容實量核實（fragment 必須喺新行號出現），唔啱即停，唔估數。
# 用法：python3 qa528/resync528j5.py
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
IDX = os.path.join(ROOT, "index.html")
lines = open(IDX, encoding="utf8").read().split("\n")  # 0-based；行號 = idx+1
TOTAL_OLD, TOTAL_NEW = 59166, 59189


def shift(old):
    if old < 16032:
        return old
    if old <= 35051:
        return old + 6
    return old + 23


def check(old, frag):
    """核實 fragment 喺 shift 後嘅新行號；回傳新行號。"""
    new = shift(old)
    assert 1 <= new <= len(lines), f"行號越界：舊 {old} → 新 {new}"
    assert frag in lines[new - 1], (
        f"內容唔符：舊 L{old} → 新 L{new}，該行無 {frag!r}；實際：{lines[new - 1][:90]!r}")
    return new


def edit(path, old, new, must=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding="utf8").read()
    n = s.count(old)
    assert n == must, f"{path}：{old[:60]!r} 出現 {n} 次（預期 {must}）"
    open(p, "w", encoding="utf8").write(s.replace(old, new))
    print(f"  {path}：{old[:70]!r} → {new[:70]!r}")


HDR = ("# v528 J5 resync：index.html 淨 +23 行（59166→59189；showResult B-R1 +4 @舊 L16032／"
       "結局收束註解 +2 @舊 L18492／rom528CommitNotice +17 @舊 L35052）；"
       "釘行按段 shift（<16032 唔郁、16032–35051 +6、≥35052 +23），內容逐字核實純漂移。\n")


def add_header(path):
    p = os.path.join(ROOT, path)
    s = open(p, encoding="utf8").read()
    assert "v528 J5 resync" not in s, f"{path} 已有 J5 resync 頭"
    open(p, "w", encoding="utf8").write(HDR + s)
    print(f"  {path}：加 resync 頭")


print("== 核實釘行內容 ==")
# rom159：line_has 1-based
pins_rom159 = [
    (34615, "v20a159 ROM159 Phase 1"),
    (35603, "COMMIT48_NODES.CMT_lan_commit"),
    (20340, "rom159ApplyGiftOverrides()"),
    (35458, "function rom159SoMeetGate"),
]
for old, frag in pins_rom159:
    print(f"  rom159 L{old} → L{check(old, frag)}：{frag[:40]}")
assert "查實" in lines[shift(34643) - 1], "全佳查實行唔符"  # test 用 0-based index 34642＝1-based 34643
print(f"  rom159 全佳查實行 34643 → {shift(34643)}（idx_lines[34642]→[{shift(34643) - 1}]）")
# rom176：line() 1-based
pins_rom176 = [
    (20338, "GIFT_REACT = giftReact"),
    (51280, "/* ===== v20a176 ROM176"),
    (51634, "function rom176ApplyGiftOverrides()"),
    (53358, "function addLocTalkGiftActs(add, L, npcId)"),
    (53573, "rom176TryIntercept(id)"),
]
for old, frag in pins_rom176:
    print(f"  rom176 L{old} → L{check(old, frag)}：{frag[:40]}")
# tang152：lines() 0-based → 行號 = idx+1
for idx0, frag in [(20203, "function normaliseTangStub152(pack){"),
                   (20392, "try{ normaliseTangStub152(rom2);")]:
    new = shift(idx0 + 1)
    assert frag in lines[new - 1], f"tang152 L{idx0 + 1}→L{new} 內容唔符"
    print(f"  tang152 lines()[{idx0}] → [{new - 1}]（L{new}）：{frag[:40]}")
# text125：ls[] 0-based；只有 applyFamilySafe 嗰釘喺插入點之後
for idx0, frag in [(15382, None), (15699, None), (22248, 'if(typeof b.text === "string" && b.text){')]:
    new = shift(idx0 + 1)
    if frag:
        assert frag in lines[new - 1], f"text125 L{idx0 + 1}→L{new} 內容唔符"
    print(f"  text125 ls[{idx0}] → ls[{new - 1}]（L{idx0 + 1}→L{new}）")
# tang171/173：openLoc DEF lines[] 0-based
new_ol = shift(53523)
assert "function openLoc(id, opts){" in lines[new_ol - 1], "openLoc DEF 內容唔符"
print(f"  openLoc DEF L53523 → L{new_ol}（lines[{new_ol - 1}]）")
# travel114：新免費呼叫點
assert "openLoc(clue.loc, {travelFree:true})" in lines[35068 - 1], "新免費呼叫點 L35068 內容唔符"
print("  travel114 新免費呼叫點 L35068 在場")
# travel114：DEF_LINE／WRAPPER_LINE 兩釘
for _old, _frag in [(53523, "function openLoc(id, opts){"), (38753, "openLoc: function(id, opts){ openLoc(id, opts); }")]:
    _new = shift(_old)
    assert _frag in lines[_new - 1], f"travel114 DEF/WRAPPER L{_old}→L{_new} 內容唔符"
    print(f"  travel114 DEF/WRAPPER L{_old} → L{_new}")
assert len(lines) - 1 == TOTAL_NEW or open(IDX, encoding="utf8").read().count("\n") == TOTAL_NEW, \
    f"總行數唔係 {TOTAL_NEW}"
print(f"  總行數 {TOTAL_OLD} → {TOTAL_NEW} 核實")

print("== 改測試檔 ==")
# --- rom159 ---
add_header("tests/test_rom159_static.py")
edit("tests/test_rom159_static.py", "line_has(34615,", "line_has(34621,")
edit("tests/test_rom159_static.py", "line_has(35603,", "line_has(35626,")
edit("tests/test_rom159_static.py", "line_has(20340,", "line_has(20346,")
edit("tests/test_rom159_static.py", "line_has(35458,", "line_has(35481,")
edit("tests/test_rom159_static.py", "idx_lines[34642]", "idx_lines[34648]")
# --- rom176 ---
add_header("tests/test_rom176_static.py")
edit("tests/test_rom176_static.py", "line(20338)", "line(20344)", must=2)  # 同一 ok() 行兩次
edit("tests/test_rom176_static.py", "line(51280)", "line(51303)")
edit("tests/test_rom176_static.py", "line(51634)", "line(51657)")
edit("tests/test_rom176_static.py", "line(53358)", "line(53381)")
edit("tests/test_rom176_static.py", "line(53573)", "line(53596)")
# --- tang152 ---
add_header("tests/test_tang152_static.py")
edit("tests/test_tang152_static.py", "lines()[20203]", "lines()[20209]")
edit("tests/test_tang152_static.py", "lines()[20392]", "lines()[20398]")
# --- text125 ---
add_header("tests/test_text125_static.py")
edit("tests/test_text125_static.py", "ls[22248]", "ls[22254]")
# --- gift185 / tang171 / tang173：總行數鏈 ---
for f in ["tests/test_gift185_static.py", "tests/test_tang171_static.py", "tests/test_tang173_static.py"]:
    add_header(f)
    edit(f, "＋v527 G4 +96）", "＋v527 G4 +96＋v528 J5 +23）")
    edit(f, "總行數 59166", "總行數 59189")
    edit(f, "== 59166", "== 59189")
# --- tang171 / tang173：openLoc DEF ---
for f in ["tests/test_tang171_static.py", "tests/test_tang173_static.py"]:
    edit(f, "lines[53522]", "lines[53545]")
# --- travel114：COUNT_LINES / FREE_LINES 按段 shift＋加 L35068 ---
p = os.path.join(ROOT, "tests/test_travel114_static.py")
s = open(p, encoding="utf8").read()


def remap_set(name):
    m = re.search(re.escape(name) + r" = \{([^}]*)\}", s)
    assert m, f"{name} 搵唔到"
    nums = [int(x) for x in m.group(1).replace("\n", " ").split(",") if x.strip()]
    new = sorted(shift(n) for n in nums)
    return m, nums, new


m, old_c, new_c = remap_set("COUNT_LINES")
m2, old_f, new_f = remap_set("FREE_LINES")
assert 35068 not in new_f
new_f = sorted(new_f + [35068])
s2 = s[:m.start()] + "COUNT_LINES = {" + ", ".join(str(x) for x in new_c) + "}" + s[m.end():]
m2b = re.search(re.escape("FREE_LINES") + r" = \{([^}]*)\}", s2)
s2 = s2[:m2b.start()] + "FREE_LINES = {" + ", ".join(str(x) for x in new_f) + "}" + s2[m2b.end():]
assert HDR.strip() not in s2
# DEF_LINE / WRAPPER_LINE 兩釘（舊值各出現一次）
assert s2.count("DEF_LINE = 53523") == 1 and s2.count("WRAPPER_LINE = 38753") == 1
s2 = s2.replace("DEF_LINE = 53523", "DEF_LINE = 53546").replace("WRAPPER_LINE = 38753", "WRAPPER_LINE = 38776")
open(p, "w", encoding="utf8").write(HDR + s2)
print(f"  tests/test_travel114_static.py：COUNT_LINES {len(old_c)} 項重映射＋FREE_LINES {len(old_f)} 項重映射＋加 35068＋DEF 53523→53546＋WRAPPER 38753→38776")
print("RESYNC OK")
