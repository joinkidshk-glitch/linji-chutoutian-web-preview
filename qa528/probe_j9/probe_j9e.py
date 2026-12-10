# -*- coding: utf-8 -*-
"""v528 J9 probe E: G4 migration-notice FIX verification (post-code-change).
Runs against the FIXED build (rom159EnsureLock now sets pendingNotice on
first-time/migration lock). Reuses probe_j9.py method: window-exposed entry
points only (rom159* are closure-scoped, NOT window globals).
Checks:
  E1 old-save load: rel_hiu=5, no flag -> after 繼續： flag true, who hiu,
     pendingNotice {type:lock, who:hiu} (live + raw localStorage).
  E2 real flush path: 返回地圖 -> pin tvb_longmen -> openLoc calls
     rom159FlushNotices -> lock modal 「你心入面已經有人喇」+ 林曉晴；
     關閉後 pendingNotice 已消耗 (null)。
  E3 tie 5v5 (hiu+choi): bumpRel trigger -> who hiu, notice lock/hiu.
  E4 fresh bump path (hiu 4 -> 5 via bumpRel): rom159SetLock notice stands,
     EnsureLock tail does NOT overwrite/duplicate it (pendingNotice still
     exactly {type:lock, who:hiu}).
  E5 no false positive: all rel 0, bumpRel -> flag false, pendingNotice null.
"""
import json, os, subprocess, time, signal, urllib.request
from playwright.sync_api import sync_playwright

