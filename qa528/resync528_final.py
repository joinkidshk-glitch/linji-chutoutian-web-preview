#!/usr/bin/env python3
"""v528 final resync：11 票合併後，8 個行號釘測試檔對住合併版 index.html（59,427 行）重對。

方法：每票合併嗰陣測試釘檔衝突取咗 main 版（J2 態，總行數 59249），之後 J3–J9
嘅 +178 行未跟到。呢度用 difflib 由基線 14703643（v527，59,166 行）映射全部釘
行，內容逐字核實純漂移；寫檔用 regex 錨點（唔用舊數值硬對，免撞值；見 AGENTS.md
v162 教訓），每處取代 assert 次數。
基線：14703643（59,166 行）→ 合併版 59,427 行，淨 +261。
各票行數（合併嗰陣 wc 核實）：J2 +83／J3 +24／J4 +34／J5 +23／J6 +39／J7 +44／
J8 +8／J9 +6／J11 +0。全部插入點都喺 openLoc DEF（L53784）之前，所以總鏈同 DEF
鏈用同一段。travel114 另有新呼叫點：J5 commit 提示 L35241 openLoc(clue.loc,
{travelFree:true})——帶免費旗，入 FREE（44→45），openLoc( 總數 63→64。
用法：python3 qa528/resync528_final.py（由 repo root 行；dry-run 先印對位表，--write 先寫檔）
"""
import re, subprocess, sys, difflib

ROOT = "/home/hatch/workspace/linji-repo"
WRITE = "--write" in sys.argv

merged = open(f"{ROOT}/index.html", encoding="utf-8").read().split("\n")
assert merged[-1] == "", "index.html 尾行預期空字串（wc -l 計法）"
TOTAL = len(merged) - 1  # == 59427（'\n' 數）
assert TOTAL == 59427, TOTAL
base = subprocess.run(["git", "show", "14703643:index.html"],
                      capture_output=True, text=True, cwd=ROOT).stdout.split("\n")

SEG = "＋v528 J3 +24＋v528 J4 +34＋v528 J5 +23＋v528 J6 +39＋v528 J7 +44＋v528 J8 +8＋v528 J9 +6＋v528 J11 +0"

def line1(n):
    """merged 1-based 行內容。"""
    return merged[n - 1]

# ---------- difflib 映射（基線 1-based → 合併版 1-based） ----------
sm = difflib.SequenceMatcher(None, base, merged, autojunk=False)
b2m = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            b2m[i1 + k + 1] = j1 + k + 1  # 1-based

def map1(n, what):
    """基線 1-based 行 → 合併版 1-based 行，內容逐字相同先收。"""
    assert n in b2m, f"{what}：基線 L{n} 唔喺 equal 區"
    m = b2m[n]
    assert merged[m - 1] == base[n - 1], f"{what}：L{n}→L{m} 內容唔同"
    return m

def map0(n, what):
    """基線 0-based 索引 → 合併版 0-based 索引。"""
    return map1(n + 1, what) - 1

# ---------- 1. 真行核實（difflib 映射＋內容逐字） ----------
print("== 真行核實 ==")
# rom159（line_has 係 1-based）
R159 = {
    "block": map1(34615, "rom159 block 頭"),
    "bumpRel": map1(12431, "rom159 bumpRel"),
    "cmt": map1(35603, "rom159 CMT_lan_commit"),
    "prep": map1(14888, "rom159 PrepareNode"),
    "call": map1(20340, "rom159 ApplyGiftOverrides 呼叫"),
    "gate": map1(35458, "rom159 SoMeetGate"),
}
R159_FULL = map0(34642, "rom159 全佳行")
print(f"  rom159：{R159}，全佳 0-based {R159_FULL}")
assert "v20a159 ROM159 Phase 1" in line1(R159["block"])
assert "rom159GainAllowed(k)" in line1(R159["bumpRel"])
assert "COMMIT48_NODES.CMT_lan_commit" in line1(R159["cmt"])
assert "rom159PrepareNode(node)" in line1(R159["prep"])
assert "rom159ApplyGiftOverrides()" in line1(R159["call"]) and "function rom159ApplyGiftOverrides" not in line1(R159["call"])
assert "function rom159SoMeetGate" in line1(R159["gate"])
assert "查實" in line1(R159_FULL + 1) and sum(1 for l in merged if "全佳" in l) == 1
# rom176（line() 係 1-based）
R176 = {
    "lan": map1(10516, "rom176 NPCS lan"),
    "load": map1(20338, "rom176 載入點"),
    "block": map1(51280, "rom176 block 起點"),
    "def": map1(51634, "rom176 ApplyGiftOverrides 定義"),
    "gift": map1(53358, "rom176 addLocTalkGiftActs"),
    "intercept": map1(53573, "rom176 openLoc 攔截"),
}
print(f"  rom176：{R176}")
# tang152（lines() 係 0-based）
T152 = {"def": map0(20203, "tang152 定義"), "call": map0(20392, "tang152 呼叫")}
print(f"  tang152：{T152}")
assert merged[T152["def"]].startswith("function normaliseTangStub152(pack){")
assert merged[T152["call"]].strip().startswith("try{ normaliseTangStub152(rom2);")
# text125（ls[] 係 0-based）
T125 = {"cur": map0(15382, "text125 currentLine"), "adv": map0(15699, "text125 advance"),
        "fam": map0(22248, "text125 b.text 分支")}
