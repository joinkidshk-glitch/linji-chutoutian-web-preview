#!/usr/bin/env python3
"""v528 J8 resync：J8 淨 +8 行（59166→59174），8 個行號釘測試檔重對。

J8 插入點（舊行號）：
  CSS ＋3 ＠舊 L9917 後（#ending410-review528）；
  HTML ＋1 ＠舊 L10186 後（重睇結局總結 span）；
  B-K3 原地改行（L23657，零行數）；
  B-K4 ＋2 ＠舊 L26767 後（週結算紙病假行）；
  enterHome ＋2 ＠舊 L28055 後（鎖定態重睇掣＋onkeydown）；
  預設 tab 原地改行（L28101，零行數）。
移位表：＜9917 唔郁；9917–10186 各 ＋3；10187–26767 各 ＋4；
26768–28055 各 ＋6；≥28056 各 ＋8。
方法：每釘先核實 pristine 舊行同工作版新行逐字相同（純漂移），
全部核實先寫檔；寫檔用單次掃描 dict 查表（唔逐對 re.sub，
免撞值丟失／重複；見 AGENTS.md v162 教訓）。
用法：python3 qa528/resync528_j8.py（由 repo root 行；dry-run 先印對位表，--write 先寫檔）
"""
import re, subprocess, sys

ROOT = "/home/hatch/workspace/linji-work528-j8"
WRITE = "--write" in sys.argv

merged = open(f"{ROOT}/index.html", encoding="utf-8").read().split("\n")
assert merged[-1] == "", "index.html 尾行預期空字串（wc -l 計法）"
TOTAL = len(merged) - 1  # == 59174（'\n' 數）
assert TOTAL == 59174, TOTAL
base = subprocess.run(["git", "show", "HEAD:index.html"],
                      capture_output=True, text=True, cwd=ROOT).stdout.split("\n")
assert len(base) - 1 == 59166, len(base) - 1

def line1(lines, n):
    """1-based 行內容。"""
    return lines[n - 1]

def check_move(old, new, frag, what):
    """pristine 舊行＝工作版新行（逐字相同，純漂移），兼含碎片。"""
    assert frag in line1(merged, new), f"{what}：工作版 L{new} 唔含 {frag!r}，實為 {line1(merged, new)[:80]!r}"
    assert line1(base, old) == line1(merged, new), \
        f"{what}：pristine L{old} ≠ 工作版 L{new}：{line1(base, old)[:80]!r} vs {line1(merged, new)[:80]!r}"
    print(f"  ok {what}: L{old}→L{new} 含 {frag[:40]!r}")

def check_move0(old_idx, new_idx, frag, what):
    """0-based 版（ls[]／lines()／lines[] 釘）。"""
    assert frag in merged[new_idx], f"{what}：工作版 idx {new_idx} 唔含 {frag!r}"
    assert base[old_idx] == merged[new_idx], \
        f"{what}：pristine idx {old_idx} ≠ 工作版 idx {new_idx}"
    print(f"  ok {what}: idx {old_idx}→{new_idx} 含 {frag[:40]!r}")

def single_scan(path, table, expect_counts):
    """單次掃描 dict 查表取代；table key 必須係獨一無二舊字串。
    冪等：已套用嘅 key（出現 0 次）跳過，只取代仍在場嘅 key。"""
    s = open(path, encoding="utf-8").read()
    pending = {}
    for old, want in expect_counts.items():
        got = s.count(old)
        if got == 0:
            continue  # 已套用
        assert got == want, f"{path}：{old[:60]!r} 出現 {got} 次，預期 {want} 次"
        pending[old] = table[old]
    if not pending:
        print(f"  已套用，跳過 {path}")
        return
    pat = re.compile("|".join(re.escape(k) for k in sorted(pending, key=len, reverse=True)))
    out, n = pat.subn(lambda m: pending[m.group(0)], s)
    assert n == sum(expect_counts[k] for k in pending), \
        f"{path}：取代 {n} 處，預期 {sum(expect_counts[k] for k in pending)} 處"
    if WRITE:
        open(path, "w", encoding="utf-8").write(out)
    print(f"  {'寫入' if WRITE else 'dry-run'} {path}：{n} 處取代")

