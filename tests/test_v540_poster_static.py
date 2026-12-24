# v540 海報顯示框跟媒介＋標題帶排字＋試點 10 張入 repo static tests:
# (1) 框跟媒介：電影／電視／綜藝 2:3、唱片 1:1、廣告 3:4（作品牆／頒獎卡／請柬三位），
#     object-fit:contain 唔裁圖（唔切標題帶／面）。
# (2) 標題帶 app 排字：posterBand540 片名＋主演／歌手名；作品牆全版、頒獎卡 sm、
#     請柬 xs 只排片名；缺圖連帶撤走（parentNode.remove）降級 CSS 卡唔重複出字；
#     未揭曉頒獎卡標題帶收起唔洩露。
# (3) 試點 10 張＋v541 W1 唱片 40 張＋v542 W2 電影前半 37 張 assets/posters/poster-<gigId>.webp 在位、
#     比例啱媒介；舊 59 張
#     poster-1988_* 零引用已刪；死 CSS .cn-poster59 已刪。
# (4) SAVE key 不變。
# 反證: run against v539 index -> 上述規則未入 -> FAIL。
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
fails = []

def chk(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)

# (1) 框跟媒介
chk('作品牆預設 2:3', '.work-media59{position:relative;aspect-ratio:2/3' in src)
chk('作品牆唱片 1:1／廣告 3:4',
    '.work-media59.ar540-rec{aspect-ratio:1/1}' in src and '.work-media59.ar540-ad{aspect-ratio:3/4}' in src)
chk('作品牆唔裁圖 contain', '.work-poster59{' in src and 'object-fit:contain' in src.split('.work-poster59{')[1].split('}')[0])
chk('頒獎卡框跟媒介', '.awd63-media540{position:relative;aspect-ratio:2/3' in src
    and '.awd63-media540.ar540-rec{aspect-ratio:1/1}' in src
    and '.awd63-media540.ar540-ad{aspect-ratio:3/4}' in src)
chk('頒獎卡舊 3/4／4/5 覆寫已刪',
    '.awd63-card img{ aspect-ratio:3/4 !important; }' not in src
    and '.awd63-card img{ aspect-ratio:4/5 !important; }' not in src)
chk('請柬框跟媒介', '.awd63-invite-poster{width:84px;aspect-ratio:2/3;object-fit:contain' in src
    and '.awd63-invite-poster.ar540-rec{aspect-ratio:1/1}' in src
    and '.awd63-invite-poster.ar540-ad{aspect-ratio:3/4}' in src)
chk('posterAr540 分流（type＋medium 兩種入參）',
    'function posterAr540(typeOrMedium)' in src and '"ar540-rec"' in src and '"ar540-ad"' in src)

# (2) 標題帶
chk('posterBand540 在位', 'function posterBand540(title, sub, cls, gig568)' in src and 'poster-band540' in src)
chk('作品牆底帶片名＋陣容', 'posterBand540(e.work, e.castLine' in src)
chk('頒獎卡底帶 sm 單行（片名＋提名人）', '"sm one540", c.poster)' in src and 'posterBand540((typeof titled525' in src)
chk('請柬底帶 xs 只排片名', '"xs", pack.repGigId63)' in src)
chk('缺圖連帶撤走（parentNode.remove 三位）', src.count('onerror="this.parentNode.remove()"') >= 3)
chk('未揭曉收起標題帶', '.awd63-card:not(.show) .poster-band540' in src)
chk('死 CSS .cn-poster59 已刪', '.cn-poster59' not in src)
# v568：21張唱片封面圖中已有字，底帶跳過（作品牆 e.gigId／頒獎 c.poster／請柬 repGigId63）
chk('v568+v570+v571+v572+v574+v575 圖中字清單93張', 'POSTER_TEXT568=' in src and len(src.split('POSTER_TEXT568="')[1].split('"')[0].split()) == 93)
chk('v568 三位傳 gig 跳帶', ', e.gigId)' in src and ', c.poster)' in src and ', pack.repGigId63)' in src)

