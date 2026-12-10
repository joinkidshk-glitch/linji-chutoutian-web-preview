#!/usr/bin/env python3
"""v528 J2 resync：J2（三 年數字＋回望摘要）合併後，8 個行號釘測試檔對住新版 index.html（59,249 行）重對。

方法：每個釘先用內容搜尋求真行，再對 HEAD（14703643，59,166 行）逐字核實內容相同
（純漂移先寫檔）；寫檔用單次掃描 dict 查表（唔逐對 re.sub，免撞值丟失／重複；
見 AGENTS.md v160／v162 教訓）。
基線：14703643（59,166 行）→ J2 版 59,249 行，淨 +83。
J2 插入點（全部喺釘行之前，除註明外）：
  helper endingThreeYear528 ＋59 行 @舊 L18890 前；
  look528 ＋2／三年數字 IIFE ＋20／moneyAtEnd ＋1／lookback ＋2（@舊 L18949–19196）；
  強制路 moneyAtEnd ＋1／lookback ＋2（@舊 L23604–23613）。
  → 19193–23613 區間釘 +80；23613 之後釘 +83；18887 之前釘唔郁。
用法：python3 qa528-j2/resync528_j2.py（由 repo root 行；dry-run 先印對位表，--write 先寫檔）
"""
import re, subprocess, sys, difflib

ROOT = "/home/hatch/workspace/linji-work528-j2"
WRITE = "--write" in sys.argv

merged = open(f"{ROOT}/index.html", encoding="utf-8").read().split("\n")
assert merged[-1] == "", "index.html 尾行預期空字串（wc -l 計法）"
TOTAL = len(merged) - 1  # == 59249（'\n' 數）
assert TOTAL == 59249, TOTAL
base = subprocess.run(["git", "show", "14703643:index.html"],
                      capture_output=True, text=True, cwd=ROOT).stdout.split("\n")
assert len(base) - 1 == 59166, len(base) - 1

def line1(n):
    """merged 1-based 行內容。"""
    return merged[n - 1]

def check_pin(old, new, frag, what):
    assert frag in line1(new), f"{what}：merged L{new} 唔含 {frag!r}，實為 {line1(new)[:80]!r}"
    assert merged[new - 1] == base[old - 1], f"{what}：L{old}→L{new} 內容唔同（唔係純漂移）"
    print(f"  ok {what}: L{old}→L{new} 含 {frag[:40]!r}")

def check_pin0(old0, new0, frag, what):
    """0-based 行釘。"""
    assert frag in merged[new0], f"{what}：merged[0-based {new0}] 唔含 {frag!r}"
    assert merged[new0] == base[old0], f"{what}：[{old0}]→[{new0}] 內容唔同（唔係純漂移）"
    print(f"  ok {what}: [{old0}]→[{new0}] 含 {frag[:40]!r}")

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

# ---------- 1. 真行核實（內容搜尋＋HEAD 逐字對照） ----------
print("== 真行核實 ==")
# rom159（line_has 係 1-based；12431／14888 喺插入點之前唔郁）
check_pin(34615, 34698, "v20a159 ROM159 Phase 1", "rom159 block 頭")
check_pin(12431, 12431, "rom159GainAllowed(k)", "rom159 bumpRel（唔郁）")
check_pin(35603, 35686, "COMMIT48_NODES.CMT_lan_commit", "rom159 CMT_lan_commit")
check_pin(14888, 14888, "rom159PrepareNode(node)", "rom159 StoryPlay 預備鉤（唔郁）")
check_pin(20340, 20420, "rom159ApplyGiftOverrides()", "rom159 載入覆寫呼叫")
check_pin(35458, 35541, "function rom159SoMeetGate", "rom159 rom159SoMeetGate")
assert sum(1 for l in merged if "全佳" in l) == 1 and "查實" in merged[34725], "rom159 全佳行"
print("  ok rom159 全佳：L34726（0-based idx 34725）")
# rom176（line() 係 1-based；10516 喺插入點之前唔郁）
check_pin(10516, 10516, 'lan:{ id:"lan", name:"藍若曦"', "rom176 NPCS lan（唔郁）")
assert "GIFT_REACT = giftReact" in line1(20418) and "rom176ApplyGiftOverrides()" in line1(20418)
print("  ok rom176 載入點：L20418 雙碎片同行")
check_pin(51280, 51363, "/* ===== v20a176 ROM176", "rom176 block 起點")
check_pin(51634, 51717, "function rom176ApplyGiftOverrides()", "rom176 rom176ApplyGiftOverrides")
check_pin(53358, 53441, "function addLocTalkGiftActs(add, L, npcId)", "rom176 addLocTalkGiftActs")
check_pin(53573, 53656, "rom176TryIntercept(id)", "rom176 openLoc 攔截")
# tang152（lines() 係 0-based）
check_pin0(20203, 20283, "function normaliseTangStub152(pack){", "tang152 定義")
check_pin0(20392, 20472, "try{ normaliseTangStub152(rom2);", "tang152 呼叫")
# text125（ls[] 係 0-based；15382／15699 喺插入點之前唔郁）
FB = '(typeof b.text === "string" && b.text ? [b.text] : [])'
assert FB in merged[15382] and FB in merged[15699], "text125 currentLine／advance 唔郁"
print("  ok text125：ls[15382] currentLine、ls[15699] advance（唔郁）")
check_pin0(22248, 22328, 'if(typeof b.text === "string" && b.text){', "text125 b.text 分支")
# openLoc DEF（1-based）
check_pin(53523, 53606, "function openLoc(id, opts){", "openLoc DEF")
# tang173 L5356（lines[] 0-based；5511 喺插入點之前唔郁）
assert "loc-acts-more171::after" in merged[5511] and "act-locked171" in merged[5511]
print("  ok tang173 L5356：lines[5511]（唔郁）")
assert sum(1 for l in merged if "openLoc(" in l) == 63, "openLoc( 呼叫總數應維持 63"