# ---------- 1. 真行核實（pristine 舊行＝工作版新行，逐字相同） ----------
print("== 真行核實 ==")
# rom159（line_has 係 1-based）
check_move(34615, 34623, "v20a159 ROM159 Phase 1", "rom159 block 頭")
check_move(12431, 12435, "rom159GainAllowed(k)", "rom159 bumpRel")
check_move(35603, 35611, "COMMIT48_NODES.CMT_lan_commit", "rom159 CMT_lan_commit")
check_move(14888, 14892, "rom159PrepareNode(node)", "rom159 StoryPlay 預備鉤")
check_move(20340, 20344, "rom159ApplyGiftOverrides()", "rom159 載入覆寫呼叫")
check_move(35458, 35466, "function rom159SoMeetGate", "rom159 rom159SoMeetGate")
# rom159 全佳行（idx_lines[] 係 0-based；1-based L34643→L34651）
check_move0(34642, 34650, "查實", "rom159 全佳行")
assert "全佳" in merged[34650]
# rom176（line() 係 1-based）
check_move(10516, 10520, 'lan:{ id:"lan", name:"藍若曦"', "rom176 NPCS lan")
check_move(20338, 20342, "GIFT_REACT = giftReact", "rom176 載入點 GIFT_REACT")
assert "rom176ApplyGiftOverrides()" in line1(merged, 20342), "rom176 載入點同行呼叫"
print("  ok rom176 載入點：L20342 雙碎片同行")
check_move(51280, 51288, "/* ===== v20a176 ROM176", "rom176 block 起點")
check_move(51634, 51642, "function rom176ApplyGiftOverrides()", "rom176 rom176ApplyGiftOverrides")
check_move(53358, 53366, "function addLocTalkGiftActs(add, L, npcId)", "rom176 addLocTalkGiftActs")
check_move(53573, 53581, "rom176TryIntercept(id)", "rom176 openLoc 攔截")
# tang152（lines() 係 0-based）
check_move0(20203, 20207, "function normaliseTangStub152(pack){", "tang152 定義")
assert merged[20396].strip().startswith("try{ normaliseTangStub152(rom2);")
assert base[20392] == merged[20396]
print("  ok tang152 呼叫：idx 20392→20396")
# text125（ls[] 係 0-based）
FB = '(typeof b.text === "string" && b.text ? [b.text] : [])'
check_move0(15382, 15386, FB, "text125 currentLine")
check_move0(15699, 15703, FB, "text125 advance")
check_move0(22248, 22252, 'if(typeof b.text === "string" && b.text){', "text125 b.text 分支")
# tang173 L5356（lines[] 0-based idx 5511）：5511 ＜ 9917，喺 J8 插入點之前，唔郁；
# suite 亦只報總行數＋DEF 兩項，L5356 本身 PASS——唔改。
# openLoc DEF（1-based 53523→53531；tang171/173 用 0-based lines[53522]→[53530]）
check_move(53523, 53531, "function openLoc(id, opts){", "openLoc DEF")
# travel114 WRAPPER（1-based）
check_move(38753, 38761, "openLoc: function(id, opts){ openLoc(id, opts); }", "travel114 wrapper")
# travel114 FREE／COUNT 清單：逐行逐字相同＋旗狀態
FREE_FLAGS = ("travelFree:true", "encDone:true", "forceRestore:true", "wf4Done:true")
FREE_OLD = [10777, 10778, 12407, 19724, 19725, 19737, 19738, 19749, 19750, 19845,
            33763, 35248, 35249, 35358, 37763, 37796, 51035, 51172, 51271, 51476,
            51516, 51591, 51593, 51596, 51623, 52432, 52453, 53321, 53403, 53467,
            53468, 53835, 53865, 53902, 54066, 54071, 55279, 57143, 57284, 57285,
            57322, 57323, 57375, 58418]
COUNT_OLD = [20927, 25232, 25350, 28437, 29946, 31070, 31073, 31104, 38003,
             57432, 57670, 57838, 57859]
