#!/usr/bin/env python3
"""v527 final resync：10 票合併後，8 個行號釘測試檔對住合併版 index.html（59,166 行）重對。

方法：每個釘先用內容搜尋／difflib 映射求真行，全部核實先寫檔；寫檔用單次掃描
dict 查表（唔逐對 re.sub，免撞值丟失／重複；見 AGENTS.md v162 教訓）。
基線：38a03f96（58,738 行）→ 合併版 59,166 行，淨 +428。
各票總行數：H1 +19（已喺鏈尾）／G5 −10／G6 +70／G1 +72／G3 +60／G2 +121／G4 +96。
openLoc DEF 上方貢獻：H1 +19／G5 −10／G6 +70／G1 +72／G3 +60／G2 +121／G4 +73
（G4 其餘 +23 喺 DEF 之下：送禮 lockLine +22＋空行 +1；各分支 DEF 行逐支實量核實）。
用法：python3 qa527/resync527_final.py（由 repo root 行；dry-run 先印對位表，--write 先寫檔）
"""
import re, subprocess, sys, difflib

ROOT = "/home/hatch/workspace/linji-repo"
WRITE = "--write" in sys.argv

merged = open(f"{ROOT}/index.html", encoding="utf-8").read().split("\n")
assert merged[-1] == "", "index.html 尾行預期空字串（wc -l 計法）"
TOTAL = len(merged) - 1  # == 59166（'\n' 數）
assert TOTAL == 59166, TOTAL
base = subprocess.run(["git", "show", "38a03f96:index.html"],
                      capture_output=True, text=True, cwd=ROOT).stdout.split("\n")

def line1(n):
    """merged 1-based 行內容。"""
    return merged[n - 1]

def check_line(n, frag, what):
    assert frag in line1(n), f"{what}：merged L{n} 唔含 {frag!r}，實為 {line1(n)[:80]!r}"
    print(f"  ok {what}: L{n} 含 {frag[:40]!r}")

def single_scan(path, table, expect_counts):
    """單次掃描 dict 查表取代；table key 必須係獨一無二舊字串。"""
    s = open(path, encoding="utf-8").read()
    if all(s.count(old) == 0 for old in table):
        print(f"  已套用，跳過 {path}")
        return
    for old, want in expect_counts.items():
        got = s.count(old)
        assert got == want, f"{path}：{old[:60]!r} 出現 {got} 次，預期 {want} 次"
    pat = re.compile("|".join(re.escape(k) for k in sorted(table, key=len, reverse=True)))
    out, n = pat.subn(lambda m: table[m.group(0)], s)
    want_total = sum(expect_counts.values())
    assert n == want_total, f"{path}：取代 {n} 處，預期 {want_total} 處"
    if WRITE:
        open(path, "w", encoding="utf-8").write(out)
    print(f"  {'寫入' if WRITE else 'dry-run'} {path}：{n} 處取代")

# ---------- 1. 真行核實（內容搜尋） ----------
print("== 真行核實 ==")
# rom159（line_has 係 1-based）
check_line(34615, "v20a159 ROM159 Phase 1", "rom159 block 頭")
check_line(12431, "rom159GainAllowed(k)", "rom159 bumpRel")
check_line(35603, "COMMIT48_NODES.CMT_lan_commit", "rom159 CMT_lan_commit")
check_line(14888, "rom159PrepareNode(node)", "rom159 StoryPlay 預備鉤")
check_line(20340, "rom159ApplyGiftOverrides()", "rom159 載入覆寫呼叫")
check_line(35458, "function rom159SoMeetGate", "rom159 rom159SoMeetGate")
assert sum(1 for l in merged if "全佳" in l) == 1 and "查實" in merged[34642], "rom159 全佳行"
print("  ok rom159 全佳：L34643（0-based idx 34642）")
# rom176（line() 係 1-based）
check_line(10516, 'lan:{ id:"lan", name:"藍若曦"', "rom176 NPCS lan")
assert "GIFT_REACT = giftReact" in line1(20338) and "rom176ApplyGiftOverrides()" in line1(20338)
print("  ok rom176 載入點：L20338 雙碎片同行")
check_line(51280, "/* ===== v20a176 ROM176", "rom176 block 起點")
check_line(51634, "function rom176ApplyGiftOverrides()", "rom176 rom176ApplyGiftOverrides")
check_line(53358, "function addLocTalkGiftActs(add, L, npcId)", "rom176 addLocTalkGiftActs")
check_line(53573, "rom176TryIntercept(id)", "rom176 openLoc 攔截")
# tang152（lines() 係 0-based）
assert merged[20203].startswith("function normaliseTangStub152(pack){")
assert merged[20392].strip().startswith("try{ normaliseTangStub152(rom2);")
print("  ok tang152：lines()[20203] 定義、lines()[20392] 呼叫")
# text125（ls[] 係 0-based）
FB = '(typeof b.text === "string" && b.text ? [b.text] : [])'
assert FB in merged[15382] and FB in merged[15699]
assert 'if(typeof b.text === "string" && b.text){' in merged[22248]
print("  ok text125：ls[15382] currentLine、ls[15699] advance、ls[22248] b.text 分支")
# tang173 L5356（lines[] 0-based）
assert "loc-acts-more171::after" in merged[5511] and "act-locked171" in merged[5511]
print("  ok tang173 L5356：lines[5511]")
# openLoc DEF / wrapper（1-based）
check_line(53523, "function openLoc(id, opts){", "openLoc DEF")
check_line(38753, "openLoc: function(id, opts){ openLoc(id, opts); }", "travel114 wrapper")
assert sum(1 for l in merged if "openLoc(" in l) == 63, "openLoc( 呼叫總數應維持 63"

