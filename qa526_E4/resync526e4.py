#!/usr/bin/env python3
"""v526 E4 resync: index.html net +105 lines (E4a board + E4b awards/newspaper copy);
pins remapped via difflib, content verified pure drift (single-scan dict lookup, no chained re.sub).

Covers the 6 files the E4 full-suite run newly failed (vs the E3 baseline 454/11):
  tests/test_gift185_static.py, tests/test_tang171_static.py, tests/test_tang173_static.py
    -> total-line ledger +105 (58461 -> 58566); tang pair also openLoc DEF ledger +75 (52937 -> 53012)
  tests/test_rom176_static.py -> 4 line() pins, each +75 (all sit in the +75 band 43136..54516)
  tests/test_travel114_static.py -> COUNT/FREE sets + DEF_LINE (+75) via difflib; WRAPPER 38269 unchanged
  tests/test_newspaper214_award_static.py -> T03 pin follows the SPEC-ordered press-dek rewrite
    ('陳偉翔的名字第一次出現' -> '陳偉翔的名字出現在典禮側記上')
  tests/test_newspaper214_award_logic.js -> NEW_AWARD_STUB fixture mirrors the same live wording
Usage: python3 qa526_E4/resync526e4.py [--apply]   (dry run prints the plan; --apply writes)
"""
import difflib, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git", "show", "HEAD:index.html"], cwd=ROOT,
                     capture_output=True, text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
print("net lines", len(NEW) - len(OLD), "(expect +105)")
assert len(NEW) - len(OLD) == 105
assert OLD and NEW
_sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for tag, i1, i2, j1, j2 in _sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            _map[i1 + k] = j1 + k


def map0(o):
    n = _map.get(o)
    assert n is not None and OLD[o] == NEW[n], f"line0 {o} drift-verify fail: {OLD[o][:60]!r}"
    return n


def map1(o):
    return map0(o - 1) + 1


# --- sanity: the pins this resync moves, with byte-identical content ---
for o in (50694, 51048, 52772, 52987, 19973, 52937, 38269):
    print(f"  pin {o} -> {map1(o)}  {OLD[o-1][:60]!r}")
assert map1(52937) == 53012 and map1(38269) == 38269

NOTE = ("# v526 E4 resync: index.html net +105 lines; pins remapped via difflib, "
        "content verified pure drift; see qa526_E4/resync526e4.py.")
PAT = re.compile(r"(ls\[|lines\(\)\[|lines\[|idx_lines\[)(\d+)(\])"
                 r"|(line_has\(|line\(|DEF_LINE = |WRAPPER_LINE = )(\d+)")
SHIFT_SUMMARY = ("39447 之前唔郁；39448–43134 各 +53～+59；43136–54516 各 +75；"
                 "54517 起各 +98～+105")


def apply_table(path, table):
    """Single-scan dict replacement: one regex pass, longest key first; every key must
    occur exactly once (fail closed on overlap/ambiguity instead of chained re.sub)."""
    src = open(os.path.join(ROOT, path), encoding="utf-8").read()
    for k in table:
        c = src.count(k)
        assert c == 1, f"{path}: key occurs {c}x, not 1x: {k[:70]!r}"
    alt = re.compile("|".join(re.escape(k) for k in sorted(table, key=len, reverse=True)))
    src2 = alt.sub(lambda m: table[m.group(0)], src)
    return src2


def remap_set_numbers(body):
    table = {}
    for x in re.findall(r"\d+", body):
        table[int(x)] = map1(int(x))
    out = re.sub(r"\d+", lambda m: str(table[int(m.group(0))]), body)
    for old, new in sorted(table.items()):
        if old != new:
            print(f"    set pin {old} -> {new}")
    return out


FILES = ["tests/test_gift185_static.py", "tests/test_tang171_static.py",
         "tests/test_tang173_static.py", "tests/test_rom176_static.py",
         "tests/test_travel114_static.py"]

