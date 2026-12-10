#!/usr/bin/env python3
"""v528 J7 resync：J7（作品牆搜尋＋典禮揭曉）淨 +44 行後，10 檔測試釘位重對。

方法：每個釘先用 difflib 映射求真行，全部核實先寫檔；寫檔用單次掃描
dict 查表（唔逐對 re.sub，免撞值丟失／重複；見 AGENTS.md v162 教訓）。
基線：14703643（59,166 行）→ 工作版 59,210 行，淨 +44。
J7 插入段（difflib opcodes 核實，全部係 (a)–(g) 改動）：
  CSS +6（749 搜尋框 +1／822–823 跳格掣 +2／6458 共用紅 +1／7250 卡小字 +2）；
  作品牆 +23（21376–21456）；請柬 (f) +8（41079–41131 淨 +7，41131  eyebrow 換行 0）；
  卡 data-cat (d) +3（42607／42609／42670 各 +1，42670 係同行加屬性）；
  跳格掣 (e) +7（42690 同行改 0／42714 +5／42969 +1／43139 +1）。
  段漂移：<21373 各 +6；21373–41079 各 +29；41079 起各 +44。
用法：python3 qa528/resync_j7.py（由 repo root 行；dry-run 先印對位表，--write 先寫檔）
"""
import re, subprocess, sys, difflib

ROOT = "/home/hatch/workspace/linji-work528-j7"
WRITE = "--write" in sys.argv

base = subprocess.run(["git", "show", "HEAD:index.html"], capture_output=True,
                      text=True, cwd=ROOT).stdout.split("\n")
new = open(f"{ROOT}/index.html", encoding="utf-8").read().split("\n")
assert base[-1] == "" and new[-1] == ""
assert len(base) - 1 == 59166 and len(new) - 1 == 59210, (len(base)-1, len(new)-1)

sm = difflib.SequenceMatcher(a=base, b=new, autojunk=False)
mapping = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            mapping[i1 + 1 + k] = j1 + 1 + k

def line1(n):
    return new[n - 1]

def check_old1(n, frag, what):
    """舊 1-based 行 n 含 frag，且 difflib 映射到新行內容逐字相同；回傳新行號。"""
    old = base[n - 1]
    assert frag in old, f"{what}：base L{n} 唔含 {frag!r}：{old[:90]!r}"
    m = mapping.get(n)
    assert m is not None, f"{what}：base L{n} 唔在 equal 區"
    assert new[m - 1] == old, f"{what}：新 L{m} 內容唔同"
    print(f"  ok {what}：base L{n} -> new L{m}（內容逐字相同）")
    return m

def single_scan(path, table, expect_counts):
    """單次掃描 dict 查表取代；table key 必須係獨一無二舊字串。"""
    s = open(path, encoding="utf-8").read()
    if all(s.count(old) == 0 for old in table):
        print(f"  已套用，跳過 {path}")
        return
    for old, want in expect_counts.items():
        got = s.count(old)
        assert got == want, f"{path}：{old[:70]!r} 出現 {got} 次，預期 {want} 次"
    pat = re.compile("|".join(re.escape(k) for k in sorted(table, key=len, reverse=True)))
    out, n = pat.subn(lambda m: table[m.group(0)], s)
    want_total = sum(expect_counts.values())
    assert n == want_total, f"{path}：取代 {n} 處，預期 {want_total} 處"
    if WRITE:
        open(path, "w", encoding="utf-8").write(out)
    print(f"  {'寫入' if WRITE else 'dry-run'} {path}：{n} 處取代")

# ---------- 1. 真行核實（difflib 映射） ----------
print("== 真行核實 ==")
assert check_old1(53523, "function openLoc(id, opts){", "openLoc DEF") == 53567
# tang173 CSS：test 用 0-based lines[5511]，即 1-based L5512
assert check_old1(5512, "loc-acts-more171::after", "tang173 CSS 行") == 5515
FREE_OLD = [10777, 10778, 12407, 19724, 19725, 19737, 19738, 19749, 19750, 19845,
            33763, 35248, 35249, 35358, 37763, 37796,
            51035, 51172, 51271, 51476, 51516, 51591, 51593, 51596, 51623, 52432,
            52453, 53321, 53403, 53467, 53468, 53835, 53865, 53902, 54066, 54071,
            55279, 57143, 57284, 57285, 57322, 57323, 57375, 58418]
FREE_NEW = [mapping[n] for n in FREE_OLD]
for n, m in zip(FREE_OLD, FREE_NEW):
    assert new[m - 1] == base[n - 1], f"FREE L{n}->L{m} 內容唔同"
