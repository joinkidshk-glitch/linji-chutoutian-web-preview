#!/usr/bin/env python3
"""v526 E6 resync：index.html 淨 +81 行（58461→58542；E6a 地點卡牆＋E6b 通告詳情：
CSS 鎖行 block ＋27 @9934／ux68OrganizeLocSheet 鎖組 wrap ＋3 @20788／
castingNoticeDetailHtml hero 抽 helper ＋7 @24508／openCastingNoticeDetail
fixedHead 接線 ＋2 @24868＋1 @24961／modal() fixedHeadHtml ＋1 @31113／
closeModal 清 fixed head ＋1 @31205／試鏡帶 transform＋early skip 刪除 ＋2 @36929／
openLoc early skip 刪除 ＋1 @53440／boardNextSteps526 ＋21 @54513／
doScout 下一步盒接線 ＋1 @54602＋1 @54618＋13 @54672；另 撳開→點開 1 行 0 淨
（terms57：撳只准對白，UI 用點開）。
釘行按 difflib 映射重寫，內容逐字核實純漂移；ok() 名入面嘅 L 號係歷史標籤，
唔郁（總行數／DEF 行名嘅數字本身就係期望值，要跟住改）。
單次掃描 dict 查表做替換（唔逐對 re.sub，防重疊 pair 食錨點）。
用法：python3 qa526/resync526_E6.py（OLD 攞 HEAD=160cca13，assert 總行數 58461）。
可重跑（已註記 E6 嘅檔案會跳過）。"""
import difflib
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(OLD) - 1 == 58461, len(OLD) - 1
assert len(NEW) - 1 == 58542, len(NEW) - 1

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


def already_patched(path):
    return read(path).split("\n")[0].startswith("# v526 E6 resync")


def patch(path, subs, note):
    """subs：(old, new, expected_count)；單次掃描 dict 查表，一次過替換。"""
    if already_patched(path):
        print(f"skip {path}（已註記 E6）")
        return
    src = read(path)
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


NOTE = ("# v526 E6 resync：index.html 淨 +81 行（58461→58542；E6a＋E6b：CSS 鎖行 ＋27／"
        "ux68 鎖組 ＋3／詳情 hero helper ＋7／fixedHead 接線 ＋2＋1／modal fixedHead ＋1／"
        "closeModal ＋1／試鏡帶 ＋2／early skip 刪除 ＋1／下一步盒 ＋21＋1＋1＋13；"
        "另 撳開→點開 1 行 0 淨）；釘行按 difflib 映射重寫，內容逐字核實純漂移；"
        "見 qa526/resync526_E6.py。")


def section_rom159():
    if already_patched("tests/test_rom159_static.py"):
        print("skip tests/test_rom159_static.py（已註記 E6）")
        return
    pins = [
        (34195, "v20a159 ROM159 Phase 1"),
        (12315, "rom159GainAllowed(k)"),
        (35121, "COMMIT48_NODES.CMT_lan_commit"),
        (14745, "rom159PrepareNode(node)"),
        (19975, "rom159ApplyGiftOverrides()"),
        (34976, "function rom159SoMeetGate"),
    ]
    subs = []
    for old, frag in pins:
        new = map1(old)
        assert frag in OLD[old - 1], f"rom159 pin {old} frag missing"
        print(f"rom159 {old} -> {new} ({frag[:40]})")
        if new != old:
            subs.append((f"line_has({old},", f"line_has({new},", 1))
    old_quanjia_0 = 34222
    new_quanjia_0 = map0(old_quanjia_0)
    assert "查實" in OLD[old_quanjia_0], "rom159 全佳行 frag missing"
    print(f"rom159 全佳 0-based {old_quanjia_0} -> {new_quanjia_0}")
    if new_quanjia_0 != old_quanjia_0:
        subs.append((f"idx_lines[{old_quanjia_0}]",
                     f"idx_lines[{new_quanjia_0}]", 1))
    patch("tests/test_rom159_static.py", subs, NOTE)


def section_rom176():
    if already_patched("tests/test_rom176_static.py"):
        print("skip tests/test_rom176_static.py（已註記 E6）")
        return
    pins = [
        (10458, 'lan:{ id:"lan", name:"藍若曦"'),
        (19973, "GIFT_REACT = giftReact"),
        (50694, "/* ===== v20a176 ROM176"),
        (51048, "function rom176ApplyGiftOverrides()"),
        (52772, "function addLocTalkGiftActs(add, L, npcId)"),
        (52987, "rom176TryIntercept(id)"),
    ]
    src = read("tests/test_rom176_static.py")
    subs = []
    for old, frag in pins:
        new = map1(old)
        assert frag in OLD[old - 1], f"rom176 pin {old} frag missing"
        print(f"rom176 {old} -> {new} ({frag[:40]})")
        if new != old:
            # line(19973) 出現兩次（同一行驗兩個 frag），兩處一齊換
            c = src.count(f"line({old})")
            assert c >= 1, f"rom176 pin {old} not found in test"
            subs.append((f"line({old})", f"line({new})", c))
    patch("tests/test_rom176_static.py", subs, NOTE)