def shift(n):
    if n < 9917: return n
    if n <= 10186: return n + 3
    if n <= 26767: return n + 4
    if n <= 28055: return n + 6
    return n + 8
FREE_NEW = [shift(n) for n in FREE_OLD]
COUNT_NEW = [shift(n) for n in COUNT_OLD]
for old, new in zip(FREE_OLD, FREE_NEW):
    assert line1(base, old) == line1(merged, new), f"FREE L{old}→L{new} 內容唔同"
    assert any(f in line1(merged, new) for f in FREE_FLAGS), f"FREE L{new} 唔帶旗"
print(f"  ok travel114 FREE {len(FREE_OLD)} 行：逐字相同＋帶旗")
for old, new in zip(COUNT_OLD, COUNT_NEW):
    assert line1(base, old) == line1(merged, new), f"COUNT L{old}→L{new} 內容唔同"
    assert not any(f in line1(merged, new) for f in FREE_FLAGS), f"COUNT L{new} 意外帶旗"
print(f"  ok travel114 COUNT {len(COUNT_OLD)} 行：逐字相同＋冇帶旗")

# ---------- 2. 寫檔（單次掃描 dict 查表） ----------
print("== 寫檔 ==")
# gift185：總行數公式
single_scan(f"{ROOT}/tests/test_gift185_static.py", {
    "總行數 59166（": "總行數 59174（",
    "＋v527 G4 +96）', html.count(\"\\n\") == 59166":
        "＋v527 G4 +96＋v528 J8 +8）', html.count(\"\\n\") == 59174",
}, {"總行數 59166（": 1,
    "＋v527 G4 +96）', html.count(\"\\n\") == 59166": 1})
