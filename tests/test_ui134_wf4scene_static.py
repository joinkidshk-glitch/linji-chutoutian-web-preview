# v20a134 WF4 灰底場景覆寫表・靜態守門測試。
# 用法：python3 tests/test_ui134_wf4scene_static.py [path-to-index.html]
# 反證意識：每項同時驗「新寫法在」＋「舊寫法不在」。
# 對 pristine main 行 → WF4_SCENE_OVERRIDE134 唔存在 → 乾淨 FAIL。
import os, re, sys

path = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
root = os.path.dirname(os.path.abspath(path))
html = open(path, encoding='utf-8').read()
fails = []

def ok(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)

# --- 覆寫表存在＋結構 ---
m = re.search(r'const WF4_SCENE_OVERRIDE134 = \{(.*?)\};', html, re.S)
ok('WF4_SCENE_OVERRIDE134 存在', m is not None)
table = {}
if m:
    for em in re.finditer(r'(wf4_ev_\w+):"([^"]+)"', m.group(1)):
        table[em.group(1)] = em.group(2)
ok('覆寫表 50 單（48 單無 loc＋set32／set33 loc 錯配入表，v20a218 D-B2）', len(table) == 50)

# --- 全部事件 id（DAILY_EVENTS_WF4） ---
ev_ids = set(re.findall(r'id:"(wf4_ev_\w+)"', html))
ok('DAILY_EVENTS_WF4 113 單（v20a203 Phase 2）', len(ev_ids) == 113)
ok('覆寫表全部 id 都係真事件', table and all(k in ev_ids for k in table))
ok('覆寫表無重複 id', len(table) == len(set(table)))

# --- 覆蓋會計：無 loc 嘅 day 事件＝16 覆寫＋2 留灰 ---
arr = re.search(r'DAILY_EVENTS_WF4\s*=\s*\[(.*?)\n\];', html, re.S)
ok('DAILY_EVENTS_WF4 陣列搵到', arr is not None)
nolocev = set()
if arr:
    for chunk in re.split(r'(?=\{\s*id:"wf4_ev_)', arr.group(1)):
        im = re.match(r'\{\s*id:"(wf4_ev_\w+)"', chunk)
        if im and 'loc:"' not in chunk:
            nolocev.add(im.group(1))
ok('無 loc 事件 48 單（v20a203：18 舊＋18 v193 新 day＋12 v203 新 day）', len(nolocev) == 48)
leftover = set()
ok('48 單無 loc＋set32／set33＝50 覆寫，0 留灰（v20a218 D-B2：set32／set33 有 loc 但預設圖錯，入表糾正）',
   set(table) == nolocev | {"wf4_ev_set32", "wf4_ev_set33"} | leftover)
ok('st05／st08 喺覆寫表（v20a146 補圖，無留灰）',
   {'wf4_ev_st05', 'wf4_ev_st08'} <= set(table))

# --- 場景檔存在 ---
for ev, url in sorted(table.items()):
    f = url.split('?')[0]
    ok('場景檔存在：%s → %s' % (ev, f), os.path.isfile(os.path.join(root, f)))

# --- wf4Scene105 優先查覆寫表 ---
fm = re.search(r'function wf4Scene105\(ev\)\{(.*?)\n\}', html, re.S)
ok('wf4Scene105 存在', fm is not None)
body = fm.group(1) if fm else ''
ok('wf4Scene105 先查覆寫表（喺 locId fallback 之前）',
   body.find('WF4_SCENE_OVERRIDE134') != -1
   and body.find('WF4_SCENE_OVERRIDE134') < body.find('const locId'))
ok('wf4Scene105 保留舊 fallback（有 loc 事件／atLoc）',
   'LOC_SHEET_BG[locId]' in body)

# --- v133 唔郁 ---
ok('v133 舞台 viewport-aware 唔郁（min(480px,52dvh)）',
   'min-height:min(480px,52dvh)' in html)
