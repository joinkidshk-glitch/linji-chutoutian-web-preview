#!/usr/bin/env python3
"""v526 E3 resync：index.html 淨 +110 行（58351→58461；終身計數器 tpl526＋
模板首次／重複版：fresh ＋1 @21435／normalizeSaveObj backfill 呼叫 ＋2 @21574／
openCastingNoticeDetail pending 分支 ＋11 @24835／afterDayModal 註解 ＋2 @26881／
confirmWeekAccel 首次全文 ＋3 @28116／dayEndContinueButtons 計數 ＋3 @28320＋
每週首次分支 ＋3 @28370／newspaperWrapFaceLines rumor 尾句變體 ＋5 @43193／
renderMorningPaperHtml 填充輪換 ＋18 @44329／tpl526Get＋tpl526Backfill526 ＋35 @55817／
aud91CreatePending aud++ ＋2 @55896／aud91PresentOne hire++ ＋3 @56062＋
獲聘短版 ＋9 @56108／fail++ ＋3 @56122＋落選短版 ＋3 @56138／doAudition 短版 ＋7 @56452）。
釘行按 difflib 映射重寫，內容逐字核實純漂移；ok() 名入面嘅 L 號係歷史標籤，
唔郁（總行數／DEF 行名嘅數字本身就係期望值，要跟住改）。
單次掃描 dict 查表做替換（唔逐對 re.sub，防重疊 pair 食錨點）。
用法：python3 qa526/resync526_E3.py（OLD 攞 HEAD=92ba7dc8，assert 總行數 58351）。
唔可重跑（patch 會跳過已註記 E3 檔案）。"""
import difflib
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(OLD) - 1 == 58351, len(OLD) - 1
assert len(NEW) - 1 == 58461, len(NEW) - 1

_sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for _tag, _i1, _i2, _j1, _j2 in _sm.get_opcodes():
    if _tag == "equal":
        for _k in range(_i2 - _i1):
            _map[_i1 + _k] = _j1 + _k


def map1(old_1based):
    """1-based 行號映射，斷言舊新行逐字相同。"""
    n = _map.get(old_1based - 1)
    assert n is not None, f"line {old_1based} not in equal blocks"
    assert OLD[old_1based - 1] == NEW[n], f"line {old_1based} content changed"
    return n + 1


def map0(old_0based):
    """0-based 索引映射，斷言舊新行逐字相同。"""
    n = _map.get(old_0based)
    assert n is not None, f"idx {old_0based} not in equal blocks"
    assert OLD[old_0based] == NEW[n], f"idx {old_0based} content changed"
    return n


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def write(path, src):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(src)


def patch(path, subs, note):
    """subs：(old, new, expected_count)；單次掃描 dict 查表，一次過替換。"""
    src = read(path)
    if src.split("\n")[0].startswith("# v526 E3 resync"):
        print(f"skip {path}（已註記 E3）")
        return
    table = {}
    for old, new, n in subs:
        c = src.count(old)
        assert c == n, f"{path}: {old[:70]!r} count={c} expect={n}"
        assert old not in table, f"{path}: duplicate key {old[:40]!r}"
        table[old] = new
    # 最長鍵先，避免某鍵係另一鍵前綴嗰陣短鍵先食
    pat = re.compile("|".join(re.escape(k) for k in
                              sorted(table, key=len, reverse=True)))
    src2 = pat.sub(lambda m: table[m.group(0)], src)
    assert src2 != src, f"{path}: no change applied"
    lines = src2.split("\n")
    lines.insert(0, note)
    write(path, "\n".join(lines))
    print(f"patched {path}")


NOTE = ("# v526 E3 resync：index.html 淨 +110 行（58351→58461；終身計數器 tpl526＋"
        "模板首次／重複版：fresh ＋1／normalize backfill ＋2／通告詳情 pending 分支 ＋11／"
        "afterDayModal 註解 ＋2／confirmWeekAccel ＋3／dayEndContinueButtons 計數＋每週首次 ＋6／"
        "rumor 尾句 ＋5／填充輪換 ＋18／tpl526 helper ＋35／aud91CreatePending ＋2／"
        "aud91PresentOne ＋18／doAudition ＋7）；釘行按 difflib 映射重寫，內容逐字核實純漂移；"
        "見 qa526/resync526_E3.py。")

# ---------- rom159：6 個 line_has 釘行＋全佳行 ----------
rom159_pins = [
    (34170, "v20a159 ROM159 Phase 1"),
    (12315, "rom159GainAllowed(k)"),
    (35096, "COMMIT48_NODES.CMT_lan_commit"),
    (14745, "rom159PrepareNode(node)"),
    (19975, "rom159ApplyGiftOverrides()"),
    (34951, "function rom159SoMeetGate"),
]
rom159_subs = []
for old, frag in rom159_pins:
    new = map1(old)
    assert frag in OLD[old - 1], f"rom159 pin {old} frag missing"
    print(f"rom159 {old} -> {new} ({frag[:40]})")
    if new != old:
        rom159_subs.append((f"line_has({old},", f"line_has({new},", 1))
old_quanjia_0 = 34197
new_quanjia_0 = map0(old_quanjia_0)
assert "查實" in OLD[old_quanjia_0], "rom159 全佳行 frag missing"
print(f"rom159 全佳 0-based {old_quanjia_0} -> {new_quanjia_0}")
if new_quanjia_0 != old_quanjia_0:
    rom159_subs.append((f"idx_lines[{old_quanjia_0}]",
                         f"idx_lines[{new_quanjia_0}]", 1))
