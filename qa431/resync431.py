#!/usr/bin/env python3
"""v431 UI33 resync: index.html net +25 lines (54009->54034). Line pins via difflib; text pins updated for intentional v431 copy changes."""
import difflib, os, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = subprocess.run(["git","show","HEAD:index.html"],cwd=ROOT,capture_output=True,text=True).stdout.split("\n")
NEW = open(os.path.join(ROOT,"index.html"),encoding="utf-8").read().split("\n")
assert len(OLD)-1 == 54009, len(OLD)-1
assert len(NEW)-1 == 54034, len(NEW)-1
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
NOTE = "# v431 UI33 resync：index.html 淨 +25 行（54009→54034）；行號釘按 difflib 映射重寫，內容逐字核實純漂移；文字釘跟 v431 文案更新；見 qa431/resync431.py。"
def patch(path, subs, note=True):
    src = read(path); seen=set()
    for old,new,n in subs:
        if old in seen: continue
        seen.add(old)
        c = src.count(old)
        if c==0 and new in src: continue
        assert c==n, f"{path}: {old[:60]!r} count={c} expect={n}"
        src = src.replace(old,new)
    if note and not src.split("\n")[0].startswith("# v431 UI33 resync"):
        lines=src.split("\n"); lines.insert(0,NOTE); src="\n".join(lines)
    write(path,src); print(f"patched {path}")
for p in ["tests/test_gift185_static.py","tests/test_tang171_static.py","tests/test_tang173_static.py"]:
    src=read(p)
    subs=[("54009","54034",src.count("54009")), ("＋v430 +12）","＋v430 +12＋v431 +25）",src.count("＋v430 +12）"))]
    patch(p,subs)
def repins(path, pattern, fn):
    src=read(path)
    src2=re.sub(pattern, lambda m: fn(int(m.group(1))), src)
    if src2!=src: write(path,src2); print(f"repinned {path}")
for p in ["tests/test_tang171_static.py","tests/test_tang173_static.py"]:
    repins(p, r"lines\[(\d+)\]", lambda n: f"lines[{map0(n)}]")
    repins(p, r"\b(45818)\b", lambda n: str(map1(n)))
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
# text pins
COST_OLD = "提交報名即用去 1 日，能否獲聘視乎試鏡結果。"
COST_NEW = '提交報名即<b class=\\"cost-day431\\">用去 1 日</b>，能否獲聘視乎試鏡結果。'
for p in ["tests/test_v425_static.py","tests/test_s30text115_static.py","tests/test_qa101_static.py","tests/test_aud91_static.py"]:
    src=read(p); patch(p,[(COST_OLD, COST_NEW, src.count(COST_OLD))])
src=read("tests/test_book145_logic.js"); patch("tests/test_book145_logic.js",[("行程已定，下週一回家結算後再排。","下週一回家結算後，再排下週行程。",src.count("行程已定，下週一回家結算後再排。"))],note=False)
src=read("tests/test_v400_static.py"); patch("tests/test_v400_static.py",[('本週外出機會剩" + n423 + "日','本週外出機會剩 " + n423 + " 日',1)])
src=read("tests/test_v400_logic.js"); patch("tests/test_v400_logic.js",[("本週外出機會剩3日","本週外出機會剩 3 日",src.count("本週外出機會剩3日"))],note=False)
for p in ["tests/test_venue99_static.py","tests/test_ui137_map_static.py"]:
    src=read(p); patch(p,[(">金禧大酒店</div>",'>金禧大酒店<span class="venue-sub431">頒獎禮會場</span></div>',src.count(">金禧大酒店</div>"))])
src=read("tests/test_v155_static.py"); patch("tests/test_v155_static.py",[('>金禧大酒店</div>','>金禧大酒店<span class="venue-sub431">頒獎禮會場</span></div>',src.count(">金禧大酒店</div>"))])
print("DONE")
