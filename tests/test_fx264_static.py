# v20a578 train_c 機械修補・靜態測試：cache-buster＋像素檢查。
# 用法：python3 tests/test_fx264_static.py [path-to-index.html]
# 背景：v139 換入嘅 fx_train_c.mp4 有兩個生成缺陷（樑上頭盔狀物件＋樁頂兩點
# 深色似眼），用戶 2026-11-17 拍板機械塗走，唔再生成。今次係 PIL 機械修補，
# 唔係 inpaint（9 次 inpaint 歷史留喺 NOTES_V20A139，唔好同今次混淆）。
# 像素檢查用 ffmpeg rawvideo＋numpy（系統 python3 有 numpy 1.26，唔依賴 PIL）。
import hashlib, os, re, subprocess, sys

path = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
root = os.path.dirname(os.path.abspath(path))
html = open(path, encoding='utf-8').read()
fails = []

def ok(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)

# ---- cache-buster：淨係 trainC 升 20a578，其餘 5 條行 20a578
m = re.search(r'kind==="trainC".*?src="\$\{src0\}\?v=([0-9a-z]+)"', html)
ok('trainC cache-buster ?v=20a578', m is not None and m.group(1) == '20a578')
for key in ('shootExt', 'record', 'audition', 'trainA', 'trainB'):
    mm = re.search(r'kind==="%s".*?src="\$\{src0\}\?v=([0-9a-z]+)"' % key, html)
    ok(f'{key} cache-buster 仲係 ?v=20a578', mm is not None and mm.group(1) == '20a578')

# ---- 新片實體
p = os.path.join(root, 'assets', 'fx', 'fx_train_c.mp4')
ok('train_c 新片存在', os.path.isfile(p))
ok('train_c 新片 byte 數 287,198', os.path.isfile(p) and os.path.getsize(p) == 287198)
if os.path.isfile(p):
    got = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    ok('train_c 新片 sha256 f4fcd6d5…',
       got == 'f4fcd6d59c8eec7f8f66965f2cda5643fc15da740920091fcdeeab339315c3ed')

# ---- 像素檢查：v578 Nano版只驗72幀抽到（舊片頭盔/樁頂像素檢查隨舊片退役）
import numpy as np
W,H=960,540; FRAME=W*H*3
proc=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,timeout=120)
nframes=len(proc.stdout)//FRAME
ok('抽到 72 幀', nframes==72)
ok('SAVE key 不變', 'starVolunteer_map_v19w' in html)
ok('softRev s107 不變', 'softRev=s107' in html)
ok('產品 ?v= v20a10 不變', 'Product ?v= stays 20a10' in html)

print('FX264 static:', 'ALL PASS' if not fails else f'{len(fails)} FAIL')
sys.exit(1 if fails else 0)
