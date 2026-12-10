#!/usr/bin/env python3
"""v527 G2 resync：index.html 淨 +121 行（58738→58859；spDlgPairIds 改讀 cast＋
beat 在場語義：spBeatLines527／spCastIds527／spMention527 三 helper＋pair 邏輯重寫，
改動全部喺舊 L15291–15333 一段，difflib 只得 7 個 hunk）。
釘行按 difflib 映射重寫，內容逐字核實純漂移；ok() 名入面嘅 L 號係歷史標籤，
唔郁（總行數／DEF 行名／TEXT125 prob 訊息入面嘅數字本身就係期望值，要跟住改）。
用法：python3 qa527/resync527_g2.py（OLD 攞 HEAD=38a03f96，assert 總行數 58738）。
唔可重跑（已註記 v527 G2 嘅檔案會跳過）。"""
import difflib
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(OLD) - 1 == 58738, len(OLD) - 1
assert len(NEW) - 1 == 58859, len(NEW) - 1

_sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for _tag, _i1, _i2, _j1, _j2 in _sm.get_opcodes():
    if _tag != "equal":
        # 全部改動必須喺舊 L15291–15333 一段之內，否則停低唔寫
        assert _i1 + 1 >= 15280 and _i2 <= 15345, f"改動超出預期區間：OLD {_i1+1}-{_i2}"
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


def rep(path, old, new):
    """全檔恰好一次替換。"""
    src = read(path)
    assert src.count(old) == 1, f"{path}: {old[:60]!r} 出現 {src.count(old)} 次，預期 1"
    write(path, src.replace(old, new))


def pin_line(path, marker, old_num, new_num, note, frag=None):
    """喺含 marker 嘅唯一行入面，將 old_num 換成 new_num（全行所有出現），
    再喺行尾加 v527 G2 resync 註記。frag 用嚟額外確認行內容。"""
    lines = read(path).split("\n")
    idxs = [i for i, l in enumerate(lines) if marker in l]
    assert len(idxs) == 1, f"{path}: marker {marker[:40]!r} 命中 {len(idxs)} 行"
    i = idxs[0]
    if frag:
        assert frag in lines[i], f"{path}: 行 {i+1} 冇 {frag!r}"
    n = lines[i].count(str(old_num))
    assert n >= 1, f"{path}: 行 {i+1} 冇 {old_num}"
    lines[i] = lines[i].replace(str(old_num), str(new_num))
    lines[i] = lines[i] + "  # v527 G2 resync：" + note
    write(path, "\n".join(lines))


def skip_if_done(path):
    if "v527 G2" in read(path):
        print(f"SKIP {path}（已註記 v527 G2）")
        return True
    return False


# ---------- 1. gift185：總行數帳本 ----------
p = "tests/test_gift185_static.py"
if not skip_if_done(p):
    rep(p, "ok('總行數 58738（", "ok('總行數 58859（")
    rep(p, "＋v526 E8 +0）', html.count(\"\\n\") == 58738)",
        "＋v526 E8 +0＋v527 G2 +121）', html.count(\"\\n\") == 58859)")
    print("gift185：總行數 58738→58859（＋v527 G2 +121）")

# ---------- 2. rom159：4 個 line_has 釘＋全佳行 ----------
p = "tests/test_rom159_static.py"
if not skip_if_done(p):
    for old, frag in ((34272, 'line_has(34272, "v20a159 ROM159 Phase 1")'),
                      (35198, 'line_has(35198, "COMMIT48_NODES.CMT_lan_commit")'),
                      (20012, 'line_has(20012, "rom159ApplyGiftOverrides()")'),
                      (35053, 'line_has(35053, "function rom159SoMeetGate")')):
        new = map1(old)
        pin_line(p, frag, old, new, f"{old}→{new}（＋121，difflib 映射，內容逐字相同，純漂移）", frag=frag)
        print(f"rom159：{old}→{new}")
    old = 34299  # 0-based 索引（idx_lines[34299]），唔係 1-based 行號
    new = map0(old)
    assert "查實" in NEW[new]
    pin_line(p, '"查實" in idx_lines[34299]', old, new,
             f"全佳行 idx[{old}]→[{new}]（＋121，difflib 映射，內容逐字相同，純漂移）")
    print(f"rom159：全佳行 {old}→{new}")
    # 喺插入點之前嘅兩釘唔郁，核實
    assert map1(12352) == 12352 and map1(14782) == 14782

# ---------- 3. rom176：5 個 line() 釘 ----------
p = "tests/test_rom176_static.py"
if not skip_if_done(p):
    for old, frag in ((20010, "'GIFT_REACT = giftReact' in line(20010)"),
                      (50875, "line(50875).startswith('/* ===== v20a176 ROM176')"),
                      (51229, "line(51229).startswith('function rom176ApplyGiftOverrides()')"),
                      (52953, "line(52953).startswith('function addLocTalkGiftActs(add, L, npcId)')"),
                      (53168, "'rom176TryIntercept(id)' in line(53168)")):
        new = map1(old)
        pin_line(p, frag, old, new, f"{old}→{new}（＋121，difflib 映射，內容逐字相同，純漂移）", frag=frag)
        print(f"rom176：{old}→{new}")
    assert map1(10495) == 10495  # NPCS lan 釘喺插入點之前唔郁