# ---------- 2. travel114：base 值經 difflib 映射 ----------
print("== travel114 difflib 映射 ==")
sm = difflib.SequenceMatcher(None, base, merged, autojunk=False)
b2m = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            b2m[i1 + k + 1] = j1 + k + 1  # 1-based
base_test = subprocess.run(["git", "show", "38a03f96:tests/test_travel114_static.py"],
                           capture_output=True, text=True, cwd=ROOT).stdout
def base_set(name):
    m = re.search(name + r" = \{([^}]*)\}", base_test)
    return [int(x) for x in m.group(1).replace("\n", " ").split(",") if x.strip()]
base_free = base_set("FREE_LINES")
base_count = base_set("COUNT_LINES")
base_def = int(re.search(r"DEF_LINE = (\d+)", base_test).group(1))
base_wrap = int(re.search(r"WRAPPER_LINE = (\d+)", base_test).group(1))
print(f"  base：FREE {len(base_free)} 項、COUNT {len(base_count)} 項、DEF {base_def}、WRAP {base_wrap}")
new_free, new_count = [], []
for v in base_free:
    assert v in b2m, f"FREE base L{v} 唔喺 equal 區"
    nv = b2m[v]
    assert merged[nv - 1] == base[v - 1], f"FREE L{v}→L{nv} 內容唔同"
    new_free.append(nv)
for v in base_count:
    assert v in b2m, f"COUNT base L{v} 唔喺 equal 區"
    nv = b2m[v]
    assert merged[nv - 1] == base[v - 1], f"COUNT L{v}→L{nv} 內容唔同"
    new_count.append(nv)
assert b2m[base_def] == 53523 and b2m[base_wrap] == 38753, (b2m[base_def], b2m[base_wrap])
assert len(set(new_free)) == len(new_free) == 44, len(new_free)
assert len(set(new_count)) == len(new_count) == 13, len(new_count)
print(f"  映射後：FREE {sorted(new_free)[:3]}…{sorted(new_free)[-3:]}（44 項）、"
      f"COUNT {sorted(new_count)}（13 項）、DEF 53523、WRAP 38753")

# ---------- 3. 寫檔（單次掃描 dict 查表） ----------
print("== 取代 ==")
TOTAL_SEG = "＋v527 G5 −10＋v527 G6 +70＋v527 G1 +72＋v527 G3 +60＋v527 G2 +121＋v527 G4 +96"
DEF_SEG = "＋v527 G5 −10＋v527 G6 +70＋v527 G1 +72＋v527 G3 +60＋v527 G2 +121＋v527 G4 +73"

# gift185：總鏈
single_scan(f"{ROOT}/tests/test_gift185_static.py", {
    "總行數 58757（": "總行數 59166（",
    "＋v527 H1 +19）": "＋v527 H1 +19" + TOTAL_SEG + "）",
    'html.count("\\n") == 58757': 'html.count("\\n") == 59166',
}, {"總行數 58757（": 1, "＋v527 H1 +19）": 1, 'html.count("\\n") == 58757': 1})

# tang171：總鏈＋DEF 鏈
single_scan(f"{ROOT}/tests/test_tang171_static.py", {
    "總行數 58757（": "總行數 59166（",
    "＋v527 H1 +19）": "＋v527 H1 +19" + TOTAL_SEG + "）",
    "src.count('\\n') == 58757": "src.count('\\n') == 59166",
    "openLoc DEF 行 53137（": "openLoc DEF 行 53523（",
    "＋v527 H1 +19，travel114 釘行）": "＋v527 H1 +19" + DEF_SEG + "，travel114 釘行）",
    "lines[53136]": "lines[53522]",
}, {"總行數 58757（": 1, "＋v527 H1 +19）": 1, "src.count('\\n') == 58757": 1,
    "openLoc DEF 行 53137（": 1, "＋v527 H1 +19，travel114 釘行）": 1, "lines[53136]": 1})

# tang173：總鏈＋DEF 鏈＋L5356
single_scan(f"{ROOT}/tests/test_tang173_static.py", {
    "總行數 58757（": "總行數 59166（",
    "＋v527 H1 +19）": "＋v527 H1 +19" + TOTAL_SEG + "）",
    "src.count('\\n') == 58757": "src.count('\\n') == 59166",
    "openLoc DEF 行 53137（": "openLoc DEF 行 53523（",
    "＋v527 H1 +19，travel114 釘行）": "＋v527 H1 +19" + DEF_SEG + "，travel114 釘行）",
    "lines[53136]": "lines[53522]",
    "lines[5490]": "lines[5511]",
}, {"總行數 58757（": 1, "＋v527 H1 +19）": 1, "src.count('\\n') == 58757": 1,
    "openLoc DEF 行 53137（": 1, "＋v527 H1 +19，travel114 釘行）": 1, "lines[53136]": 1,
    "lines[5490]": 8})

