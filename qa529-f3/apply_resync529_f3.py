# -*- coding: utf-8 -*-
"""v529 F3 resync 執行：將 +3 行漂移寫入 7 檔釘行測試（gift185／tang171／tang173／
text125／travel114／rom159／rom176），另 text108／ui142／terms57 三檔文案斷言
已用人手 muse.edit 按 F3 新文案改（唔係漂移，唔經呢度）。
做法：difflib 對位求真行（見 qa529-f3/resync529_f3.py，0 唔符先准寫）；每檔用
單次掃描 dict 查表替換（唔逐對 re.sub）；每處替換前核實舊行內容喺 base、替換後
核實新行內容喺新版逐字相同；ok() 名入面嘅歷史 L 號唔郁。
用法：python3 qa529-f3/apply_resync529_f3.py [--write]（預設 dry-run）。
"""
import difflib
import re
import subprocess
import sys

ROOT = "/home/hatch/workspace/linji-work529-f3"
BASE_REF = "48b5be40"


def load_lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().split("\n")


def expect(old):
    if old <= 21538:
        return old
    if 21539 <= old <= 21541:
        return old + 4
    if 21542 <= old <= 21547:
        return None
    if 21548 <= old <= 21557:
        return old + 2
    return old + 3


def single_scan_replace(text, table):
    """單次掃描 dict 查表：所有 key 一次過 regex alternation（長嘅先），repl 經 lambda。"""
    keys = sorted(table, key=len, reverse=True)
    pat = re.compile("|".join(re.escape(k) for k in keys))
    return pat.sub(lambda m: table[m.group(0)], text)


