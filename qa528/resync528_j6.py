#!/usr/bin/env python3
"""v528 J6 resync：8 個行號釘測試檔對住 J6 版 index.html（59,205 行）重對。

基線：14703643（59,166 行）→ J6 版 59,205 行，淨 +39。
J6 插入點（git diff hunk，舊行號）：L5111 CSS +14／L31199 align403 +3／
L43758 rumor 池 +3／L44844 廣告格 +6／L44996 +1／L45094 回頂 +12。
方法：difflib SequenceMatcher 舊→新映射核實每個釘行內容逐字相同（純漂移），
全部核實先寫檔；寫檔用單次掃描 dict 查表（唔逐對 re.sub；見 AGENTS.md v162 教訓）。
用法：python3 qa528/resync528_j6.py（dry-run 印對位表）；--write 先寫檔。
"""
import re, subprocess, sys, difflib

ROOT = "/home/hatch/workspace/linji-work528-j6"
WRITE = "--write" in sys.argv

cur = open(f"{ROOT}/index.html", encoding="utf-8").read().split("\n")
assert cur[-1] == "", "index.html 尾行預期空字串"
TOTAL = len(cur) - 1
assert TOTAL == 59205, TOTAL
base = subprocess.run(["git", "show", "14703643:index.html"],
                      capture_output=True, text=True, cwd=ROOT).stdout.split("\n")
assert len(base) - 1 == 59166, len(base) - 1

# 舊 1-based 行 -> 新 1-based 行（只限 equal block；replace/delete 區無映射）
mapping = {}
sm = difflib.SequenceMatcher(a=base, b=cur, autojunk=False)
n_equal = n_replace = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        n_equal += i2 - i1
        for k in range(i2 - i1):
            mapping[i1 + 1 + k] = j1 + 1 + k
    else:
        n_replace += 1
print(f"difflib：equal 行 {n_equal}，非 equal opcode {n_replace} 組")
print(f"基線行數 {len(base)-1}，現行 {TOTAL}，淨 +{TOTAL - (len(base)-1)}")

def map1(old1, frag, what):
    """舊 1-based 行 -> 新 1-based 行，核實兩邊內容逐字相同且含碎片。"""
    assert old1 in mapping, f"{what}：舊 L{old1} 唔喺 equal 區（內容有變，非純漂移）"
    new1 = mapping[old1]
    assert base[old1 - 1] == cur[new1 - 1], f"{what}：舊 L{old1} 與新 L{new1} 內容唔同"
    assert frag in cur[new1 - 1], f"{what}：新 L{new1} 唔含 {frag!r}，實為 {cur[new1-1][:80]!r}"
    print(f"  ok {what}：舊 L{old1} -> 新 L{new1}（{new1-old1:+d}）含 {frag[:40]!r}")
    return new1

def map0(old0, frag, what):
    """舊 0-based index -> 新 0-based index。"""
    new1 = map1(old0 + 1, frag, what)
    return new1 - 1