# rom159：6 釘（整行取代，ok() 名內歷史行號標籤唔郁）
single_scan(f"{ROOT}/tests/test_rom159_static.py", {
    'ok("行號釘 ROM159 block 頭 25558", line_has(34615, "v20a159 ROM159 Phase 1"))  # v525 C1 resync：33563→33620（＋57，difflib 映射，內容逐字相同，純漂移）':
    'ok("行號釘 ROM159 block 頭 25558", line_has(34623, "v20a159 ROM159 Phase 1"))  # v525 C1 resync：33563→33620（＋57，difflib 映射，內容逐字相同，純漂移）；＋v528 J8 +8（34615→34623，內容逐字相同，純漂移）',
    'ok("行號釘 bumpRel 凍結鉤 8032", line_has(12431, "rom159GainAllowed(k)"))':
    'ok("行號釘 bumpRel 凍結鉤 8032", line_has(12435, "rom159GainAllowed(k)"))  # v528 J8 resync：12431→12435（＋4，內容逐字相同，純漂移）',
    'ok("行號釘 CMT_lan_commit 26393", line_has(35603, "COMMIT48_NODES.CMT_lan_commit"))  # v525 C1 resync：34489→34546（＋57）；＋v527 H1 +19（35198→35217）':
    'ok("行號釘 CMT_lan_commit 26393", line_has(35611, "COMMIT48_NODES.CMT_lan_commit"))  # v525 C1 resync：34489→34546（＋57）；＋v527 H1 +19（35198→35217）；＋v528 J8 +8（35603→35611，內容逐字相同，純漂移）',
    'ok("行號釘 StoryPlay 預備鉤 10612", line_has(14888, "rom159PrepareNode(node)"))':
    'ok("行號釘 StoryPlay 預備鉤 10612", line_has(14892, "rom159PrepareNode(node)"))  # v528 J8 resync：14888→14892（＋4，內容逐字相同，純漂移）',
    'ok("行號釘載入覆寫呼叫 14936", line_has(20340, "rom159ApplyGiftOverrides()"))':
    'ok("行號釘載入覆寫呼叫 14936", line_has(20344, "rom159ApplyGiftOverrides()"))  # v528 J8 resync：20340→20344（＋4，內容逐字相同，純漂移）',
    'ok("行號釘 rom159SoMeetGate 26308", line_has(35458, "function rom159SoMeetGate"))  # v525 C1 resync：34344→34401（＋57）；＋v527 H1 +19（35053→35072）':
    'ok("行號釘 rom159SoMeetGate 26308", line_has(35466, "function rom159SoMeetGate"))  # v525 C1 resync：34344→34401（＋57）；＋v527 H1 +19（35053→35072）；＋v528 J8 +8（35458→35466，內容逐字相同，純漂移）',
    'ok("全佳只出現喺 ROM159 查實註解", idx.count("全佳") == 1 and "查實" in idx_lines[34642])  # v525 C1 resync：33590→33647（＋57）':
    'ok("全佳只出現喺 ROM159 查實註解", idx.count("全佳") == 1 and "查實" in idx_lines[34650])  # v528 J8 resync：34642→34650（＋8，內容逐字相同，純漂移）  # v525 C1 resync：33590→33647（＋57）',
}, {
    'ok("行號釘 ROM159 block 頭 25558", line_has(34615, "v20a159 ROM159 Phase 1"))  # v525 C1 resync：33563→33620（＋57，difflib 映射，內容逐字相同，純漂移）': 1,
    'ok("行號釘 bumpRel 凍結鉤 8032", line_has(12431, "rom159GainAllowed(k)"))': 1,
    'ok("行號釘 CMT_lan_commit 26393", line_has(35603, "COMMIT48_NODES.CMT_lan_commit"))  # v525 C1 resync：34489→34546（＋57）；＋v527 H1 +19（35198→35217）': 1,
    'ok("行號釘 StoryPlay 預備鉤 10612", line_has(14888, "rom159PrepareNode(node)"))': 1,
    'ok("行號釘載入覆寫呼叫 14936", line_has(20340, "rom159ApplyGiftOverrides()"))': 1,
    'ok("行號釘 rom159SoMeetGate 26308", line_has(35458, "function rom159SoMeetGate"))  # v525 C1 resync：34344→34401（＋57）；＋v527 H1 +19（35053→35072）': 1,
    'ok("全佳只出現喺 ROM159 查實註解", idx.count("全佳") == 1 and "查實" in idx_lines[34642])  # v525 C1 resync：33590→33647（＋57）': 1,
})
# rom176：6 釘
single_scan(f"{ROOT}/tests/test_rom176_static.py", {
    "ok('釘：NPCS lan 條目 L6152', line(10516).startswith('  lan:{ id:\"lan\", name:\"藍若曦\"'))":
    "ok('釘：NPCS lan 條目 L6152', line(10520).startswith('  lan:{ id:\"lan\", name:\"藍若曦\"'))  # v528 J8 resync：10516→10520（＋4，內容逐字相同，純漂移）",
    "   'GIFT_REACT = giftReact' in line(20338) and 'rom176ApplyGiftOverrides()' in line(20338))":
    "   'GIFT_REACT = giftReact' in line(20342) and 'rom176ApplyGiftOverrides()' in line(20342))  # v528 J8 resync：20338→20342（＋4，內容逐字相同，純漂移）",
    "ok('釘：ROM176 block 起點 L49750', line(51280).startswith('/* ===== v20a176 ROM176'))  # v525 C1 resync：50014→50083（＋69，difflib 映射，內容逐字相同，純漂移）；＋v527 H1 +19（50875→50894）":
    "ok('釘：ROM176 block 起點 L49750', line(51288).startswith('/* ===== v20a176 ROM176'))  # v525 C1 resync：50014→50083（＋69，difflib 映射，內容逐字相同，純漂移）；＋v527 H1 +19（50875→50894）；＋v528 J8 +8（51280→51288，內容逐字相同，純漂移）",
    "ok('釘：rom176ApplyGiftOverrides 定義 L50104', line(51634).startswith('function rom176ApplyGiftOverrides()'))  # v525 C1 resync：50368→50437（＋69）；＋v527 H1 +19（51229→51248）":
    "ok('釘：rom176ApplyGiftOverrides 定義 L50104', line(51642).startswith('function rom176ApplyGiftOverrides()'))  # v525 C1 resync：50368→50437（＋69）；＋v527 H1 +19（51229→51248）；＋v528 J8 +8（51634→51642，內容逐字相同，純漂移）",
    "ok('釘：addLocTalkGiftActs L51816', line(53358).startswith('function addLocTalkGiftActs(add, L, npcId)'))  # v525 C1 resync：52080→52149（＋69）；＋v527 H1 +19（52953→52972）":
    "ok('釘：addLocTalkGiftActs L51816', line(53366).startswith('function addLocTalkGiftActs(add, L, npcId)'))  # v525 C1 resync：52080→52149（＋69）；＋v527 H1 +19（52953→52972）；＋v528 J8 +8（53358→53366，內容逐字相同，純漂移）",
    "ok('釘：openLoc rom176 攔截 L52027', 'rom176TryIntercept(id)' in line(53573))  # v525 C1 resync：52291→52360（＋69）；＋v527 H1 +19（53168→53187）":
    "ok('釘：openLoc rom176 攔截 L52027', 'rom176TryIntercept(id)' in line(53581))  # v525 C1 resync：52291→52360（＋69）；＋v527 H1 +19（53168→53187）；＋v528 J8 +8（53573→53581，內容逐字相同，純漂移）",
}, {
    "ok('釘：NPCS lan 條目 L6152', line(10516).startswith('  lan:{ id:\"lan\", name:\"藍若曦\"'))": 1,
    "   'GIFT_REACT = giftReact' in line(20338) and 'rom176ApplyGiftOverrides()' in line(20338))": 1,
    "ok('釘：ROM176 block 起點 L49750', line(51280).startswith('/* ===== v20a176 ROM176'))  # v525 C1 resync：50014→50083（＋69，difflib 映射，內容逐字相同，純漂移）；＋v527 H1 +19（50875→50894）": 1,
    "ok('釘：rom176ApplyGiftOverrides 定義 L50104', line(51634).startswith('function rom176ApplyGiftOverrides()'))  # v525 C1 resync：50368→50437（＋69）；＋v527 H1 +19（51229→51248）": 1,
    "ok('釘：addLocTalkGiftActs L51816', line(53358).startswith('function addLocTalkGiftActs(add, L, npcId)'))  # v525 C1 resync：52080→52149（＋69）；＋v527 H1 +19（52953→52972）": 1,
    "ok('釘：openLoc rom176 攔截 L52027', 'rom176TryIntercept(id)' in line(53573))  # v525 C1 resync：52291→52360（＋69）；＋v527 H1 +19（53168→53187）": 1,
})
# tang152：2 釘（註解尾用換行錨定，免舊字串係新字串前綴而重複附加）
single_scan(f"{ROOT}/tests/test_tang152_static.py", {
    "lines()[20203]": "lines()[20207]",
    "lines()[20392]": "lines()[20396]",
    "19762→19779，內容逐字核實純漂移\n": "19762→19779，內容逐字核實純漂移；＋v528 J8 +4（20203→20207，內容逐字相同，純漂移）\n",
    "19951→19968，內容逐字核實純漂移\n": "19951→19968，內容逐字核實純漂移；＋v528 J8 +4（20392→20396，內容逐字相同，純漂移）\n",
}, {"lines()[20203]": 1, "lines()[20392]": 1,
    "19762→19779，內容逐字核實純漂移\n": 1, "19951→19968，內容逐字核實純漂移\n": 1})
