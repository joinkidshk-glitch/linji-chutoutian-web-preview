#!/usr/bin/env python3
"""v526 E1 resync：index.html 淨 +122 行（58213→58335；E1a 幽靈背景分級收起＋
E1b 長紙固定帶／真分頁＋E1c 手帳殼收合＋測試更新 dayend202／conseq61／
r345／v394／weave410）。
插入點（舊行號，淨增）：E1a 背景層＋19 @3325／刪結局 visibility −1 @5738／
刪 reconfirm 補丁 −2 @9381／刪 v499 去字＋2 @9639／刪 .bar 淡化 −1 @9702／
E1b 捲動提示＋固定帶 CSS＋27 @9850／E1c 收合掣 HTML＋2 @10135／結局 helper
＋19 @18696／E7 分頁＋0 −6 行 @23080／日結 helper＋16 @26866／afterDayModal
＋3 @26943／afterDayRes 兩卡＋3＋3 @28990／fold408Align＋5 @30924／modal＋4
@31083／closeModal＋1 @31181／進度抽屜＋3 @37700／renderProgressPane71 −1
@38047／得獎報紙＋12／−9 @40754／晨報＋1 @44382／休息卡＋3 @54871／手帳收合
接線＋23 @57751。
釘行按 difflib 映射重寫，內容逐字核實純漂移；ok() 名入面嘅 L 號係歷史標籤，
唔郁（總行數／DEF 行名／L5356 名嘅數字本身就係期望值，要跟住改）。
用法：python3 qa526/resync526.py（OLD 攞 HEAD=f74e5c3e，assert 總行數 58213）。
唔可重跑（patch 會跳過已註記檔案）。"""
import difflib
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(OLD) - 1 == 58213, len(OLD) - 1
assert len(NEW) - 1 == 58335, len(NEW) - 1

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
    src = read(path)
    if src.split("\n")[0].startswith("# v526 resync"):
        print(f"skip {path}（已註記）")
        return
    for old, new, n in subs:
        c = src.count(old)
        assert c == n, f"{path}: {old[:70]!r} count={c} expect={n}"
        src = src.replace(old, new)
    lines = src.split("\n")
    lines.insert(0, note)
    write(path, "\n".join(lines))
    print(f"patched {path}")


NOTE = ("# v526 resync：index.html 淨 +122 行（58213→58335）；釘行按 difflib 映射重寫，"
        "內容逐字核實純漂移；見 qa526/resync526.py。")

# ---------- rom159：6 個 line_has 釘行＋全佳行 ----------
rom159_pins = [
    (34080, "v20a159 ROM159 Phase 1"),
    (12275, "rom159GainAllowed(k)"),
    (35006, "COMMIT48_NODES.CMT_lan_commit"),
    (14705, "rom159PrepareNode(node)"),
    (19916, "rom159ApplyGiftOverrides()"),
    (34861, "function rom159SoMeetGate"),
]
rom159_subs = []
for old, frag in rom159_pins:
    new = map1(old)
    assert frag in OLD[old - 1], f"rom159 pin {old} frag missing"
    rom159_subs.append((f"line_has({old}, ", f"line_has({new}, ", 1))
    print(f"rom159 {old} -> {new} ({frag[:40]})")
old_qj0 = 34107  # 0-based idx_lines[34107]
new_qj0 = map0(old_qj0)
assert "查實" in OLD[old_qj0], "rom159 全佳行 frag missing"
rom159_subs.append((f"idx_lines[{old_qj0}]", f"idx_lines[{new_qj0}]", 1))
print(f"rom159 全佳 0-based {old_qj0} -> {new_qj0}")
patch("tests/test_rom159_static.py", rom159_subs, NOTE)

# ---------- rom176：6 個 line() 釘行 ----------
rom176_pins = [
    (10418, 'lan:{ id:"lan", name:"藍若曦"'),
    (19914, "GIFT_REACT = giftReact"),
    (50549, "/* ===== v20a176 ROM176"),
    (50903, "function rom176ApplyGiftOverrides()"),
    (52615, "function addLocTalkGiftActs(add, L, npcId)"),
    (52826, "rom176TryIntercept(id)"),
]
rom176_subs = []
for old, frag in rom176_pins:
    new = map1(old)
    assert frag in OLD[old - 1], f"rom176 pin {old} frag missing"
    # 載入點斷言同行用兩次 line(19914)（GIFT_REACT＋呼叫注入兩個條件）
    cnt = 2 if old == 19914 else 1
    rom176_subs.append((f"line({old})", f"line({new})", cnt))
    print(f"rom176 {old} -> {new} ({frag[:40]})")
patch("tests/test_rom176_static.py", rom176_subs, NOTE)

