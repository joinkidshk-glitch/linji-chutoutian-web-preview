#!/usr/bin/env python3
"""v527 G6 resync：index.html 淨 +70 行（58738→58808；G6 服裝呈現：CSS ＋14／
COSTUME265 helper ＋25／店模板＋試身預覽 ＋4／衣櫃模板＋著衫提示 ＋8／bust109 ＋2／
dlg106Candidates 缺圖跳過 ＋17）。
釘行按 difflib 映射重寫，內容逐字核實純漂移；ok() 名入面嘅 L 號係歷史標籤，唔郁。
另修 terms57 違禁字：試身提示「撳一行」→「揀一行」（index.html 已改，見 G6 diff）。
用法：python3 qa527/resync527_g6.py（OLD 攞 HEAD=v526，assert 總行數 58738）。"""
import difflib
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(OLD) - 1 == 58738, len(OLD) - 1
assert len(NEW) - 1 == 58808, len(NEW) - 1


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def write(path, src):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(src)


def patch(path, subs, note):
    src = read(path)
    if src.split("\n")[0].startswith("# v527 G6 resync"):
        print(f"skip {path}（已註記）")
        return
    for old, new, n in subs:
        c = src.count(old)
        assert c == n, f"{path}: {old[:60]!r} count={c} expect={n}"
        src = src.replace(old, new)
    lines = src.split("\n")
    lines.insert(0, note)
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


# ---- travel114：FREE／COUNT 係單行 set，用 re.sub 函數一次過換（唔逐對 re.sub） ----
_travel_src = read("tests/test_travel114_static.py")


def _current_set_singleline(src, name):
    m = re.search(name + r" = \{([^}]*)\}", src)
    assert m, name
    return [int(x) for x in re.findall(r"\d+", m.group(1))]


FREE_MAP = {o: map_line(o) for o in _current_set_singleline(_travel_src, "FREE_LINES")}
COUNT_MAP = {o: map_line(o) for o in _current_set_singleline(_travel_src, "COUNT_LINES")}
print(f"travel114 FREE {len(FREE_MAP)} 處 COUNT {len(COUNT_MAP)} 處")
DEF_NEW = map_line(53118)
WRAP_NEW = map_line(38348)
print(f"travel114 DEF 53118->{DEF_NEW} WRAPPER 38348->{WRAP_NEW}")


def resync_travel114():
    path = "tests/test_travel114_static.py"
    src = read(path)
    if src.split("\n")[0].startswith("# v527 G6 resync"):
        print(f"skip {path}（已註記）")
        return

    def _sub_set(src, name, d):
        m = re.search(name + r" = \{([^}]*)\}", src)
        assert m, name
        span = m.group(1)
        used = set()

        def _rep(mm):
            old = int(mm.group(0))
            assert old in d, f"{name}: {old} not in map"
            used.add(old)
            return str(d[old])

        new_span = re.sub(r"\d+", _rep, span)
        assert used == set(d), f"{name}: unused {set(d) - used}"
        return src[:m.start(1)] + new_span + src[m.end(1):]

    src = _sub_set(src, "FREE_LINES", FREE_MAP)
    src = _sub_set(src, "COUNT_LINES", COUNT_MAP)
    for old, new, n in [("DEF_LINE = 53118", f"DEF_LINE = {DEF_NEW}", 1),
                        ("WRAPPER_LINE = 38348", f"WRAPPER_LINE = {WRAP_NEW}", 1)]:
        assert src.count(old) == n, f"{path}: {old!r} count={src.count(old)}"
        src = src.replace(old, new)
    lines = src.split("\n")
    lines.insert(0, "# v527 G6 resync：index.html 淨 +70 行（58738→58808）；FREE／COUNT／DEF／WRAPPER 按 difflib 映射重寫，內容逐行核實純漂移；見 qa527/resync527_g6.py。")
    write(path, "\n".join(lines))
    print(f"patched {path}")


resync_travel114()

patch("tests/test_rom159_static.py",
      [(f'line_has(34272, "v20a159 ROM159 Phase 1")',
        f'line_has({map_line(34272)}, "v20a159 ROM159 Phase 1")', 1),
       (f'line_has(12352, "rom159GainAllowed(k)")',
        f'line_has({map_line(12352)}, "rom159GainAllowed(k)")', 1),
       (f'line_has(35198, "COMMIT48_NODES.CMT_lan_commit")',
        f'line_has({map_line(35198)}, "COMMIT48_NODES.CMT_lan_commit")', 1),
       (f'line_has(14782, "rom159PrepareNode(node)")',
        f'line_has({map_line(14782)}, "rom159PrepareNode(node)")', 1),
       (f'line_has(20012, "rom159ApplyGiftOverrides()")',
        f'line_has({map_line(20012)}, "rom159ApplyGiftOverrides()")', 1),
       (f'line_has(35053, "function rom159SoMeetGate")',
        f'line_has({map_line(35053)}, "function rom159SoMeetGate")', 1),
       ('"查實" in idx_lines[34299]', f'"查實" in idx_lines[{map_line(34300) - 1}]', 1)],
      "# v527 G6 resync：index.html 淨 +70 行；6 個 line_has 釘行＋全佳行按 difflib 映射重寫，內容逐字核實純漂移；見 qa527/resync527_g6.py。")