# ---------- 2. travel114：base 值經 difflib 映射 ----------
print("== travel114 difflib 映射 ==")
sm = difflib.SequenceMatcher(None, base, merged, autojunk=False)
b2m = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            b2m[i1 + k + 1] = j1 + k + 1  # 1-based
t114_src = open(f"{ROOT}/tests/test_travel114_static.py", encoding="utf-8").read()
def cur_set(name):
    m = re.search(name + r" = \{([^}]*)\}", t114_src)
    return [int(x) for x in m.group(1).replace("\n", " ").split(",") if x.strip()]
base_free = cur_set("FREE_LINES")
base_count = cur_set("COUNT_LINES")
base_def = int(re.search(r"DEF_LINE = (\d+)", t114_src).group(1))
base_wrap = int(re.search(r"WRAPPER_LINE = (\d+)", t114_src).group(1))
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
assert b2m[base_def] == 53606 and b2m[base_wrap] == 38836, (b2m[base_def], b2m[base_wrap])
assert len(set(new_free)) == len(new_free) == 44, len(new_free)
assert len(set(new_count)) == len(new_count) == 13, len(new_count)
print(f"  映射後：FREE {sorted(new_free)[:3]}…{sorted(new_free)[-3:]}（44 項）、"
      f"COUNT {sorted(new_count)}（13 項）、DEF 53606、WRAP 38836")

# ---------- 3. 寫檔（單次掃描 dict 查表） ----------
print("== 取代 ==")
TOTAL_SEG = "＋v528 J2 +83"
DEF_SEG = "＋v528 J2 +83"

# gift185：總鏈
single_scan(f"{ROOT}/tests/test_gift185_static.py", {
    "總行數 59166（": "總行數 59249（",
    "＋v527 G4 +96）": "＋v527 G4 +96" + TOTAL_SEG + "）",
    'html.count("\\n") == 59166': 'html.count("\\n") == 59249',
}, {"總行數 59166（": 1, "＋v527 G4 +96）": 1, 'html.count("\\n") == 59166': 1})

# tang171：總鏈＋DEF 鏈
single_scan(f"{ROOT}/tests/test_tang171_static.py", {
    "總行數 59166（": "總行數 59249（",
    "＋v527 G4 +96）": "＋v527 G4 +96" + TOTAL_SEG + "）",
    "src.count('\\n') == 59166": "src.count('\\n') == 59249",
    "openLoc DEF 行 53523（": "openLoc DEF 行 53606（",
    "＋v527 G4 +73，travel114 釘行）": "＋v527 G4 +73" + DEF_SEG + "，travel114 釘行）",
    "lines[53522]": "lines[53605]",
}, {"總行數 59166（": 1, "＋v527 G4 +96）": 1, "src.count('\\n') == 59166": 1,
    "openLoc DEF 行 53523（": 1, "＋v527 G4 +73，travel114 釘行）": 1, "lines[53522]": 1})

