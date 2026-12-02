#!/usr/bin/env python3
"""v462 UI61 resync: index.html net +7 lines (55021->55028).
Line pins rewritten by difflib mapping, content verified; ok() names' L numbers are historical labels, untouched.
Usage: python3 qa462/resync462.py (OLD from HEAD=v461)."""
import difflib, os, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git","show","HEAD:index.html"],cwd=ROOT,capture_output=True,text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT,"index.html"),encoding="utf-8").read().split("\n")
assert len(OLD)-1 == 55021, len(OLD)-1
assert len(NEW)-1 == 55028, len(NEW)-1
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
NOTE = "# v462 UI61 resync：index.html 淨 +7 行（55021→55028）；行號釘按 difflib 映射重寫，內容逐字核實純漂移；文字釘跟 v462 文案更新；見 qa462/resync462.py。"
def patch(path, subs):
    src = read(path); seen=set()
    for old,new,n in subs:
        if old in seen: continue
        seen.add(old)
        c = src.count(old)
        if c==0 and new in src: continue
        assert c==n, f"{path}: {old[:60]!r} count={c} expect={n}"
        src = src.replace(old,new)
    if not src.split("\n")[0].startswith("# v462 UI61 resync"):
        lines=src.split("\n"); lines.insert(0,NOTE); src="\n".join(lines)
    write(path,src); print(f"patched {path}")
# total-lines chain
for p in ["tests/test_gift185_static.py","tests/test_tang171_static.py","tests/test_tang173_static.py"]:
    src=read(p)
    subs=[("== 55021","== 55028",src.count("== 55021")), ("＋v452 +2）","＋v452 +2＋v462 +7）",src.count("＋v452 +2）"))]
    patch(p,subs)
# openLoc DEF pins (single-pass to avoid chain collisions)
for p in ["tests/test_tang171_static.py","tests/test_tang173_static.py"]:
    src=read(p)
    src2=re.sub(r"lines\[(\d+)\]", lambda m: f"lines[{map0(int(m.group(1)))}]", src)
    if src2!=src:
        if not src2.split("\n")[0].startswith("# v462 UI61 resync"):
            lines=src2.split("\n"); lines.insert(0,NOTE); src2="\n".join(lines)
        write(p,src2); print(f"patched {p}")
# tang152 lines()[N]
src=read("tests/test_tang152_static.py"); subs=[]
for m in re.finditer(r"lines\(\)\[(\d+)\]", src):
    n=int(m.group(1)); subs.append((f"lines()[{n}]", f"lines()[{map0(n)}]", 1))
patch("tests/test_tang152_static.py", subs)
# rom159 line_has(N,
src=read("tests/test_rom159_static.py"); subs=[]
for m in re.finditer(r"line_has\((\d+),", src):
    n=int(m.group(1)); subs.append((f"line_has({n},", f"line_has({map1(n)},", 1))
patch("tests/test_rom159_static.py", subs)
# rom176 line(N)
src=read("tests/test_rom176_static.py"); subs=[]
for m in re.finditer(r"(?<![\w])line\((\d+)\)", src):
    n=int(m.group(1)); subs.append((f"line({n})", f"line({map1(n)})", src.count(f"line({n})")))
patch("tests/test_rom176_static.py", subs)
# travel114 number sets
src=read("tests/test_travel114_static.py"); subs=[]
for m in re.finditer(r"^    (\d+),", src, re.M):
    n=int(m.group(1)); subs.append((f"    {n},", f"    {map1(n)},", 1))
for m in re.finditer(r"^    (\d+)$", src, re.M):
    n=int(m.group(1)); subs.append((f"    {n}\n", f"    {map1(n)}\n", 1))
patch("tests/test_travel114_static.py", subs)
# text125 ls[N] + labels
src=read("tests/test_text125_static.py"); subs=[]
for m in re.finditer(r"ls\[(\d+)\]", src):
    n=int(m.group(1)); subs.append((f"ls[{n}]", f"ls[{map0(n)}]", src.count(f"ls[{n}]")))
    subs.append((f"第 {n+1} 行", f"第 {map0(n)+1} 行", src.count(f"第 {n+1} 行")))
patch("tests/test_text125_static.py", subs)
print("resync462 done")