def section_travel114():
    if already_patched("tests/test_travel114_static.py"):
        print("skip tests/test_travel114_static.py（已註記 E6）")
        return
    count_old = [20562, 24832, 24948, 28033, 29542, 30666, 30669, 30700, 37519,
                 56756, 56965, 57133, 57154]
    free_old = [10689, 10690, 12291, 19359, 19360, 19372, 19373, 19384, 19385,
                19480, 33343, 34797, 34798, 34888, 37279, 37312, 50449, 50586,
                50685, 50890, 50930, 51005, 51007, 51010, 51037, 51846, 51867,
                52735, 52817, 52881, 52882, 53249, 53279, 53316, 53479, 53484,
                54639, 56490, 56631, 56632, 56669, 56670, 56699, 57713]
    for old in count_old + free_old:
        new = map1(old)
        assert "openLoc(" in OLD[old - 1], f"travel114 pin {old} not openLoc"
    count_new = [map1(x) for x in count_old]
    free_new = [map1(x) for x in free_old]
    def_new = map1(52937)
    assert "function openLoc(id, opts){" in OLD[52937 - 1]
    wrap_new = map1(38269)
    print(f"travel114 DEF 52937 -> {def_new}, WRAPPER 38269 -> {wrap_new}")
    print(f"travel114 COUNT {count_old} -> {count_new}")
    print(f"travel114 FREE {free_old} -> {free_new}")
    subs = [
        ("COUNT_LINES = {" + ", ".join(str(x) for x in count_old) + "}",
         "COUNT_LINES = {" + ", ".join(str(x) for x in count_new) + "}", 1),
        ("FREE_LINES = {" + ", ".join(str(x) for x in free_old) + "}",
         "FREE_LINES = {" + ", ".join(str(x) for x in free_new) + "}", 1),
        ("DEF_LINE = 52937", f"DEF_LINE = {def_new}", 1),
        ("WRAPPER_LINE = 38269", f"WRAPPER_LINE = {wrap_new}", 1),
    ]
    patch("tests/test_travel114_static.py", subs, NOTE)
    return def_new


def section_text125():
    if already_patched("tests/test_text125_static.py"):
        print("skip tests/test_text125_static.py（已註記 E6）")
        return
    pins = [
        (15230, '(typeof b.text === "string" && b.text ? [b.text] : [])'),
        (15387, '(typeof b.text === "string" && b.text ? [b.text] : [])'),
        (21855, 'if(typeof b.text === "string" && b.text){'),
    ]
    subs = []
    for old_0, frag in pins:
        new_0 = map0(old_0)
        assert frag in OLD[old_0], f"text125 pin {old_0} frag missing"
        print(f"text125 ls[{old_0}] -> ls[{new_0}]")
        if new_0 != old_0:
            subs.append((f"ls[{old_0}]", f"ls[{new_0}]", 1))
    patch("tests/test_text125_static.py", subs, NOTE)


def section_tang152():
    if already_patched("tests/test_tang152_static.py"):
        print("skip tests/test_tang152_static.py（已註記 E6）")
        return
    pins = [
        (19838, "function normaliseTangStub152(pack){"),
        (20027, "try{ normaliseTangStub152(rom2);"),
    ]
    subs = []
    for old_0, frag in pins:
        new_0 = map0(old_0)
        assert frag in OLD[old_0], f"tang152 pin {old_0} frag missing"
        print(f"tang152 lines()[{old_0}] -> lines()[{new_0}]")
        if new_0 != old_0:
            subs.append((f"lines()[{old_0}]", f"lines()[{new_0}]", 1))
    patch("tests/test_tang152_static.py", subs, NOTE)


def section_totals(def_new):
    # ---------- 總行數鏈：gift185／tang171／tang173（＋v526 E6 +81） ----------
    total_subs = [
        ("總行數 58461（", "總行數 58542（", 1),
        ("＋v526 E3 +110）", "＋v526 E3 +110＋v526 E6 +81）", 1),
        ("== 58461", "== 58542", 1),
    ]
    patch("tests/test_gift185_static.py", total_subs, NOTE)
    # ---------- 總行數鏈＋openLoc DEF 鏈：tang171／tang173 ----------
    def_drift = def_new - 52937
    print(f"tang DEF drift +{def_drift} (52937 -> {def_new})")
    tang_subs = total_subs + [
        ("openLoc DEF 行 52937（", f"openLoc DEF 行 {def_new}（", 1),
        ("＋v526 E3 +48，travel114 釘行）",
         f"＋v526 E3 +48＋v526 E6 +{def_drift}，travel114 釘行）", 1),
        ("lines[52936]", f"lines[{def_new - 1}]", 1),
    ]
    patch("tests/test_tang171_static.py", tang_subs, NOTE)
    # tang173 另有 L5356 釘行 lines[5480] 0-based：喺插入點（9934）之前，核實唔郁
    old_5356_0 = 5480
    new_5356_0 = map0(old_5356_0)
    assert new_5356_0 == old_5356_0, f"L5356 moved {old_5356_0} -> {new_5356_0}"
    assert "loc-acts-more171::after" in OLD[old_5356_0]
    print(f"tang173 L5356 0-based {old_5356_0} -> {new_5356_0} (unchanged, before insertion)")
    patch("tests/test_tang173_static.py", tang_subs, NOTE)


section_rom159()
section_rom176()
def_new = section_travel114()
if def_new is None:
    # 已註記 E6：DEF 新值讀返測試檔
    import re as _re
    def_new = int(_re.search(r"DEF_LINE = (\d+)", read("tests/test_travel114_static.py")).group(1))
section_text125()
section_tang152()
section_totals(def_new)
print("resync526_E6 done")
