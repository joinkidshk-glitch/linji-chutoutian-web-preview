# -*- coding: utf-8 -*-
"""v528 J7 實駕：作品牆搜尋／其他／得獎＋典禮跳格／?卡／請柬四連。
用法：/home/hatch/pwenv49/bin/python qa528/drive_j7.py
Serve 工作副本 port 8978，390x844 dsf 2，proxy 127.0.0.1:18081。
播種：新遊戲後直接改 live S（wrapHistory／awardsLog／fame），再經 __phase2.setTab／__awards 實駕。
"""
import sys, os, json, subprocess, time, signal, hashlib, urllib.request
from playwright.sync_api import sync_playwright

ROOT = "/home/hatch/workspace/linji-work528-j7"
HERE = os.path.join(ROOT, "qa528")
SHOTS = os.path.join(HERE, "shots_j7")
os.makedirs(SHOTS, exist_ok=True)
EXE = "/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"
PORT = 8978
URL = f"http://127.0.0.1:{PORT}/index.html?softPreview=1"
RES = {"pass": [], "fail": []}

def ok(name, cond, extra=""):
    (RES["pass"] if cond else RES["fail"]).append(name)
    print(("PASS " if cond else "FAIL ") + name + ((" :: " + str(extra)) if extra else ""), flush=True)