# (3) 試點 10 張＋W1 唱片 40 張＋W2 電影 37 張（v542 resync 50→87）
PILOT = {
    'gig_1991_film_116': 2/3, 'gig_1992_film_112': 2/3,
    'gig_1991_tv_115': 2/3, 'gig_1992_tv_113': 2/3,
    'gig_1991_variety_105': 2/3, 'gig_1992_variety_102': 2/3,
    'gig_1992_rec_109': 1.0, 'gig_1990_rec_110': 1.0,
    'gig_1991_ad_110': 3/4, 'gig_1992_ad_112': 3/4,
}
# (3b) v541 W1 唱片 40 張（1:1）
W1_REC = [
    'gig_1990_rec_101','gig_1990_rec_102','gig_1990_rec_103','gig_1990_rec_104',
    'gig_1990_rec_105','gig_1990_rec_106','gig_1990_rec_107','gig_1990_rec_108',
    'gig_1990_rec_109','gig_1990_rec_114','gig_1990_rec_115','gig_1990_rec_302',
    'gig_1990_rec_303','gig_1990_rec_304','gig_1991_rec_101','gig_1991_rec_102',
    'gig_1991_rec_103','gig_1991_rec_104','gig_1991_rec_105','gig_1991_rec_106',
    'gig_1991_rec_107','gig_1991_rec_108','gig_1991_rec_109','gig_1991_rec_110',
    'gig_1991_rec_113','gig_1991_rec_208','gig_1992_rec_101','gig_1992_rec_102',
    'gig_1992_rec_103','gig_1992_rec_104','gig_1992_rec_105','gig_1992_rec_106',
    'gig_1992_rec_107','gig_1992_rec_108','gig_1992_rec_110','gig_1992_rec_111',
    'gig_1992_rec_112','gig_1992_rec_205','gig_1992_rec_206','gig_1992_rec_207',
]
# (3c) v542 W2 電影前半 37 張（2:3；喜劇 11／動作 11／武俠 5／賭片 4／江湖 4／警匪 2）
W2_FILM = [
    'gig_1990_film_101', 'gig_1990_film_102', 'gig_1990_film_103', 'gig_1990_film_106',
    'gig_1990_film_107', 'gig_1990_film_109', 'gig_1990_film_110', 'gig_1990_film_111',
    'gig_1990_film_113', 'gig_1991_film_102', 'gig_1991_film_103', 'gig_1991_film_105',
    'gig_1991_film_106', 'gig_1991_film_107', 'gig_1991_film_108', 'gig_1991_film_109',
    'gig_1991_film_110', 'gig_1991_film_111', 'gig_1991_film_113', 'gig_1991_film_114',
    'gig_1991_film_115', 'gig_1992_film_101', 'gig_1992_film_102', 'gig_1992_film_103',
    'gig_1992_film_104', 'gig_1992_film_105', 'gig_1992_film_106', 'gig_1992_film_107',
    'gig_1992_film_108', 'gig_1992_film_109', 'gig_1992_film_113', 'gig_1991_film_211',
    'gig_1991_film_212', 'gig_1992_film_207', 'gig_1992_film_206', 'gig_1991_film_214',
    'gig_1990_film_302',
]
# (3d) v544 W3 電影後半16+綜藝21=37張（2:3）
W3 = [
    'gig_1990_film_104',
    'gig_1990_film_105',
    'gig_1990_film_108',
    'gig_1990_film_112',
    'gig_1990_variety_101',
    'gig_1990_variety_102',
    'gig_1990_variety_103',
    'gig_1990_variety_104',
    'gig_1990_variety_105',
    'gig_1991_film_101',
    'gig_1991_film_104',
    'gig_1991_film_112',
    'gig_1991_variety_101',
    'gig_1991_variety_102',
    'gig_1991_variety_103',
    'gig_1991_variety_104',
    'gig_1991_variety_106',
    'gig_1991_variety_109',
    'gig_1992_film_110',
    'gig_1992_film_111',
    'gig_1992_film_114',
    'gig_1992_variety_101',
    'gig_1992_variety_103',
    'gig_1992_variety_104',
    'gig_1992_variety_105',
    'gig_1992_variety_106',
    'gig_1991_film_213',
    'gig_1990_film_303',
    'gig_1990_variety_302',
    'gig_1990_variety_303',
    'gig_1990_film_306',
    'gig_1990_film_307',
    'gig_1992_film_302',
    'gig_1992_film_303',
    'gig_1991_variety_110',
    'gig_1991_variety_107',
    'gig_1992_variety_107',
]
# (3e) v546 W4 電視47張（2:3）
W4_TV = [
    'gig_1990_tv_101',
    'gig_1990_tv_102',
    'gig_1990_tv_103',
    'gig_1990_tv_104',
    'gig_1990_tv_105',
    'gig_1990_tv_106',
    'gig_1990_tv_107',
    'gig_1990_tv_108',
    'gig_1990_tv_109',
    'gig_1990_tv_110',
    'gig_1990_tv_111',
    'gig_1990_tv_112',
    'gig_1990_tv_113',
    'gig_1991_tv_101',
    'gig_1991_tv_102',
    'gig_1991_tv_103',
    'gig_1991_tv_104',
    'gig_1991_tv_105',
    'gig_1991_tv_106',
    'gig_1991_tv_107',
    'gig_1991_tv_108',
    'gig_1991_tv_109',
    'gig_1991_tv_110',
    'gig_1991_tv_111',
    'gig_1991_tv_112',
    'gig_1991_tv_113',
    'gig_1991_tv_114',
    'gig_1992_tv_101',
    'gig_1992_tv_102',
    'gig_1992_tv_103',
    'gig_1992_tv_104',
    'gig_1992_tv_105',
    'gig_1992_tv_106',
    'gig_1992_tv_107',
    'gig_1992_tv_108',
    'gig_1992_tv_109',
    'gig_1992_tv_110',
    'gig_1992_tv_111',
    'gig_1992_tv_112',
    'gig_1992_tv_114',
    'gig_1990_tv_302',
    'gig_1990_tv_303',
    'gig_1990_tv_304',
    'gig_1990_tv_305',
    'gig_1991_tv_302',
    'gig_1992_tv_302',
    'gig_1992_tv_303',
]
# (3f) v547 W5 廣告33張（3:4）
W5_AD = [
    'gig_1990_ad_101',
    'gig_1990_ad_102',
    'gig_1990_ad_103',
    'gig_1990_ad_104',
    'gig_1990_ad_105',
    'gig_1990_ad_106',
    'gig_1990_ad_107',
    'gig_1990_ad_108',
    'gig_1991_ad_101',
    'gig_1991_ad_102',
    'gig_1991_ad_103',
    'gig_1991_ad_104',
    'gig_1991_ad_105',
    'gig_1991_ad_106',
    'gig_1991_ad_107',
    'gig_1991_ad_108',
    'gig_1992_ad_101',
    'gig_1992_ad_102',
    'gig_1992_ad_103',
    'gig_1992_ad_104',
    'gig_1992_ad_105',
    'gig_1992_ad_106',
    'gig_1992_ad_107',
    'gig_1992_ad_108',
    'gig_1992_ad_109',
    'gig_1992_ad_110',
    'gig_1992_ad_111',
    'gig_1990_ad_302',
    'gig_1991_ad_206',
    'gig_1991_ad_207',
    'gig_1991_ad_208',
    'gig_1991_ad_109',
    'gig_1991_ad_111',
]
POSTERS = dict(PILOT, **{g: 1.0 for g in W1_REC}, **{g: 2/3 for g in W2_FILM}, **{g: 2/3 for g in W3}, **{g: 2/3 for g in W4_TV}, **{g: 3/4 for g in W5_AD})
poster_dir = os.path.join(ROOT, 'assets', 'posters')
files = sorted(os.listdir(poster_dir)) if os.path.isdir(poster_dir) else []
chk('assets/posters 恰 204 張（試點 10＋W1 40＋W2 37＋W3 37＋W4 電視 47＋W5 廣告 33）', files == sorted('poster-%s.webp' % g for g in POSTERS))
chk('舊 poster-1988_* 已刪', not any(f.startswith('poster-1988') for f in files))

