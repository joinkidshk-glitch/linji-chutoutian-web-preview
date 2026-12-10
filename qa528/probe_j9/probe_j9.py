# -*- coding: utf-8 -*-
"""v528 J9 probe v2: G4 silent-lock measurement + G5 B1 live acceptance. Zero code change.
Serves work copy ~/workspace/linji-work528-j9 on 127.0.0.1:8891, drives it with
Playwright (headless shell, proxy 127.0.0.1:18081 with localhost bypass).
Baseline: main 14703643 (v527 landed).

NOTE (probe method, verified 2026-12-10): rom159*/fresh/saveQ/contFromSlot are
closure-scoped inside the big script IIFE — NOT window globals. The probe therefore
uses only window-exposed entry points, exactly as a player would reach them:
  * start a game via the title-screen DOM button (新遊戲）
  * mutate the live global S (window.S) to build the old-save state, persist it with
    a direct localStorage write (saveQ itself is closure-scoped)
  * load it via the title-screen 繼續 button (cont -> contFromSlot)
  * trigger the migration through StoryOC.bumpRel (window.StoryOC), whose code path
    is bumpRel -> rom159GainAllowed -> rom159LockedWho -> rom159EnsureLock
    (verified by reading index.html L12423-12456, L34942-34967)
  * force-play a story node via window.StoryPlay.start(id, {force:true})
"""
import json, os, subprocess, sys, time, signal, urllib.request
from playwright.sync_api import sync_playwright

ROOT = "/home/hatch/workspace/linji-work528-j9"
HERE = os.path.join(ROOT, "qa528", "probe_j9")
SHOTS = os.path.join(HERE, "shots")
os.makedirs(SHOTS, exist_ok=True)
EXE = "/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"
PORT = 8891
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

SNAP_JS = """() => {
  try {
    const f = (typeof S !== 'undefined' && S && S.flags) ? S.flags : {};
    const r159 = (typeof S !== 'undefined' && S) ? (S.romance159 || null) : null;
    const mask = document.getElementById('mask');
    const maskOn = !!(mask && mask.classList && mask.classList.contains('on'));
    const maskTxt = mask ? (mask.innerText || '') : '';
    const toasts = [...document.querySelectorAll('.toast, [class*="toast"]')].map(e => (e.innerText||'').trim()).filter(Boolean);
    return {
      hasS: (typeof S !== 'undefined' && !!S),
      dayIndex: (typeof S !== 'undefined' && S) ? (S.dayIndex|0) : null,
      rel: (typeof S !== 'undefined' && S && S.story && S.story.rel) ? S.story.rel : null,
      flag: !!f.flag_romance_locked, who: f.romance_locked_who || null,
      pendingNotice: r159 ? (r159.pendingNotice || null) : null,
      maskOn, lockModal: maskTxt.indexOf('你心入面已經有人') >= 0,
      maskTxtHead: maskTxt.replace(/\\s+/g,' ').slice(0, 200),
      toasts
    };
  } catch(e) { return { err: String(e && e.message || e) }; }
}"""

RAW_FLAG_JS = """() => {
  try { const o = JSON.parse(localStorage.getItem('starVolunteer_map_v19w') || 'null');
    return o ? { flag: !!(o.flags && o.flags.flag_romance_locked), who: (o.flags && o.flags.romance_locked_who) || null,
      rel: (o.story && o.story.rel) || null } : null; } catch(e) { return { err: String(e) }; }
}"""