def serve(cwd):
    p = subprocess.Popen(["python3", "-m", "http.server", str(PORT)], cwd=cwd,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    if p.poll() is not None:
        raise RuntimeError("http.server died")
    with urllib.request.urlopen(f"http://127.0.0.1:{PORT}/index.html", timeout=5) as r:
        assert r.status == 200
    print("serve ok", flush=True)
    return p

def stop(p):
    try:
        p.send_signal(signal.SIGTERM); p.wait(timeout=5)
    except Exception:
        try: p.kill()
        except Exception: pass

def click_first(pg, texts, wait=1000):
    for t in texts:
        try:
            loc = pg.locator("button:has-text('" + t + "')")
            for i in range(loc.count()):
                el = loc.nth(i)
                try:
                    if el.is_visible() and el.is_enabled():
                        el.click(timeout=900); pg.wait_for_timeout(wait); return t
                except Exception:
                    pass
        except Exception:
            pass
    return None

def click_btn(pg, text, wait=1200):
    """JS 直接點 modal 掣（實體 click 會被場景遮罩攔截；掣本身 onClick 照行）。"""
    ok = pg.evaluate("""(t) => {
      const els=[...document.querySelectorAll('#modal-btns button, #mask button')].filter(e=>e.offsetParent!==null && (e.textContent||'').trim()===t);
      if(!els.length) return false; els[0].click(); return true; }""", text)
    pg.wait_for_timeout(wait)
    return ok

def new_game(pg):
    pg.goto(URL); pg.wait_for_timeout(3000)
    click_first(pg, ["新遊戲"], 1500)
    pg.evaluate("""() => { const b = document.querySelector('[data-slot="3"]');
      if (b && b.offsetParent !== null) { b.click(); return true; } return false; }""")
    pg.wait_for_timeout(1200)
    click_first(pg, ["覆蓋", "確定", "確認"], 900)
    click_first(pg, ["跳過教學"], 1200)
    click_first(pg, ["開始寫手帳"], 1400)
    try:
        pg.locator("#btn-confirm-plan").click(timeout=3000); pg.wait_for_timeout(1200)
    except Exception:
        pass
    click_first(pg, ["確定出發"], 1500)
    for _ in range(4):
        if not click_first(pg, ["確定", "確認", "好", "知道了"], 900):
            break
    good = pg.evaluate("() => !!(window.S && typeof window.S.dayIndex === 'number')")
    print("NEW GAME OK:", good, pg.evaluate("() => window.S ? (S.dayIndex + ' ' + S.dateStr) : 'no S'"), flush=True)
    return good

def clear_story(pg):
    for _ in range(25):
        active = pg.evaluate("() => !!document.querySelector('.story-play .dlg106-plate')")
        if not active:
            return True
        clicked = pg.evaluate("""() => { const row = document.getElementById('modal-btns');
          if (!row) return false; const bs = [...row.querySelectorAll('button')].filter(x => x.offsetParent !== null && !x.disabled);
          if (!bs.length) return false; bs[0].click(); return true; }""")
        if not clicked:
            break
        pg.wait_for_timeout(600)
    return not pg.evaluate("() => !!document.querySelector('.story-play .dlg106-plate')")

JS_PICK = """() => {
  const gs = (window.GIGS || []).filter(g => g && g.category === '作品');
  const has = (s, k) => String(s || '').indexOf(k) >= 0;
  const typeOf = t => has(t,'電影') ? 'film' : (has(t,'電視') || has(t,'綜藝')) ? 'tv'
    : (has(t,'唱片') || has(t,'音樂')) ? 'music' : has(t,'廣告') ? 'ad' : 'other';
  const picks = {}, counts = {all:0, film:0, tv:0, music:0, ad:0, other:0};
  for (const g of gs) { const k = typeOf(g.type); counts.all++; counts[k]++; if (!picks[k]) picks[k] = g; }
  return { picks: Object.fromEntries(Object.entries(picks).map(([k,g]) => [k, {id:g.id, title:g.workTitle || g.title, type:g.type}])),
           counts: counts, total: gs.length };
}"""

def main():
    srv = serve(ROOT)
    try:
        with sync_playwright() as pw:
            br = pw.chromium.launch(executable_path=EXE, args=[
                "--no-sandbox", "--proxy-server=http://127.0.0.1:18081",
                "--proxy-bypass-list=127.0.0.1,localhost",
                "--ignore-certificate-errors"])
            pg = br.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("console", lambda m: errs.append("console." + m.type + ": " + m.text) if m.type == "error" else None)
            assert new_game(pg), "new game failed"
            clear_story(pg)

            # ---------- 播種：後期存檔定點 ----------
            pick = pg.evaluate(JS_PICK)
            print("PICKS:", json.dumps(pick, ensure_ascii=False), flush=True)
            # 作品庫 65 部入面冇 other 類（typeOf526 四類以外＝0）——另加一筆後備路徑殺青紀錄
            # （gigId 查唔到，work59IsNamed／work59WorkOf 跌返 h 自帶 category／workTitle／type＝舞台劇→other）。
            pick = pg.evaluate("""(picks) => {
              const ids = Object.values(picks).map(p => p.id);
              S.wrapHistory = ids.map(id => ({ gigId: id }));
              S.wrapHistory.push({ gigId:'gig_1990_other_seed', workTitle:'雷雨夜', type:'舞台劇', category:'作品', year:1991 });
              S.fame = 320; S.industryCredit = 80;
              S.awardsLog = [{ id:'seed-j7', ceremonyId:'award_harbour_film', displayName:'維港影藝獎',
                medium:'film', year:1991, season:'秋', week:1, tier:'nominee',
                categories:[{ id:'cat_film_lead_m', outcome:'won', repTitle: picks.film.title, fellows63:[], winner63:'' }],
                rewardsApplied:{}, metricEcho:'', venue99:'', skipped:false, dayIndex:0 }];
              picks.other = { id:'gig_1990_other_seed', title:'雷雨夜', type:'舞台劇' };
              return picks;
            }""", pick["picks"])
            print("SEEDED PICKS:", json.dumps(pick, ensure_ascii=False), flush=True)
            ok("播種：五類作品齊晒（含 other 舞台劇）", all(k in pick for k in ["film", "tv", "music", "ad", "other"]), list(pick.keys()))

            # ---------- (a)(b)(c) 作品牆 ----------
            pg.evaluate("() => { window.__phase2.enterHome(); window.__phase2.setTab('works'); }")
            pg.wait_for_timeout(1200)
            pg.screenshot(path=os.path.join(SHOTS, "j7_wall_all.png"))
            nav = pg.evaluate("""() => {
              const rows = [...document.querySelectorAll('.works-navrow526')].map(r => ({ top: Math.round(r.getBoundingClientRect().top), h: Math.round(r.getBoundingClientRect().height) }));
              const cards = [...document.querySelectorAll('.work-card59')].map(c => (c.textContent || '').replace(/\\s+/g,' ').trim().slice(0, 30));
              const chips = [...document.querySelectorAll('[data-works526-filter]')].map(c => (c.textContent || '').trim());
              return { rows, nCards: cards.length, cards, chips,
                       search: !!document.querySelector('[data-works528-q]'),
                       wonChip: (document.querySelector('[data-works526-won]') || {}).textContent || '' };
            }""")
            print("WALL:", json.dumps(nav, ensure_ascii=False), flush=True)
            ok("作品牆：搜尋框在場", nav["search"])
            ok("作品牆：篩選掣齊（全部／電影／電視／唱片／廣告／其他）",
               all(any(c.startswith(x) for c in nav["chips"]) for x in ["全部", "電影", "電視", "唱片", "廣告", "其他"]))
            ok("作品牆：全部＝播種部數", nav["nCards"] == len(pick), nav["nCards"])
            ok("作品牆：導航列每組唔超過兩行", all(r["h"] <= 78 for r in nav["rows"]), nav["rows"])

            # (a) 搜尋片名關鍵字 → 唯一結果
            film_title = pick["film"]["title"]
            kw = film_title[:2]
            pg.locator("[data-works528-q]").fill(kw)
            pg.wait_for_timeout(700)
            found = pg.evaluate("""() => [...document.querySelectorAll('.work-card59')].map(c => (c.textContent || '').replace(/\\s+/g,' ').trim().slice(0, 40))""")
            print("SEARCH", kw, "->", found, flush=True)
            ok("搜尋：「" + kw + "」即出唯一結果（電影嗰部）", len(found) == 1 and film_title in found[0], found)
            pg.screenshot(path=os.path.join(SHOTS, "j7_wall_search.png"))
            pg.locator("[data-works528-q]").fill("")
            pg.wait_for_timeout(600)

            # (b) 其他掣計數＝全部減四類
            pg.evaluate("""() => { const b=[...document.querySelectorAll('[data-works526-filter]')].find(x=>x.getAttribute('data-works526-filter')==='other'); if(b) b.click(); }""")
            pg.wait_for_timeout(700)
            other_cards = pg.evaluate("() => [...document.querySelectorAll('.work-card59')].map(c => (c.textContent || '').replace(/\\s+/g,' ').trim().slice(0, 30))")
            # live count of other-typed entries among seeded picks
            exp_other_n = 1 if pick["other"] else 0
            print("OTHER ->", other_cards, flush=True)
            ok("其他掣：只出 other 類（計數＝全部減四類）", len(other_cards) == exp_other_n and (not other_cards or pick["other"]["title"] in other_cards[0]), other_cards)
            pg.screenshot(path=os.path.join(SHOTS, "j7_wall_other.png"))

            # (c) 得獎篩選只出得獎作品
            pg.evaluate("""() => { const b=[...document.querySelectorAll('[data-works526-filter]')].find(x=>x.getAttribute('data-works526-filter')==='all'); if(b) b.click(); }""")
            pg.wait_for_timeout(600)
            pg.evaluate("""() => { const b=document.querySelector('[data-works526-won]'); if(b) b.click(); }""")
            pg.wait_for_timeout(700)
            won_cards = pg.evaluate("() => [...document.querySelectorAll('.work-card59')].map(c => (c.textContent || '').replace(/\\s+/g,' ').trim().slice(0, 40))")
            print("WON ->", won_cards, flush=True)
            ok("得獎篩選：只出得獎作品（電影嗰部）", len(won_cards) == 1 and film_title in won_cards[0], won_cards)
            pg.screenshot(path=os.path.join(SHOTS, "j7_wall_won.png"))

            # ---------- 典禮：入圍 2 格之夜 ----------
            pack_info = pg.evaluate("""() => {
              const pack = window.__awards.debugForceSeasonWindow('award_harbour_film', { forceTier: 'nominee' });
              if (!pack) return { error: 'no pack' };
              const table = window.__awards.table188()['award_harbour_film'];
              const label = id => ((table.find(c => c.id === id) || {}).label) || id;
              const fell = [{ star:'高俊傑', title:'潮汐家庭' }, { star:'葉敏芝', title:'渡輪燈火' }];
              const want = { cat_film_support_m: 1, cat_film_lead_m: 1 };
              pack.categories = pack.categories || [];
              for (const id of Object.keys(want)) {
                let c = pack.categories.find(x => x.id === id);
                if (!c) { c = { id, label: label(id), outcome: 'nominated', repWorkTitle: pack.repWork62 || '', fellows63: fell.slice(), winner63: { star:'高俊傑', title:'潮汐家庭' } }; pack.categories.push(c); }
                else { c.outcome = 'nominated'; c.repWorkTitle = pack.repWork62 || c.repWorkTitle || ''; if (!c.winner63) c.winner63 = { star:'高俊傑', title:'潮汐家庭' }; }
              }
              pack.categories.forEach(c => { if (!want[c.id]) c.outcome = 'gallery'; });
              pack.bestOutcome = 'nominated';
              const night = window.__awards.night208(pack).map(n => n.id + ':' + (n.isPlayer ? 'P' : '-') + ':' + n.label);
              return { cats: pack.categories.map(c => c.id + ':' + c.outcome), night, rep: pack.repWork62, day: pack.ceremonyDay213 };
            }""")
            print("PACK:", json.dumps(pack_info, ensure_ascii=False), flush=True)
            ok("典禮 pack：全晚 4 格，玩家格 2 格（男配角＋男主角）",
               pack_info.get("night") and sum(1 for n in pack_info["night"] if ":P:" in n) == 2, pack_info.get("night"))

            # 請柬
            pg.evaluate("() => window.__awards.present()")
            pg.wait_for_timeout(1000)
            pg.screenshot(path=os.path.join(SHOTS, "j7_invite_nominee.png"))
            invite = pg.evaluate("""() => { const m = document.getElementById('mask'); const t = m ? m.innerText : '';
              return { has: t.length > 0, masthead: t.indexOf('維港日報') >= 0, eng: t.indexOf('VICTORIA HARBOUR DAILY') >= 0,
                       nightLine: (t.match(/今晚獎項：[^\\n]*/) || [''])[0], fullN: t.indexOf('全晚共頒發四個獎項') >= 0 }; }""")
            print("INVITE:", json.dumps(invite, ensure_ascii=False), flush=True)
            ok("請柬：共用維港日報報頭（名＋英文）", invite["masthead"] and invite["eng"])
            ok("請柬：獎項列＝全晚 4 格（玩家格有你競逐標記）",
               invite["nightLine"].count("最佳") == 4 and invite["nightLine"].count("你競逐") == 2, invite["nightLine"])
            ok("請柬：全晚格數句在場", invite["fullN"])
            # 出席 → 二次確認（確定選擇）→ 預約
            clicked = click_btn(pg, "出席")
            confirmed = click_btn(pg, "確定選擇") if clicked else False
            ok("請柬：撳出席＋確定選擇預約到", clicked and confirmed)
            booked = pg.evaluate("() => { const b = window.S ? window.S.awardBooked213 : null; return b ? { day: b.ceremonyDay, dec: b.decision } : (window.__awards.booked213 ? 'fn' : null); }")
            print("BOOKED:", booked, flush=True)
            day = booked.get("day") if isinstance(booked, dict) else None
            if day is None:
                day = pg.evaluate("() => { const p = window.__awards.pending(); return p ? (p.ceremonyDay213 || 0) : 0; }")
            ok("預約：有典禮日", isinstance(day, int) and day > 0, day)
            pg.evaluate("(d) => { S.dayIndex = d + 1; }", day)
            played = pg.evaluate("() => window.__awards.playEvening213()")
            ok("典禮：到期晚間典禮播出", played is True)
            # 一見舞台即撳跳格（open beat 得 1200ms，等截圖先撳會錯過第 1 格玩家格）
            jumped0 = pg.evaluate("""() => { const st = document.querySelector('.awd62-stage');
              if (!st) return 'no-stage'; const b = document.querySelector('.awd62-skipmine528');
              if (!b) return 'no-jump'; b.click(); return 'jumped'; }""")
            print("JUMP-AT-OPEN:", jumped0, flush=True)
            pg.wait_for_timeout(500)
            stage = pg.evaluate("""() => { const st = document.querySelector('.awd62-stage');
              if (!st) return { on: false };
              const q = [...document.querySelectorAll('.awd63-card:not(.show)')].map(c => c.getAttribute('data-cat528') || '');
              const after = [...document.querySelectorAll('.awd63-card:not(.show)')].map(c => getComputedStyle(c, '::after').content);
              return { on: true, jump: !!document.querySelector('.awd62-skipmine528'),
                       jumpVisible: (() => { const b = document.querySelector('.awd62-skipmine528'); return b ? b.offsetParent !== null : false; })(),
                       prog: (document.querySelector('.awd418-progress') || {}).innerText || '',
                       board: (document.querySelector('.awd181-t') || {}).innerText || '',
                       qCards: q, after: after,
                       bannerBg: getComputedStyle(document.querySelector('.awd181-banner')).backgroundImage || '' }; }""")
            print("STAGE:", json.dumps(stage, ensure_ascii=False), flush=True)
            ok("典禮：舞台開咗", stage.get("on") is True)
            ok("典禮：入圍之夜有跳格掣（只睇我入圍嗰格）", stage.get("jump") is True and stage.get("jumpVisible") is True)
            ok("典禮：每格「？」卡有獎項名（data-cat528＋::after）",
               len(stage.get("qCards", [])) > 0 and all(stage.get("qCards")) and all(a not in ("none", '""') for a in stage.get("after", [])), stage.get("qCards"))
            pg.screenshot(path=os.path.join(SHOTS, "j7_stage_open.png"))

            # 跳格 1 已喺開場嗰刻撳咗：應落喺第一格玩家格（最佳男配角）
            prog1 = pg.evaluate("() => ({ prog: (document.querySelector('.awd418-progress') || {}).innerText || '', board: (document.querySelector('.awd181-t') || {}).innerText || '' })")
            print("AFTER-JUMP-1:", prog1, flush=True)
            ok("跳格 1：跳到第一格玩家格（最佳男配角）", "最佳男配角" in prog1["board"] and "第 1 個" in prog1["prog"], prog1)
            # 行完第 1 格：不斷撳舞台，直到進度去到第 2 格
            for _ in range(30):
                cur = pg.evaluate("() => (document.querySelector('.awd418-progress') || {}).innerText || ''")
                if "第 2 個" in cur:
                    break
                pg.evaluate("() => { const st = document.querySelector('.awd62-stage'); if (st) st.click(); }")
                pg.wait_for_timeout(350)
            cur2 = pg.evaluate("() => ({ prog: (document.querySelector('.awd418-progress') || {}).innerText || '', board: (document.querySelector('.awd181-t') || {}).innerText || '' })")
            print("AT-CAT-2:", cur2, flush=True)
            ok("行到第 2 格（非玩家格：最佳女配角）", "第 2 個" in cur2["prog"], cur2)
            pg.evaluate("""() => { const b = document.querySelector('.awd62-skipmine528'); if (b) b.click(); }""")
            pg.wait_for_timeout(600)
            cur3 = pg.evaluate("() => ({ prog: (document.querySelector('.awd418-progress') || {}).innerText || '', board: (document.querySelector('.awd181-t') || {}).innerText || '' })")
            print("AFTER-JUMP-2:", cur3, flush=True)
            ok("跳格 2：跳過非玩家格，只播玩家格（第 4 格最佳男主角）",
               "第 4 個" in cur3["prog"] and "最佳男主角" in cur3["board"], cur3)
            pg.screenshot(path=os.path.join(SHOTS, "j7_stage_jumped.png"))
            # 行到尾：不斷撳舞台
            for _ in range(90):
                if not pg.evaluate("() => !!document.querySelector('.awd62-stage')"):
                    break
                pg.evaluate("() => { const st = document.querySelector('.awd62-stage'); if (st) st.click(); }")
                pg.wait_for_timeout(300)
            pg.wait_for_timeout(1200)
            stage_gone = pg.evaluate("() => !document.querySelector('.awd62-stage')")
            ok("典禮：播完舞台拆走", stage_gone is True)
            pg.screenshot(path=os.path.join(SHOTS, "j7_result_nominee.png"))
            result = pg.evaluate("""() => { const m = document.getElementById('mask'); const t = m ? m.innerText : '';
              return { paper: t.indexOf('維港日報') >= 0, sup: (t.match(/入圍 · 最佳男配角/g) || []).length, lead: (t.match(/入圍 · 最佳男主角/g) || []).length, len: t.length }; }""")
            print("RESULT:", result, flush=True)
            ok("結果卡：兩格玩家格齊晒（入圍男配角＋男主角）", result["sup"] >= 1 and result["lead"] >= 1, result)
            ok("結果卡：係維港日報報紙", result["paper"])
            for _lbl in ["確定", "確認", "好", "知道了", "繼續"]:
                if click_btn(pg, _lbl, 600):
                    break

            # ---------- 觀禮之夜：無跳格掣 ----------
            pg.evaluate("() => window.__awards.debugForceSeasonWindow('award_harbour_film', { forceTier: 'gallery' })")
            pg.evaluate("() => window.__awards.present()")
            pg.wait_for_timeout(1000)
            pg.screenshot(path=os.path.join(SHOTS, "j7_invite_gallery.png"))
            g_inv = pg.evaluate("""() => { const m = document.getElementById('mask'); const t = m ? m.innerText : '';
              return { hasLine: t.indexOf('最佳男主角、最佳女主角、最佳男配角、最佳女配角（觀禮）') >= 0, mast: t.indexOf('維港日報') >= 0 }; }""")
            print("GAL-INVITE:", json.dumps(g_inv, ensure_ascii=False), flush=True)
            ok("觀禮請柬：全 slate＋（觀禮）", g_inv["hasLine"] is True, g_inv)
            click_btn(pg, "出席")
            click_btn(pg, "確定選擇")
            day2 = pg.evaluate("() => { const b = window.S ? window.S.awardBooked213 : null; return b ? b.ceremonyDay : 0; }")
            pg.evaluate("(d) => { S.dayIndex = d + 1; }", day2)
            played2 = pg.evaluate("() => window.__awards.playEvening213()")
            pg.wait_for_timeout(1500)
            g_stage = pg.evaluate("() => ({ on: !!document.querySelector('.awd62-stage'), jump: !!document.querySelector('.awd62-skipmine528') })")
            print("GAL-STAGE:", g_stage, flush=True)
            ok("觀禮之夜：播出", played2 is True and g_stage["on"] is True)
            ok("觀禮之夜：無跳格掣", g_stage["jump"] is False)
            pg.screenshot(path=os.path.join(SHOTS, "j7_stage_gallery.png"))
            # 跳過揭曉收尾
            pg.evaluate("""() => { const b = document.querySelector('.awd62-skip'); if (b) b.click(); }""")
            pg.wait_for_timeout(1200)
            pg.screenshot(path=os.path.join(SHOTS, "j7_result_gallery.png"))
            for _lbl in ["確定", "確認", "好", "知道了", "繼續"]:
                if click_btn(pg, _lbl, 600):
                    break

            print("PAGEERRORS:", errs[:10], flush=True)
            ok("實駕：零 pageerror", len(errs) == 0, errs[:3])
            br.close()
    finally:
        stop(srv)

    print("\n==== J7 DRIVE: PASS %d FAIL %d ====" % (len(RES["pass"]), len(RES["fail"])))
    if RES["fail"]:
        print("FAILED:", RES["fail"])
    return 1 if RES["fail"] else 0

if __name__ == "__main__":
    sys.exit(main())