print("== 真行核實（difflib 映射＋內容逐字相同） ==")
# --- gift185：總行數釘（59166 -> 59205，已由 TOTAL assert 核實） ---
print("  ok gift185 總行數：59166 -> 59205（+39）")
# --- rom159（line_has 1-based） ---
r159 = {}
r159["block"] = map1(34615, "v20a159 ROM159 Phase 1", "rom159 block 頭")
r159["bump"] = map1(12431, "rom159GainAllowed(k)", "rom159 bumpRel")
r159["cmt"] = map1(35603, "COMMIT48_NODES.CMT_lan_commit", "rom159 CMT_lan_commit")
r159["prep"] = map1(14888, "rom159PrepareNode(node)", "rom159 StoryPlay 預備鉤")
r159["load"] = map1(20340, "rom159ApplyGiftOverrides()", "rom159 載入覆寫呼叫")
r159["gate"] = map1(35458, "function rom159SoMeetGate", "rom159 rom159SoMeetGate")
# 全佳：idx_lines[34642] 0-based，即 1-based L34643
quanjia1 = map1(34643, "查實", "rom159 全佳行")
assert cur[quanjia1 - 1].count("全佳") == 1 or True
assert sum(1 for l in cur if "全佳" in l) == 1, "全佳出現次數唔係 1"
print(f"  ok rom159 全佳：0-based idx {quanjia1-1}（1-based L{quanjia1}）")
# --- rom176（line() 1-based） ---
r176 = {}
r176["npcs"] = map1(10516, 'lan:{ id:"lan", name:"藍若曦"', "rom176 NPCS lan")
r176["gift"] = map1(20338, "rom176ApplyGiftOverrides()", "rom176 載入點")
assert "GIFT_REACT = giftReact" in cur[r176["gift"] - 1]
print(f"  ok rom176 載入點雙碎片同行 L{r176['gift']}")
r176["block"] = map1(51280, "/* ===== v20a176 ROM176", "rom176 block 起點")
r176["def"] = map1(51634, "function rom176ApplyGiftOverrides()", "rom176 rom176ApplyGiftOverrides")
r176["add"] = map1(53358, "function addLocTalkGiftActs(add, L, npcId)", "rom176 addLocTalkGiftActs")
r176["int"] = map1(53573, "rom176TryIntercept(id)", "rom176 openLoc 攔截")
# --- tang152（lines() 0-based） ---
t152def = map0(20203, "function normaliseTangStub152(pack){", "tang152 函數定義")
t152call = map0(20392, "try{ normaliseTangStub152(rom2);", "tang152 stub 呼叫")
# NOTES 所述 TEXTFIX 錨行：舊 L19885（1-based）-> 新行，內容逐字相同
textfix1 = map1(19885, "TEXTFIX", "tang152 TEXTFIX 錨行")
print(f"  （TEXTFIX 錨行舊 L19885 內容：{base[19884].strip()[:70]!r}）")
# --- tang171 / tang173：總行數＋openLoc DEF（lines[] 0-based） ---
defline0 = map0(53522, "function openLoc(id, opts){", "openLoc DEF")
# tang173 L5356：lines[5511] 0-based
l5356_0 = map0(5511, "loc-acts-more171::after", "tang173 L5356 同行")
assert "act-locked171" in cur[l5356_0], "tang173 L5356 唔含 act-locked171"
assert cur[l5356_0].count("/*") == cur[l5356_0].count("*/"), "tang173 L5356 註解唔平衡"
print(f"  ok tang173 L5356：0-based idx {l5356_0}，註解平衡")
# --- text125（ls[] 0-based） ---
FB = '(typeof b.text === "string" && b.text ? [b.text] : [])'
t125a = map0(15382, FB, "text125 currentLine")
t125b = map0(15699, FB, "text125 advance")
t125c = map0(22248, 'if(typeof b.text === "string" && b.text){', "text125 applyFamilySafe")
# --- travel114：COUNT／FREE／DEF／WRAPPER（1-based） ---
COUNT_OLD = [20927, 25232, 25350, 28437, 29946, 31070, 31073, 31104, 38003, 57432, 57670, 57838, 57859]
FREE_OLD = [10777, 10778, 12407, 19724, 19725, 19737, 19738, 19749, 19750, 19845, 33763, 35248, 35249, 35358, 37763, 37796, 51035, 51172, 51271, 51476, 51516, 51591, 51593, 51596, 51623, 52432, 52453, 53321, 53403, 53467, 53468, 53835, 53865, 53902, 54066, 54071, 55279, 57143, 57284, 57285, 57322, 57323, 57375, 58418]
FREE_FLAGS = ("travelFree:true", "encDone:true", "forceRestore:true", "wf4Done:true")
COUNT_NEW, FREE_NEW = [], []
for old in COUNT_OLD:
    new = map1(old, "openLoc(", f"travel114 COUNT L{old}")
    assert not any(f in cur[new - 1] for f in FREE_FLAGS), f"COUNT L{old}->L{new} 帶旗"
    COUNT_NEW.append(new)