patch("tests/test_rom176_static.py",
      [(f"line(10495).startswith('  lan:{{ id:\"lan\", name:\"藍若曦\"'",
        f"line({map_line(10495)}).startswith('  lan:{{ id:\"lan\", name:\"藍若曦\"'", 1),
       ("line(20010)", f"line({map_line(20010)})", 2),
       (f"line(50875).startswith('/* ===== v20a176 ROM176'",
        f"line({map_line(50875)}).startswith('/* ===== v20a176 ROM176'", 1),
       (f"line(51229).startswith('function rom176ApplyGiftOverrides()')",
        f"line({map_line(51229)}).startswith('function rom176ApplyGiftOverrides()')", 1),
       (f"line(52953).startswith('function addLocTalkGiftActs(add, L, npcId)')",
        f"line({map_line(52953)}).startswith('function addLocTalkGiftActs(add, L, npcId)')", 1),
       (f"'rom176TryIntercept(id)' in line(53168)",
        f"'rom176TryIntercept(id)' in line({map_line(53168)})", 1)],
      "# v527 G6 resync：index.html 淨 +70 行；6 個 line() 釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa527/resync527_g6.py。")

patch("tests/test_gift185_static.py",
      [("總行數 58738（", "總行數 58808（", 1),
       ("== 58738)", "== 58808)", 1),
       ("＋v526 E8 +0）'", "＋v526 E8 +0＋v527 G6 +70）'", 1)],
      "# v527 G6 resync：index.html 淨 +70 行（58738→58808）；見 qa527/resync527_g6.py。")

patch("tests/test_tang152_static.py",
      [("lines()[19875].startswith('function normaliseTangStub152(pack){')",
        f"lines()[{map_line(19876) - 1}].startswith('function normaliseTangStub152(pack){{')", 1),
       ("lines()[20064].strip().startswith('try{ normaliseTangStub152(rom2);')",
        f"lines()[{map_line(20065) - 1}].strip().startswith('try{{ normaliseTangStub152(rom2);')", 1)],
      "# v527 G6 resync：index.html 淨 +70 行；normaliseTangStub152 兩釘按 difflib 映射重寫，內容逐字核實純漂移；見 qa527/resync527_g6.py。")

for _tang in ["tests/test_tang171_static.py", "tests/test_tang173_static.py"]:
    _subs = [("總行數 58738（", "總行數 58808（", 1),
             ("== 58738)", "== 58808)", 1),
             ("＋v526 E8 +0）'", "＋v526 E8 +0＋v527 G6 +70）'", 1),
             ("＋v526 E8 +0，travel114 釘行）'", "＋v526 E8 +0＋v527 G6 +70，travel114 釘行）'", 1),
             ("'function openLoc(id, opts){' in lines[53117]", f"'function openLoc(id, opts){{' in lines[{map_line(53118) - 1}]", 1)]
    if _tang.endswith("tang173_static.py"):
        _subs.append(("lines[5490]", f"lines[{map_line(5491) - 1}]", 8))  # L5356 釘 8 處（4 行，每行 2 次）
    patch(_tang, _subs,
          "# v527 G6 resync：index.html 淨 +70 行（58738→58808）；總行數＋openLoc DEF 釘按 difflib 映射重寫，內容逐字核實純漂移；見 qa527/resync527_g6.py。")

patch("tests/test_text125_static.py",
      [("FALLBACK not in ls[15267]", f"FALLBACK not in ls[{map_line(15268) - 1}]", 1),
       ("currentLine 第 15268 行冇 text fallback", f"currentLine 第 {map_line(15268)} 行冇 text fallback", 1),
       ("FALLBACK not in ls[15424]", f"FALLBACK not in ls[{map_line(15425) - 1}]", 1),
       ("advance 第 15425 行冇 text fallback", f"advance 第 {map_line(15425)} 行冇 text fallback", 1),
       ("'if(typeof b.text === \"string\" && b.text){' not in ls[21920]",
        f"'if(typeof b.text === \"string\" && b.text){{' not in ls[{map_line(21921) - 1}]", 1),
       ("applyFamilySafeToNode 第 21921 行冇 b.text 分支", f"applyFamilySafeToNode 第 {map_line(21921)} 行冇 b.text 分支", 1)],
      "# v527 G6 resync：index.html 淨 +70 行；3 個 fallback 釘行按 difflib 映射重寫，內容逐字核實純漂移；見 qa527/resync527_g6.py。")

print("RESYNC527_G6 DONE")
