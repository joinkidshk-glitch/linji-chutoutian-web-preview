#!/usr/bin/env python3
"""v539 resync: index.html 59839 -> 59881 lines (net +42, grant decline).
Pure-drift pins remapped via difflib HEAD->worktree, byte-identical verified."""
import difflib, re, subprocess
ROOT="/home/hatch/workspace/linji-work539"
old=subprocess.check_output(["git","-C",ROOT,"show","HEAD:index.html"],text=True).splitlines()
new=open(ROOT+"/index.html",encoding="utf-8").read().splitlines()
assert len(old)==59839 and len(new)==59881,(len(old),len(new))
sm=difflib.SequenceMatcher(a=old,b=new,autojunk=False)
mapping={}
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=="equal":
        for k in range(i2-i1): mapping[i1+k+1]=j1+k+1
def mp(ln):
    assert ln in mapping,f"pin {ln} not equal"
    assert old[ln-1]==new[mapping[ln]-1]
    return mapping[ln]
HDR="# v539 resync：index.html 淨 +42 行（59839→59881；即派擔正婉拒權）；釘行 difflib 映射、逐字核實純漂移；見 qa539/resync539.py。\n"
def process(name,patterns):
    p=ROOT+"/tests/"+name; src=open(p,encoding="utf-8").read()
    if src.startswith(HDR): print(name,"skip"); return
    for pat,base in patterns:
        def repl(m,base=base):
            n=int(m.group(1))
            if n<10000: return m.group(0)
            nn=mp(n+base)-base
            return m.group(0).replace(str(n),str(nn),1)
        src=re.sub(pat,repl,src)
    open(p,"w",encoding="utf-8").write(HDR+src); print(name,"done")
process("test_rom159_static.py",[(r"line_has\((\d+),",0),(r"idx_lines\[(\d+)\]",1)])
process("test_rom176_static.py",[(r"line\((\d+)\)",0)])
process("test_text125_static.py",[(r"ls\[(\d+)\]",1),(r"第 (\d+) 行",0)])
process("test_tang152_static.py",[(r"lines\(\)\[(\d+)\]",1)])
for name in ("test_gift185_static.py","test_tang171_static.py","test_tang173_static.py"):
    p=ROOT+"/tests/"+name; src=open(p,encoding="utf-8").read()
    if src.startswith(HDR): continue
    src=src.replace("總行數 59839（","總行數 59881（",1)
    src=src.replace("零行數漂移：總行數 59839（","零行數漂移：總行數 59881（",1)
    src=src.replace("＋v538 +13）","＋v538 +13＋v539 +42）",1)
    src=src.replace("== 59839","== 59881",1)
    def repl(m):
        n=int(m.group(1))
        return m.group(0) if n<10000 else f"lines[{mp(n+1)-1}]"
    src=re.sub(r"lines\[(\d+)\]",repl,src)
    open(p,"w",encoding="utf-8").write(HDR+src); print(name,"total/pins")
p=ROOT+"/tests/test_travel114_static.py"; src=open(p,encoding="utf-8").read()
if not src.startswith(HDR):
    def parse(name):
        m=re.search(name+r" = \{([^}]*)\}",src); return [int(x) for x in m.group(1).split(",") if x.strip()]
    for name in ("COUNT_LINES","FREE_LINES"):
        vals=sorted(mp(v) for v in parse(name))
        src=re.sub(name+r" = \{[^}]*\}",lambda m,n=name,v=vals:n+" = {"+", ".join(map(str,v))+"}",src,count=1)
    for name in ("DEF_LINE","WRAPPER_LINE"):
        v=int(re.search(name+r" = (\d+)",src).group(1))
        src=re.sub(name+r" = \d+",lambda m,n=name,v=mp(v):f"{n} = {v}",src,count=1)
    open(p,"w",encoding="utf-8").write(HDR+src); print("travel114 done")
print("resync539 done")
