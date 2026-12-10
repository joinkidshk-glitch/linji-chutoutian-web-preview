#!/usr/bin/env python3
"""v527 G4 resync 補遺（g4b）：第一輪 resync 腳本嘅 pin-pattern 審計漏咗三種形式——
  (a) tang152 `lines()[N]`（function-call 形式）；(b) text125 `ls[N]`（split list index）；
  (c) 計數斷言 `html.count(...)`（reconfirm236 confirmChoice236 呼叫點＋1、rom183
  flag_romance_locked 出現次數＋1——兩處都係 G4 改動本身嘅合法後果，唔係 code 倒退）。
段 shift 同 g4 一致（舊行 1-based）：<=14702 +0；14703–15584 +8；15585–34652 +29；
34653–34974 +60；34975–34976 +67；34977–34981 被替換行；34982–56929 +73；
56930–56933 +95；>=56934 +96。
全部釘先 difflib 映射逐字核實純漂移，先核實晒先寫檔；寫檔用單次掃描 dict 查表。
注意：腳本唔可重跑；中途失敗要還原 tests/ 四檔再重跑一次。
"""
import difflib, os, re, subprocess

ROOT = "/home/hatch/workspace/linji-work527-g4"
OLD = subprocess.run(["git", "show", "38a03f96:index.html"], cwd=ROOT,
                     capture_output=True, text=True, check=True).stdout.split("\n")
NEW = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read().split("\n")
assert len(OLD) - 1 == 58738 and len(NEW) - 1 == 58834

_sm = difflib.SequenceMatcher(a=OLD, b=NEW, autojunk=False)
_map = {}
for tag, i1, i2, j1, j2 in _sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            _map[i1 + k] = j1 + k

def shift(o):
    if o <= 14702: return 0
    if o <= 15584: return 8
    if o <= 34652: return 29
    if o <= 34974: return 60
    if o <= 34976: return 67
    if o <= 34981: raise AssertionError(f"舊 L{o} 係被替換行，唔應有釘")
    if o <= 56929: return 73
    if o <= 56933: return 95
    return 96

def map0(o):
    n = _map.get(o)
    assert n is not None, f"line0 {o} has no difflib map: {OLD[o][:120]!r}"
    assert OLD[o] == NEW[n], f"line0 {o}->{n} 內容唔同（非純漂移）"
    return n

def verify_pin0(old0, frag=None):
    n = map0(old0)
    want = old0 + shift(old0 + 1)
    assert n == want, f"pin0 {old0}: difflib {n} != 段 shift 手算 {want}"
    assert OLD[old0] == NEW[n], f"pin0 {old0}->{n} 內容唔同"
    if frag is not None:
        assert frag in NEW[n], f"pin0 {n} 欠錨點 {frag!r}: {NEW[n][:160]!r}"
    return n

# ---- 預先核實全部釘 ----
TANG152 = [(19875, "function normaliseTangStub152(pack){"),
           (20064, "try{ normaliseTangStub152(rom2);")]
TANG152_NEW = {o: verify_pin0(o, f) for o, f in TANG152}
print("tang152:", TANG152_NEW)

TEXT125 = [(15267, '(typeof b.text === "string" && b.text ? [b.text] : [])'),
           (15424, '(typeof b.text === "string" && b.text ? [b.text] : [])'),
           (21920, 'if(typeof b.text === "string" && b.text){')]
TEXT125_NEW = {o: verify_pin0(o, f) for o, f in TEXT125}
print("text125:", TEXT125_NEW)

# 計數斷言：舊檔→新檔實數核實
old_html = "\n".join(OLD)
new_html = "\n".join(NEW)
assert old_html.count("confirmChoice236(") == 14 and new_html.count("confirmChoice236(") == 15, \
    "confirmChoice236( 舊 14→新 15 唔啱"
assert old_html.count("flag_romance_locked") == 6 and new_html.count("flag_romance_locked") == 7, \
    "flag_romance_locked 舊 6→新 7 唔啱"
print("counts: confirmChoice236( 14->15, flag_romance_locked 6->7")

NOTE = "# v527 G4 resync 補遺：tang152 lines()[N]／text125 ls[N] 釘行按 difflib 映射重寫，內容逐字核實純漂移；reconfirm236 呼叫點 14→15（G4 約會好回應新確認）、rom183 flag_romance_locked 6→7（G4 helper 純讀取）；見 qa527/resync527_g4b.py。"

def patch_single_scan(path, mapping):
    text = open(path, encoding="utf-8").read()
    for old, (_, want) in mapping.items():
        assert text.count(old) == want, f"{path}: {old!r} 出現 {text.count(old)} 次（預期 {want}）"
    toks = list(mapping)
    for a in toks:
        for b in toks:
            assert a == b or a not in b, f"{path}: token 重疊 {a!r} / {b!r}"
    pat = re.compile("|".join(re.escape(t) for t in sorted(toks, key=len, reverse=True)))
    text = pat.sub(lambda m: mapping[m.group(0)][0], text)
    open(path, "w", encoding="utf-8").write(NOTE + "\n" + text)
    print("patched", os.path.basename(path), {k: v[0] for k, v in mapping.items() if len(k) < 60},
          f"({len(mapping)} tokens)")

patch_single_scan(ROOT + "/tests/test_tang152_static.py", {
    "lines()[19875]": (f"lines()[{TANG152_NEW[19875]}]", 1),
    "lines()[20064]": (f"lines()[{TANG152_NEW[20064]}]", 1),
})

patch_single_scan(ROOT + "/tests/test_text125_static.py", {
    "ls[15267]": (f"ls[{TEXT125_NEW[15267]}]", 1),
    "ls[15424]": (f"ls[{TEXT125_NEW[15424]}]", 1),
    "ls[21920]": (f"ls[{TEXT125_NEW[21920]}]", 1),
    "第 15268 行": ("第 15276 行", 1),
    "第 15425 行": ("第 15433 行", 1),
    "第 21921 行": ("第 21950 行", 1),
})

patch_single_scan(ROOT + "/tests/test_reconfirm236_static.py", {
    "# 12 個呼叫點＋1 個定義＝13 次 'confirmChoice236('（pickChoice／WF4／還債×2／請柬×2／傾談×2／打聽／買禮物／治療／v265 買衫）":
        ("# 14 個呼叫點＋1 個定義＝15 次 'confirmChoice236('（pickChoice／WF4／還債×2／請柬×2／傾談×2／打聽／買禮物／治療／v265 買衫／試鏡帶確認／G4 約會好回應）  # v527 G4 resync：舊檔 14 次＝13 呼叫點＋定義（註解舊算 12＋1＝13 已過時，漏咗試鏡帶確認一處）；G4 約會好回應加一處確認 → 15", 1),
    "ok('A 呼叫點齊 13 處（＋定義＝14）', html.count('confirmChoice236(') == 14)":
        ("ok('A 呼叫點齊 14 處（＋定義＝15）', html.count('confirmChoice236(') == 15)", 1),
})

patch_single_scan(ROOT + "/tests/test_rom183_static.py", {
    "html.count('flag_romance_locked') == 6)  # v20a159：Phase 1 引入鎖旗 6 處（rom159EnsureLock／GainAllowed），B1 只讀 rel 唔掂鎖":
        ("html.count('flag_romance_locked') == 7)  # v20a159：Phase 1 引入鎖旗 6 處（rom159EnsureLock／GainAllowed），B1 只讀 rel 唔掂鎖；v527 G4：rom159WouldLock527 純讀取原始鎖旗＋1 處（唔寫旗／唔改鎖邏輯）", 1),
})

print("RESYNC527_G4B OK")
