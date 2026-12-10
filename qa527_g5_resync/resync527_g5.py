"""v527 G5 resync: index.html net -10 lines (58738 -> 58728); re-pin the
line-number anchors in the 9 drift-failing static tests via difflib mapping
(baseline HEAD vs work copy), verifying each anchored line is byte-identical
(pure drift) except the one intentional G5 wording change (terms57).

Convention (per qa420/qa526 resyncs): ok() names keep their historical L
labels; only the line-number argument moves; a resync comment records the
old->new mapping. The total-line ledgers gain a "+v527 G5 -10" entry.

Usage: python3 qa527_g5_resync/resync527_g5.py [--apply]
Without --apply it only reports the mapping + verification.
"""
import difflib, subprocess, sys

ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"],
                               text=True).strip()

def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

old_src = subprocess.check_output(["git", "show", "HEAD:index.html"], text=True)
new_src = read(f"{ROOT}/index.html")
old_lines = old_src.split("\n")
new_lines = new_src.split("\n")
print(f"baseline lines: {len(old_lines)}  current lines: {len(new_lines)}  "
      f"net: {len(new_lines) - len(old_lines)}")

sm = difflib.SequenceMatcher(None, old_lines, new_lines, autojunk=False)
mapping = {}  # old 1-based -> new 1-based, for lines inside equal blocks
for a, b, n in sm.get_matching_blocks():
    for i in range(n):
        mapping[a + i + 1] = b + i + 1

def translate(old_no):
    """Return (new_no, status) where status is 'same' | 'mapped' | 'EDITED'."""
    if old_no in mapping:
        new_no = mapping[old_no]
        return new_no, ("same" if new_no == old_no else "mapped")
    return None, "EDITED"

# (test file, old line 1-based, anchor fragment expected on that line)
PINS = [
    ("tests/test_rom159_static.py", 34272, "v20a159 ROM159 Phase 1"),
    ("tests/test_rom159_static.py", 12352, "rom159GainAllowed(k)"),
    ("tests/test_rom159_static.py", 35198, "COMMIT48_NODES.CMT_lan_commit"),
    ("tests/test_rom159_static.py", 14782, "rom159PrepareNode(node)"),
    ("tests/test_rom159_static.py", 20012, "rom159ApplyGiftOverrides()"),
    ("tests/test_rom159_static.py", 35053, "function rom159SoMeetGate"),
    ("tests/test_rom159_static.py", 34300, "查實"),  # 全佳行 idx_lines[34299] (0-based) = line 34300
    ("tests/test_rom176_static.py", 10495, 'lan:{ id:"lan", name:"藍若曦"'),
    ("tests/test_rom176_static.py", 20010, "GIFT_REACT = giftReact"),
    ("tests/test_rom176_static.py", 50875, "/* ===== v20a176 ROM176"),
    ("tests/test_rom176_static.py", 51229, "function rom176ApplyGiftOverrides()"),
    ("tests/test_rom176_static.py", 52953, "function addLocTalkGiftActs(add, L, npcId)"),
    ("tests/test_rom176_static.py", 53168, "rom176TryIntercept(id)"),
    ("tests/test_tang152_static.py", 19876, "function normaliseTangStub152(pack){"),
    ("tests/test_tang152_static.py", 20065, "try{ normaliseTangStub152(rom2);"),
    ("tests/test_text125_static.py", 21921, 'if(typeof b.text === "string" && b.text){'),
]

print("\n-- pin translations --")
bad = []
for fname, old_no, anchor in PINS:
    new_no, status = translate(old_no)
    if new_no is None:
        print(f"{fname} L{old_no}: EDITED LINE (content changed by G5) anchor={anchor[:50]!r}")
        bad.append((fname, old_no, "edited"))
        continue
    same_content = old_lines[old_no - 1] == new_lines[new_no - 1]
    has_anchor = anchor in new_lines[new_no - 1]
    flag = "" if (same_content and has_anchor) else "  <-- MISMATCH"
    if flag:
        bad.append((fname, old_no, "mismatch"))
    print(f"{fname} L{old_no} -> L{new_no} [{status}] content_identical={same_content} anchor_ok={has_anchor}{flag}")

# travel114 FREE_LINES
free = [10726, 10727, 12328, 19396, 19397, 19409, 19410, 19421, 19422, 19517,
        33420, 34874, 34875, 34965, 37358, 37391, 50630, 50767, 50866, 51071,
        51111, 51186, 51188, 51191, 51218, 52027, 52048, 52916, 52998, 53062,
        53063, 53430, 53460, 53497, 53661, 53666, 54874, 56738, 56879, 56880,
        56917, 56918, 56947, 57990]
print("\n-- travel114 FREE_LINES translations --")
new_free = []
for old_no in free:
    new_no, status = translate(old_no)
    if new_no is None:
        print(f"FREE_LINES L{old_no}: EDITED LINE: {old_lines[old_no-1][:80]!r}")
        bad.append(("travel114", old_no, "edited"))
        new_free.append(old_no)
        continue
    same_content = old_lines[old_no - 1] == new_lines[new_no - 1]
    if not same_content:
        print(f"FREE_LINES L{old_no} -> L{new_no}: CONTENT DIFFERS: old={old_lines[old_no-1][:60]!r} new={new_lines[new_no-1][:60]!r}")
        bad.append(("travel114", old_no, "mismatch"))
    new_free.append(new_no)
print("new FREE_LINES =", "{" + ", ".join(str(x) for x in new_free) + "}")

# openLoc DEF line (tang171/173 ledger): find it in both files
def find_def(lines, needle):
    return [i + 1 for i, l in enumerate(lines) if l.startswith(needle)]
print("\n-- openLoc DEF --")
print("baseline:", find_def(old_lines, "function openLoc("))
print("current: ", find_def(new_lines, "function openLoc("))

print("\n-- problems --")
print(bad if bad else "none — all pins are pure drift")
