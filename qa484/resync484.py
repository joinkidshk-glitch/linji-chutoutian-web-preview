#!/usr/bin/env python3
"""v484 resync: index.html net +7 lines (UI484 CSS/wording); pins remapped via difflib, content verified pure drift. v155 venue color expectation updated (#43301c -> #35271F, intentional darkening)."""
import difflib, os, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git","show","HEAD:index.html"],cwd=ROOT,capture_output=True,text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT,"index.html"),encoding="utf-8").read().split("\n")
assert len(NEW)-len(OLD)==7,(len(OLD),len(NEW))
_sm=difflib.SequenceMatcher(a=OLD,b=NEW,autojunk=False)
_map={}
for tag,i1,i2,j1,j2 in _sm.get_opcodes():
    if tag=="equal":
        for k in range(i2-i1): _map[i1+k]=j1+k
def map0(o):
    n=_map.get(o); assert n is not None and OLD[o]==NEW[n], f"line0 {o} drift-verify fail"
    return n
def map1(o): return map0(o-1)+1
NOTE="# v484 resync: index.html net +7 lines (UI484); pins remapped via difflib, content verified pure drift; see qa484/resync484.py."
FILES=["tests/test_text125_static.py","tests/test_gift185_static.py","tests/test_rom159_static.py","tests/test_rom176_static.py","tests/test_tang152_static.py","tests/test_tang171_static.py","tests/test_tang173_static.py","tests/test_travel114_static.py","tests/test_v155_static.py"]
PAT=re.compile(r"(ls\[|lines\(\)\[|lines\[|idx_lines\[)(\d+)(\])|(line_has\(|line\(|DEF_LINE = |WRAPPER_LINE = )(\d+)")
for path in FILES:
    src=open(os.path.join(ROOT,path),encoding="utf-8").read()
    if src.split("\n")[0].startswith("# v484 resync"): print("skip",path); continue
    def sub(m):
        if m.group(1): return f"{m.group(1)}{map0(int(m.group(2)))}{m.group(3)}"
        return f"{m.group(4)}{map1(int(m.group(5)))}"
    src2=PAT.sub(sub,src)
    for name in ("COUNT_LINES","FREE_LINES"):
        m=re.search(name+r" = \{([^}]*)\}",src2)
        if m:
            nums=[int(x) for x in re.findall(r"\d+",m.group(1))]
            table={n:map1(n) for n in nums}
            body=re.sub(r"\d+",lambda mm:str(table[int(mm.group(0))]),m.group(1))
            src2=src2[:m.start(1)]+body+src2[m.end(1):]
    src2=src2.replace("56245","56252")
    if path.endswith("test_v155_static.py"):
        assert "#43301c" in src2
        src2=src2.replace("#43301c","#35271F")
    lines=src2.split("\n"); lines.insert(0,NOTE)
    open(os.path.join(ROOT,path),"w",encoding="utf-8").write("\n".join(lines))
    print("patched",path)
print("RESYNC484 DONE")