TABLES = {
    "tests/test_gift185_static.py": {
        "總行數 58461（": "總行數 58566（",
        "＋v526 E3 +110）": "＋v526 E3 +110＋v526 E4 +105）",
        "html.count(\"\\n\") == 58461": "html.count(\"\\n\") == 58566",
        "# v525 C1 resync：index.html 淨 +73 行，總行數 57616→57689，內容逐字核實純漂移":
            "# v526 E4 resync：index.html 淨 +105 行，總行數 58461→58566，內容逐字核實純漂移",
    },
    "tests/test_tang171_static.py": {
        "總行數 58461（": "總行數 58566（",
        "＋v526 E3 +110）": "＋v526 E3 +110＋v526 E4 +105）",
        "src.count('\\n') == 58461": "src.count('\\n') == 58566",
        "# v525 C1 resync：index.html 淨 +73 行，總行數 57616→57689":
            "# v526 E4 resync：index.html 淨 +105 行，總行數 58461→58566",
        "openLoc DEF 行 52937（": "openLoc DEF 行 53012（",
        "＋v526 E3 +48，travel114 釘行）": "＋v526 E3 +48＋v526 E4 +75，travel114 釘行）",
        "# v525 C1 resync：openLoc DEF 52245→52314（difflib 映射，內容逐字相同，純漂移）":
            "# v526 E4 resync：openLoc DEF 52937→53012（difflib 映射，內容逐字相同，純漂移）",
    },
    "tests/test_tang173_static.py": {
        "總行數 58461（": "總行數 58566（",
        "＋v526 E3 +110）": "＋v526 E3 +110＋v526 E4 +105）",
        "src.count('\\n') == 58461": "src.count('\\n') == 58566",
        "# v525 C1 resync：index.html 淨 +73 行，總行數 57616→57689":
            "# v526 E4 resync：index.html 淨 +105 行，總行數 58461→58566",
        "openLoc DEF 行 52937（": "openLoc DEF 行 53012（",
        "＋v526 E3 +48，travel114 釘行）": "＋v526 E3 +48＋v526 E4 +75，travel114 釘行）",
        "# v525 C1 resync：openLoc DEF 52245→52314（difflib 映射，內容逐字相同，純漂移）":
            "# v526 E4 resync：openLoc DEF 52937→53012（difflib 映射，內容逐字相同，純漂移）",
    },
    "tests/test_rom176_static.py": {
        "# v525 C1 resync：50014→50083（＋69，difflib 映射，內容逐字相同，純漂移）":
            "# v526 E4 resync：50694→50769（＋75，difflib 映射，內容逐字相同，純漂移）",
        "# v525 C1 resync：50368→50437（＋69）":
            "# v526 E4 resync：51048→51123（＋75）",
        "# v525 C1 resync：52080→52149（＋69）":
            "# v526 E4 resync：52772→52847（＋75）",
        "# v525 C1 resync：52291→52360（＋69）":
            "# v526 E4 resync：52987→53062（＋75）",
    },
    "tests/test_newspaper214_award_static.py": {
        "'陳偉翔的名字第一次出現' in venue":
            "'陳偉翔的名字出現在典禮側記上' in venue  # v526 E4：press dek 改通用寫法，唔寫「第一次」",
    },
    "tests/test_newspaper214_award_logic.js": {
        'dek: "星河金碟夜結束，陳偉翔的名字第一次出現在典禮側記上。"':
            'dek: "星河金碟夜結束，陳偉翔的名字出現在典禮側記上。",  // v526 E4：跟 live press dek 改通用寫法',
        'cleanedNew.dek.indexOf("陳偉翔的名字第一次出現")':
            'cleanedNew.dek.indexOf("陳偉翔的名字出現在典禮側記上")',
    },
}

APPLY = "--apply" in sys.argv
for path in FILES + ["tests/test_newspaper214_award_static.py",
                     "tests/test_newspaper214_award_logic.js"]:
    src = open(os.path.join(ROOT, path), encoding="utf-8").read()
    # 1) line-number pins, single regex pass with dict lookup.
    #    History comments (lines starting with #) are NOT pins: they record past
    #    mappings (e.g. "lines[48990]→[47084]") and must stay verbatim -- the v160
    #    lesson: a blind PAT pass would rewrite history into wrong numbers.
    def sub(m):
        if m.group(1):
            old = int(m.group(2))
            new = map0(old)
            if old != new:
                print(f"  {path}: pin {old} -> {new}")
            return f"{m.group(1)}{new}{m.group(3)}"
        old = int(m.group(5))
        new = map1(old)
        if old != new:
            print(f"  {path}: pin {old} -> {new}")
        return f"{m.group(4)}{new}"
    src2 = "\n".join(PAT.sub(sub, ln) if not ln.lstrip().startswith("#") else ln
                     for ln in src.split("\n"))
    # 2) COUNT/FREE sets (travel114 only)
    for name in ("COUNT_LINES", "FREE_LINES"):
        m = re.search(name + r" = \{([^}]*)\}", src2)
        if m:
            print(f"  {path}: remapping {name}")
            body = remap_set_numbers(m.group(1))
            src2 = src2[:m.start(1)] + body + src2[m.end(1):]
    # 3) ledger / name / condition / comment table, single scan
    table = TABLES.get(path, {})
    if table:
        for k in table:
            assert src2.count(k) == 1, f"{path}: table key occurs {src2.count(k)}x: {k[:70]!r}"
        alt = re.compile("|".join(re.escape(k) for k in sorted(table, key=len, reverse=True)))
        src2 = alt.sub(lambda m: table[m.group(0)], src2)
        print(f"  {path}: applied {len(table)} table edits")
    # 4) travel114 trailing comments (line-targeted, whole comment replaced)
    if path == "tests/test_travel114_static.py":
        lines = src2.split("\n")
        for i, ln in enumerate(lines):
            if ln.startswith("COUNT_LINES = {") or ln.startswith("FREE_LINES = {"):
                lines[i] = ln.split("  #")[0] + ("  # v526 E4 resync：difflib 映射，內容逐字相同，純漂移（"
                                                + SHIFT_SUMMARY + "）")
            elif ln.startswith("DEF_LINE = "):
                lines[i] = ln.split("  #")[0] + ("  # v526 E4 resync：difflib 映射 52937→53012"
                                                 "（＋75），內容逐字相同，純漂移")
        src2 = "\n".join(lines)
    # 5) prepend resync note (drift files only)
    if path in FILES:
        assert not src2.split("\n")[0].startswith("# v526 E4 resync"), path
        src2 = NOTE + "\n" + src2
    if src2 != src:
        print("patched", path)
        if APPLY:
            open(os.path.join(ROOT, path), "w", encoding="utf-8").write(src2)
    else:
        print("no change", path)
print("RESYNC526E4 DONE" + (" (applied)" if APPLY else " (dry run)"))
