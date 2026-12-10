# -*- coding: utf-8 -*-
"""v528 J9 probe D: B2 favourite-gift CLEAN case (rel 0, below pace cap).
probe_j9b seeded rel_hiu=2; the fav gift (+3) landed exactly on the meet-stage
pace cap 3, so the result modal also carried the stage-cap sentence. This run
seeds rel_hiu=0 so the same fav gift (0 -> 3, unclipped) must show the gold
line 「你們更親近了。」 with NO cap sentence and no relationship numbers.
Method identical to probe_j9b (fresh boot -> seed met hiu -> reload -> 繼續 ->
map -> tvb_longmen pin -> 送禮給林曉晴 -> fav item -> 送出 -> result modal).
"""
import json, os, subprocess, time, signal, urllib.request
from playwright.sync_api import sync_playwright

ROOT = "/home/hatch/workspace/linji-work528-j9"
HERE = os.path.join(ROOT, "qa528", "probe_j9")
SHOTS = os.path.join(HERE, "shots")
os.makedirs(SHOTS, exist_ok=True)
EXE = "/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"
PORT = 8896
URL = f"http://127.0.0.1:{PORT}/index.html"
SAVE_KEY = "starVolunteer_map_v19w"
RESULTS = {}

def serve(cwd):
    p = subprocess.Popen(["python3", "-m", "http.server", str(PORT)], cwd=cwd,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    if p.poll() is not None:
        raise RuntimeError("http.server died on start")
    with urllib.request.urlopen(f"http://127.0.0.1:{PORT}/index.html", timeout=5) as r:
        assert r.status == 200
    print("serve ok", flush=True)
    return p

def click_visible_button(pg, texts):
    return pg.evaluate("""(texts) => {
      const btns = [...document.querySelectorAll('button')].filter(b => {
        const r = b.getBoundingClientRect(); const cs = getComputedStyle(b);
        return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none';
      });
      for (const t of texts) {
        const b = btns.find(x => (x.innerText || '').includes(t));
        if (b) { b.click(); return t; }
      }
      return null;
    }""", texts)

def mask_text(pg):
    return pg.evaluate("() => { const m = document.getElementById('mask'); return m ? (m.innerText || '') : ''; }")

def gold_text(pg):
    return pg.evaluate("() => { const g = document.querySelector('#mask .gold'); return g ? (g.innerText || '') : null; }")

def visible_buttons(pg):
    return pg.evaluate("""() => [...document.querySelectorAll('button')].filter(b => {
      const r = b.getBoundingClientRect(); return r.width > 0 && r.height > 0;
    }).map(b => (b.innerText || '').trim().replace(/\\s+/g, ' ').slice(0, 30)).filter(Boolean).slice(0, 40)""")

def main():
    srv = serve(ROOT)
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path=EXE, args=[
                "--no-sandbox",
                "--proxy-server=http://127.0.0.1:18081",
                "--proxy-bypass-list=127.0.0.1,localhost",
                "--ignore-certificate-errors"])
            pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
            pg.on("pageerror", lambda e: print("PAGEERROR:", e, flush=True))
            pg.goto(URL)
            pg.wait_for_timeout(3000)
            print("clicked 新遊戲:", click_visible_button(pg, ["新遊戲"]), flush=True)
            pg.wait_for_timeout(2000)
            for i in range(10):
                c = click_visible_button(pg, ["跳過教學", "我知道了", "開始", "下一步"])
                pg.wait_for_timeout(900)
                if c is None or c in ("跳過教學", "我知道了", "開始"):
                    break
            live = pg.evaluate("() => ({ hasS: !!(typeof S !== 'undefined' && S), day: (typeof S !== 'undefined' && S) ? (S.dayIndex|0) : null })")
            print("live after new game:", json.dumps(live, ensure_ascii=False), flush=True)
            if not live.get("hasS"):
                print("ABORT: no live S", flush=True)
                return
            seed = pg.evaluate("""() => {
              try {
                S.flags = S.flags || {}; S.flags.tutorialDone = true;
                S.flags.gift_met_hiu = true; S.flags.flag_colleague_talk_met = true;
                delete S.flags.flag_romance_locked; delete S.flags.romance_locked_who;
                S.story = S.story || {}; S.story.rel = S.story.rel || {};
                S.story.rel.rel_hiu = 0;
                ['rel_choi','rel_lan','rel_xu','rel_yip','rel_so'].forEach(k => S.story.rel[k] = 0);
                S.story.done = S.story.done || {}; S.story.done['R_hiu_meet'] = true;
                S.money = 100000;
                S.inventory = S.inventory || {};
                S.giftMeta = S.giftMeta || {}; S.giftMeta.weekGiftGain = {}; S.giftMeta.givenCount = {};
                S.giftMeta.lastGiveDay = {};
                const pref = GiftShop.prefFor('hiu');
                const favId = (pref.favorites || [])[0] || null;
                if (favId) S.inventory[favId] = 2;
                S.romDay = { day: S.dayIndex|0, presence: { tvb_longmen: ['hiu'] }, triggered: 0, doneToday: {} };
                if (!S.romance159) S.romance159 = {}; S.romance159.pendingNotice = null;
                localStorage.setItem('starVolunteer_map_v19w', JSON.stringify(S));
                return { ok: true, favId, canGive: GiftShop.canGive('hiu') };
              } catch(e) { return { ok: false, err: String(e && e.message || e) }; }
            }""")
            print("SEED:", json.dumps(seed, ensure_ascii=False), flush=True)
            RESULTS["seed"] = seed
            fav_id = seed.get("favId")
            pg.reload(); pg.wait_for_timeout(2500)
            print("clicked 繼續:", click_visible_button(pg, ["繼續"]), flush=True)
            pg.wait_for_timeout(2500)
            print("返回地圖:", click_visible_button(pg, ["返回地圖"]), flush=True)
            pg.wait_for_timeout(1500)
            pin = pg.evaluate("""() => {
              const el = document.querySelector('[data-loc="tvb_longmen"]');
              if (!el) return 'no-pin';
              el.click(); return 'clicked-pin';
            }""")
            pg.wait_for_timeout(2000)
            print("pin tvb_longmen:", pin, flush=True)
            c = click_visible_button(pg, ["送禮給林曉晴", "送禮"])
            pg.wait_for_timeout(1200)
            print("gift entry clicked:", c, flush=True)
            pg.screenshot(path=os.path.join(SHOTS, "b2d_fav_picker.png"))
            picked = pg.evaluate("""(id) => {
              const el = document.querySelector('[data-give="' + id + '"]');
              if (!el) return 'no-data-give:' + id;
              el.click(); return 'clicked-item';
            }""", fav_id)
            pg.wait_for_timeout(1200)
            print("pick item:", picked, flush=True)
            pg.screenshot(path=os.path.join(SHOTS, "b2d_fav_confirm.png"))
            c2 = click_visible_button(pg, ["送出"])
            pg.wait_for_timeout(1800)
            print("送出 clicked:", c2, flush=True)
            txt = mask_text(pg)
            gold = gold_text(pg)
            print("result gold:", gold, flush=True)
            print("result modal text:", txt.replace("\n", " ")[:500], flush=True)
            pg.screenshot(path=os.path.join(SHOTS, "b2d_fav_result.png"))
            RESULTS["b2d_fav_rel0"] = {"confirm_clicked": c2, "gold": gold,
                "modal_text": txt.replace("\n", " ")[:600],
                "has_cap_sentence": "目前劇情階段的上限" in txt,
                "rel_after": pg.evaluate("() => S.story.rel.rel_hiu")}
            print("D PASS (gold + no cap sentence):",
                  gold == "你們更親近了。" and "目前劇情階段的上限" not in txt, flush=True)
            b.close()
    finally:
        try:
            srv.send_signal(signal.SIGTERM); srv.wait(timeout=5)
        except Exception:
            try: srv.kill()
            except Exception: pass
    with open(os.path.join(HERE, "probe_j9d_results.json"), "w", encoding="utf-8") as f:
        json.dump(RESULTS, f, ensure_ascii=False, indent=2)
    print("RESULTS WRITTEN", flush=True)

if __name__ == "__main__":
    main()