patch("tests/test_rom159_static.py", rom159_subs, NOTE)

# ---------- rom176：6 個 line() 釘行，核實其餘唔郁 ----------
rom176_pins = [
    (10458, 'lan:{ id:"lan", name:"藍若曦"'),
    (19973, "GIFT_REACT = giftReact"),
    (50646, "/* ===== v20a176 ROM176"),
    (51000, "function rom176ApplyGiftOverrides()"),
    (52724, "function addLocTalkGiftActs(add, L, npcId)"),
    (52939, "rom176TryIntercept(id)"),
]
rom176_subs = []
for old, frag in rom176_pins:
    new = map1(old)
    assert frag in OLD[old - 1], f"rom176 pin {old} frag missing"
    print(f"rom176 {old} -> {new} ({frag[:40]})")
    if new != old:
        rom176_subs.append((f"line({old})", f"line({new})", 1))
patch("tests/test_rom176_static.py", rom176_subs, NOTE)

# ---------- travel114：COUNT／FREE／DEF／WRAPPER ----------
count_old = [20562, 24829, 24934, 28017, 29517, 30641, 30644, 30675, 37494,
             56646, 56855, 57023, 57044]
free_old = [10689, 10690, 12291, 19359, 19360, 19372, 19373, 19384, 19385,
            19480, 33318, 34772, 34773, 34863, 37254, 37287, 50401, 50538,
            50637, 50842, 50882, 50957, 50959, 50962, 50989, 51798, 51819,
            52687, 52769, 52833, 52834, 53201, 53231, 53268, 53431, 53436,
            54591, 56387, 56521, 56522, 56559, 56560, 56589, 57603]
for old in count_old + free_old:
    new = map1(old)
    assert "openLoc(" in OLD[old - 1], f"travel114 pin {old} not openLoc"
count_new = [map1(x) for x in count_old]
free_new = [map1(x) for x in free_old]
def_new = map1(52889)
assert "function openLoc(id, opts){" in OLD[52889 - 1]
wrap_new = map1(38244)
print(f"travel114 DEF 52889 -> {def_new}, WRAPPER 38244 -> {wrap_new}")
print(f"travel114 COUNT {count_old} -> {count_new}")
print(f"travel114 FREE {free_old} -> {free_new}")
travel_subs = [
    ("COUNT_LINES = {" + ", ".join(str(x) for x in count_old) + "}",
     "COUNT_LINES = {" + ", ".join(str(x) for x in count_new) + "}", 1),
    ("FREE_LINES = {" + ", ".join(str(x) for x in free_old) + "}",
     "FREE_LINES = {" + ", ".join(str(x) for x in free_new) + "}", 1),
    ("DEF_LINE = 52889", f"DEF_LINE = {def_new}", 1),
    ("WRAPPER_LINE = 38244", f"WRAPPER_LINE = {wrap_new}", 1),
]
patch("tests/test_travel114_static.py", travel_subs, NOTE)

# ---------- text125：ls[] 三錨，前兩個喺插入點之前唔郁，第三個 ＋3 ----------
for old_0 in (15230, 15387, 21852):
    new_0 = map0(old_0)
    print(f"text125 ls[{old_0}] -> ls[{new_0}]")
assert map0(15230) == 15230 and map0(15387) == 15387
text125_subs = []
if map0(21852) != 21852:
    text125_subs.append(("ls[21852]", f"ls[{map0(21852)}]", 1))
patch("tests/test_text125_static.py", text125_subs, NOTE)

# ---------- 總行數鏈：gift185／tang171／tang173（＋v526 E3 +110） ----------
total_subs = [
    ("總行數 58351（", "總行數 58461（", 1),
    ("＋v526 +122＋v526 E2 +16）", "＋v526 +122＋v526 E2 +16＋v526 E3 +110）", 1),
    ("== 58351", "== 58461", 1),
]
patch("tests/test_gift185_static.py", total_subs, NOTE)

# ---------- 總行數鏈＋openLoc DEF 鏈：tang171／tang173 ----------
def_new_0 = def_new - 1  # lines[52888] 0-based
def_drift = def_new - 52889
print(f"tang DEF drift +{def_drift} (52889 -> {def_new})")
tang_subs = total_subs + [
    ("openLoc DEF 行 52889（", f"openLoc DEF 行 {def_new}（", 1),
    ("＋v526 +97＋v526 E2 +12，travel114 釘行）",
     f"＋v526 +97＋v526 E2 +12＋v526 E3 +{def_drift}，travel114 釘行）", 1),
    ("lines[52888]", f"lines[{def_new_0}]", 1),
]
patch("tests/test_tang171_static.py", tang_subs, NOTE)
# tang173 另有 L5356 釘行 lines[5480] 0-based：喺插入點（21435）之前，核實唔郁
old_5356_0 = 5480
new_5356_0 = map0(old_5356_0)
assert new_5356_0 == old_5356_0, f"L5356 moved {old_5356_0} -> {new_5356_0}"
assert "loc-acts-more171::after" in OLD[old_5356_0]
print(f"tang173 L5356 0-based {old_5356_0} -> {new_5356_0} (unchanged, before insertion)")
patch("tests/test_tang173_static.py", tang_subs, NOTE)
print("resync526_E3 done")
