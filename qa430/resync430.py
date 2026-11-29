#!/usr/bin/env python3
"""v430 UI32 resync: index.html net +12 lines (53997->54009).
Line pins rewritten by difflib mapping, content verified; ok() names' L numbers are historical labels, untouched.
Usage: python3 qa430/resync430.py (OLD from HEAD=v429)."""
import difflib, os, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git","show","HEAD:index.html"],cwd=ROOT,capture_output=True,text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT,"index.html"),encoding="utf-8").read().split("\n")
assert len(OLD)-1 == 53997, len(OLD)-1
assert len(NEW)-1 == 54009, len(NEW)-1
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
NOTE = "# v430 UI32 resync：index.html 淨 +12 行（53997→54009）；行號釘按 difflib 映射重寫，內容逐字核實純漂移；見 qa430/resync430.py。"
def patch(path, subs):
    src = read(path); seen=set()
    for old,new,n in subs:
        if old in seen: continue
        seen.add(old)
        c = src.count(old)
        if c==0 and new in src: continue
        assert c==n, f"{path}: {old[:60]!r} count={c} expect={n}"
        src = src.replace(old,new)
    if not src.split("\n")[0].startswith("# v430 UI32 resync"):
        lines=src.split("\n"); lines.insert(0,NOTE); src="\n".join(lines)
    write(path,src); print(f"patched {path}")
# total-lines chain
for p in ["tests/test_gift185_static.py","tests/test_tang171_static.py","tests/test_tang173_static.py"]:
    src=read(p)
    subs=[("53997","54009",src.count("53997")), ("＋v429 +64）","＋v429 +64＋v430 +12）",src.count("＋v429 +64）"))]
    patch(p,subs)
# openLoc DEF pins
for p in ["tests/test_tang171_static.py","tests/test_tang173_static.py"]:
    src=read(p); subs=[]
    for m in re.finditer(r"lines\[(\d+)\]", src):
        n=int(m.group(1)); subs.append((f"lines[{n}]", f"lines[{map0(n)}]", src.count(f"lines[{n}]")))
    for m in re.finditer(r"\b(45806)\b", src):
        n=int(m.group(1)); subs.append((str(n), str(map1(n)), src.count(str(n))))
    if subs: patch(p,subs)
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
# text pins
patch("tests/test_mask146_static.py",[("background:rgba(0,0,0,.6);z-index:50;display:none;align-items:flex-end;","background:rgba(0,0,0,.55);z-index:50;display:none;align-items:flex-end;",1)])
patch("tests/test_v401_static.py",[("chk('⑤ 合約紙 CSS（「合約」印章）', '.cn-contract401::before' in src and 'content:\"合約\"' in src)","chk('⑤ 合約紙 CSS（印章已刪，區題交代）', '.cn-contract401::before' not in src and '片酬與合約' in src)",1)])
patch("tests/test_v426_static.py",[("and '可報名最高總片酬置頂' in html","and '總片酬最高者置頂' in html",1)])
patch("tests/test_v427_static.py",[("'推介：可報名通告中總片酬最高者置頂' in html","'可報名通告中，總片酬最高者置頂' in html",1)])
patch("tests/test_tang169_static.py",[("'if(!hasUrgent && !hasLocked && groupSet.size <= 1 && !cafeSlip404) return;' in src","'if(!hasUrgent && !hasLocked && groupSet.size <= 1 && !cafeSlip404 && !info.some(it=>it.done))' in src",1)])
patch("tests/test_costume265_static.py",[('"未購入嘅衫可以去花園街成衣店買" in ward_src','"未購入的衣服可到花園街成衣店購買" in ward_src',1)])
print("resync430 done")