assert FREE_NEW == [10783, 10784, 12413, 19730, 19731, 19743, 19744, 19755, 19756,
                    19851, 33792, 35277, 35278, 35387, 37792, 37825, 51079, 51216,
                    51315, 51520, 51560, 51635, 51637, 51640, 51667, 52476, 52497,
                    53365, 53447, 53511, 53512, 53879, 53909, 53946, 54110, 54115,
                    55323, 57187, 57328, 57329, 57366, 57367, 57419, 58462], FREE_NEW
print("  ok travel114 FREE_LINES 44 行：<21373 各 +6；33763–37796 各 +29；51035 起各 +44")
COUNT_OLD = [20927, 25232, 25350, 28437, 29946, 31070, 31073, 31104, 38003,
             57432, 57670, 57838, 57859]
FREE_FLAGS = ("travelFree:true", "encDone:true", "forceRestore:true", "wf4Done:true")
COUNT_NEW = []
for n in COUNT_OLD:
    m = mapping[n]
    assert new[m - 1] == base[n - 1] and "openLoc(" in base[n - 1]
    assert not any(f in base[n - 1] for f in FREE_FLAGS)
    COUNT_NEW.append(m)
assert COUNT_NEW == [20933, 25261, 25379, 28466, 29975, 31099, 31102, 31133, 38032,
                     57476, 57714, 57882, 57903], COUNT_NEW
print("  ok travel114 COUNT_LINES 13 行：20927 +6；25232–38003 各 +29；57432 起各 +44")
assert check_old1(38753, "openLoc: function(id, opts){ openLoc(id, opts); }",
                  "travel114 WRAPPER") == 38782
FB = '(typeof b.text === "string" && b.text ? [b.text] : [])'
assert check_old1(15383, FB, "text125 currentLine") == 15389
assert check_old1(15700, FB, "text125 advance") == 15706
assert check_old1(22249, 'if(typeof b.text === "string" && b.text){',
                  "text125 applyFamilySafe") == 22278
assert sum(l.count("<button") for l in base) == 115
assert sum(l.count("<button") for l in new) == 117
print("  ok <button 總數 115 -> 117（+2：得獎掣模板 wonChip528＋跳格掣模板 skipmine528）")
# awards166／buttons197 放寬斷言用 regex：跳過掣後可選插跳格掣三元式，再閂標記＋glamHtml
SKIP_RE = re.compile(r'awd62-skip">跳過揭曉</button>\' \+ '
                     r'(?:\(.*?awd62-skipmine528.*? : ""\) \+ )?\"</div>\" \+ glamHtml')
src_new = "\n".join(new)
assert SKIP_RE.search(src_new), "放寬 regex 喺新 index.html 搵唔到跳過掣→glamHtml"
assert 'awd62-skip">跳過揭曉</button>\' + "</div>" + glamHtml' not in src_new
print("  ok 跳過掣→閂標記→glamHtml：舊字面已無，新式（可選跳格掣三元式）regex 命中")

# ---------- 2. 寫檔（單次掃描 dict 查表） ----------
print("== 寫檔 ==")
T = "tests/test_gift185_static.py"
single_scan(T, {
    "總行數 59166（v193": "總行數 59210（v193",
    "＋v527 G4 +96）": "＋v527 G4 +96＋v528 J7 +44）",
    'html.count("\\n") == 59166)': 'html.count("\\n") == 59210)',
}, {"總行數 59166（v193": 1, "＋v527 G4 +96）": 1,
    'html.count("\\n") == 59166)': 1})

for T in ("tests/test_tang171_static.py", "tests/test_tang173_static.py"):
    single_scan(T, {
        "總行數 59166（v193": "總行數 59210（v193",
        "＋v527 G4 +96）": "＋v527 G4 +96＋v528 J7 +44）",
        "src.count('\\n') == 59166)": "src.count('\\n') == 59210)",
        "openLoc DEF 行 53523（v193": "openLoc DEF 行 53567（v193",
        "＋v527 G4 +73，travel114 釘行）": "＋v527 G4 +73＋v528 J7 +44，travel114 釘行）",
        "lines[53522]": "lines[53566]",
        "# v525 C1 resync：openLoc DEF 52245→52314（difflib 映射，內容逐字相同，純漂移）":
            "# v525 C1 resync：openLoc DEF 52245→52314（difflib 映射，內容逐字相同，純漂移）；"
            "v528 J7 resync：53523→53567（difflib 對位核實純漂移）",
    }, {"總行數 59166（v193": 1, "＋v527 G4 +96）": 1,
        "src.count('\\n') == 59166)": 1, "openLoc DEF 行 53523（v193": 1,
        "＋v527 G4 +73，travel114 釘行）": 1, "lines[53522]": 1,
        "# v525 C1 resync：openLoc DEF 52245→52314（difflib 映射，內容逐字相同，純漂移）": 1})

