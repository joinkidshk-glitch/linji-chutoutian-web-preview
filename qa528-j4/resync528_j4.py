#!/usr/bin/env python3
"""v528 J4跟進 resync：index.html 淨 +34 行（59166→59200；J4 +31：CSS .awd528-tall +6／tints＋drawBase 簽名 +11／其餘 JS +14；
跟進 logic fix +3：drawBase 預設 tint 字面值＋註解，實機效果不變）。
釘行按 difflib 映射重寫，內容逐字核實純漂移；ok() 名入面嘅 L 號係歷史標籤，唔郁（另有註明者除外）。
另更新 J4 刻意改動嘅期望（非漂移）：drawBase 5 參簽名（+tint528）／entryPlan rank*260／from 企位側邊 72px／HS211 門檻 844；
跟進修復連帶令 awards187／190 static 復活（drawBase 內重現四隻色碼字面），嗰兩檔唔使改。
用法：python3 qa528-j4/resync528_j4.py（OLD 攞 HEAD=v527，assert 總行數 59166）。"""
import difflib
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(OLD) - 1 == 59166, len(OLD) - 1
assert len(NEW) - 1 == 59200, len(NEW) - 1

NOTE = "# v528 J4跟進 resync：index.html 淨 +34 行（59166→59200；J4 +31＋跟進 logic fix +3）；釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa528-j4/resync528_j4.py。"


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def write(path, src):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(src)


def patch(path, subs, note=None):
    src = read(path)
    if src.split("\n")[0].startswith("# v528 J4跟進 resync"):
        print(f"skip {path}（已註記）")
        return
    for old, new, n in subs:
        c = src.count(old)
        assert c == n, f"{path}: {old[:70]!r} count={c} expect={n}"
        src = src.replace(old, new)
    lines = src.split("\n")
    lines.insert(0, note or NOTE)
    write(path, "\n".join(lines))
    print(f"patched {path}")


_sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for _tag, _i1, _i2, _j1, _j2 in _sm.get_opcodes():
    if _tag == "equal":
        for _k in range(_i2 - _i1):
            _map[_i1 + _k] = _j1 + _k


def map_line(old_1based):
    n = _map.get(old_1based - 1)
    assert n is not None, f"line {old_1based} not in equal blocks"
    assert OLD[old_1based - 1] == NEW[n], f"line {old_1based} content changed"
    return n + 1


# --- 預期映射（先印出嚟對數，唔合預期即停） ---
DEF_NEW = map_line(53523)
WRAP_NEW = map_line(38753)
print(f"openLoc DEF 53523->{DEF_NEW}  WRAPPER 38753->{WRAP_NEW}")
print(f"tang152 fn 20204->{map_line(20204)} call 20393->{map_line(20393)}")
print(f"text125 15383->{map_line(15383)} 15700->{map_line(15700)} 22249->{map_line(22249)}")
print(f"tang173 L5356 5512->{map_line(5512)}")

SIG_OLD = "'function awards181DrawBase(ctx, W, H, off)' in src"
SIG_NEW = "'function awards181DrawBase(ctx, W, H, off, tint528)' in src"

# --- 9 檔 awards static：J4 刻意改動，跟新預期值 ---
patch("tests/test_awards160_m1_static.py",
      [(SIG_OLD, SIG_NEW, 1),
       ("chk('程式舞台函數在場（awards181DrawBase）'",
        "chk('程式舞台函數在場（awards181DrawBase，v528 J4 (d)：5 參＋tint528）'", 1)])

patch("tests/test_awards170_static.py",
      [("# 唔郁：slotCx 行前 x 向中心 22%、entryPlan（左右兩流／0.16px/ms／rank*380）、glamour overlay 並置",
        "# 唔郁：slotCx 行前 x 向中心 22%、glamour overlay 並置；entryPlan（左右兩流／0.16px/ms／rank*260；v528 J4 (a) 台上短行入）", 1),
       ("chk('入場 entryPlan 唔郁（左右兩流／0.16px/ms／rank*380）',\n    'entryPlan' in play_fn and '0.16' in play_fn and 'rank * 380' in play_fn)",
        "chk('入場 entryPlan（左右兩流／0.16px/ms／rank*260；v528 J4 (a) 台上短行入）',\n    'entryPlan' in play_fn and '0.16' in play_fn and 'rank * 260' in play_fn)", 1)])

patch("tests/test_awards177_static.py",
      [("#   (c) 行走：enter beat 逐個由台側行到企位（entryPlan 0.16px/ms＋rank*380，唔郁；from −40／520）；",
        "#   (c) 行走：enter beat 逐個由企位側邊 72px 外短行入企位（entryPlan 0.16px/ms＋rank*260；v528 J4 (a)；舊 from −40／520 台側長行入已改）；", 1),
       ("chk('入場 entryPlan 唔郁（左右兩流／0.16px/ms／rank*380）',\n    'entryPlan' in play_fn and '0.16' in play_fn and 'rank * 380' in play_fn)",
        "chk('入場 entryPlan（左右兩流／0.16px/ms／rank*260；v528 J4 (a) 台上短行入）',\n    'entryPlan' in play_fn and '0.16' in play_fn and 'rank * 260' in play_fn)", 1),
       ("chk('入場由台側行入（from −40／520）', 'p.from = side < 0 ? -40 : 520' in play_fn)",
        "chk('入場台上短行入（from 企位側邊 72px；v528 J4 (a)）', 'p.from = p.cx + side * 72' in play_fn)", 1)])

