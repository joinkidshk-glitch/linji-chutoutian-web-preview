# 頒獎禮三層接入：四場平塗舞台底＋三條 pixel 動畫＋揭曉大圖（beat 內 overlay，唔加 beat）。
import os, sys
idx_path = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
root = os.path.dirname(os.path.abspath(idx_path))
src = open(idx_path, encoding='utf-8').read()
fails = []
def chk(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond: fails.append(name)
for cid, f in [('award_harbour_ad','stage_ad'),('award_golddisc_music','stage_music'),
               ('award_harbour_film','stage_film'),('award_singho_tv','stage_tv')]:
    chk(f'底圖 map {cid}', f'{cid}: "assets/awards/{f}.webp' in src)
    chk(f'底圖檔存在 {f}', os.path.isfile(os.path.join(root,'assets/awards',f+'.webp')))
for f in ['fx_host','fx_accept','fx_applause']:
    chk(f'動畫路徑 {f}', f'assets/awards/{f}.mp4' in src)
    chk(f'動畫檔存在 {f}', os.path.isfile(os.path.join(root,'assets/awards',f+'.mp4')))
chk('揭曉大圖路徑＋檔', 'assets/awards/reveal.webp' in src and os.path.isfile(os.path.join(root,'assets/awards/reveal.webp')))
chk('fx video pointer-events none', '.awd-fxvid{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;pointer-events:none' in src)
chk('掌聲下段條', '.awd-fxvid.appl{height:38%' in src)
chk('揭曉大圖 pointer-events none', '.awd-revealbig{' in src and 'z-index:2;pointer-events:none' in src)
chk('syncFxVid advance＋init 兩處', src.count('syncFxVid(beats[') == 2)
chk('底圖 draw 分支＋程式舞台 fallback', 'drawImage(bgRec.img' in src and 'else awards181DrawBase(ctx, W, H, panOff, tint528)' in src)
chk('禁用名唔出現', 'const AWARDS62_STAGE_BG' not in src and 'AWARDS62_STAGE_PX' not in src and 'awd_walkup_m4.gif' not in src)
chk('video muted loop playsinline', src.count('playsinline muted loop preload="auto" src="assets/awards/fx_') == 3)
print('ALL PASS' if not fails else f'FAILED: {len(fails)}')
sys.exit(1 if fails else 0)