# tang171：總行數＋openLoc DEF
single_scan(f"{ROOT}/tests/test_tang171_static.py", {
    "總行數 59166（": "總行數 59174（",
    "＋v527 G4 +96）', src.count('\\n') == 59166": "＋v527 G4 +96＋v528 J8 +8）', src.count('\\n') == 59174",
    "openLoc DEF 行 53523（": "openLoc DEF 行 53531（",
    "＋v527 G4 +73，travel114 釘行）": "＋v527 G4 +73＋v528 J8 +8，travel114 釘行）",
    "lines[53522]": "lines[53530]",
}, {"總行數 59166（": 1,
    "＋v527 G4 +96）', src.count('\\n') == 59166": 1,
    "openLoc DEF 行 53523（": 1,
    "＋v527 G4 +73，travel114 釘行）": 1,
    "lines[53522]": 1})
# tang173：總行數＋openLoc DEF（L5356 idx 5511 喺插入點之前，唔郁）
single_scan(f"{ROOT}/tests/test_tang173_static.py", {
    "總行數 59166（": "總行數 59174（",
    "＋v527 G4 +96）', src.count('\\n') == 59166": "＋v527 G4 +96＋v528 J8 +8）', src.count('\\n') == 59174",
    "openLoc DEF 行 53523（": "openLoc DEF 行 53531（",
    "＋v527 G4 +73，travel114 釘行）": "＋v527 G4 +73＋v528 J8 +8，travel114 釘行）",
    "lines[53522]": "lines[53530]",
}, {"總行數 59166（": 1,
    "＋v527 G4 +96）', src.count('\\n') == 59166": 1,
    "openLoc DEF 行 53523（": 1,
    "＋v527 G4 +73，travel114 釘行）": 1,
    "lines[53522]": 1})