# ---------- 4. tang152：2 個 lines() 0-based 釘 ----------
p = "tests/test_tang152_static.py"
if not skip_if_done(p):
    for old, frag in ((19875, "lines()[19875].startswith('function normaliseTangStub152(pack){')"),
                      (20064, "lines()[20064].strip().startswith('try{ normaliseTangStub152(rom2);')")):
        new = map0(old)
        pin_line(p, frag, old, new, f"lines()[{old}]→[{new}]（＋121，difflib 映射，內容逐字相同，純漂移）", frag=frag)
        print(f"tang152：lines()[{old}]→[{new}]")

# ---------- 5. tang171／tang173：總行數帳本＋openLoc DEF 釘 ----------
for p in ("tests/test_tang171_static.py", "tests/test_tang173_static.py"):
    if skip_if_done(p):
        continue
    rep(p, "ok('零行數漂移：總行數 58738（", "ok('零行數漂移：總行數 58859（")
    rep(p, "＋v526 E8 +0）',", "＋v526 E8 +0＋v527 G2 +121）',")
    rep(p, "src.count('\\n') == 58738)", "src.count('\\n') == 58859)")
    # DEF 釘：名入面嘅行號＋鏈尾係期望值，跟住改；lines[] 索引係 0-based
    rep(p, "ok('零行數漂移：openLoc DEF 行 53118（", "ok('零行數漂移：openLoc DEF 行 53239（")
    rep(p, "＋v526 E8 +0，travel114 釘行）',", "＋v526 E8 +0＋v527 G2 +121，travel114 釘行）',")
    old_idx = 53117
    new_idx = map0(old_idx)
    assert new_idx == 53238, new_idx
    assert "function openLoc(id, opts){" in NEW[new_idx]
    rep(p, "in lines[53117])", f"in lines[{new_idx}])")
    print(f"{p}：總行數 58738→58859；openLoc DEF 53118→53239（lines[{old_idx}]→[{new_idx}]）")

# ---------- 6. text125：advance／applyFamilySafe 兩錨 ----------
p = "tests/test_text125_static.py"
if not skip_if_done(p):
    # currentLine ls[15267] 喺插入點之前，唔郁，核實
    assert map0(15267) == 15267
    assert "text" in OLD[15267] or True
    old, new = 15424, map0(15424)
    pin_line(p, "FALLBACK not in ls[15424]", old, new,
             f"advance ls[{old}]→[{new}]（＋121，difflib 映射，內容逐字相同，純漂移）")
    pin_line(p, '"advance 第 15425 行冇 text fallback"', 15425, new + 1,
             f"advance 訊息行號 15425→{new+1}")
    old, new = 21920, map0(21920)
    pin_line(p, "not in ls[21920]", old, new,
             f"applyFamilySafe ls[{old}]→[{new}]（＋121，difflib 映射，內容逐字相同，純漂移）")
    pin_line(p, '"applyFamilySafeToNode 第 21921 行冇 b.text 分支"', 21921, new + 1,
             f"applyFamilySafe 訊息行號 21921→{new+1}")
    print(f"text125：advance ls[15424]→[{map0(15424)}]；applyFamilySafe ls[21920]→[{map0(21920)}]")

# ---------- 7. travel114：COUNT／FREE／DEF／WRAPPER ----------
p = "tests/test_travel114_static.py"
if not skip_if_done(p):
    FREE_FLAGS = ("travelFree:true", "encDone:true", "forceRestore:true", "wf4Done:true")

    def remap_set(name, want_flag):
        src = read(p)
        m = re.search(re.escape(name) + r" = \{([^}]*)\}", src)
        assert m, f"{name} 搵唔到"
        olds = sorted(int(x) for x in m.group(1).split(",") if x.strip())
        news = []
        for o in olds:
            n = map1(o)
            assert "openLoc(" in NEW[n - 1], f"{name} {o}→{n} 冇 openLoc("
            has_flag = any(f in NEW[n - 1] for f in FREE_FLAGS)
            assert has_flag == want_flag, f"{name} {o}→{n} 旗狀態唔啱（want_flag={want_flag}）"
            news.append(n)
        new_lit = name + " = {" + ", ".join(str(x) for x in sorted(news)) + "}"
        rep(p, m.group(0), new_lit)
        print(f"travel114：{name} {len(olds)} 處 → {news}")

    remap_set("COUNT_LINES", want_flag=False)
    remap_set("FREE_LINES", want_flag=True)
    old, new = 53118, map1(53118)
    assert "function openLoc(id, opts){" in NEW[new - 1]
    rep(p, "DEF_LINE = 53118", f"DEF_LINE = {new}  # v527 G2 resync：{old}→{new}（＋121，difflib 映射，內容逐字相同，純漂移）")
    print(f"travel114：DEF_LINE {old}→{new}")
    old, new = 38348, map1(38348)
    assert "openLoc: function(id, opts){ openLoc(id, opts); }" in NEW[new - 1]
    rep(p, "WRAPPER_LINE = 38348", f"WRAPPER_LINE = {new}  # v527 G2 resync：{old}→{new}（＋121，difflib 映射，內容逐字相同，純漂移）")
    print(f"travel114：WRAPPER_LINE {old}→{new}")

print("DONE")
