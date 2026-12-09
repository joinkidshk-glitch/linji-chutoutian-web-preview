#!/usr/bin/env python3
"""v524 A resync：index.html 56965 -> 56903（淨 -62；刪教學舞台/舊開局橫圖、加示範入卡+全屏 CSS）。
全部 operative 釘 difflib equal 映射、逐處斷言舊新行逐字相同；單次掃描 dict 查表寫檔。
歷史標籤唔郁。唔可重跑。"""
import difflib, os, re, subprocess
ROOT="/home/hatch/workspace/linji-work524"
OLD=subprocess.run(["git","show","77fd3ad6:index.html"],cwd=ROOT,capture_output=True,text=True,check=True).stdout.split("\n")
NEW=open(os.path.join(ROOT,"index.html"),encoding="utf-8").read().split("\n")
print("old",len(OLD)-1,"new",len(NEW)-1,"net",len(NEW)-len(OLD)); assert len(OLD)-1==56965 and len(NEW)-1==56903
sm=difflib.SequenceMatcher(a=OLD,b=NEW,autojunk=False); _map={}
for tag,i1,i2,j1,j2 in sm.get_opcodes():
 if tag=="equal":
  for k in range(i2-i1): _map[i1+k]=j1+k
def map0(o):
 n=_map.get(o); assert n is not None,f"0-based {o} no map: {OLD[o][:120]!r}"; assert OLD[o]==NEW[n],f"{o}->{n} 內容唔同"; return n
def map1(o): return map0(o-1)+1
NOTE="# v524 A resync：index.html 淨 -62 行（56965→56903，教學示範入卡＋開局全屏、刪舊舞台/橫圖）；釘行 difflib 映射，內容逐字核實純漂移；見 qa524/resync524a.py。"
def patch(name,mapping):
 p=os.path.join(ROOT,"tests",name); t=open(p,encoding="utf-8").read()
 for old,(new,want) in mapping.items(): assert t.count(old)==want,(name,old,t.count(old),want)
 toks=list(mapping)
 for a in toks:
  for b in toks: assert a==b or a not in b,(name,a,b)
 pat=re.compile("|".join(re.escape(x) for x in sorted(toks,key=len,reverse=True)))
 t=pat.sub(lambda m:mapping[m.group(0)][0],t); open(p,"w",encoding="utf-8").write(NOTE+"\n"+t); print(name,{k:v[0] for k,v in mapping.items() if len(k)<50})
CHAIN={"＋v523 +10）":("＋v523 +10＋v524A -62）",1),"== 56965":("== 56903",1)}
patch("test_gift185_static.py",dict(CHAIN))
patch("test_tang171_static.py",dict(CHAIN)|{"lines[51532]":(f"lines[{map0(51532)}]",1)})
# tang173 lines[5512] operative 8? count exact incl comments? check
t173=open(ROOT+"/tests/test_tang173_static.py",encoding="utf-8").read(); c5512=t173.count("lines[5512]"); print("5512 count",c5512,"->",map0(5512))
patch("test_tang173_static.py",dict(CHAIN)|{"lines[51532]":(f"lines[{map0(51532)}]",1),"lines[5512]":(f"lines[{map0(5512)}]",c5512)})
patch("test_rom159_static.py",{f"line_has({o},":(f"line_has({map1(o)},",1) for o in (33222,12391,34148,14807,19770,34003)}|{"idx_lines[33249]":(f"idx_lines[{map0(33249)}]",1)})
# rom176 line(19768) twice
m={f"line({o})":(f"line({map1(o)})",2 if o==19768 else 1) for o in (10534,19768,49313,49672,51386,51578)}
patch("test_rom176_static.py",m)
patch("test_tang152_static.py",{f"lines()[{o}]":(f"lines()[{map0(o)}]",1) for o in (19697,19822)})
patch("test_text125_static.py",{f"ls[{o}]":(f"ls[{map0(o)}]",1) for o in (15394,15536,21636)})
t=open(ROOT+"/tests/test_travel114_static.py",encoding="utf-8").read()
FREE=[int(v) for v in re.search(r"FREE_LINES = \{([^}]*)\}",t).group(1).split(",")]
COUNT=[int(v) for v in re.search(r"COUNT_LINES = \{([^}]*)\}",t).group(1).split(",")]
FLAGS=("travelFree:true","encDone:true","forceRestore:true","wf4Done:true")
FN=[map1(v) for v in FREE]; CN=[map1(v) for v in COUNT]
for n in FN: assert any(f in NEW[n-1] for f in FLAGS),n
for n in CN: assert not any(f in NEW[n-1] for f in FLAGS),n
patch("test_travel114_static.py",{
 "FREE_LINES = {"+", ".join(str(v) for v in FREE)+"}":("FREE_LINES = {"+", ".join(str(v) for v in sorted(FN))+"}",1),
 "COUNT_LINES = {"+", ".join(str(v) for v in COUNT)+"}":("COUNT_LINES = {"+", ".join(str(v) for v in sorted(CN))+"}",1),
 "DEF_LINE = 51533":(f"DEF_LINE = {map1(51533)}",1),
 "WRAPPER_LINE = 37236":(f"WRAPPER_LINE = {map1(37236)}",1)})
print("RESYNC524A OK")
