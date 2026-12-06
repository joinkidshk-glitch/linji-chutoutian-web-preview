# v501 resync: index.html net +6 lines (CSS insert at old L9834); all pins after insertion shift +6.
# Single-pass dict lookup per file; content at new lines verified before writing.
import re, sys
ROOT = "/home/hatch/workspace/linji-work501"
idx = open(ROOT + "/index.html", encoding="utf-8").read().split("\n")

def verify(pairs):
    # pairs: (new_line_1based_or_index, fragment, zero_based)
    for n, frag, zb in pairs:
        line = idx[n] if zb else idx[n - 1]
        assert frag in line, f"verify fail line {n}: {line[:120]!r} lacks {frag!r}"

def patch(path, mapping, verify_pairs):
    verify(verify_pairs)
    src = open(path, encoding="utf-8").read()
    def sub(m):
        n = int(m.group(1))
        return m.group(0).replace(m.group(1), str(mapping[n])) if n in mapping else m.group(0)
    for pat in mapping["_patterns"]:
        src = re.sub(pat, sub, src)
    open(path, "w", encoding="utf-8").write(src)
    print("patched", path)

# rom159: line_has(N, ...) 1-based
patch(ROOT + "/tests/test_rom159_static.py",
      {"_patterns": [r"line_has\((\d+),", r"idx_lines\[(\d+)\]"],
       32912: 32918, 12229: 12235, 33838: 33844, 14645: 14651, 19527: 19533, 33693: 33699, 32939: 32945},
      [(32918, "v20a159 ROM159 Phase 1", False), (12235, "rom159GainAllowed(k)", False),
       (33844, "COMMIT48_NODES.CMT_lan_commit", False), (14651, "rom159PrepareNode(node)", False),
       (19533, "rom159ApplyGiftOverrides()", False), (33699, "function rom159SoMeetGate", False),
       (32945, "查實", True)])

# rom176: line(N) 1-based
patch(ROOT + "/tests/test_rom176_static.py",
      {"_patterns": [r"\bline\((\d+)\)"],
       10371: 10377, 19525: 19531, 49001: 49007, 49360: 49366, 51074: 51080, 51266: 51272},
      [(10377, 'lan:{ id:"lan"', False), (19531, "rom176ApplyGiftOverrides()", False),
       (49007, "v20a176 ROM176", False), (49366, "function rom176ApplyGiftOverrides()", False),
       (51080, "function addLocTalkGiftActs", False), (51272, "rom176TryIntercept(id)", False)])

# tang152: lines()[N] 0-based
patch(ROOT + "/tests/test_tang152_static.py",
      {"_patterns": [r"lines\(\)\[(\d+)\]"], 19454: 19460, 19579: 19585},
      [(19460, "function normaliseTangStub152(pack){", True), (19585, "try{ normaliseTangStub152(rom2);", True)])

# text125: ls[N] 0-based
patch(ROOT + "/tests/test_text125_static.py",
      {"_patterns": [r"\bls\[(\d+)\]"], 15232: 15238, 15374: 15380, 21390: 21396},
      [(15238, "Array.isArray(b.lines)", True), (15380, "Array.isArray(b.lines)", True),
       (21396, 'if(typeof b.text === "string"', True)])

# travel114: FREE_LINES set, all >9833 shift +6
src = open(ROOT + "/tests/test_travel114_static.py", encoding="utf-8").read()
m = re.search(r"FREE_LINES = \{([^}]*)\}", src)
nums = [int(x) for x in m.group(1).split(",")]
newnums = [n + 6 for n in nums]
for n in newnums:
    assert "travelFree:true" in idx[n - 1] or "openLoc" in idx[n - 1], f"travel114 line {n}: {idx[n-1][:120]!r}"
src = src[:m.start(1)] + ", ".join(str(n) for n in newnums) + src[m.end(1):]
open(ROOT + "/tests/test_travel114_static.py", "w", encoding="utf-8").write(src)
print("patched travel114", len(newnums))

# total line counts + openLoc DEF pin
for f in ("test_gift185_static.py", "test_tang171_static.py", "test_tang173_static.py"):
    p = ROOT + "/tests/" + f
    src = open(p, encoding="utf-8").read()
    assert "56639" in src, f
    src = src.replace("56639", "56645")
    src = src.replace("＋v498 +42）", "＋v498 +42＋v501 +6）")
    src = src.replace("lines[51220]", "lines[51226]")
    open(p, "w", encoding="utf-8").write(src)
    print("patched", f)
assert "function openLoc(id, opts){" in idx[51226]
print("RESYNC501 OK")
