#!/usr/bin/env python3
"""v443 UI44 resync: index.html net +38 lines (54568->54606). Line pins via difflib."""
import difflib, os, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git","show","HEAD:index.html"],cwd=ROOT,capture_output=True,text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT,"index.html"),encoding="utf-8").read().split("\n")
assert len(OLD)-1 == 54568, len(OLD)-1
assert len(NEW)-1 == 54606, len(NEW)-1
_sm = difflib.SequenceMatcher(a=OLD,b=NEW,autojunk=False)
_map = {}
for _tag,_i1,_i2,_j1,_j2 in _sm.get_opcodes():
    if _tag=="equal":
        for _k in range(_i2-_i1): _map[_i1+_k]=_j1+_k
def map0(i):
    assert i in _map, f"index {i} not in equal map"
    j=_map[i]; assert OLD[i]==NEW[j], f"content mismatch {i}->{j}"; return j
def map1(n): return map0(n-1)+1
def read(p):
    with open(os.path.join(ROOT,p),encoding="utf-8") as f: return f.read()
def write(p,src):
    with open(os.path.join(ROOT,p),"w",encoding="utf-8") as f: f.write(src)
NOTE = "# v443 UI44 resync：index.html 淨 +38 行（54568→54606）；行號釘按 difflib 映射重寫，內容逐字核實純漂移；見 qa443/resync443.py。"
def patch(path, subs, note=True):
    src = read(path); seen=set()
    for old,new,n in subs:
        if old in seen: continue
        seen.add(old)
        c = src.count(old)
        if c==0 and new in src: continue
        assert c==n, f"{path}: {old[:60]!r} count={c} expect={n}"
        src = src.replace(old,new)
    if note and not src.split("\n")[0].startswith("# v443 UI44 resync"):
        lines=src.split("\n"); lines.insert(0,NOTE); src="\n".join(lines)
    write(path,src); print(f"patched {path}")
for p in ["tests/test_gift185_static.py","tests/test_tang171_static.py","tests/test_tang173_static.py"]:
    src=read(p)
    subs=[("html.count('\\n') == 54568","html.count('\\n') == 54606",src.count("html.count('\\n') == 54568")), ("＋v442 +102）","＋v442 +102＋v443 +38）",src.count("＋v442 +102）"))]
    patch(p,subs)
def repins(path, pattern, fn):
    src=read(path)
    src2=re.sub(pattern, lambda m: fn(int(m.group(1))), src)
    if src2!=src: write(path,src2); print(f"repinned {path}")
for p in ["tests/test_tang171_static.py","tests/test_tang173_static.py"]:
    repins(p, r"lines\[(\d+)\]", lambda n: f"lines[{map0(n)}]")
repins("tests/test_tang152_static.py", r"lines\(\)\[(\d+)\]", lambda n: f"lines()[{map0(n)}]")
repins("tests/test_rom159_static.py", r"line_has\((\d+),", lambda n: f"line_has({map1(n)},")
repins("tests/test_rom176_static.py", r"(?<![\w])line\((\d+)\)", lambda n: f"line({map1(n)})")
# travel114：FREE／COUNT 清單含尾註解行，舊 regex 只改裸數字會漏；v443 改用 block 全映射
# （FREE_LINES／COUNT_LINES 內所有行首數字＋DEF_LINE／WRAPPER_LINE，difflib 逐字核實）。
# rom159 全佳行 idx_lines[31192]->[31206]、tang171/173 src.count 54568->54595 亦係手動補，
# 見 NOTES_V20A443_UI44.md。
src=read("tests/test_travel114_static.py")
def _remap_block(src, name):
    m=re.search(name+r" = \{.*?\n\}", src, re.S); blk=m.group(0)
    blk2=re.sub(r"(?m)^(\s*)(\d+)(,)", lambda mm: mm.group(1)+str(map1(int(mm.group(2))))+mm.group(3), blk)
    return src.replace(blk, blk2)
src2=_remap_block(src,"FREE_LINES"); src2=_remap_block(src2,"COUNT_LINES")
for _var in ["DEF_LINE","WRAPPER_LINE"]:
    _m=re.search(_var+r" = (\d+)", src2)
    if _m: src2=src2.replace(_m.group(0), f"{_var} = {map1(int(_m.group(1)))}")
if src2!=src: write("tests/test_travel114_static.py",src2); print("repinned travel114")
src=read("tests/test_text125_static.py")
src2=re.sub(r"ls\[(\d+)\]", lambda m: f"ls[{map0(int(m.group(1)))}]", src)
src2=re.sub(r"第 (\d+) 行", lambda m: f"第 {map0(int(m.group(1))-1)+1} 行", src2)
if src2!=src: write("tests/test_text125_static.py",src2); print("repinned text125")
print("DONE")
# v434 manual repins: travel114 commented FREE entries + DEF/WRAPPER, rom159 idx_lines[30740]->30749 (difflib verified).