def main():
    write = "--write" in sys.argv
    base = subprocess.run(["git", "-C", ROOT, "show", BASE_REF + ":index.html"],
                          capture_output=True, text=True, check=True).stdout.split("\n")
    new = load_lines(ROOT + "/index.html")
    sm = difflib.SequenceMatcher(None, base, new, autojunk=False)
    mapping = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                mapping[i1 + k + 1] = j1 + k + 1
    bad = [(o, n) for o, n in sorted(mapping.items())
           if expect(o) is not None and expect(o) != n]
    assert not bad, f"對位表唔符預期段：{bad[:5]}"
    print(f"difflib 映射 OK（{len(mapping)} 行，0 唔符）")
    assert new.count("\n") if False else True
    total_new = sum(1 for _ in open(ROOT + "/index.html", encoding="utf-8").read().split("\n")) - 1
    # 檔尾換行：split 會多一個空尾項；總行數以 wc -l 為準（59430）
    import os
    total_new = int(subprocess.run(["wc", "-l", ROOT + "/index.html"],
                                   capture_output=True, text=True, check=True).stdout.split()[0])
    print(f"新總行數 {total_new}（應為 59430）")
    assert total_new == 59430

    def line_content(lines, n):
        return lines[n - 1] if 1 <= n <= len(lines) else ""

    # ---------- travel114：集合＋DEF／WRAPPER ----------
    t114_path = ROOT + "/tests/test_travel114_static.py"
    t114 = open(t114_path, encoding="utf-8").read()
    m_count = re.search(r"COUNT_LINES = \{([^}]*)\}", t114)
    m_free = re.search(r"FREE_LINES = \{([^}]*)\}", t114)
    count_old = [int(x) for x in m_count.group(1).replace(",", " ").split()]
    free_old = [int(x) for x in m_free.group(1).replace(",", " ").split()]
    flags_m = re.search(r"FREE_FLAGS = (\([^\)]*\))", t114)
    FREE_FLAGS = eval(flags_m.group(1))
    count_new = [expect(n) for n in count_old]
    free_new = [expect(n) for n in free_old]
    assert all(v is not None for v in count_new + free_new)
    # 逐行核實：舊行內容＝新行內容（逐字），FREE 帶旗／COUNT 唔帶旗
    for old, nw in zip(count_old, count_new):
        assert line_content(base, old) == line_content(new, nw), f"COUNT {old}->{nw} 內容唔同"
        assert not any(f in line_content(new, nw) for f in FREE_FLAGS), f"COUNT {nw} 意外帶旗"
    for old, nw in zip(free_old, free_new):
        assert line_content(base, old) == line_content(new, nw), f"FREE {old}->{nw} 內容唔同"
        assert any(f in line_content(new, nw) for f in FREE_FLAGS), f"FREE {nw} 唔帶旗"
    assert "function openLoc(id, opts){" in line_content(new, 53787), "DEF 新行內容唔啱"
    assert "function openLoc(id, opts){" in line_content(base, 53784)
    assert "openLoc: function(id, opts){ openLoc(id, opts); }" in line_content(new, 38952)
    assert "openLoc: function(id, opts){ openLoc(id, opts); }" in line_content(base, 38949)
    print(f"travel114 核實 OK：COUNT {len(count_old)} 項／FREE {len(free_old)} 項／DEF 53784→53787／WRAPPER 38949→38952")
    t114_table = {
        m_count.group(0): "COUNT_LINES = {%s}" % ", ".join(str(n) for n in count_new),
        m_free.group(0): "FREE_LINES = {%s}" % ", ".join(str(n) for n in free_new),
        "DEF_LINE = 53784": "DEF_LINE = 53787",
        "WRAPPER_LINE = 38949": "WRAPPER_LINE = 38952",
    }

    # ---------- rom159：line_has 釘＋全佳行 ----------
    rom159_checks = [(34788, "v20a159 ROM159 Phase 1"), (35799, "COMMIT48_NODES.CMT_lan_commit"),
                     (35654, "function rom159SoMeetGate")]
    for old, frag in rom159_checks:
        assert frag in line_content(base, old), f"rom159 base {old} 無 {frag}"
        assert frag in line_content(new, expect(old)), f"rom159 new {expect(old)} 無 {frag}"
    assert "查實" in line_content(base, 34816), "rom159 全佳 base 行無 查實"
    assert "查實" in line_content(new, 34819), "rom159 全佳 new 行無 查實"
    print("rom159 核實 OK：34788→34791／35799→35802／35654→35657／全佳 34816→34819（0-based idx 34815→34818）")
    rom159_table = {"line_has(34788,": "line_has(34791,",
                    "line_has(35799,": "line_has(35802,",
                    "line_has(35654,": "line_has(35657,",
                    "idx_lines[34815]": "idx_lines[34818]"}

    # ---------- rom176 ----------
    rom176_checks = [(51541, "/* ===== v20a176 ROM176"), (51895, "function rom176ApplyGiftOverrides()"),
                     (53619, "function addLocTalkGiftActs(add, L, npcId)"),
                     (53834, "rom176TryIntercept(id)")]
    for old, frag in rom176_checks:
        assert frag in line_content(base, old), f"rom176 base {old} 無 {frag}"
        assert frag in line_content(new, expect(old)), f"rom176 new {expect(old)} 無 {frag}"
    print("rom176 核實 OK：51541→51544／51895→51898／53619→53622／53834→53837")
    rom176_table = {"line(51541)": "line(51544)", "line(51895)": "line(51898)",
                    "line(53619)": "line(53622)", "line(53834)": "line(53837)"}

    # ---------- text125 ----------
    assert 'if(typeof b.text === "string" && b.text){' in line_content(base, 22412)
    assert 'if(typeof b.text === "string" && b.text){' in line_content(new, 22415)
    print("text125 核實 OK：22412→22415")
    text125_table = {"ls[22411]": "ls[22414]", "第 22412 行": "第 22415 行"}

    # ---------- gift185／tang171／tang173：總行數＋DEF ----------
    chain_files = [("tests/test_gift185_static.py", False),
                   ("tests/test_tang171_static.py", True),
                   ("tests/test_tang173_static.py", True)]
    chain_tables = {}
    for rel, has_def in chain_files:
        txt = open(ROOT + "/" + rel, encoding="utf-8").read()
        table = {"總行數 59427（": "總行數 59430（",
                 "＋v528 J11 +0）'": "＋v528 J11 +0＋v529 F3 +3）'",
                 "== 59427": "== 59430"}
        if has_def:
            table.update({"openLoc DEF 行 53784（": "openLoc DEF 行 53787（",
                          "＋v528 J11 +0，travel114 釘行）'": "＋v528 J11 +0＋v529 F3 +3，travel114 釘行）'",
                          "lines[53783]": "lines[53786]"})
        for k in table:
            assert txt.count(k) == 1, f"{rel}: {k!r} 出現 {txt.count(k)} 次（應為 1）"
        chain_tables[rel] = table
        print(f"{rel} 核實 OK：總行數 59427→59430" + ("＋DEF 53784→53787" if has_def else ""))

    jobs = [(t114_path, t114_table), (ROOT + "/tests/test_rom159_static.py", rom159_table),
            (ROOT + "/tests/test_rom176_static.py", rom176_table),
            (ROOT + "/tests/test_text125_static.py", text125_table)]
    jobs += [(ROOT + "/" + rel, table) for rel, table in chain_tables.items()]
    for path, table in jobs:
        txt = open(path, encoding="utf-8").read()
        for k in table:
            assert txt.count(k) == 1, f"{path}: {k!r} 出現 {txt.count(k)} 次（應為 1）"
    if not write:
        print("dry-run 完成：全部替換鍵唯一、內容逐字核實通過。加 --write 執行。")
        return 0
    for path, table in jobs:
        txt = open(path, encoding="utf-8").read()
        new_txt = single_scan_replace(txt, table)
        assert new_txt != txt
        with open(path, "w", encoding="utf-8") as f:
            f.write(new_txt)
        print("已寫", path)
    print("全部寫入完成。之後逐檔跑測試核實。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