# rom159
single_scan(f"{ROOT}/tests/test_rom159_static.py", {
    'line_has(34272, "v20a159 ROM159 Phase 1")': 'line_has(34615, "v20a159 ROM159 Phase 1")',
    'line_has(12352, "rom159GainAllowed(k)")': 'line_has(12431, "rom159GainAllowed(k)")',
    'line_has(35217, "COMMIT48_NODES.CMT_lan_commit")': 'line_has(35603, "COMMIT48_NODES.CMT_lan_commit")',
    'line_has(14782, "rom159PrepareNode(node)")': 'line_has(14888, "rom159PrepareNode(node)")',
    'line_has(20012, "rom159ApplyGiftOverrides()")': 'line_has(20340, "rom159ApplyGiftOverrides()")',
    'line_has(35072, "function rom159SoMeetGate")': 'line_has(35458, "function rom159SoMeetGate")',
    "idx_lines[34299]": "idx_lines[34642]",
}, {k: 1 for k in [
    'line_has(34272, "v20a159 ROM159 Phase 1")',
    'line_has(12352, "rom159GainAllowed(k)")',
    'line_has(35217, "COMMIT48_NODES.CMT_lan_commit")',
    'line_has(14782, "rom159PrepareNode(node)")',
    'line_has(20012, "rom159ApplyGiftOverrides()")',
    'line_has(35072, "function rom159SoMeetGate")',
    "idx_lines[34299]"]})

# rom176
single_scan(f"{ROOT}/tests/test_rom176_static.py", {
    "line(10495)": "line(10516)",
    "line(20010)": "line(20338)",
    "line(50894)": "line(51280)",
    "line(51248)": "line(51634)",
    "line(52972)": "line(53358)",
    "line(53187)": "line(53573)",
}, {f"line({n})": 1 for n in (10495, 50894, 51248, 52972, 53187)} | {"line(20010)": 2})

# tang152（0-based）
single_scan(f"{ROOT}/tests/test_tang152_static.py", {
    "lines()[19866]": "lines()[20203]",
    "lines()[20055]": "lines()[20392]",
}, {"lines()[19866]": 1, "lines()[20055]": 1})

# text125（ls[] 0-based；訊息行號係 1-based）
single_scan(f"{ROOT}/tests/test_text125_static.py", {
    "ls[15267]": "ls[15382]",
    "ls[15424]": "ls[15699]",
    "ls[21911]": "ls[22248]",
    "currentLine 第 15268 行": "currentLine 第 15383 行",
    "advance 第 15425 行": "advance 第 15700 行",
    "applyFamilySafeToNode 第 21912 行": "applyFamilySafeToNode 第 22249 行",
}, {"ls[15267]": 1, "ls[15424]": 1, "ls[21911]": 1,
    "currentLine 第 15268 行": 1, "advance 第 15425 行": 1,
    "applyFamilySafeToNode 第 21912 行": 1})

# travel114：成組取代
t114 = f"{ROOT}/tests/test_travel114_static.py"
s = open(t114, encoding="utf-8").read()
if "DEF_LINE = 53523" in s and "WRAPPER_LINE = 38753" in s:
    print(f"  已套用，跳過 {t114}")
else:
    m_free = re.search(r"FREE_LINES = \{[^}]*\}", s)
    m_count = re.search(r"COUNT_LINES = \{[^}]*\}", s)
    assert m_free and m_count, "travel114 集合字面搵唔到"
    new_free_txt = "FREE_LINES = {" + ", ".join(str(x) for x in sorted(new_free)) + "}"
    new_count_txt = "COUNT_LINES = {" + ", ".join(str(x) for x in sorted(new_count)) + "}"
    table = {m_free.group(0): new_free_txt, m_count.group(0): new_count_txt,
             "DEF_LINE = 53137": "DEF_LINE = 53523", "WRAPPER_LINE = 38367": "WRAPPER_LINE = 38753"}
    for old, want in {"DEF_LINE = 53137": 1, "WRAPPER_LINE = 38367": 1}.items():
        assert s.count(old) == want, f"travel114：{old} 出現 {s.count(old)} 次"
    pat = re.compile("|".join(re.escape(k) for k in sorted(table, key=len, reverse=True)))
    out, n = pat.subn(lambda m: table[m.group(0)], s)
    assert n == 4, f"travel114 取代 {n} 處，預期 4 處"
    if WRITE:
        open(t114, "w", encoding="utf-8").write(out)
    print(f"  {'寫入' if WRITE else 'dry-run'} {t114}：4 處取代")

print("完成。" + ("" if WRITE else "（dry-run，未寫檔；加 --write 執行）"))