# tang173：總鏈＋DEF 鏈（lines[5511] 唔郁，唔入表）
single_scan(f"{ROOT}/tests/test_tang173_static.py", {
    "總行數 59166（": "總行數 59249（",
    "＋v527 G4 +96）": "＋v527 G4 +96" + TOTAL_SEG + "）",
    "src.count('\\n') == 59166": "src.count('\\n') == 59249",
    "openLoc DEF 行 53523（": "openLoc DEF 行 53606（",
    "＋v527 G4 +73，travel114 釘行）": "＋v527 G4 +73" + DEF_SEG + "，travel114 釘行）",
    "lines[53522]": "lines[53605]",
}, {"總行數 59166（": 1, "＋v527 G4 +96）": 1, "src.count('\\n') == 59166": 1,
    "openLoc DEF 行 53523（": 1, "＋v527 G4 +73，travel114 釘行）": 1, "lines[53522]": 1})

# rom159
single_scan(f"{ROOT}/tests/test_rom159_static.py", {
    'line_has(34615, "v20a159 ROM159 Phase 1")': 'line_has(34698, "v20a159 ROM159 Phase 1")',
    'line_has(35603, "COMMIT48_NODES.CMT_lan_commit")': 'line_has(35686, "COMMIT48_NODES.CMT_lan_commit")',
    'line_has(20340, "rom159ApplyGiftOverrides()")': 'line_has(20420, "rom159ApplyGiftOverrides()")',
    'line_has(35458, "function rom159SoMeetGate")': 'line_has(35541, "function rom159SoMeetGate")',
    "idx_lines[34642]": "idx_lines[34725]",
}, {k: 1 for k in [
    'line_has(34615, "v20a159 ROM159 Phase 1")',
    'line_has(35603, "COMMIT48_NODES.CMT_lan_commit")',
    'line_has(20340, "rom159ApplyGiftOverrides()")',
    'line_has(35458, "function rom159SoMeetGate")',
    "idx_lines[34642]"]})

# rom176
single_scan(f"{ROOT}/tests/test_rom176_static.py", {
    "line(20338)": "line(20418)",
    "line(51280)": "line(51363)",
    "line(51634)": "line(51717)",
    "line(53358)": "line(53441)",
    "line(53573)": "line(53656)",
}, {"line(20338)": 2, "line(51280)": 1, "line(51634)": 1, "line(53358)": 1, "line(53573)": 1})

# tang152（0-based）
single_scan(f"{ROOT}/tests/test_tang152_static.py", {
    "lines()[20203]": "lines()[20283]",
    "lines()[20392]": "lines()[20472]",
}, {"lines()[20203]": 1, "lines()[20392]": 1})

# text125（ls[] 0-based；訊息行號係 1-based；15382／15699 唔郁）
single_scan(f"{ROOT}/tests/test_text125_static.py", {
    "ls[22248]": "ls[22328]",
    "applyFamilySafeToNode 第 22249 行": "applyFamilySafeToNode 第 22329 行",
}, {"ls[22248]": 1, "applyFamilySafeToNode 第 22249 行": 1})

# travel114：成組取代
t114 = f"{ROOT}/tests/test_travel114_static.py"
s = open(t114, encoding="utf-8").read()
if "DEF_LINE = 53606" in s and "WRAPPER_LINE = 38836" in s:
    print(f"  已套用，跳過 {t114}")
else:
    m_free = re.search(r"FREE_LINES = \{[^}]*\}", s)
    m_count = re.search(r"COUNT_LINES = \{[^}]*\}", s)
    assert m_free and m_count, "travel114 集合字面搵唔到"
    new_free_txt = "FREE_LINES = {" + ", ".join(str(x) for x in sorted(new_free)) + "}"
    new_count_txt = "COUNT_LINES = {" + ", ".join(str(x) for x in sorted(new_count)) + "}"
    table = {m_free.group(0): new_free_txt, m_count.group(0): new_count_txt,
             "DEF_LINE = 53523": "DEF_LINE = 53606", "WRAPPER_LINE = 38753": "WRAPPER_LINE = 38836"}
    for old, want in {"DEF_LINE = 53523": 1, "WRAPPER_LINE = 38753": 1}.items():
        assert s.count(old) == want, f"travel114：{old} 出現 {s.count(old)} 次"
    pat = re.compile("|".join(re.escape(k) for k in sorted(table, key=len, reverse=True)))
    out, n = pat.subn(lambda m: table[m.group(0)], s)
    assert n == 4, f"travel114 取代 {n} 處，預期 4 處"
    if WRITE:
        open(t114, "w", encoding="utf-8").write(out)
    print(f"  {'寫入' if WRITE else 'dry-run'} {t114}：4 處取代")

print("完成。" + ("" if WRITE else "（dry-run，未寫檔；加 --write 執行）"))
