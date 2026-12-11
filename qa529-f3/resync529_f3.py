# -*- coding: utf-8 -*-
"""v529 F3 resync：index.html 淨 +3 行（作品牆總帳行 +4／腳註死碼分支 −2／
renderWorksPane 註釋 +1）令釘行測試嘅行號漂移。
做法（跟 qa528-j3/resync528_j3.py）：difflib 對位求真行，內容逐字相同先寫；
寫檔用單次掃描 dict 查表，唔逐對 re.sub（AGENTS.md v160／v162 教訓）。
用法：python3 qa529-f3/resync529_f3.py [--write]（預設 dry-run 只印對位表）。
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


def main():
    write = "--write" in sys.argv
    base = subprocess.run(
        ["git", "-C", ROOT, "show", BASE_REF + ":index.html"],
        capture_output=True, text=True, check=True).stdout.split("\n")
    new = load_lines(ROOT + "/index.html")
    print(f"base {len(base)} 行 / new {len(new)} 行（淨 {len(new) - len(base):+d}）")
    sm = difflib.SequenceMatcher(None, base, new, autojunk=False)
    mapping = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                mapping[i1 + k + 1] = j1 + k + 1  # 1-based
    # 漂移段（difflib 核實）：舊行 → 新行
    #   ≤21538：+0；21539–21541（wall526 三行）：+4；21542–21547（腳註舊塊六行）：已刪／重寫，無映射
    #   21548–21557：+2；≥21558：+3（renderWorksPane 註釋 +1 疊加）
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

    bad = []
    for old, new_no in sorted(mapping.items()):
        e = expect(old)
        if e is not None and e != new_no:
            bad.append((old, new_no, e))
    print(f"difflib 映射 {len(mapping)} 行；同預期段唔符：{len(bad)}")
    for b in bad[:20]:
        print("  MISMATCH old %d -> difflib %d, expected %d" % b)
    if bad:
        print("對位表同預期段唔符，停手唔寫。")
        return 1
    # 檢查：舊腳註塊行（21542–21547）確實唔喺映射入面（已重寫）
    gone = [n for n in range(21542, 21548) if n in mapping]
    print(f"舊腳註塊 21542–21547 殘留映射：{gone}（應為空）")
    if gone:
        return 1
    # 逐字核實幾處關鍵行嘅新位置內容
    checks = {
        21538: "const head526",
        21542: "const total529",
        21549: "const note528 = '作品圖繪製中，殺青作品先以片名卡留位。",
        21550: "return head526 + total529",
        21563: "let jobsN528 = 0;",
        58134: "const hist = (S.wrapHistory || []);",
    }
    for ln, frag in checks.items():
        got = new[ln - 1] if ln - 1 < len(new) else ""
        ok = frag in got
        print(("PASS " if ok else "FAIL ") + f"新 L{ln} 含 {frag!r}")
        if not ok:
            print("  實際：", got[:120])
            return 1
    print("dry-run 完成（未寫檔）。加 --write 先會改測試檔——現階段只做映射核實，測試檔由 suite 失敗清單決定。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
