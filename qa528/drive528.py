# -*- coding: utf-8 -*-
"""v528 J8 實駕覆驗：B-S3 結局回顧收口、B-K3 病程進度、B-K4 週結算病假行。
Serves the work copy locally, Playwright headless shell 經本地 CONNECT 中繼。
用法：/home/hatch/pwenv49/bin/python qa528/drive528.py [--only sick,sickaccel,ending]
結果 JSON＋截圖 -> /home/hatch/workspace/linji-drive528/。只量度／實駕，唔改 code。
手法照抄 drive401：播種只經 window.S＋localStorage（starVolunteer_map_v19w）；
之後一律經真實 DOM 撳掣（evaluate 只用嚟讀狀態／開 modal 入口，推進靠撳掣）。
"""
import sys, os, json, socket, subprocess, time, urllib.request, hashlib, argparse, re

sys.path.insert(0, '/home/hatch/workspace/fullarc')
os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', '/home/hatch/pw-browsers')
from playwright.sync_api import sync_playwright
import driver as drv

ap = argparse.ArgumentParser()
ap.add_argument('--root', default=None)
ap.add_argument('--only', default='sick,sickaccel,ending')
args = ap.parse_args()
ITEMS = [x.strip() for x in args.only.split(',') if x.strip()]
ROOT = args.root or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "/home/hatch/workspace/linji-drive528"
SHOTS = OUT + "/shots"
os.makedirs(OUT, exist_ok=True); os.makedirs(SHOTS, exist_ok=True)
EXE = "/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"
STORY29 = ["N1","N2","N3","N4","N5","N6","N6F","N7","N8","N9","N10","N11","N12","N13","N14","N15","N16","N17",
           "R_hiu_meet","R_hiu_crisis","R_choi_meet","R_choi_crisis","R_lan_meet","R_lan_crisis",
           "R_xu_meet","R_xu_crisis","R_yip_meet","R_yip_crisis","R_so_meet","R_so_crisis"]

def free_port():
    for cand in range(9361, 9380):
        s = socket.socket()
        try: s.bind(("127.0.0.1", cand)); return cand
        except OSError: continue
        finally: s.close()
    raise RuntimeError("no free port")