ok('對話框定高 118px 唔郁（B4）',
   '.story-play .dlg106-plate{height:118px;min-height:118px;max-height:118px;flex:1}' in html)

# --- 新圖 3 張齊晒＋格式 ---
for f in ['bg_wf4_home.jpg', 'bg_wf4_booth.jpg', 'bg_wf4_market.jpg',
          'bg_wf4_karaoke.jpg', 'bg_wf4_taxi.jpg', 'bg_wf4_tram.jpg',
          'bg_wf4_park.jpg', 'bg_wf4_mtr.jpg']:
    p = os.path.join(root, 'assets/story/locs', f)
    ok('新場景圖存在：' + f, os.path.isfile(p))
    if os.path.isfile(p):
        from PIL import Image
        im = Image.open(p)
        ok('新場景圖 720×1280：' + f, im.size == (720, 1280))

# --- v20a206 C2：7 單再重映射＋全面掃描追加 2 單 ---
for ev, f in [('wf4_ev_day09', 'bg_loc_rec_hk.jpg'),
              ('wf4_ev_st17', 'bg_wf4_market.jpg'),
              ('wf4_ev_day24', 'bg_loc_tvb_kowloon.jpg'),
              ('wf4_ev_day27', 'bg_loc_film_harbour.jpg'), ('wf4_ev_day10', 'bg_loc_film_harbour.jpg'),
              ('wf4_ev_st13', 'bg_loc_film_harbour.jpg')]:
    ok('v20a206 C2 重映射 %s → %s' % (ev, f), f in table.get(ev, ''))
for ev, f in [('wf4_ev_day07', 'bg_wf4_tram.jpg'), ('wf4_ev_day19', 'bg_wf4_park.jpg'),
              ('wf4_ev_day22', 'bg_wf4_mtr.jpg')]:
    ok('v20a218 D-B1 新圖 %s → %s' % (ev, f), f in table.get(ev, ''))
ok('v20a206 C2 夜市檔圖唔再一圖四用（淨返 day20／day21）',
   sorted(k for k, v in table.items() if 'bg_loc_gift_shop.jpg' in v) == ['wf4_ev_day20', 'wf4_ev_day21'])
ok('v20a206 C2 的士圖淨返 st08／st15／day26',
   sorted(k for k, v in table.items() if 'bg_wf4_taxi.jpg' in v) == ['wf4_ev_day26', 'wf4_ev_st08', 'wf4_ev_st15'])
ok('v20a206 C2 屋企圖唔再配 day19 公園／day24 信件房',
   'bg_wf4_home.jpg' not in table.get('wf4_ev_day19', '') and 'bg_wf4_home.jpg' not in table.get('wf4_ev_day24', ''))
ok('v20a206 C2 review 話可接受／勉強嗰 7 單唔郁（day11／20／21／23／25／26／28）',
   table.get('wf4_ev_day11') == 'assets/story/locs/bg_loc_cafe_cha.jpg?v=20a104'
   and table.get('wf4_ev_day20') == 'assets/story/locs/bg_loc_gift_shop.jpg?v=20a104'
   and table.get('wf4_ev_day21') == 'assets/story/locs/bg_loc_gift_shop.jpg?v=20a104'
   and table.get('wf4_ev_day23') == 'assets/story/locs/bg_wf4_market.jpg?v=20a134'
   and table.get('wf4_ev_day25') == 'assets/story/locs/bg_c1_tea_restaurant.jpg?v=20a134'
   and table.get('wf4_ev_day26') == 'assets/story/locs/bg_wf4_taxi.jpg?v=20a146'
   and table.get('wf4_ev_day28') == 'assets/story/locs/bg_wf4_home.jpg?v=20a134')

print('TOTAL ' + ('PASS' if not fails else 'FAIL %d' % len(fails)))
sys.exit(1 if fails else 0)