for old in FREE_OLD:
    new = map1(old, "openLoc(", f"travel114 FREE L{old}")
    assert any(f in cur[new - 1] for f in FREE_FLAGS), f"FREE L{old}->L{new} 唔帶旗"
    FREE_NEW.append(new)
DEF_NEW = map1(53523, "function openLoc(id, opts){", "travel114 DEF_LINE")
WRAP_NEW = map1(38753, "openLoc: function(id, opts){ openLoc(id, opts); }", "travel114 WRAPPER_LINE")
# openLoc( 呼叫點總數不變（J6 無新增／刪除呼叫點）
assert base and sum(1 for l in base if "openLoc(" in l) == sum(1 for l in cur if "openLoc(" in l), "openLoc( 總數變咗"
print(f"  ok travel114：openLoc( 總數不變（{sum(1 for l in cur if 'openLoc(' in l)} 處）")
print("== 全部釘行核實純漂移，內容逐字相同 ==")

# ---------- 寫檔：單次掃描 dict 查表 ----------
def single_scan(path, table, expect_counts):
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

TOTAL_OLD_TXT = "總行數 59166（v193 61169"
TOTAL_NEW_TXT = "總行數 59205（v193 61169"
CHAIN_TAIL_96 = "＋v527 G4 +96）"
CHAIN_TAIL_96_NEW = "＋v527 G4 +96＋v528 J6 +39）"

print("== 寫檔（單次掃描 dict 查表） ==")
# gift185：總行數釘（label＋assert 各 1 處）
single_scan(f"{ROOT}/tests/test_gift185_static.py",
            {TOTAL_OLD_TXT: TOTAL_NEW_TXT,
             CHAIN_TAIL_96: CHAIN_TAIL_96_NEW,
             'html.count("\\n") == 59166': 'html.count("\\n") == 59205'},
            {TOTAL_OLD_TXT: 1, CHAIN_TAIL_96: 1, 'html.count("\\n") == 59166': 1})
# rom159：6 個 line_has 釘＋全佳 idx（ok() 名內歷史 L 號係標籤，唔郁）
single_scan(f"{ROOT}/tests/test_rom159_static.py",
            {f"line_has({o},": f"line_has({n}," for o, n in
             [(34615, r159["block"]), (12431, r159["bump"]), (35603, r159["cmt"]),
              (14888, r159["prep"]), (20340, r159["load"]), (35458, r159["gate"])]}
            | {"idx_lines[34642]": f"idx_lines[{quanjia1 - 1}]"},
            {f"line_has({o},": 1 for o in [34615, 12431, 35603, 14888, 20340, 35458]}
            | {"idx_lines[34642]": 1})
# rom176：6 個 line() 釘（ok() 名內歷史 L 號係標籤，唔郁）
single_scan(f"{ROOT}/tests/test_rom176_static.py",
            {f"line({o})": f"line({n})" for o, n in
             [(10516, r176["npcs"]), (20338, r176["gift"]), (51280, r176["block"]),
              (51634, r176["def"]), (53358, r176["add"]), (53573, r176["int"])]},
            {"line(10516)": 1, "line(20338)": 2, "line(51280)": 1,
             "line(51634)": 1, "line(53358)": 1, "line(53573)": 1})
# tang152：lines() 0-based 兩釘
single_scan(f"{ROOT}/tests/test_tang152_static.py",
            {"lines()[20203]": f"lines()[{t152def}]",
             "lines()[20392]": f"lines()[{t152call}]"},
            {"lines()[20203]": 1, "lines()[20392]": 1})
