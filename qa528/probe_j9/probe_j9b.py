# -*- coding: utf-8 -*-
"""v528 J9 probe B2: gift result lines, live UI path. Zero code change.
Boots fresh, seeds a met hiu (R_hiu_meet done, rel 2, fav+dislike in inventory,
presence at tvb_longmen), loads via 繼續， walks map -> location panel ->
送禮給林曉晴 -> picker -> confirm -> result modal, for a favourite gift and
then a disliked gift. Checks the result modal shows the de-numeralled phrase.
"""
import json, os, subprocess, time, signal, urllib.request
from playwright.sync_api import sync_playwright

ROOT = "/home/hatch/workspace/linji-work528-j9"
HERE = os.path.join(ROOT, "qa528", "probe_j9")
SHOTS = os.path.join(HERE, "shots")
os.makedirs(SHOTS, exist_ok=True)
EXE = "/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"
PORT = 8892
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
            costs = pg.evaluate("() => { try { return (typeof softSocialCostsDay === 'function') ? softSocialCostsDay() : 'n/a'; } catch(e) { return 'err:' + e; } }")
            print("softSocialCostsDay():", costs, flush=True)
            RESULTS["softSocialCostsDay"] = costs

            # ---- Seed gift-ready state ----
            seed = pg.evaluate("""() => {
              try {
                S.flags = S.flags || {}; S.flags.tutorialDone = true;
                S.flags.gift_met_hiu = true; S.flags.flag_colleague_talk_met = true;
                delete S.flags.flag_romance_locked; delete S.flags.romance_locked_who;
                S.story = S.story || {}; S.story.rel = S.story.rel || {};
                S.story.rel.rel_hiu = 2;
                ['rel_choi','rel_lan','rel_xu','rel_yip','rel_so'].forEach(k => S.story.rel[k] = 0);
                S.story.done = S.story.done || {}; S.story.done['R_hiu_meet'] = true;
                S.money = 100000;
                S.inventory = S.inventory || {};
                S.giftMeta = S.giftMeta || {}; S.giftMeta.weekGiftGain = {}; S.giftMeta.givenCount = {};
                S.giftMeta.lastGiveDay = {};
                const pref = GiftShop.prefFor('hiu');
                const favId = (pref.favorites || [])[0] || null;
                const disId = (pref.dislikes || [])[0] || null;
                if (favId) S.inventory[favId] = 2;
                if (disId) S.inventory[disId] = 2;
                S.romDay = { day: S.dayIndex|0, presence: { tvb_longmen: ['hiu'] }, triggered: 0, doneToday: {} };
                if (!S.romance159) S.romance159 = {}; S.romance159.pendingNotice = null;
                localStorage.setItem('starVolunteer_map_v19w', JSON.stringify(S));
                return { ok: true, pref: { favorites: pref.favorites, likes: (pref.likes||[]).slice(0,3), dislikes: pref.dislikes },
                         favId, disId, canGive: GiftShop.canGive('hiu') };
              } catch(e) { return { ok: false, err: String(e && e.message || e) }; }
            }""")
            print("SEED:", json.dumps(seed, ensure_ascii=False), flush=True)
            RESULTS["seed"] = seed
            fav_id = seed.get("favId"); dis_id = seed.get("disId")

            # ---- Reload + cont ----
            pg.reload(); pg.wait_for_timeout(2500)
            print("clicked 繼續:", click_visible_button(pg, ["繼續"]), flush=True)
            pg.wait_for_timeout(2500)
            print("after cont buttons:", visible_buttons(pg), flush=True)
            pg.screenshot(path=os.path.join(SHOTS, "b2_00_after_cont.png"))

            def go_to_map_and_open_loc():
                c = click_visible_button(pg, ["返回地圖"])
                pg.wait_for_timeout(1500)
                print("  返回地圖 clicked:", c, "| buttons:", visible_buttons(pg)[:12], flush=True)
                pg.screenshot(path=os.path.join(SHOTS, "b2_01_map.png"))
                pin = pg.evaluate("""() => {
                  const el = document.querySelector('[data-loc="tvb_longmen"]');
                  if (!el) return 'no-pin';
                  el.click(); return 'clicked-pin';
                }""")
                pg.wait_for_timeout(2000)
                print("  pin tvb_longmen:", pin, "| buttons:", visible_buttons(pg), flush=True)
                pg.screenshot(path=os.path.join(SHOTS, "b2_02_locpanel.png"))
                return pin

            def do_gift(item_id, tag):
                # location panel (or encounter) -> gift entry
                c = click_visible_button(pg, ["送禮給林曉晴", "送禮"])
                pg.wait_for_timeout(1200)
                print(f"  [{tag}] gift entry clicked:", c, "| buttons:", visible_buttons(pg), flush=True)
                pg.screenshot(path=os.path.join(SHOTS, f"b2_{tag}_picker.png"))
                picked = pg.evaluate("""(id) => {
                  const el = document.querySelector('[data-give="' + id + '"]');
                  if (!el) return 'no-data-give:' + id;
                  el.click(); return 'clicked-item';
                }""", item_id)
                pg.wait_for_timeout(1200)
                print(f"  [{tag}] pick item {item_id}:", picked, flush=True)
                print(f"  [{tag}] confirm modal text:", mask_text(pg).replace("\n", " ")[:300], flush=True)
                pg.screenshot(path=os.path.join(SHOTS, f"b2_{tag}_confirm.png"))
                c2 = click_visible_button(pg, ["送出"])
                pg.wait_for_timeout(1800)
                print(f"  [{tag}] 送出 clicked:", c2, flush=True)
                txt = mask_text(pg)
                gold = gold_text(pg)
                print(f"  [{tag}] result gold:", gold, flush=True)
                print(f"  [{tag}] result modal text:", txt.replace("\n", " ")[:400], flush=True)
                pg.screenshot(path=os.path.join(SHOTS, f"b2_{tag}_result.png"))
                return {"confirm_clicked": c2, "gold": gold, "modal_text": txt.replace("\n", " ")[:600]}

            # ---- Favourite gift ----
            go_to_map_and_open_loc()
            fav = do_gift(fav_id, "fav") if fav_id else {"err": "no fav id"}
            RESULTS["b2_fav"] = fav
            print("B2 fav gold == 你們更親近了。:", fav.get("gold") == "你們更親近了。", flush=True)
            # close result modal (whatever its dismiss button is)
            c = click_visible_button(pg, ["知道喇", "關閉", "返回", "返去", "好"])
            pg.wait_for_timeout(1200)
            print("closed fav result modal via:", c, "| buttons now:", visible_buttons(pg)[:12], flush=True)
            pg.screenshot(path=os.path.join(SHOTS, "b2_03_after_fav.png"))
            # re-seed presence for the (possibly advanced) day, in case tickDay ran
            pg.evaluate("""() => {
              try {
                S.romDay = { day: S.dayIndex|0, presence: { tvb_longmen: ['hiu'] }, triggered: 0, doneToday: {} };
                if (S.romance159) S.romance159.pendingNotice = null;
                localStorage.setItem('starVolunteer_map_v19w', JSON.stringify(S));
                return { day: S.dayIndex|0, rel_hiu: S.story.rel.rel_hiu };
              } catch(e) { return { err: String(e) }; }
            }""")
            print("reseeded presence; state:", pg.evaluate("() => ({ day: S.dayIndex|0, rel_hiu: S.story.rel.rel_hiu, flag: !!(S.flags||{}).flag_romance_locked })"), flush=True)

            # ---- Disliked gift ----
            go_to_map_and_open_loc()
            dis = do_gift(dis_id, "dislike") if dis_id else {"err": "no dislike id"}
            RESULTS["b2_dislike"] = dis
            print("B2 dislike gold == 關係冷淡了些。:", dis.get("gold") == "關係冷淡了些。", flush=True)
            b.close()
    finally:
        try:
            srv.send_signal(signal.SIGTERM); srv.wait(timeout=5)
        except Exception:
            try: srv.kill()
            except Exception: pass
    with open(os.path.join(HERE, "probe_j9b_results.json"), "w", encoding="utf-8") as f:
        json.dump(RESULTS, f, ensure_ascii=False, indent=2)
    print("RESULTS WRITTEN", flush=True)

if __name__ == "__main__":
    main()