print(f"  text125：{T125}")
FB = '(typeof b.text === "string" && b.text ? [b.text] : [])'
assert FB in merged[T125["cur"]] and FB in merged[T125["adv"]]
assert 'if(typeof b.text === "string" && b.text){' in merged[T125["fam"]]
# tang173 L5356（lines[] 0-based）
T173 = map0(5511, "tang173 L5356")
print(f"  tang173 L5356：lines[{T173}]")
assert "loc-acts-more171::after" in merged[T173] and "act-locked171" in merged[T173]
# openLoc DEF / wrapper（1-based）
DEF = map1(53523, "openLoc DEF")
WRAP = map1(38753, "travel114 wrapper")
print(f"  openLoc DEF：L{DEF}，wrapper：L{WRAP}")
assert "function openLoc(id, opts){" in line1(DEF)
assert "openLoc: function(id, opts){ openLoc(id, opts); }" in line1(WRAP)
assert sum(1 for l in merged if "openLoc(" in l) == 64, "openLoc( 總數應為 64（J5 新 call +1）"

# ---------- 2. travel114：FREE／COUNT 集合映射＋新呼叫點 ----------
print("== travel114 difflib 映射 ==")
base_test = subprocess.run(["git", "show", "14703643:tests/test_travel114_static.py"],
                           capture_output=True, text=True, cwd=ROOT).stdout
def base_set(name):
    m = re.search(name + r" = \{([^}]*)\}", base_test)
    return [int(x) for x in m.group(1).replace("\n", " ").split(",") if x.strip()]
base_free = base_set("FREE_LINES")
base_count = base_set("COUNT_LINES")
base_def = int(re.search(r"DEF_LINE = (\d+)", base_test).group(1))
base_wrap = int(re.search(r"WRAPPER_LINE = (\d+)", base_test).group(1))
assert (base_def, base_wrap) == (53523, 38753), (base_def, base_wrap)
new_free, new_count = [], []
for v in base_free:
    nv = map1(v, f"travel114 FREE base L{v}")
    new_free.append(nv)
for v in base_count:
    nv = map1(v, f"travel114 COUNT base L{v}")
    new_count.append(nv)
assert len(set(new_free)) == len(new_free) == 44, len(new_free)
assert len(set(new_count)) == len(new_count) == 13, len(new_count)
# J5 新呼叫點：帶 travelFree:true，入 FREE
NEW_FREE = 35241
assert "openLoc(clue.loc, {travelFree:true})" in line1(NEW_FREE), line1(NEW_FREE)[:120]
assert NEW_FREE not in new_free
new_free.append(NEW_FREE)
new_free.sort()
print(f"  映射後：FREE {len(new_free)} 項（＋J5 L{NEW_FREE}）、COUNT {len(new_count)} 項、"
      f"DEF {DEF}、WRAP {WRAP}")

# ---------- 3. 寫檔 ----------
print("== 取代 ==")
def sub_file(path, pairs):
    """pairs：(regex, repl, 預期次數)。逐對 re.sub，每對 assert 次數。
    注意：repl 一律經 lambda 傳入——re.sub 會解讀取代字串入面嘅 \n 做換行，
    直接傳字串會將 html.count("\\n") 寫成真換行（v528 final resync 第一版中招，
    gift185／tang171／tang173 SyntaxError）。"""
    s = open(path, encoding="utf-8").read()
    for pat, repl, want in pairs:
        s2, n = re.subn(pat, lambda m, r=repl: r, s)
        assert n == want, f"{path}：{pat[:70]!r} 取代 {n} 處，預期 {want} 處"
        s = s2
    if WRITE:
        open(path, "w", encoding="utf-8").write(s)
    print(f"  {'寫入' if WRITE else 'dry-run'} {path}：{len(pairs)} 組取代")