def webp_size(path):
    # VP8X / VP8 / VP8L 尺寸解析（唔靠 PIL，suite 環境未必有）
    d = open(path, 'rb').read(64)
    if d[:4] != b'RIFF' or d[8:12] != b'WEBP':
        return None
    kind = d[12:16]
    if kind == b'VP8X':
        w = int.from_bytes(d[24:27], 'little') + 1
        h = int.from_bytes(d[27:30], 'little') + 1
        return w, h
    if kind == b'VP8 ':
        w = int.from_bytes(d[26:28], 'little') & 0x3fff
        h = int.from_bytes(d[28:30], 'little') & 0x3fff
        return w, h
    if kind == b'VP8L':
        b = int.from_bytes(d[21:25], 'little')
        return (b & 0x3fff) + 1, ((b >> 14) & 0x3fff) + 1
    return None

for gid, ratio in sorted(POSTERS.items()):
    p = os.path.join(poster_dir, 'poster-%s.webp' % gid)
    size = webp_size(p) if os.path.isfile(p) else None
    ok = bool(size) and abs(size[0] / size[1] - ratio) < 0.02 and os.path.getsize(p) < 200 * 1024
    chk('海報 %s 比例啱媒介＋<200KB %s' % (gid, size), ok)

# (4) 紀律
chk('SAVE key 不變', 'starVolunteer_map_v19w' in src)

print('')
print('FAILED: %d' % len(fails) if fails else 'ALL PASS')
sys.exit(1 if fails else 0)