single_scan("tests/test_tang173_static.py", {
    "零行數漂移：L5356 仲係 v169／v171／v173 同行（v181 CSS ＋13，kwan151／tang152 釘行已一併 resync）":
        "零行數漂移：L5359 仲係 v169／v171／v173 同行（v181 CSS ＋13，kwan151／tang152 釘行已一併 resync；v528 J7 resync ＋3）",
    "L5356 註解平衡：": "L5359 註解平衡：",
    "lines[5511]": "lines[5514]",
}, {"零行數漂移：L5356 仲係 v169／v171／v173 同行（v181 CSS ＋13，kwan151／tang152 釘行已一併 resync）": 1,
    "L5356 註解平衡：": 1, "lines[5511]": 8})

free_old_lit = "{" + ", ".join(map(str, FREE_OLD)) + "}"
free_new_lit = "{" + ", ".join(map(str, FREE_NEW)) + "}"
count_old_lit = "{" + ", ".join(map(str, COUNT_OLD)) + "}"
count_new_lit = "{" + ", ".join(map(str, COUNT_NEW)) + "}"
single_scan("tests/test_travel114_static.py", {
    free_old_lit: free_new_lit,
    "＋v527 H1 +19（插入點之後 31 項各 +19，之前 13 項唔郁）":
        "＋v527 H1 +19（插入點之後 31 項各 +19，之前 13 項唔郁）；v528 J7 resync：difflib 映射，"
        "內容逐字相同，純漂移（<21373 各 +6；33763–37796 各 +29；51035 起各 +44）",
    count_old_lit: count_new_lit,
    "＋v527 H1 +19，插入點之後 5 項各 +19）":
        "＋v527 H1 +19，插入點之後 5 項各 +19）；v528 J7 resync：difflib 映射，"
        "內容逐字相同，純漂移（20927 +6；25232–38003 各 +29；57432 起各 +44）",
    "DEF_LINE = 53523": "DEF_LINE = 53567",
    "＋v527 H1 +19（53118→53137）":
        "＋v527 H1 +19（53118→53137）；v528 J7 resync：53523→53567（+44，difflib 對位核實純漂移）",
    "WRAPPER_LINE = 38753": "WRAPPER_LINE = 38782",
    "＋v527 H1 +19（38348→38367）":
        "＋v527 H1 +19（38348→38367）；v528 J7 resync：38753→38782（+29，difflib 對位核實純漂移）",
}, {free_old_lit: 1,
    "＋v527 H1 +19（插入點之後 31 項各 +19，之前 13 項唔郁）": 1,
    count_old_lit: 1, "＋v527 H1 +19，插入點之後 5 項各 +19）": 1,
    "DEF_LINE = 53523": 1, "＋v527 H1 +19（53118→53137）": 1,
    "WRAPPER_LINE = 38753": 1, "＋v527 H1 +19（38348→38367）": 1})

single_scan("tests/test_text125_static.py", {
    "FALLBACK not in ls[15382]": "FALLBACK not in ls[15388]",
    "FALLBACK not in ls[15699]": "FALLBACK not in ls[15705]",
    "'if(typeof b.text === \"string\" && b.text){' not in ls[22248]":
        "'if(typeof b.text === \"string\" && b.text){' not in ls[22277]",
    '"currentLine 第 15383 行冇 text fallback"': '"currentLine 第 15389 行冇 text fallback"',
    '"advance 第 15700 行冇 text fallback"': '"advance 第 15706 行冇 text fallback"',
    '"applyFamilySafeToNode 第 22249 行冇 b.text 分支"': '"applyFamilySafeToNode 第 22278 行冇 b.text 分支"',
    "12633→12753（difflib 對位核實純漂移，見 qa405/resync405.py）":
        "12633→12753（difflib 對位核實純漂移，見 qa405/resync405.py）；v528 J7 resync：15383→15389（difflib 對位核實純漂移）",
    "12775→12895（difflib 對位核實純漂移，見 qa405/resync405.py）":
        "12775→12895（difflib 對位核實純漂移，見 qa405/resync405.py）；v528 J7 resync：15700→15706（difflib 對位核實純漂移）",
    "18485→18609（difflib 對位核實純漂移，見 qa405/resync405.py）":
        "18485→18609（difflib 對位核實純漂移，見 qa405/resync405.py）；v528 J7 resync：22249→22278（difflib 對位核實純漂移）",
}, {"FALLBACK not in ls[15382]": 1, "FALLBACK not in ls[15699]": 1,
    "'if(typeof b.text === \"string\" && b.text){' not in ls[22248]": 1,
    '"currentLine 第 15383 行冇 text fallback"': 1,
    '"advance 第 15700 行冇 text fallback"': 1,
    '"applyFamilySafeToNode 第 22249 行冇 b.text 分支"': 1,
    "12633→12753（difflib 對位核實純漂移，見 qa405/resync405.py）": 1,
    "12775→12895（difflib 對位核實純漂移，見 qa405/resync405.py）": 1,
    "18485→18609（difflib 對位核實純漂移，見 qa405/resync405.py）": 1})

