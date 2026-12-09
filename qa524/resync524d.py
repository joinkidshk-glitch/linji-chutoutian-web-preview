#!/usr/bin/env python3
"""v524 D resync：index.html 56914 -> 56733（淨 -181；通告欄直排卡/刪舊三欄推介 CSS/板頭兩行/捲動還原；travel FREE/COUNT 按判準重新盤點）。
全部 operative 釘 difflib equal 映射、逐處斷言舊新行逐字相同；單次掃描 dict 查表寫檔。
歷史標籤唔郁。唔可重跑。"""
import difflib, os, re, subprocess
ROOT="/home/hatch/workspace/linji-work524"
OLD=subprocess.run(["git","show","c7d6d316:index.html"],cwd=ROOT,capture_output=True,text=True,check=True).stdout.split("\n")
NEW=open(os.path.join(ROOT,"index.html"),encoding="utf-8").read().split("\n")
print("old",len(OLD)-1,"new",len(NEW)-1,"net",len(NEW)-len(OLD)); assert len(OLD)-1==56914 and len(NEW)-1==56733
sm=difflib.SequenceMatcher(a=OLD,b=NEW,autojunk=False); _map={}
for tag,i1,i2,j1,j2 in sm.get_opcodes():
 if tag=="equal":
  for k in range(i2-i1): _map[i1+k]=j1+k
def map0(o):
 n=_map.get(o); assert n is not None,f"0-based {o} no map: {OLD[o][:120]!r}"; assert OLD[o]==NEW[n],f"{o}->{n} 內容唔同"; return n
def map1(o): return map0(o-1)+1
NOTE="# v524 D resync：index.html 淨 -181 行（56914→56733，通告欄直排卡/刪舊CSS/板頭兩行/捲動還原）；釘行 difflib 映射逐字核實，travel 呼叫點重新盤點；見 qa524/resync524d.py。"
def read(name): return open(os.path.join(ROOT,"tests",name),encoding="utf-8").read()
def patch(name,mapping):
 p=os.path.join(ROOT,"tests",name); t=read(name)
 mapping={k:v for k,v in mapping.items() if k!=v[0]}
 for old,(new,want) in mapping.items(): assert t.count(old)==want,(name,old,t.count(old),want)
 toks=list(mapping)
 for a in toks:
  for b in toks: assert a==b or a not in b,(name,a,b)
 if toks:
  pat=re.compile("|".join(re.escape(x) for x in sorted(toks,key=len,reverse=True)))
  t=pat.sub(lambda m:mapping[m.group(0)][0],t)
 open(p,"w",encoding="utf-8").write(NOTE+"\n"+t); print(name,{k:v[0] for k,v in mapping.items() if len(k)<60})
CHAIN={"＋v524C -5）":("＋v524C -5＋v524D -181）",1),"== 56914":("== 56733",1)}
patch("test_gift185_static.py",dict(CHAIN))
for name in ("test_tang171_static.py","test_tang173_static.py"):
 t=read(name); m=dict(CHAIN)
 for o in sorted(set(int(x) for x in re.findall(r"'function openLoc\(id, opts\)\{' in lines\[(\d+)\]",t))):
  m[f"lines[{o}]"]=(f"lines[{map0(o)}]",t.count(f"lines[{o}]"))
 if "173" in name:
  for o in sorted(set(int(x) for x in re.findall(r"loc-acts-more171::after' in lines\[(\d+)\]",t))):
   m[f"lines[{o}]"]=(f"lines[{map0(o)}]",t.count(f"lines[{o}]"))
 patch(name,m)
t=read("test_rom159_static.py")
m={f"line_has({o},":(f"line_has({map1(int(o))},",1) for o in re.findall(r"line_has\((\d+),",t)}
for o in re.findall(r"idx_lines\[(\d+)\]",t):
 if int(o)>1000: m[f"idx_lines[{o}]"]=(f"idx_lines[{map0(int(o))}]",t.count(f"idx_lines[{o}]"))
patch("test_rom159_static.py",m)
t=read("test_rom176_static.py")
vals=sorted(set(int(x) for x in re.findall(r"(?<!\w)line\((\d+)\)",t) if int(x)>1000))
patch("test_rom176_static.py",{f"line({o})":(f"line({map1(o)})",t.count(f"line({o})")) for o in vals})
t=read("test_tang152_static.py")
vals=sorted(set(int(x) for x in re.findall(r"lines\(\)\[(\d+)\]",t)))
patch("test_tang152_static.py",{f"lines()[{o}]":(f"lines()[{map0(o)}]",t.count(f"lines()[{o}]")) for o in vals})
t=read("test_text125_static.py")
vals=sorted(set(int(x) for x in re.findall(r"(?<!\w)ls\[(\d+)\]",t) if int(x)>1000))
patch("test_text125_static.py",{f"ls[{o}]":(f"ls[{map0(o)}]",t.count(f"ls[{o}]")) for o in vals})
t=read("test_travel114_static.py")
FREE=[int(v) for v in re.search(r"FREE_LINES = \{([^}]*)\}",t).group(1).split(",")]
COUNT=[int(v) for v in re.search(r"COUNT_LINES = \{([^}]*)\}",t).group(1).split(",")]
FLAGS=("travelFree:true","encDone:true","forceRestore:true","wf4Done:true")
d=int(re.search(r"DEF_LINE = (\d+)",t).group(1)); w=int(re.search(r"WRAPPER_LINE = (\d+)",t).group(1))
dn=map1(d); wn=map1(w)
src="\n".join(NEW)
st=src.find("function runSoftP0Checks(){"); dep=0; jj=src.find("{",st)
for k in range(jj,len(src)):
 if src[k]=="{": dep+=1
 elif src[k]=="}":
  dep-=1
  if dep==0: jj=k; break
TS,TE=src[:st].count("\n")+1,src[:jj].count("\n")+1
FN=[];CN=[]
for ln,line in enumerate(NEW,1):
 if "openLoc(" not in line or ln in (dn,wn) or TS<=ln<=TE or "back176" in line: continue
 (FN if any(f in line for f in FLAGS) else CN).append(ln)
print("travel old",len(FREE),len(COUNT),"new",len(FN),len(CN),dn,wn)
patch("test_travel114_static.py",{
 "FREE_LINES = {"+", ".join(str(v) for v in FREE)+"}":("FREE_LINES = {"+", ".join(str(v) for v in FN)+"}",1),
 "COUNT_LINES = {"+", ".join(str(v) for v in COUNT)+"}":("COUNT_LINES = {"+", ".join(str(v) for v in CN)+"}",1),
 f"DEF_LINE = {d}":(f"DEF_LINE = {dn}",1),
 f"WRAPPER_LINE = {w}":(f"WRAPPER_LINE = {wn}",1)})
print("RESYNC524D OK")