patch("tests/test_awards181_static.py",
      [(SIG_OLD, SIG_NEW, 1),
       ("chk('入場由台側行入（from -40／520，界外起步）', 'p.from = side < 0 ? -40 : 520' in play_fn)",
        "chk('入場台上短行入（from 企位側邊 72px；v528 J4 (a)）', 'p.from = p.cx + side * 72' in play_fn)", 1)])

patch("tests/test_awards211_static.py",
      [("#   B1 高 viewport（≥850px，即 932）舞台加高 480×540（×1.25），矮 viewport（700）留返 480×432——",
        "#   B1 高 viewport（≥844px，即 844／932；v528 J4 (b)：850→844）舞台加高 480×540（×1.25），矮 viewport（700）留返 480×432——", 1),
       ("chk('B1 HS211 門檻 innerHeight ≥850 → 540，否則 432',\n    'window.innerHeight >= 850) ? 540 : 432' in play_fn)",
        "chk('B1 HS211 門檻 innerHeight ≥844 → 540，否則 432（v528 J4 (b)）',\n    'window.innerHeight >= 844) ? 540 : 432' in play_fn)", 1)])

patch("tests/test_awards62_static.py",
      [(SIG_OLD, SIG_NEW, 1)])

patch("tests/test_awards64_chibi_static.py",
      [("chk('入場計劃 entryPlan（兩流深位先行）', 'entryPlan' in play_fn and 'rank * 380' in play_fn)",
        "chk('入場計劃 entryPlan（兩流深位先行；rank*260，v528 J4 (a) 台上短行入）', 'entryPlan' in play_fn and 'rank * 260' in play_fn)", 1)])

# --- 8 檔行號漂移 static：difflib 映射，內容逐字核實純漂移 ---
patch("tests/test_tang152_static.py",
      [("lines()[20203].startswith('function normaliseTangStub152(pack){')",
        f"lines()[{map_line(20204) - 1}].startswith('function normaliseTangStub152(pack){{')", 1),
       ("lines()[20392].strip().startswith('try{ normaliseTangStub152(rom2);')",
        f"lines()[{map_line(20393) - 1}].strip().startswith('try{{ normaliseTangStub152(rom2);')", 1)])

for _tang in ["tests/test_tang171_static.py", "tests/test_tang173_static.py"]:
    _subs = [("總行數 59166（", "總行數 59200（", 1),
             ("== 59166)", "== 59200)", 1),
             ("＋v527 G4 +96）'", "＋v527 G4 +96＋v528 J4 +31＋v528 J4跟進 +3）'", 1),
             ("openLoc DEF 行 53523（", f"openLoc DEF 行 {DEF_NEW}（", 1),
             ("＋v527 G4 +73，travel114 釘行）'", "＋v527 G4 +73＋v528 J4 +31＋v528 J4跟進 +3，travel114 釘行）'", 1),
             ("'function openLoc(id, opts){' in lines[53522]",
              f"'function openLoc(id, opts){{' in lines[{DEF_NEW - 1}]", 1)]
    if _tang.endswith("tang173_static.py"):
        _subs.append(("lines[5511]", f"lines[{map_line(5512) - 1}]", 8))
    patch(_tang, _subs)

patch("tests/test_text125_static.py",
      [("if len(ls) < 13147 or FALLBACK not in ls[15382]:",
        f"if len(ls) < 13147 or FALLBACK not in ls[{map_line(15383) - 1}]:", 1),
       ("if len(ls) < 13289 or FALLBACK not in ls[15699]:",
        f"if len(ls) < 13289 or FALLBACK not in ls[{map_line(15700) - 1}]:", 1),
       ("if len(ls) < 19222 or 'if(typeof b.text === \"string\" && b.text){' not in ls[22248]:",
        f"if len(ls) < 19222 or 'if(typeof b.text === \"string\" && b.text){{' not in ls[{map_line(22249) - 1}]:", 1),
       ('probs.append("currentLine 第 15383 行冇 text fallback")',
        f'probs.append("currentLine 第 {map_line(15383)} 行冇 text fallback")', 1),
       ('probs.append("advance 第 15700 行冇 text fallback")',
        f'probs.append("advance 第 {map_line(15700)} 行冇 text fallback")', 1),
       ('probs.append("applyFamilySafeToNode 第 22249 行冇 b.text 分支")',
        f'probs.append("applyFamilySafeToNode 第 {map_line(22249)} 行冇 b.text 分支")', 1)])