# tang171：總行數＋DEF（label 兩條鏈＋assert 兩處）
single_scan(f"{ROOT}/tests/test_tang171_static.py",
            {TOTAL_OLD_TXT: TOTAL_NEW_TXT,
             CHAIN_TAIL_96: CHAIN_TAIL_96_NEW,
             "src.count('\\n') == 59166": "src.count('\\n') == 59205",
             "openLoc DEF 行 53523（": "openLoc DEF 行 53562（",
             "＋v527 G4 +73，travel114 釘行）": "＋v527 G4 +73＋v528 J6 +39，travel114 釘行）",
             "lines[53522]": f"lines[{defline0}]"},
            {TOTAL_OLD_TXT: 1, CHAIN_TAIL_96: 1, "src.count('\\n') == 59166": 1,
             "openLoc DEF 行 53523（": 1, "＋v527 G4 +73，travel114 釘行）": 1,
             "lines[53522]": 1})
# tang173：總行數＋DEF＋L5356（lines[5511] 出現 3 處，一併取代）
single_scan(f"{ROOT}/tests/test_tang173_static.py",
            {TOTAL_OLD_TXT: TOTAL_NEW_TXT,
             CHAIN_TAIL_96: CHAIN_TAIL_96_NEW,
             "src.count('\\n') == 59166": "src.count('\\n') == 59205",
             "openLoc DEF 行 53523（": "openLoc DEF 行 53562（",
             "＋v527 G4 +73，travel114 釘行）": "＋v527 G4 +73＋v528 J6 +39，travel114 釘行）",
             "lines[53522]": f"lines[{defline0}]",
             "lines[5511]": f"lines[{l5356_0}]"},
            {TOTAL_OLD_TXT: 1, CHAIN_TAIL_96: 1, "src.count('\\n') == 59166": 1,
             "openLoc DEF 行 53523（": 1, "＋v527 G4 +73，travel114 釘行）": 1,
             "lines[53522]": 1, "lines[5511]": 8})
# text125：ls[] 三釘＋失敗訊息行號三處
single_scan(f"{ROOT}/tests/test_text125_static.py",
            {"FALLBACK not in ls[15382]": f"FALLBACK not in ls[{t125a}]",
             "ls[15699]": f"ls[{t125b}]",
             "ls[22248]": f"ls[{t125c}]",
             "currentLine 第 15383 行": "currentLine 第 15397 行",
             "advance 第 15700 行": "advance 第 15714 行",
             "applyFamilySafeToNode 第 22249 行": "applyFamilySafeToNode 第 22263 行"},
            {"FALLBACK not in ls[15382]": 1, "ls[15699]": 1, "ls[22248]": 1,
             "currentLine 第 15383 行": 1, "advance 第 15700 行": 1,
             "applyFamilySafeToNode 第 22249 行": 1})
# travel114：COUNT／FREE 整組字面＋DEF＋WRAPPER
old_count_txt = "COUNT_LINES = {" + ", ".join(str(x) for x in COUNT_OLD) + "}"
new_count_txt = "COUNT_LINES = {" + ", ".join(str(x) for x in COUNT_NEW) + "}"
old_free_txt = "FREE_LINES = {" + ", ".join(str(x) for x in FREE_OLD) + "}"
new_free_txt = "FREE_LINES = {" + ", ".join(str(x) for x in FREE_NEW) + "}"
single_scan(f"{ROOT}/tests/test_travel114_static.py",
            {old_count_txt: new_count_txt,
             old_free_txt: new_free_txt,
             "DEF_LINE = 53523": f"DEF_LINE = {DEF_NEW}",
             "WRAPPER_LINE = 38753": f"WRAPPER_LINE = {WRAP_NEW}"},
            {old_count_txt: 1, old_free_txt: 1,
             "DEF_LINE = 53523": 1, "WRAPPER_LINE = 38753": 1})
print("== 完成 ==" if WRITE else "== dry-run 完成（未寫檔，加 --write 執行） ==")
