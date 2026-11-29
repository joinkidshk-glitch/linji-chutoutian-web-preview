#!/usr/bin/env python3
"""v433 UI34 resync: index.html net +66 lines (54053->54119). Line pins via difflib; button-count pin 111->112 (new map-confirm-plan433 template)."""
import difflib, os, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git","show","HEAD:index.html"],cwd=ROOT,capture_output=True,text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT,"index.html"),encoding="utf-8").read().split("\n")
assert len(OLD)-1 == 54053, len(OLD)-1
assert len(NEW)-1 == 54119, len(NEW)-1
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
NOTE = "# v433 UI34 resync：index.html 淨 +66 行（54053→54119）；行號釘按 difflib 映射重寫，內容逐字核實純漂移；見 qa433/resync433.py。"
def patch(path, subs, note=True):
    src = read(path); seen=set()
    for old,new,n in subs:
        if old in seen: continue
        seen.add(old)
        c = src.count(old)
        if c==0 and new in src: continue
        assert c==n, f"{path}: {old[:60]!r} count={c} expect={n}"
        src = src.replace(old,new)
    if note and not src.split("\n")[0].startswith("# v433 UI34 resync"):
        lines=src.split("\n"); lines.insert(0,NOTE); src="\n".join(lines)
    write(path,src); print(f"patched {path}")
for p in ["tests/test_gift185_static.py","tests/test_tang171_static.py","tests/test_tang173_static.py"]:
    src=read(p)
    subs=[("54053","54119",src.count("54053")), ("＋v432 +19）","＋v432 +19＋v433 +66）",src.count("＋v432 +19）"))]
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
src=read("tests/test_travel114_static.py")
src2=re.sub(r"^    (\d+)(,?)$", lambda m: f"    {map1(int(m.group(1)))}{m.group(2)}", src, flags=re.M)
if src2!=src: write("tests/test_travel114_static.py",src2); print("repinned travel114")
src=read("tests/test_text125_static.py")
src2=re.sub(r"ls\[(\d+)\]", lambda m: f"ls[{map0(int(m.group(1)))}]", src)
src2=re.sub(r"第 (\d+) 行", lambda m: f"第 {map0(int(m.group(1))-1)+1} 行", src2)
if src2!=src: write("tests/test_text125_static.py",src2); print("repinned text125")
# button count pin: v433 adds map-confirm-plan433 template (+1 static <button)
for p in ["tests/test_v396_static.py","tests/test_v397_static.py","tests/test_v398_static.py"]:
    src=read(p)
    patch(p,[('src.count("<button") == 111','src.count("<button") == 112',src.count('src.count("<button") == 111'))])
print("DONE")
# v433 manual repins (commented FREE entries + DEF/WRAPPER + rom159 全佳行):
# travel114 FREE commented lines mapped via difflib (8999->9003, 9000->9004, others single-scan);
# DEF_LINE 48757->48807, WRAPPER_LINE 34648->34671; rom159 idx_lines[30718]->idx_lines[30740].