# text125：3 釘（ls[] 索引＋報錯字串行號；錨點用成句 code，避開 L102 歷史註解入面嘅 ls[15382]）
single_scan(f"{ROOT}/tests/test_text125_static.py", {
    "FALLBACK not in ls[15382]": "FALLBACK not in ls[15386]",
    "FALLBACK not in ls[15699]": "FALLBACK not in ls[15703]",
    "'if(typeof b.text === \"string\" && b.text){' not in ls[22248]": "'if(typeof b.text === \"string\" && b.text){' not in ls[22252]",
    "第 15383 行": "第 15387 行",
    "第 15700 行": "第 15704 行",
    "第 22249 行": "第 22253 行",
}, {"FALLBACK not in ls[15382]": 1, "FALLBACK not in ls[15699]": 1,
    "'if(typeof b.text === \"string\" && b.text){' not in ls[22248]": 1,
    "第 15383 行": 1, "第 15700 行": 1, "第 22249 行": 1})
# travel114：FREE／COUNT 清單＋DEF＋WRAPPER
free_old_s = "FREE_LINES = {" + ", ".join(str(n) for n in FREE_OLD) + "}"
free_new_s = "FREE_LINES = {" + ", ".join(str(n) for n in FREE_NEW) + "}"
count_old_s = "COUNT_LINES = {" + ", ".join(str(n) for n in COUNT_OLD) + "}"
count_new_s = "COUNT_LINES = {" + ", ".join(str(n) for n in COUNT_NEW) + "}"
single_scan(f"{ROOT}/tests/test_travel114_static.py", {
    free_old_s: free_new_s,
    count_old_s: count_new_s,
    "DEF_LINE = 53523  # v525 C1 resync：difflib 映射 52245→52314（＋69），內容逐字相同，純漂移；＋v527 H1 +19（53118→53137）":
    "DEF_LINE = 53531  # v525 C1 resync：difflib 映射 52245→52314（＋69），內容逐字相同，純漂移；＋v527 H1 +19（53118→53137）；＋v528 J8 +8（53523→53531，內容逐字相同，純漂移）",
    "WRAPPER_LINE = 38753  # v525 C1 resync：difflib 映射 37629→37686（＋57），內容逐字相同，純漂移；＋v527 H1 +19（38348→38367）":
    "WRAPPER_LINE = 38761  # v525 C1 resync：difflib 映射 37629→37686（＋57），內容逐字相同，純漂移；＋v527 H1 +19（38348→38367）；＋v528 J8 +8（38753→38761，內容逐字相同，純漂移）",
}, {free_old_s: 1, count_old_s: 1,
    "DEF_LINE = 53523  # v525 C1 resync：difflib 映射 52245→52314（＋69），內容逐字相同，純漂移；＋v527 H1 +19（53118→53137）": 1,
    "WRAPPER_LINE = 38753  # v525 C1 resync：difflib 映射 37629→37686（＋57），內容逐字相同，純漂移；＋v527 H1 +19（38348→38367）": 1})
print("== 完成 ==" if not WRITE else "== 已寫入 ==")