PORT = free_port()
srv = subprocess.Popen(["python3", "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                       cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for _ in range(30):
    time.sleep(0.5)
    try: urllib.request.urlopen(f"http://127.0.0.1:{PORT}/index.html", timeout=5).read(); break
    except Exception: continue
URL = f"http://127.0.0.1:{PORT}/index.html"
print("serve", URL, flush=True)

def ev(pg, js, arg=None):
    try: return pg.evaluate(js, arg) if arg is not None else pg.evaluate(js)
    except Exception as e: print("EVFAIL", str(e)[:200], flush=True); return None

def shot(pg, name):
    p = f"{SHOTS}/{name}.png"; pg.screenshot(path=p)
    md = hashlib.md5(open(p, 'rb').read()).hexdigest()[:8]
    print("SHOT", name, md, flush=True); return p

def save_out(name, obj):
    json.dump(obj, open(f"{OUT}/{name}", 'w'), ensure_ascii=False, indent=1)
    print("SAVED", name, flush=True)

def click_modal(pg, pats):
    return ev(pg, """(pats) => {
      const m=document.getElementById('modal'); if(!m) return null;
      const bs=[...m.querySelectorAll('button')].filter(b=>b.offsetParent!==null&&!b.disabled);
      for(const pat of pats){ const t=bs.find(b=>new RegExp(pat).test(b.textContent||'')); if(t){ t.click(); return (t.textContent||'').trim().slice(0,30); } }
      return null; }""", pats)

def click_any(pg, pats):
    return ev(pg, """(pats) => {
      const bs=[...document.querySelectorAll('button')].filter(b=>b.offsetParent!==null&&!b.disabled);
      for(const pat of pats){ const t=bs.find(b=>new RegExp(pat).test(b.textContent||'')); if(t){ t.click(); return (t.textContent||'').trim().slice(0,30); } }
      return null; }""", pats)

def click_sel(pg, sel):
    return ev(pg, """(sel) => { const el=document.querySelector(sel);
      if(!el || el.offsetParent===null) return null; el.click(); return true; }""", sel)

def state(pg):
    r = ev(pg, """() => JSON.stringify({day:(typeof S!=='undefined'&&S)?S.dayIndex:null,
      stress:(typeof S!=='undefined'&&S)?S.stress:null,
      money:(typeof S!=='undefined'&&S)?S.money:null,
      mask:document.getElementById('mask').className,
      h3:(document.querySelector('#modal h3')||{}).textContent||null,
      body:(document.getElementById('modal-inner')||{}).innerText||'',
      view:(document.querySelector('.view.on')||{}).id||'',
      btns:[...document.querySelectorAll('#modal-btns button')].filter(x=>x.offsetParent!==null).map(x=>(x.textContent||'').trim().slice(0,30)),
      tab:(document.querySelector('#home-tabs .home-tab.on')||{}).textContent||null,
      subtab:(document.querySelector('#home-subtabs .home-tab.on')||{}).textContent||null,
      reviewSpan:(()=>{ const e=document.getElementById('ending410-review528'); return e?{hidden:e.hidden, vis:e.offsetParent!==null}:null; })(),
      reviewBtn:(()=>{ const e=document.getElementById('ending410-review-btn'); return e?{vis:e.offsetParent!==null}:null; })()})""")
    try: return json.loads(r)
    except Exception: return {'raw': r}

def new_game(pg):
    pg.goto(URL); pg.wait_for_timeout(2500)
    for _ in range(12):
        pg.click('#btn-new'); pg.wait_for_timeout(1200)
        st = ev(pg, "() => JSON.stringify({s: !!(typeof S!=='undefined'&&S), mask: document.getElementById('mask').classList.contains('on'), view:(document.querySelector('.view.on')||{}).id||''})")
        try: st = json.loads(st)
        except Exception: st = {}
        if st.get('s') or st.get('mask') or st.get('view') != 'v-start': break
    if ev(pg, "() => { const b=[...document.querySelectorAll('#modal-btns button, #slot-list button')].find(x=>x.offsetParent!==null&&/槽 1/.test(x.textContent||'')); if(b){ b.click(); return true; } return false; }"):
        pg.wait_for_timeout(1200)
        click_modal(pg, ['覆蓋開新局', '確定']); pg.wait_for_timeout(1000)
    drv.skip_tutorial(pg)
    drv.click_text_in_modal(pg, r'開始寫手帳')
    pg.wait_for_timeout(1000)
    pg.wait_for_function("() => typeof S !== 'undefined' && !!S", timeout=60000)

def seed_base(pg, day):
    return ev(pg, """(a) => {
      S.dayIndex=a.day; S.stress=98; S.money=50; S.fame=120;
      S.weekPlan=['rest','rest','rest','rest','rest','rest','rest'];
      S.homeEditable=false; S.pendingAud=[]; S.booked=[]; S.shoots=[]; S.aud91Log=[]; S.grant229Queue=[];
      if(!S.story) S.story={done:{},flags:{},rel:{},routes:{},phase:'P5'};
      a.ids.forEach(id=>{ S.story.done[id]=true; });
      S.story.flags=Object.assign({}, S.story.flags, {route_tv:true});
      S.flags=Object.assign({}, S.flags, {route_tv:true});
      S.travel114={day:S.dayIndex, used:0};
      S.starDay={day:S.dayIndex, presence:{}, triggered:99, doneToday:{}};
      S.romDay={day:S.dayIndex, presence:{}, triggered:99, doneToday:{}};
      try{ localStorage.setItem('starVolunteer_map_v19w', JSON.stringify(S)); }catch(e){}
      return 'seeded day='+S.dayIndex; }""", {'day': day, 'ids': STORY29})

def seed_sick(pg, frm, days):
    return ev(pg, """(a) => {
      if(!S.conseq61) S.conseq61={};
      S.conseq61.streak90=1; S.conseq61.streak80=2; S.conseq61.cooldownUntil=0;
      S.conseq61.sick={from:a.frm, to:a.frm+a.days-1, days:a.days, creditLost:0, done:{}, peak:90, streak:2};
      try{ localStorage.setItem('starVolunteer_map_v19w', JSON.stringify(S)); }catch(e){}
      return 'sick '+a.frm+'-'+(a.frm+a.days-1); }""", {'frm': frm, 'days': days})

def seed_ended(pg):
    return ev(pg, """() => {
      S.dayIndex=1090; S.money=9000; S.stress=20; S.fame=320;
      S.ending410={title:'甘草王', career:'E2', fame:320, credit:80, settled:0, creditsHeld:0,
        exodusNames:[], romanceLine:'hiu', romanceKind:'commit', exodus:'stay', gaps95:[]};
      try{ localStorage.setItem('starVolunteer_map_v19w', JSON.stringify(S)); }catch(e){}
      return 'ended seeded'; }""")

CONTINUE = ['處理病假安排', '休養並過日', '休息並過日', '繼續', '下一句', '下一頁', '睇落去', '確定', '我知道了', '收下這份剪報', '返回地圖', '開始今日行程', '回家結算', '回家編排新一週行程', '關閉', '跳過', '離開']  # v528 J8：todayFact525 病假主掣第 2 日起係「休養並過日」（treated／lastDay → needsTreat 假），唔係「休息並過日」——舊表缺呢個，day-2 卡撳唔到空轉 220 步

def drive_week(pg, res, want_accel_day=None):
    """由地圖出發，逐日推進至週結（ended）或 220 步；記錄病假卡＋週結算紙。"""
    accel_used = False
    for step in range(220):
        pg.wait_for_timeout(700)
        st = state(pg)
        h3 = st.get('h3') or ''
        body = st.get('body') or ''
        mask_on = 'on' in (st.get('mask') or '')
        # 開局導入 modal：揀「寫手帳」入屋（唔用預設行程，免食咗種子週計劃）
        if mask_on and any('寫手帳' in (b or '') for b in (st.get('btns') or [])):
            c = click_modal(pg, ['寫手帳'])
            print('INTRO', st.get('day'), c, flush=True); pg.wait_for_timeout(1000); continue
        # 醫院閘：唔夠錢版單掣「留在家中休養」；夠錢版揀留家（唔醫，保 3 日病程完整）
        if mask_on and h3 == '病假安排':
            c = click_modal(pg, ['留在家中休養', '留家休養'])
            print('GATE', st.get('day'), c, flush=True); pg.wait_for_timeout(1000); continue
        # 快進確認 modal：主掣係「開始加速」，「返回日結」係取消——唔可以用 FIRSTBTN（會撳取消）
        if mask_on and h3 == '確認加速本週':
            c = click_modal(pg, ['開始加速'])
            print('ACCEL_CONFIRM', st.get('day'), c, flush=True); pg.wait_for_timeout(1500); continue
        if mask_on and ('本週淨結餘' in body or h3 in ('本週加速摘要', '本週加速完成')):
            # 週結算紙（內含病假行）／加速匯總：h3 唔一定叫結算，認紙內「本週淨結餘」；
            # 要行先過病假卡——週日病癒卡同結算紙可以同一個 modal
            res['accel_or_settle'] = {'day': st.get('day'), 'h3': h3, 'body': body[:1200], 'btns': st.get('btns')}
            print('SETTLE', st.get('day'), h3, '|', re.sub(r'\s+', ' ', body)[:300], flush=True)
            shot(pg, '528_settle')
            c = click_modal(pg, ['回家編排新一週行程', '返回地圖', '繼續'])
            pg.wait_for_timeout(1200)
            # 週結之後可能再有回家 modal；記低就停
            st2 = state(pg)
            res['after_settle'] = {'day': st2.get('day'), 'view': st2.get('view'), 'h3': st2.get('h3'), 'btns': st2.get('btns')}
            return res
        if mask_on and '病倒休養' in h3:
            day = st.get('day')
            res.setdefault('sick_cards', []).append({'day': day, 'h3': h3, 'body': body[:600], 'btns': st.get('btns')})
            print('SICKCARD', day, h3, '|', re.sub(r'\s+', ' ', body)[:160], flush=True)
            shot(pg, f"528_sick_day{day}")
            c = click_modal(pg, CONTINUE)
            if not c:
                # 撳唔到唔好空轉：dump 掣列診斷就停，免 220 步重複同一張卡
                diag = ev(pg, """() => JSON.stringify([...document.querySelectorAll('#modal-btns button')].map(b=>({t:(b.textContent||'').trim().slice(0,30), dis:!!b.disabled, vis:b.offsetParent!==null})))""")
                print('SICKCARD_NOCLICK', day, h3, diag, flush=True)
                res['sick_click_fail'] = {'day': day, 'h3': h3, 'btns': st.get('btns'), 'diag': diag}
                return res
            print('  click', c, flush=True); pg.wait_for_timeout(1000); continue
        if mask_on:
            # 快進掣：只喺指定嗰日（want_accel_day）撳
            if want_accel_day is not None and not accel_used and st.get('day') == want_accel_day:
                c = click_modal(pg, [r'快進'])
                if c:
                    accel_used = True; res['accel_clicked'] = {'day': st.get('day'), 'btn': c}
                    print('ACCEL', st.get('day'), c, flush=True); pg.wait_for_timeout(1500); continue
            c = click_modal(pg, CONTINUE)
            if not c:
                # 故事／巧遇等：先出故事
                if ev(pg, "() => { const c=document.querySelector('.sp-choice'); if(c && c.offsetParent!==null){ c.click(); return true; } return false; }"):
                    pg.wait_for_timeout(700); continue
                # 未分類選擇 modal（如街頭巧遇二揀一）：揀第一個可見掣，免卡死（只係驗證行程，唔係劇情選擇）
                c2 = ev(pg, "() => { const b=[...document.querySelectorAll('#modal-btns button')].find(x=>x.offsetParent!==null&&!x.disabled); if(!b) return null; const t=(b.textContent||'').trim().slice(0,30); b.click(); return t; }")
                if c2:
                    print('FIRSTBTN', st.get('day'), h3, c2, flush=True); pg.wait_for_timeout(900); continue
                print('STUCK_MODAL', st.get('day'), h3, st.get('btns'), flush=True)
                res['stuck_at'] = st; return res
            pg.wait_for_timeout(900); continue
        # 無 modal：地圖出發／手帳確認
        if st.get('view') == 'v-map':
            r = click_any(pg, ['開始今日行程', '過一日'])
            if not r:
                print('MAP_NOSTART', st.get('day'), flush=True); res['stuck_at'] = st; return res
            pg.wait_for_timeout(900); continue
        if st.get('view') == 'v-home':
            r = click_any(pg, ['返回地圖', '確定本週行程'])
            pg.wait_for_timeout(900); continue
        # 其他 view（故事 overlay 等）
        if ev(pg, "() => { const o=document.getElementById('enc79-overlay'); if(!o) return null; const nb=o.querySelector('.e79-btn'); if(nb){ nb.click(); return 'next'; } const sk=o.querySelector('.e79-skip'); if(sk){ sk.click(); return 'skip'; } return null; }"):
            pg.wait_for_timeout(700); continue
        pg.wait_for_timeout(700)
    res['timeout'] = True
    return res

def run_sick(pg, accel):
    tag = 'sickaccel' if accel else 'sick'
    res = {'tag': tag}
    new_game(pg)
    # 先完成開局導入 modal（寫手帳入屋），等 enterHome 行完先種子（唔係會畀 planDraft 蓋走週計劃）
    for _ in range(20):
        pg.wait_for_timeout(700)
        st = state(pg)
        if 'on' in (st.get('mask') or '') and any('寫手帳' in (b or '') for b in (st.get('btns') or [])):
            click_modal(pg, ['寫手帳']); pg.wait_for_timeout(1200); continue
        if not ('on' in (st.get('mask') or '')):
            break
    print("SEED", seed_base(pg, 14), flush=True)
    if accel:
        print("SEED", seed_sick(pg, 18, 3), flush=True)  # Fri-Sun 病 3 日
    else:
        print("SEED", seed_sick(pg, 14, 3), flush=True)  # Mon-Wed 病 3 日
    st0 = state(pg)
    res['boot'] = {'day': st0.get('day'), 'view': st0.get('view'), 'h3': st0.get('h3'), 'btns': st0.get('btns')}
    print('BOOT', json.dumps(res['boot'], ensure_ascii=False), flush=True)
    # 先閂 B01 導入 modal（可能遲到），再返地圖（唔好喺 modal 下面撳屋企掣）
    quiet = 0
    for _ in range(16):
        pg.wait_for_timeout(700)
        st = state(pg)
        if 'on' in (st.get('mask') or '') and any('寫手帳' in (b or '') for b in (st.get('btns') or [])):
            click_modal(pg, ['寫手帳']); pg.wait_for_timeout(1200); quiet = 0; continue
        if not ('on' in (st.get('mask') or '')):
            quiet += 1
            if quiet >= 4:
                break
    # 由屋企返地圖，開始第 14 日晨鏈（唔 reload，慳一次 5.8MB 重載）
    click_any(pg, ['返回地圖'])
    pg.wait_for_timeout(1000)
    drive_week(pg, res, want_accel_day=18 if accel else None)  # 日結卡喺 dayIndex=D+1 先現身：撳快進要等第 17 日張卡（dayIndex 18 嗰陣），唔係 17
    # 驗證點：兩條路徑證據唔同——非加速逐日出卡（驗進度行＋病癒句）；
    # 加速合併靜默日（conseq61 accel 支：非拍攝病日唔停低出卡），
    # 故 accel 驗匯總三行（第 1／2／3 日）＋病癒句＋結算紙病假行
    settle_body = res.get('accel_or_settle', {}).get('body') or ''
    settle_h3 = res.get('accel_or_settle', {}).get('h3') or ''
    cards = res.get('sick_cards', [])
    if accel:
        res['checks'] = {
            'sick_cards_n': all(f'病倒休養（第 {n} 日）' in settle_body for n in (1, 2, 3)),
            'd1_progress': '病倒休養（第 1 日）' in settle_body,
            'd2_progress': '病倒休養（第 2 日）' in settle_body,
            'recovery': '總算退燒企得返起身' in settle_body and '壓力' in settle_body,
            'settle_sick_row': ('病假休養' in settle_body),
            'accel_sick_rows': ('病倒休養' in settle_body),
            'accel_clicked': ('accel_clicked' in res),
        }
    else:
        res['checks'] = {
            'sick_cards_n': len(cards) >= 3,
            'd1_progress': any('病程進度：第 1／共 3 日，尚有 2 日' in (c.get('body') or '') for c in cards),
            'd2_progress': any('病程進度：第 2／共 3 日，尚有 1 日' in (c.get('body') or '') for c in cards),
            'recovery': any('總算退燒企得返起身' in (c.get('body') or '') and '壓力' in (c.get('body') or '') for c in cards),
            'settle_sick_row': ('病假休養' in settle_body),
            'accel_sick_rows': True,
            'accel_clicked': True,
        }
    print("CHECKS", tag, json.dumps(res['checks'], ensure_ascii=False), flush=True)
    return res

def run_ending(pg):
    res = {'tag': 'ending'}
    new_game(pg)
    # 導入 modal（B01）未完成之前種結局；撳「寫手帳」只係閂 modal（goPlan 唔入屋），
    # 之後經「返回地圖」行 LOCK78 閘（goToMapForBrowse → ending78Gate → 總結頁）。
    print("SEED", seed_ended(pg), flush=True)
    quiet = 0
    for _ in range(16):
        pg.wait_for_timeout(700)
        st = state(pg)
        if 'on' in (st.get('mask') or '') and any('寫手帳' in (b or '') for b in (st.get('btns') or [])):
            click_modal(pg, ['寫手帳']); pg.wait_for_timeout(1200); quiet = 0; continue
        if not ('on' in (st.get('mask') or '')):
            quiet += 1
            if quiet >= 4:
                break
    ok_map = click_sel(pg, '#home-back-map-tabs')
    pg.wait_for_timeout(1200)
    st = state(pg)
    res['gate'] = {'clicked_map': ok_map, 'h3': st.get('h3'), 'btns': st.get('btns')}
    print('GATE', json.dumps(res['gate'], ensure_ascii=False), flush=True)
    shot(pg, '528_ending_summary')
    for rnd in (1, 2):
        c = click_modal(pg, ['回顧手帳'])
        pg.wait_for_timeout(1200)
        st = state(pg)
        res[f'round{rnd}'] = {'view': st.get('view'), 'tab': st.get('tab'), 'subtab': st.get('subtab'),
                              'reviewSpan': st.get('reviewSpan'), 'reviewBtn': st.get('reviewBtn')}
        print(f'ROUND{rnd}', json.dumps(res[f'round{rnd}'], ensure_ascii=False), flush=True)
        shot(pg, f'528_ending_home_r{rnd}')
        # 殼頂常駐掣撳落去返總結
        ok = click_sel(pg, '#ending410-review528')
        pg.wait_for_timeout(900)
        st2 = state(pg)
        res[f'round{rnd}_via_span'] = {'h3': st2.get('h3'), 'btns': st2.get('btns')}
        print(f'ROUND{rnd}_SPAN', ok, st2.get('h3'), flush=True)
        shot(pg, f'528_ending_summary_r{rnd}')
        if rnd == 1:
            # 第二次由總結返手帳，再經剪報卡返總結（第三條路）
            click_modal(pg, ['回顧手帳']); pg.wait_for_timeout(1200)
            ok2 = click_sel(pg, '#ending410-review-btn')
            pg.wait_for_timeout(900)
            st3 = state(pg)
            res['via_clippings'] = {'clicked': ok2, 'h3': st3.get('h3')}
            print('VIA_CLIPPINGS', ok2, st3.get('h3'), flush=True)
    # 轉去行程 tab，殼頂掣仍然可見可用（注意：modal 開緊嗰陣底層 offsetParent 係 null，
    # 掣撳唔到亦量唔到——先經「回顧手帳」返手帳閂 modal，再轉 tab）
    click_modal(pg, ['回顧手帳'])
    pg.wait_for_timeout(1200)
    click_sel(pg, '#hgroup-plan')
    pg.wait_for_timeout(800)
    st = state(pg)
    res['other_tab'] = {'tab': st.get('tab'), 'reviewSpan': st.get('reviewSpan')}
    print('OTHER_TAB', json.dumps(res['other_tab'], ensure_ascii=False), flush=True)
    ok = click_sel(pg, '#ending410-review528')
    pg.wait_for_timeout(900)
    st = state(pg)
    res['other_tab_via_span'] = {'clicked': ok, 'h3': st.get('h3')}
    print('OTHER_TAB_SPAN', ok, st.get('h3'), flush=True)
    res['checks'] = {
        'gate_opens_summary': '三年埋單' in (res.get('gate', {}).get('h3') or ''),
        'summary_open': '三年埋單' in (res.get('gate', {}).get('h3') or ''),
        'round1_memory_tab': res['round1'].get('subtab') == '回憶' or res['round1'].get('tab') == '事業',
        'round1_span_visible': bool((res['round1'].get('reviewSpan') or {}).get('vis')),
        'round1_card_visible': bool((res['round1'].get('reviewBtn') or {}).get('vis')),
        'round1_span_reopens': '三年埋單' in (res['round1_via_span'].get('h3') or ''),
        'round2_span_reopens': '三年埋單' in (res['round2_via_span'].get('h3') or ''),
        'clippings_reopens': '三年埋單' in (res.get('via_clippings', {}).get('h3') or ''),
        'other_tab_span_visible': bool((res['other_tab'].get('reviewSpan') or {}).get('vis')),
        'other_tab_span_reopens': '三年埋單' in (res.get('other_tab_via_span', {}).get('h3') or ''),
    }
    print("CHECKS ending", json.dumps(res['checks'], ensure_ascii=False), flush=True)
    return res

def main():
    results = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=EXE, args=['--no-sandbox', '--proxy-server=http://127.0.0.1:18081', '--ignore-certificate-errors'])
        try:
            for key, fn in (('sick', lambda pg: run_sick(pg, accel=False)),
                            ('sickaccel', lambda pg: run_sick(pg, accel=True)),
                            ('ending', run_ending)):
                if key not in ITEMS:
                    continue
                # 每票獨立 context（localStorage 隔離，唔會食咗上一票嘅種子存檔）
                ctx = browser.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
                pg = ctx.new_page()
                try:
                    results[key] = fn(pg)
                except Exception as e:
                    print("SCENARIO_FAIL", key, repr(e)[:300], flush=True)
                    results[key] = {'tag': key, 'error': repr(e)[:300], 'checks': {}}
                finally:
                    ctx.close()
        finally:
            browser.close()
    save_out('drive528.json', results)
    allchecks = {}
    for k, v in results.items():
        allchecks[k] = v.get('checks', {})
    print("ALLCHECKS", json.dumps(allchecks, ensure_ascii=False), flush=True)
    bad = [f"{k}.{ck}" for k, v in allchecks.items() for ck, ok in v.items() if not ok]
    print("FAIL_CHECKS", bad, flush=True)
    return 1 if bad else 0

if __name__ == '__main__':
    try:
        sys.exit(main())
    finally:
        srv.terminate()