for T in ("tests/test_v396_static.py", "tests/test_v397_static.py",
          "tests/test_v398_static.py"):
    single_scan(T, {
        "靜態 <button 總數 115（": "靜態 <button 總數 117（",
        'src.count("<button") == 115)': 'src.count("<button") == 117)',
        "總數 111→115（v526 E6 +1：boardNextSteps526 trainBtn526「下一步」去訓練掣模板；"
        "v526 E7 +3：作品牆篩選 chip526／排序 sort526／剪報年份 nav526 模板；"
        "E7 分支 111＋3＝114 漏咗已合併嘅 E6 +1，合併後實數 115）":
            "總數 111→115（v526 E6 +1：boardNextSteps526 trainBtn526「下一步」去訓練掣模板；"
            "v526 E7 +3：作品牆篩選 chip526／排序 sort526／剪報年份 nav526 模板；"
            "E7 分支 111＋3＝114 漏咗已合併嘅 E6 +1，合併後實數 115）；v528 J7："
            "得獎掣模板 wonChip528＋跳格掣模板 skipmine528 各 +1，總數 115→117",
    }, {"靜態 <button 總數 115（": 1, 'src.count("<button") == 115)': 1,
        "總數 111→115（v526 E6 +1：boardNextSteps526 trainBtn526「下一步」去訓練掣模板；"
        "v526 E7 +3：作品牆篩選 chip526／排序 sort526／剪報年份 nav526 模板；"
        "E7 分支 111＋3＝114 漏咗已合併嘅 E6 +1，合併後實數 115）": 1})

single_scan("tests/test_awards166_static.py", {
    "import os, sys": "import os, re, sys",
    "inner_block = play_fn[inner_i:inner_i+700] if inner_i >= 0 else ''":
        "inner_block = play_fn[inner_i:inner_i+900] if inner_i >= 0 else ''  "
        "# v528 J7 (e)：700→900——跳格掣三元式約 250 字推後 '+ glamHtml'（舊窗內搵唔到，實測 rel 818）",
    r'''chk('B1 glamHtml 新位置（canvaswrap 閂標記之後；v20a197 B3：skip 掣搬入 wrap，喺閂標記之前）', 'awd62-skip">跳過揭曉</button>\' + "</div>" + glamHtml' in play_fn)''':
        r'''chk('B1 glamHtml 新位置（canvaswrap 閂標記之後；v20a197 B3：skip 掣搬入 wrap，喺閂標記之前；v528 J7 (e)：跳過掣同閂標記之間可選插跳格掣三元式）', re.search(r'awd62-skip">跳過揭曉</button>\' \+ (?:\(.*?awd62-skipmine528.*? : ""\) \+ )?\"</div>\" \+ glamHtml', play_fn) is not None)
chk('B1 跳格掣模板在場（v528 J7 (e)：只睇我入圍嗰格，喺跳過掣同閂標記之間可選出）', 'awd62-skipmine528' in play_fn)''',
}, {"import os, sys": 1,
    "inner_block = play_fn[inner_i:inner_i+700] if inner_i >= 0 else ''": 1,
    r'''chk('B1 glamHtml 新位置（canvaswrap 閂標記之後；v20a197 B3：skip 掣搬入 wrap，喺閂標記之前）', 'awd62-skip">跳過揭曉</button>\' + "</div>" + glamHtml' in play_fn)''': 1})

single_scan("tests/test_buttons197_static.py", {
    "import sys": "import re, sys",
    r'''ok('B3：跳過掣搬入 canvaswrap（480×432 固定比例，v20a207 B2，唔跟 beat 高度走）',
   'awd62-skip">跳過揭曉</button>\' + "</div>" + glamHtml' in src)''':
        r'''ok('B3：跳過掣搬入 canvaswrap（480×432 固定比例，v20a207 B2，唔跟 beat 高度走；v528 J7 (e)：跳過掣同閂標記之間可選插跳格掣三元式）',
   re.search(r'awd62-skip">跳過揭曉</button>\' \+ (?:\(.*?awd62-skipmine528.*? : ""\) \+ )?\"</div>\" \+ glamHtml', src) is not None)
ok('B3：跳格掣模板在場（v528 J7 (e)：只睇我入圍嗰格，喺跳過掣同閂標記之間可選出）', 'awd62-skipmine528' in src)''',
}, {"import sys": 1,
    r'''ok('B3：跳過掣搬入 canvaswrap（480×432 固定比例，v20a207 B2，唔跟 beat 高度走）',
   'awd62-skip">跳過揭曉</button>\' + "</div>" + glamHtml' in src)''': 1})

print("完成。" + ("已寫入。" if WRITE else "dry-run，未寫檔。加 --write 執行。"))