# gift185：總鏈
sub_file(f"{ROOT}/tests/test_gift185_static.py", [
    (r"總行數 59249（", "總行數 59427（", 1),
    (r"＋v528 J2 \+83）", "＋v528 J2 +83" + SEG + "）", 1),
    (r'html\.count\("\\n"\) == 59249', 'html.count("\\n") == 59427', 1),
])

# tang171：總鏈＋DEF 鏈
DEF0 = DEF - 1
sub_file(f"{ROOT}/tests/test_tang171_static.py", [
    (r"總行數 59249（", "總行數 59427（", 1),
    (r"＋v528 J2 \+83）", "＋v528 J2 +83" + SEG + "）", 1),
    (r"src\.count\('\\n'\) == 59249", "src.count('\\n') == 59427", 1),
    (r"openLoc DEF 行 53606（", f"openLoc DEF 行 {DEF}（", 1),
    (r"＋v528 J2 \+83，travel114 釘行）", "＋v528 J2 +83" + SEG + "，travel114 釘行）", 1),
    (r"lines\[53605\]", f"lines[{DEF0}]", 1),
])

# tang173：總鏈＋DEF 鏈＋L5356
sub_file(f"{ROOT}/tests/test_tang173_static.py", [
    (r"總行數 59249（", "總行數 59427（", 1),
    (r"＋v528 J2 \+83）", "＋v528 J2 +83" + SEG + "）", 1),
    (r"src\.count\('\\n'\) == 59249", "src.count('\\n') == 59427", 1),
    (r"openLoc DEF 行 53606（", f"openLoc DEF 行 {DEF}（", 1),
    (r"＋v528 J2 \+83，travel114 釘行）", "＋v528 J2 +83" + SEG + "，travel114 釘行）", 1),
    (r"lines\[53605\]", f"lines[{DEF0}]", 1),
    (r"lines\[5511\]", f"lines[{T173}]", 8),
])

# rom159
sub_file(f"{ROOT}/tests/test_rom159_static.py", [
    (r'line_has\(\d+, "v20a159 ROM159 Phase 1"\)', f'line_has({R159["block"]}, "v20a159 ROM159 Phase 1")', 1),
    (r'line_has\(\d+, "rom159GainAllowed\(k\)"\)', f'line_has({R159["bumpRel"]}, "rom159GainAllowed(k)")', 1),
    (r'line_has\(\d+, "COMMIT48_NODES\.CMT_lan_commit"\)', f'line_has({R159["cmt"]}, "COMMIT48_NODES.CMT_lan_commit")', 1),
    (r'line_has\(\d+, "rom159PrepareNode\(node\)"\)', f'line_has({R159["prep"]}, "rom159PrepareNode(node)")', 1),
    (r'line_has\(\d+, "rom159ApplyGiftOverrides\(\)"\)', f'line_has({R159["call"]}, "rom159ApplyGiftOverrides()")', 1),
    (r'line_has\(\d+, "function rom159SoMeetGate"\)', f'line_has({R159["gate"]}, "function rom159SoMeetGate")', 1),
    (r"idx_lines\[\d+\]", f"idx_lines[{R159_FULL}]", 1),
])

# rom176
sub_file(f"{ROOT}/tests/test_rom176_static.py", [
    (r"line\(\d+\)\.startswith\('  lan:\{ id:\"lan\", name:\"藍若曦\"'\)",
     f"line({R176['lan']}).startswith('  lan:{{ id:\"lan\", name:\"藍若曦\"')", 1),
    (r"'GIFT_REACT = giftReact' in line\(\d+\) and 'rom176ApplyGiftOverrides\(\)' in line\(\d+\)",
     f"'GIFT_REACT = giftReact' in line({R176['load']}) and 'rom176ApplyGiftOverrides()' in line({R176['load']})", 1),
    (r"line\(\d+\)\.startswith\('/\* ===== v20a176 ROM176",
     f"line({R176['block']}).startswith('/* ===== v20a176 ROM176", 1),
    (r"line\(\d+\)\.startswith\('function rom176ApplyGiftOverrides\(\)'\)",
     f"line({R176['def']}).startswith('function rom176ApplyGiftOverrides()')", 1),
    (r"line\(\d+\)\.startswith\('function addLocTalkGiftActs\(add, L, npcId\)'\)",
     f"line({R176['gift']}).startswith('function addLocTalkGiftActs(add, L, npcId)')", 1),
    (r"'rom176TryIntercept\(id\)' in line\(\d+\)",
     f"'rom176TryIntercept(id)' in line({R176['intercept']})", 1),
])