def click_visible_button(pg, texts):
    """Click first visible button whose text contains any of `texts`. Returns text or None."""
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
            boot = pg.evaluate("""() => ({ StoryPlay: typeof StoryPlay, StoryOC: typeof StoryOC,
              GiftShop: typeof GiftShop, S: (typeof S !== 'undefined' ? (S ? 'live' : 'null') : 'undef'),
              rom159LockedWho: typeof rom159LockedWho, fresh: typeof fresh,
              titleBtns: [...document.querySelectorAll('#v-start button')].filter(x=>x.offsetParent).map(x=>(x.innerText||'').trim().slice(0,20)) })""")
            print("BOOT:", json.dumps(boot, ensure_ascii=False), flush=True)
            RESULTS["boot"] = boot

            # ---- Start a new game via title screen, dismiss tutorial ----
            clicked = click_visible_button(pg, ["新遊戲"])
            print("clicked 新遊戲:", clicked, flush=True)
            pg.wait_for_timeout(2000)
            pg.screenshot(path=os.path.join(SHOTS, "00_after_newgame.png"))
            for i in range(10):
                c = click_visible_button(pg, ["跳過教學", "我知道了", "開始", "下一步"])
                print(f"tutorial dismiss {i}: clicked={c}", flush=True)
                pg.wait_for_timeout(900)
                live = pg.evaluate("() => ({ hasS: !!(typeof S !== 'undefined' && S), day: (typeof S !== 'undefined' && S) ? (S.dayIndex|0) : null, maskOn: !!(document.getElementById('mask')||{}).classList && document.getElementById('mask').classList.contains('on') })")
                print("  state:", json.dumps(live, ensure_ascii=False), flush=True)
                if c is None:
                    break
                if c in ("跳過教學", "我知道了", "開始"):
                    break
            pg.wait_for_timeout(800)
            pg.screenshot(path=os.path.join(SHOTS, "01_after_tutorial.png"))
            s0 = pg.evaluate(SNAP_JS)
            print("S0 live state:", json.dumps(s0, ensure_ascii=False), flush=True)
            RESULTS["after_new_game"] = s0
            if not s0.get("hasS"):
                print("ABORT: no live S after new game", flush=True)
                return

            # ---- Seed old-save state in live S: rel_hiu=5, NO lock flag; persist ----
            seed = pg.evaluate("""() => {
              try {
                S.flags = S.flags || {}; S.flags.tutorialDone = true;
                S.story = S.story || {}; S.story.rel = S.story.rel || {};
                S.story.rel.rel_hiu = 5;
                ['rel_choi','rel_lan','rel_xu','rel_yip','rel_so'].forEach(k => S.story.rel[k] = 0);
                delete S.flags.flag_romance_locked; delete S.flags.romance_locked_who;
                if (S.romance159) S.romance159.pendingNotice = null;
                localStorage.setItem('starVolunteer_map_v19w', JSON.stringify(S));
                return { ok: true, rel: S.story.rel };
              } catch(e) { return { ok: false, err: String(e && e.message || e) }; }
            }""")
            print("SEED:", json.dumps(seed, ensure_ascii=False), flush=True)
            RESULTS["seed"] = seed

            # ---- A3 (ecological): reload, load old save via 繼續 ----
            pg.reload(); pg.wait_for_timeout(2500)
            raw_before = pg.evaluate(RAW_FLAG_JS)
            print("A3 raw localStorage before cont:", json.dumps(raw_before, ensure_ascii=False), flush=True)
            clicked = click_visible_button(pg, ["繼續"])
            print("A3 clicked 繼續:", clicked, flush=True)
            pg.wait_for_timeout(3000)
            snap_a3 = pg.evaluate(SNAP_JS)
            raw_a3 = pg.evaluate(RAW_FLAG_JS)
            print("A3 after cont:", json.dumps(snap_a3, ensure_ascii=False), flush=True)
            print("A3 raw localStorage after cont:", json.dumps(raw_a3, ensure_ascii=False), flush=True)
            pg.screenshot(path=os.path.join(SHOTS, "a3_load_old_save.png"))
            RESULTS["a3_load_path"] = {"raw_before": raw_before, "after_cont": snap_a3, "raw_after": raw_a3}

            # ---- A1 (controlled): reset to old-save state, trigger via StoryOC.bumpRel ----
            pg.evaluate("() => { try { const m = document.getElementById('mask'); } catch(e) {} return 1; }")
            reset = pg.evaluate("""() => {
              const f = S.flags || (S.flags = {});
              delete f.flag_romance_locked; delete f.romance_locked_who;
              S.story = S.story || {}; S.story.rel = S.story.rel || {};
              S.story.rel.rel_hiu = 5;
              ['rel_choi','rel_lan','rel_xu','rel_yip','rel_so'].forEach(k => S.story.rel[k] = 0);
              if (!S.romance159) S.romance159 = {}; S.romance159.pendingNotice = null;
              localStorage.setItem('starVolunteer_map_v19w', JSON.stringify(S));
              return 'reset-done';
            }""")
            snap_before = pg.evaluate(SNAP_JS)
            bump = pg.evaluate("() => { try { return { ret: StoryOC.bumpRel('rel_choi', 1) }; } catch(e) { return { err: String(e && e.message || e) }; } }")
            pg.wait_for_timeout(800)
            snap_after = pg.evaluate(SNAP_JS)
            raw_after = pg.evaluate(RAW_FLAG_JS)
            print("A1 before:", json.dumps(snap_before, ensure_ascii=False), flush=True)
            print("A1 StoryOC.bumpRel('rel_choi',1) returned:", json.dumps(bump, ensure_ascii=False), flush=True)
            print("A1 after (1 trigger):", json.dumps(snap_after, ensure_ascii=False), flush=True)
            print("A1 raw localStorage after:", json.dumps(raw_after, ensure_ascii=False), flush=True)
            pg.screenshot(path=os.path.join(SHOTS, "a1_after_trigger.png"))
            RESULTS["a1_controlled"] = {"before": snap_before, "bumpRel": bump,
                                        "after": snap_after, "raw_after": raw_after}

            # ---- A2 (tie-break): both >=5, trigger via bumpRel('rel_lan',1) ----
            def reset_rels(mapping):
                pg.evaluate("""(m) => {
                  const f = S.flags || (S.flags = {});
                  delete f.flag_romance_locked; delete f.romance_locked_who;
                  S.story = S.story || {}; S.story.rel = S.story.rel || {};
                  ['rel_hiu','rel_choi','rel_lan','rel_xu','rel_yip','rel_so'].forEach(k => S.story.rel[k] = 0);
                  Object.keys(m).forEach(k => S.story.rel[k] = m[k]);
                  if (!S.romance159) S.romance159 = {}; S.romance159.pendingNotice = null;
                  localStorage.setItem('starVolunteer_map_v19w', JSON.stringify(S));
                  return 1;
                }""", mapping)
                pg.wait_for_timeout(400)
            RESULTS["a2_tiebreak"] = {}
            for name, mapping in [
                ("tie_5v5_hiu_choi", {"rel_hiu": 5, "rel_choi": 5}),
                ("choi6_hiu5", {"rel_hiu": 5, "rel_choi": 6}),
                ("choi5_only", {"rel_choi": 5}),
            ]:
                reset_rels(mapping)
                bump = pg.evaluate("() => { try { return { ret: StoryOC.bumpRel('rel_lan', 1) }; } catch(e) { return { err: String(e && e.message || e) }; } }")
                pg.wait_for_timeout(500)
                snap = pg.evaluate(SNAP_JS)
                print(f"A2 {name}: bumpRel={json.dumps(bump, ensure_ascii=False)} flag={snap.get('flag')} who={snap.get('who')} pending={snap.get('pendingNotice')} lockModal={snap.get('lockModal')}", flush=True)
                RESULTS["a2_tiebreak"][name] = {"mapping": mapping, "bumpRel": bump, "snap": snap}
            pg.screenshot(path=os.path.join(SHOTS, "a2_tie_5v5.png"))

            # ---- B1: longest main-node beat, force-play, page through ----
            nodes = pg.evaluate("""() => {
              const out = {};
              const ids = ['N1','N2','N3','N4','N5','N6','N7','N8','N9','N10','N11','N12','N13','N14','N15','N16','N17','R_hiu_meet','R_choi_meet'];
              ids.forEach(id => {
                try {
                  const n = StoryOC.findNodeRaw(id);
                  if (!n) { out[id] = null; return; }
                  const beats = n.beats || [];
                  let maxLen = 0, totalLines = 0;
                  beats.forEach(b => {
                    const ls = Array.isArray(b && b.lines) ? b.lines : (b && b.line ? [b.line] : (b && typeof b.text === 'string' ? [b.text] : []));
                    totalLines += ls.length;
                    ls.forEach(t => { maxLen = Math.max(maxLen, String(t).length); });
                  });
                  out[id] = { beats: beats.length, totalLines, maxLen, title: n.title || '' };
                } catch(e) { out[id] = { err: String(e) }; }
              });
              return out;
            }""")
            print("B1 node scan:", json.dumps(nodes, ensure_ascii=False), flush=True)
            RESULTS["b1_node_scan"] = nodes
            best_id, best = None, None
            for k, v in nodes.items():
                if v and isinstance(v, dict) and "maxLen" in v:
                    if best is None or v["maxLen"] > best["maxLen"]:
                        best_id, best = k, v
            print("B1 chosen node:", best_id, best, flush=True)
            RESULTS["b1_chosen"] = {"id": best_id, "info": best}
            started = pg.evaluate("""(id) => { try { return !!StoryPlay.start(id, { force: true }); } catch(e) { return 'err:' + (e && e.message || e); } }""", best_id)
            pg.wait_for_timeout(1500)
            print("B1 StoryPlay.start:", started, flush=True)
            RESULTS["b1_started"] = started
            pages = []
            for i in range(14):
                st = pg.evaluate("""() => {
                  const plate = document.querySelector('.sp-plate');
                  const mask = document.getElementById('mask');
                  const txt = mask ? (mask.innerText || '') : '';
                  const btns = [...document.querySelectorAll('#modal-btns button')].filter(b => b.offsetParent).map(b => (b.innerText||'').trim());
                  const hasSlashNum = /\\d+\\s*\\/\\s*\\d+/.test(txt);
                  const hasJuNum = /第\\s*\\d+\\s*[\\/／]\\s*\\d+\\s*句/.test(txt);
                  return { page441: plate ? (plate.getAttribute('data-page441') || null) : null,
                    btns, hasSlashNum, hasJuNum, txtHead: txt.replace(/\\s+/g,' ').slice(0, 120) };
                }""")
                pages.append({"page_idx": i, **st})
                print(f"B1 page {i}: page441={st['page441']} btns={st['btns']} slashNum={st['hasSlashNum']} juNum={st['hasJuNum']}", flush=True)
                pg.screenshot(path=os.path.join(SHOTS, f"b1_{best_id}_p{i}.png"))
                if st["page441"] != "▸":
                    break
                clicked = pg.evaluate("""() => {
                  const b = document.querySelector('#modal-btns button.p') || [...document.querySelectorAll('#modal-btns button')].find(x => (x.innerText||'').includes('繼續'));
                  if (!b) return false; b.click(); return true;
                }""")
                if not clicked:
                    print("B1: no primary button to advance", flush=True)
                    break
                pg.wait_for_timeout(1200)
            RESULTS["b1_pages"] = pages
            b.close()
    finally:
        try:
            srv.send_signal(signal.SIGTERM); srv.wait(timeout=5)
        except Exception:
            try: srv.kill()
            except Exception: pass
    with open(os.path.join(HERE, "probe_j9_results.json"), "w", encoding="utf-8") as f:
        json.dump(RESULTS, f, ensure_ascii=False, indent=2)
    print("RESULTS WRITTEN", flush=True)

if __name__ == "__main__":
    main()
