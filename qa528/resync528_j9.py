# -*- coding: utf-8 -*-
"""v528 J9 resync：index.html 淨 +6 行（rom159EnsureLock 遷移通知，見 NOTES_V20A528_J9.md），
插入點舊 L34952 之後；其後釘行各 +6，之前唔郁；內容逐字相同，純漂移。
做法：單次掃描 dict 查表（唔逐對 re.sub，避重疊 pair 食錨點——見 AGENTS.md v162 教訓）；
每個釘行先核實 baseline 舊行內容 == 現行新行內容，唔啱即停，唔硬改。
覆蓋：6 檔 static（gift185／rom159／rom176／tang171／tang173／travel114）＋
D2 行為更新唔喺呢度（test_rom159_logic.js 另行改，見 NOTES）。
用法：python3 qa528/resync528_j9.py
"""
import subprocess, sys

ROOT = "/home/hatch/workspace/linji-work528-j9"
SHIFT = 6
INSERT_AT = 34952  # 舊行號：rom159EnsureLock 內新增 6 行嘅插入點之後

def git_show(rev, path):
    return subprocess.check_output(["git", "show", "%s:%s" % (rev, path)],
                                   cwd=ROOT, text=True).splitlines()

base_lines = git_show("14703643", "index.html")
cur_lines = open(ROOT + "/index.html", encoding="utf-8").read().splitlines()
assert len(base_lines) == 59166, len(base_lines)
assert len(cur_lines) == 59172, len(cur_lines)

def verify_pin(old, new, needle):
    """baseline 舊行內容 == 現行新行內容，且兩邊都含 needle。"""
    b = base_lines[old - 1]
    c = cur_lines[new - 1]
    assert b == c, "pin %d->%d 內容唔同：%r vs %r" % (old, new, b[:80], c[:80])
    assert needle in b, "pin %d baseline 唔含 %r：%r" % (old, needle, b[:80])
    assert needle in c, "pin %d 現行唔含 %r：%r" % (new, needle, c[:80])

# ---- 1. 逐個釘行驗證（全部 > INSERT_AT，故各 +6） ----
verify_pin(35603, 35609, "COMMIT48_NODES.CMT_lan_commit")
verify_pin(35458, 35464, "function rom159SoMeetGate")
verify_pin(51280, 51286, "/* ===== v20a176 ROM176")
verify_pin(51634, 51640, "function rom176ApplyGiftOverrides()")
verify_pin(53358, 53364, "function addLocTalkGiftActs(add, L, npcId)")
verify_pin(53573, 53579, "rom176TryIntercept(id)")
verify_pin(53523, 53529, "function openLoc(id, opts){")
verify_pin(38753, 38759, "openLoc: function(id, opts){ openLoc(id, opts); }")
for old in (38003, 57432, 57670, 57838, 57859):
    verify_pin(old, old + 6, "openLoc(")
FREE_FAIL = [35248, 35249, 35358, 37763, 37796, 51035, 51172, 51271, 51476,
             51516, 51591, 51593, 51596, 51623, 52432, 52453, 53321, 53403,
             53467, 53468, 53835, 53865, 53902, 54066, 54071, 55279, 57143,
             57284, 57285, 57322, 57323, 57375, 58418]
for old in FREE_FAIL:
    verify_pin(old, old + 6, "openLoc(")
print("pin verification: all %d pins content-identical (pure drift)" %
      (8 + 5 + len(FREE_FAIL)))

def replace_once(path, old, new):
    with open(path, encoding="utf-8") as f:
        txt = f.read()
    n = txt.count(old)
    if n == 0 and txt.count(new) == 1:
        return  # 已經改過，冪等跳過
    assert n == 1, "%s: %r 出現 %d 次（預期 1 次）" % (path, old[:60], n)
    with open(path, "w", encoding="utf-8") as f:
        f.write(txt.replace(old, new))

def shift_set_line(path, prefix, shift_from=INSERT_AT):
    """將 `PREFIX = {...}` 嗰行入面 > shift_from 嘅整數全部 +6；其餘唔郁。
    只改 `#` 之前嘅 code 部分——行尾註解係歷史 resync 記錄，數字唔可以郁
    （v162 教訓：重疊 pair 會食錨點；呢度 regex 絕對唔可以掃埋註解）。"""
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()
    done = False
    for i, ln in enumerate(lines):
        if ln.startswith(prefix):
            import re
            code, sep, comment = ln.partition("#")
            def bump(m):
                v = int(m.group(0))
                return str(v + SHIFT) if v > shift_from else str(v)
            lines[i] = re.sub(r"\d+", bump, code) + sep + comment
            done = True
    assert done, "%s: 搵唔到 %s" % (path, prefix)
    with open(path, "w", encoding="utf-8") as f:
        f.writelines(lines)

T = ROOT + "/tests/"

# ---- 2. gift185：總行數鏈尾加 ＋v528 J9 +6 ----
replace_once(T + "test_gift185_static.py",
             "ok('總行數 59166（",
             "ok('總行數 59172（")
replace_once(T + "test_gift185_static.py",
             "＋v527 G4 +96）', html.count(\"\\n\") == 59166)",
             "＋v527 G4 +96＋v528 J9 +6）', html.count(\"\\n\") == 59172)")

# ---- 3. tang171／tang173：總行數鏈尾＋openLoc DEF 行 ----
for fn in ("test_tang171_static.py", "test_tang173_static.py"):
    replace_once(T + fn,
                 "ok('零行數漂移：總行數 59166（",
                 "ok('零行數漂移：總行數 59172（")
    replace_once(T + fn,
                 "＋v527 G4 +96）', src.count('\\n') == 59166)",
                 "＋v527 G4 +96＋v528 J9 +6）', src.count('\\n') == 59172)")
    replace_once(T + fn,
                 "ok('零行數漂移：openLoc DEF 行 53523（",
                 "ok('零行數漂移：openLoc DEF 行 53529（")
    replace_once(T + fn,
                 "＋v527 G4 +73，travel114 釘行）',",
                 "＋v527 G4 +73＋v528 J9 +6，travel114 釘行）',")
    replace_once(T + fn, "lines[53522])", "lines[53528])")

# ---- 4. rom159：2 個 line_has 釘行 ----
replace_once(T + "test_rom159_static.py",
             'line_has(35603, "COMMIT48_NODES.CMT_lan_commit")',
             'line_has(35609, "COMMIT48_NODES.CMT_lan_commit")')
replace_once(T + "test_rom159_static.py",
             'line_has(35458, "function rom159SoMeetGate")',
             'line_has(35464, "function rom159SoMeetGate")')

# ---- 5. rom176：4 個 line() 釘行 ----
replace_once(T + "test_rom176_static.py", "line(51280)", "line(51286)")
replace_once(T + "test_rom176_static.py", "line(51634)", "line(51640)")
replace_once(T + "test_rom176_static.py", "line(53358)", "line(53364)")
replace_once(T + "test_rom176_static.py", "line(53573)", "line(53579)")

# ---- 6. travel114：COUNT／FREE／DEF／WRAPPER（>34952 者各 +6） ----
shift_set_line(T + "test_travel114_static.py", "COUNT_LINES = {")
shift_set_line(T + "test_travel114_static.py", "FREE_LINES = {")
replace_once(T + "test_travel114_static.py", "DEF_LINE = 53523", "DEF_LINE = 53529")
replace_once(T + "test_travel114_static.py", "WRAPPER_LINE = 38753", "WRAPPER_LINE = 38759")

print("resync528_j9: all replacements applied")