# tang152（0-based）
sub_file(f"{ROOT}/tests/test_tang152_static.py", [
    (r"lines\(\)\[\d+\]\.startswith\('function normaliseTangStub152\(pack\)\{'\)",
     f"lines()[{T152['def']}].startswith('function normaliseTangStub152(pack){{')", 1),
    (r"lines\(\)\[\d+\]\.strip\(\)\.startswith\('try\{ normaliseTangStub152\(rom2\);'\)",
     f"lines()[{T152['call']}].strip().startswith('try{{ normaliseTangStub152(rom2);')", 1),
])

# text125（ls[] 0-based；訊息行號係 1-based；ls[] 用 live 行錨點，唔好撞 L102 歷史註解）
sub_file(f"{ROOT}/tests/test_text125_static.py", [
    (r"FALLBACK not in ls\[15382\]", f"FALLBACK not in ls[{T125['cur']}]", 1),
    (r"FALLBACK not in ls\[15699\]", f"FALLBACK not in ls[{T125['adv']}]", 1),
    (r"'if\(typeof b\.text === \"string\" && b\.text\)\{' not in ls\[22328\]",
     f"'if(typeof b.text === \"string\" && b.text){{' not in ls[{T125['fam']}]", 1),
    (r"currentLine 第 \d+ 行", f"currentLine 第 {T125['cur'] + 1} 行", 1),
    (r"advance 第 \d+ 行", f"advance 第 {T125['adv'] + 1} 行", 1),
    (r"applyFamilySafeToNode 第 \d+ 行", f"applyFamilySafeToNode 第 {T125['fam'] + 1} 行", 1),
])

# travel114：成組取代
t114 = f"{ROOT}/tests/test_travel114_static.py"
s = open(t114, encoding="utf-8").read()
if f"DEF_LINE = {DEF}" in s and f"WRAPPER_LINE = {WRAP}" in s and str(NEW_FREE) in s:
    print(f"  已套用，跳過 {t114}")
else:
    new_free_txt = "FREE_LINES = {" + ", ".join(str(x) for x in sorted(new_free)) + "}"
    new_count_txt = "COUNT_LINES = {" + ", ".join(str(x) for x in sorted(new_count)) + "}"
    pairs = [
        (r"FREE_LINES = \{[^}]*\}", new_free_txt, 1),
        (r"COUNT_LINES = \{[^}]*\}", new_count_txt, 1),
        (r"DEF_LINE = 53606", f"DEF_LINE = {DEF}", 1),
        (r"WRAPPER_LINE = 38836", f"WRAPPER_LINE = {WRAP}", 1),
        (r"FREE_LINES = \{",
         "# v528 final resync：11 票合併淨 +261 行（J2 +83／J3 +24／J4 +34／J5 +23／J6 +39／J7 +44／J8 +8／J9 +6／J11 +0）；"
         f"FREE ＋J5 L{NEW_FREE}（commit 提示「去搵佢」openLoc(clue.loc, {{travelFree:true}})），"
         f"openLoc( 總數 63→64；DEF {DEF}、WRAP {WRAP}；見 qa528/resync528_final.py。\nFREE_LINES = {{", 1),
    ]
    for pat, repl, want in pairs:
        s2, n = re.subn(pat, lambda m, r=repl: r, s)
        assert n == want, f"{t114}：{pat[:60]!r} 取代 {n} 處，預期 {want} 處"
        s = s2
    if WRITE:
        open(t114, "w", encoding="utf-8").write(s)
    print(f"  {'寫入' if WRITE else 'dry-run'} {t114}：{len(pairs)} 組取代")

print("完成。" + ("" if WRITE else "（dry-run，未寫檔；加 --write 執行）"))