ROOT = "/home/hatch/workspace/linji-work528-j9"
HERE = os.path.join(ROOT, "qa528", "probe_j9")
SHOTS = os.path.join(HERE, "shots")
os.makedirs(SHOTS, exist_ok=True)
EXE = "/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"
PORT = 8895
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
      maskTxtHead: maskTxt.replace(/\\s+/g,' ').slice(0, 300),
      toasts
    };
  } catch(e) { return { err: String(e && e.message || e) }; }
}"""

RAW_JS = """() => {
  try { const o = JSON.parse(localStorage.getItem('starVolunteer_map_v19w') || 'null');
    return o ? { flag: !!(o.flags && o.flags.flag_romance_locked), who: (o.flags && o.flags.romance_locked_who) || null,
      rel: (o.story && o.story.rel) || null,
      pendingNotice: (o.romance159 && o.romance159.pendingNotice) || null } : null; } catch(e) { return { err: String(e) }; }
}"""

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
            pg.wait_for_timeout(800)
            s0 = pg.evaluate(SNAP_JS)
            print("S0:", json.dumps(s0, ensure_ascii=False), flush=True)
            if not s0.get("hasS"):
                print("ABORT: no live S", flush=True)
                return

            # ---- E1: seed old-save, reload, load via 繼續 ----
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
            pg.reload(); pg.wait_for_timeout(2500)
            raw_before = pg.evaluate(RAW_JS)
            print("E1 raw before cont:", json.dumps(raw_before, ensure_ascii=False), flush=True)
            print("E1 clicked 繼續:", click_visible_button(pg, ["繼續"]), flush=True)
            pg.wait_for_timeout(3000)
            snap_e1 = pg.evaluate(SNAP_JS)
            raw_e1 = pg.evaluate(RAW_JS)
            print("E1 after cont:", json.dumps(snap_e1, ensure_ascii=False), flush=True)
            print("E1 raw after cont:", json.dumps(raw_e1, ensure_ascii=False), flush=True)
            pg.screenshot(path=os.path.join(SHOTS, "e1_after_load.png"))
            RESULTS["e1_load"] = {"raw_before": raw_before, "after_cont": snap_e1, "raw_after": raw_e1}
            print("E1 PASS:", snap_e1.get("flag") is True and snap_e1.get("who") == "hiu"
                  and snap_e1.get("pendingNotice") == {"type": "lock", "who": "hiu"}, flush=True)

            # ---- E2: real flush path via map pin (openLoc -> rom159FlushNotices) ----
            print("E2 返回地圖:", click_visible_button(pg, ["返回地圖"]), flush=True)
            pg.wait_for_timeout(1500)
            pin = pg.evaluate("""() => {
              const el = document.querySelector('[data-loc="tvb_longmen"]');
              if (!el) return 'no-pin';
              el.click(); return 'clicked-pin';
            }""")
            pg.wait_for_timeout(2000)
            print("E2 pin tvb_longmen:", pin, flush=True)
            snap_e2 = pg.evaluate(SNAP_JS)
            print("E2 after pin:", json.dumps(snap_e2, ensure_ascii=False), flush=True)
            pg.screenshot(path=os.path.join(SHOTS, "e2_lock_modal.png"))
            RESULTS["e2_flush_modal"] = {"pin": pin, "snap": snap_e2}
            print("E2 PASS (lock modal shown):", snap_e2.get("lockModal") is True
                  and "林曉晴" in (snap_e2.get("maskTxtHead") or ""), flush=True)
            # dismiss modal, confirm notice consumed
            print("E2 dismiss:", click_visible_button(pg, ["知道喇", "關閉", "返回"]), flush=True)
            pg.wait_for_timeout(1200)
            snap_e2b = pg.evaluate(SNAP_JS)
            print("E2 after dismiss:", json.dumps(snap_e2b, ensure_ascii=False), flush=True)
            pg.screenshot(path=os.path.join(SHOTS, "e2_after_dismiss.png"))
            RESULTS["e2_after_dismiss"] = snap_e2b
            print("E2 PASS (notice consumed):", snap_e2b.get("pendingNotice") is None
                  and snap_e2b.get("flag") is True, flush=True)

            # ---- E3/E4/E5: controlled bumpRel triggers ----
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

            reset_rels({"rel_hiu": 5, "rel_choi": 5})
            bump = pg.evaluate("() => { try { return { ret: StoryOC.bumpRel('rel_lan', 1) }; } catch(e) { return { err: String(e && e.message || e) }; } }")
            pg.wait_for_timeout(600)
            snap_e3 = pg.evaluate(SNAP_JS)
            print("E3 tie 5v5:", json.dumps(snap_e3, ensure_ascii=False), flush=True)
            RESULTS["e3_tie"] = {"bumpRel": bump, "snap": snap_e3}
            print("E3 PASS:", snap_e3.get("who") == "hiu" and snap_e3.get("pendingNotice") == {"type": "lock", "who": "hiu"}, flush=True)

            reset_rels({"rel_hiu": 4})
            bump = pg.evaluate("() => { try { return { ret: StoryOC.bumpRel('rel_hiu', 1) }; } catch(e) { return { err: String(e && e.message || e) }; } }")
            pg.wait_for_timeout(600)
            snap_e4 = pg.evaluate(SNAP_JS)
            print("E4 fresh bump 4->5:", json.dumps(snap_e4, ensure_ascii=False), flush=True)
            RESULTS["e4_fresh_bump"] = {"bumpRel": bump, "snap": snap_e4}
            print("E4 PASS (single lock notice, not overwritten):",
                  snap_e4.get("flag") is True and snap_e4.get("who") == "hiu"
                  and snap_e4.get("pendingNotice") == {"type": "lock", "who": "hiu"}, flush=True)

            reset_rels({})
            bump = pg.evaluate("() => { try { return { ret: StoryOC.bumpRel('rel_lan', 1) }; } catch(e) { return { err: String(e && e.message || e) }; } }")
            pg.wait_for_timeout(600)
            snap_e5 = pg.evaluate(SNAP_JS)
            print("E5 no-lock bump:", json.dumps(snap_e5, ensure_ascii=False), flush=True)
            RESULTS["e5_no_false_positive"] = {"bumpRel": bump, "snap": snap_e5}
            print("E5 PASS:", snap_e5.get("flag") is False and snap_e5.get("pendingNotice") is None, flush=True)
            b.close()
    finally:
        try:
            srv.send_signal(signal.SIGTERM); srv.wait(timeout=5)
        except Exception:
            try: srv.kill()
            except Exception: pass
    with open(os.path.join(HERE, "probe_j9e_results.json"), "w", encoding="utf-8") as f:
        json.dump(RESULTS, f, ensure_ascii=False, indent=2)
    print("RESULTS WRITTEN", flush=True)

if __name__ == "__main__":
    main()