# ---------- tang152：2 個 lines() 0-based 釘行 ----------
tang152_pins = [
    (19779, "function normaliseTangStub152(pack){"),
    (19968, "try{ normaliseTangStub152(rom2);"),
]
tang152_subs = []
for old, frag in tang152_pins:
    new = map0(old)
    assert frag in OLD[old], f"tang152 pin {old} frag missing"
    tang152_subs.append((f"lines()[{old}]", f"lines()[{new}]", 1))
    print(f"tang152 0-based {old} -> {new} ({frag[:40]})")
patch("tests/test_tang152_static.py", tang152_subs, NOTE)

# ---------- text125：3 個 ls[] 0-based 錨點 ----------
text125_pins = [
    (15190, 'typeof b.text === "string" && b.text ? [b.text] : []'),
    (15347, 'typeof b.text === "string" && b.text ? [b.text] : []'),
    (21793, 'if(typeof b.text === "string" && b.text){'),
]
text125_subs = []
for old, frag in text125_pins:
    new = map0(old)
    assert frag in OLD[old], f"text125 pin {old} frag missing"
    text125_subs.append((f"ls[{old}]", f"ls[{new}]", 1))
    print(f"text125 0-based {old} -> {new} ({frag[:40]})")
patch("tests/test_text125_static.py", text125_subs, NOTE)

# ---------- travel114：COUNT／FREE／DEF／WRAPPER ----------
count_old = [20503, 24770, 24875, 27940, 29436, 30560, 30563, 30594, 37404,
             56531, 56740, 56908, 56929]
free_old = [10649, 10650, 12251, 19300, 19301, 19313, 19314, 19325, 19326,
            19421, 33228, 34682, 34683, 34773, 37164, 37197, 50304, 50441,
            50540, 50745, 50785, 50860, 50862, 50865, 50892, 51701, 51722,
            52578, 52660, 52724, 52725, 53088, 53118, 53155, 53318, 53323,
            54478, 56272, 56406, 56407, 56444, 56445, 56474, 57488]
for old in count_old + free_old:
    new = map1(old)
    assert "openLoc(" in OLD[old - 1], f"travel114 pin {old} not openLoc"
count_new = [map1(x) for x in count_old]
free_new = [map1(x) for x in free_old]
def_new = map1(52780)
assert "function openLoc(id, opts){" in OLD[52780 - 1]
wrap_new = map1(38152)
print(f"travel114 DEF 52780 -> {def_new}, WRAPPER 38152 -> {wrap_new}")
travel_subs = [
    ("COUNT_LINES = {" + ", ".join(str(x) for x in count_old) + "}",
     "COUNT_LINES = {" + ", ".join(str(x) for x in count_new) + "}", 1),
    ("FREE_LINES = {" + ", ".join(str(x) for x in free_old) + "}",
     "FREE_LINES = {" + ", ".join(str(x) for x in free_new) + "}", 1),
    ("DEF_LINE = 52780", f"DEF_LINE = {def_new}", 1),
    ("WRAPPER_LINE = 38152", f"WRAPPER_LINE = {wrap_new}", 1),
]
patch("tests/test_travel114_static.py", travel_subs, NOTE)

# ---------- 總行數鏈：gift185／tang171／tang173（＋v526 +122） ----------
total_subs = [
    ("總行數 58213（", "總行數 58335（", 1),
    ("＋v525 C5 +49）", "＋v525 C5 +49＋v526 +122）", 1),
    ("== 58213", "== 58335", 1),
]
patch("tests/test_gift185_static.py", total_subs, NOTE)

# ---------- 總行數鏈＋openLoc DEF 鏈＋L5356：tang171／tang173 ----------
def_new_0 = def_new - 1  # lines[52779] 0-based
def_drift = def_new - 52780
tang_subs = total_subs + [
    ("openLoc DEF 行 52780（", f"openLoc DEF 行 {def_new}（", 1),
    ("＋v525 C5 +50，travel114 釘行）",
     f"＋v525 C5 +50＋v526 +{def_drift}，travel114 釘行）", 1),
    ("lines[52779]", f"lines[{def_new_0}]", 1),
]
patch("tests/test_tang171_static.py", tang_subs, NOTE)
# tang173 另有 L5356 兩斷言（ok 名嘅 L5356 係歷史標籤唔郁；lines[5467] 0-based 要映射）
old_5356_0 = 5467
new_5356_0 = map0(old_5356_0)
assert "loc-acts-more171::after" in OLD[old_5356_0]
print(f"tang173 L5356 0-based {old_5356_0} -> {new_5356_0}")
tang173_subs = tang_subs + [
    ("lines[5467]", f"lines[{new_5356_0}]", 8),
]
patch("tests/test_tang173_static.py", tang173_subs, NOTE)
print("resync526 done")