patch("tests/test_gift185_static.py",
      [("總行數 59166（", "總行數 59200（", 1),
       ("== 59166)", "== 59200)", 1),
       ("＋v527 G4 +96）'", "＋v527 G4 +96＋v528 J4 +31＋v528 J4跟進 +3）'", 1)])


def _current_set(src, name):
    # FREE／COUNT 行家下係單行 set（{a, b, ...} 單行，唔係多行），唔用 resync413 嘅 \n\} 寫法。
    m = re.search(name + r" = \{(.*?)\}", src, re.S)
    assert m, name
    return [int(x) for x in re.findall(r"(\d+)", m.group(1))]


_travel_src = read("tests/test_travel114_static.py")
FREE_MAP = {o: map_line(o) for o in _current_set(_travel_src, "FREE_LINES")}
COUNT_MAP = {o: map_line(o) for o in _current_set(_travel_src, "COUNT_LINES")}
print(f"travel114 FREE {len(FREE_MAP)} 處 COUNT {len(COUNT_MAP)} 處")
print(f"travel114 DEF 53523->{DEF_NEW} WRAPPER 38753->{WRAP_NEW}")


def resync_travel114():
    path = "tests/test_travel114_static.py"
    src = read(path)
    if src.split("\n")[0].startswith("# v528 J4跟進 resync"):
        print(f"skip {path}（已註記）")
        return

    def _sub_set(s, name, d):
        m = re.search(name + r" = \{(.*?)\}", s, re.S)
        assert m, name
        span = m.group(1)
        used = set()

        def _rep(mm):
            old = int(mm.group(1))
            assert old in d, f"{name}: {old} not in map"
            used.add(old)
            return mm.group(0).replace(str(old), str(d[old]), 1)

        # 單行 set：逐個數字 token 查表（單次掃描，唔逐對 re.sub）。
        new_span = re.sub(r"(\d+)", _rep, span)
        assert used == set(d), f"{name}: unused {set(d) - used}"
        return s[:m.start(1)] + new_span + s[m.end(1):]

    src = _sub_set(src, "FREE_LINES", FREE_MAP)
    src = _sub_set(src, "COUNT_LINES", COUNT_MAP)
    for old, new, n in [("DEF_LINE = 53523", f"DEF_LINE = {DEF_NEW}", 1),
                        ("WRAPPER_LINE = 38753", f"WRAPPER_LINE = {WRAP_NEW}", 1)]:
        assert src.count(old) == n, f"{path}: {old!r} count={src.count(old)}"
        src = src.replace(old, new)
    lines = src.split("\n")
    lines.insert(0, NOTE)
    write(path, "\n".join(lines))
    print(f"patched {path}")


resync_travel114()

patch("tests/test_rom159_static.py",
      [(f'line_has(34615, "v20a159 ROM159 Phase 1")',
        f'line_has({map_line(34615)}, "v20a159 ROM159 Phase 1")', 1),
       (f'line_has(12431, "rom159GainAllowed(k)")',
        f'line_has({map_line(12431)}, "rom159GainAllowed(k)")', 1),
       (f'line_has(35603, "COMMIT48_NODES.CMT_lan_commit")',
        f'line_has({map_line(35603)}, "COMMIT48_NODES.CMT_lan_commit")', 1),
       (f'line_has(14888, "rom159PrepareNode(node)")',
        f'line_has({map_line(14888)}, "rom159PrepareNode(node)")', 1),
       (f'line_has(20340, "rom159ApplyGiftOverrides()")',
        f'line_has({map_line(20340)}, "rom159ApplyGiftOverrides()")', 1),
       (f'line_has(35458, "function rom159SoMeetGate")',
        f'line_has({map_line(35458)}, "function rom159SoMeetGate")', 1),
       ('"查實" in idx_lines[34642]', f'"查實" in idx_lines[{map_line(34643) - 1}]', 1)])

patch("tests/test_rom176_static.py",
      [(f"line(10516).startswith('  lan:{{ id:\"lan\", name:\"藍若曦\"'",
        f"line({map_line(10516)}).startswith('  lan:{{ id:\"lan\", name:\"藍若曦\"'", 1),
       ("line(20338)", f"line({map_line(20338)})", 2),
       (f"line(51280).startswith('/* ===== v20a176 ROM176'",
        f"line({map_line(51280)}).startswith('/* ===== v20a176 ROM176'", 1),
       (f"line(51634).startswith('function rom176ApplyGiftOverrides()')",
        f"line({map_line(51634)}).startswith('function rom176ApplyGiftOverrides()')", 1),
       (f"line(53358).startswith('function addLocTalkGiftActs(add, L, npcId)')",
        f"line({map_line(53358)}).startswith('function addLocTalkGiftActs(add, L, npcId)')", 1),
       (f"'rom176TryIntercept(id)' in line(53573)",
        f"'rom176TryIntercept(id)' in line({map_line(53573)})", 1)])

print("RESYNC528_J4 DONE")
