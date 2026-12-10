# -*- coding: utf-8 -*-
"""v528 J9 probe F: corrected E4 — fresh bump 4 -> 5 at push1 stage.
probe_j9e E4 was mis-designed: with only R_hiu_meet done the pace cap is 3,
so bumpRel('rel_hiu',1) from a seeded rel 4 gains nothing (rel stayed 4) and
rom159CheckLock correctly took the soft-warn branch (next=4). The real fresh
bump-to-5 path needs the push1 stage (cap 5): seed R_hiu_push1 done + rel 4,
then bumpRel('rel_hiu',1) must reach 5 and rom159CheckLock must take the
rom159SetLock(who,false) branch (notice + toast), with the rom159EnsureLock
tail NOT overwriting it (guard: only set pendingNotice when none exists).
Expect: rel 5, flag true, who hiu, pendingNotice exactly {type:lock,who:hiu}.
"""
import json, os, subprocess, time, signal, urllib.request
from playwright.sync_api import sync_playwright

ROOT = "/home/hatch/workspace/linji-work528-j9"
HERE = os.path.join(ROOT, "qa528", "probe_j9")
SHOTS = os.path.join(HERE, "shots")
os.makedirs(SHOTS, exist_ok=True)
EXE = "/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"
PORT = 8897
URL = f"http://127.0.0.1:{PORT}/index.html"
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
    const maskTxt = mask ? (mask.innerText || '') : '';
    const toasts = [...document.querySelectorAll('.toast, [class*="toast"]')].map(e => (e.innerText||'').trim()).filter(Boolean);
    return {
      hasS: (typeof S !== 'undefined' && !!S),
      rel: (typeof S !== 'undefined' && S && S.story && S.story.rel) ? S.story.rel : null,
      flag: !!f.flag_romance_locked, who: f.romance_locked_who || null,
      pendingNotice: r159 ? (r159.pendingNotice || null) : null,
      lockModal: maskTxt.indexOf('你心入面已經有人') >= 0,
      maskTxtHead: maskTxt.replace(/\\s+/g,' ').slice(0, 200),
      toasts
    };
  } catch(e) { return { err: String(e && e.message || e) }; }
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
            seed = pg.evaluate("""() => {
              try {
                S.flags = S.flags || {}; S.flags.tutorialDone = true;
                S.story = S.story || {}; S.story.rel = S.story.rel || {};
                S.story.rel.rel_hiu = 4;
                ['rel_choi','rel_lan','rel_xu','rel_yip','rel_so'].forEach(k => S.story.rel[k] = 0);
                S.story.done = S.story.done || {};
                S.story.done['R_hiu_meet'] = true; S.story.done['R_hiu_push1'] = true;
                delete S.flags.flag_romance_locked; delete S.flags.romance_locked_who;
                if (!S.romance159) S.romance159 = {}; S.romance159.pendingNotice = null;
                localStorage.setItem('starVolunteer_map_v19w', JSON.stringify(S));
                return { ok: true, rel: S.story.rel, done: ['R_hiu_meet','R_hiu_push1'] };
              } catch(e) { return { ok: false, err: String(e && e.message || e) }; }
            }""")
            print("SEED:", json.dumps(seed, ensure_ascii=False), flush=True)
            before = pg.evaluate(SNAP_JS)
            print("BEFORE:", json.dumps(before, ensure_ascii=False), flush=True)
            bump = pg.evaluate("() => { try { return { ret: StoryOC.bumpRel('rel_hiu', 1) }; } catch(e) { return { err: String(e && e.message || e) }; } }")
            pg.wait_for_timeout(800)
            after = pg.evaluate(SNAP_JS)
            print("BUMP:", json.dumps(bump, ensure_ascii=False), flush=True)
            print("AFTER:", json.dumps(after, ensure_ascii=False), flush=True)
            pg.screenshot(path=os.path.join(SHOTS, "e4_fixed_fresh_bump.png"))
            RESULTS["e4_fixed"] = {"seed": seed, "before": before, "bumpRel": bump, "after": after}
            print("E4-fixed PASS:",
                  (after.get("rel") or {}).get("rel_hiu") == 5
                  and after.get("flag") is True and after.get("who") == "hiu"
                  and after.get("pendingNotice") == {"type": "lock", "who": "hiu"}, flush=True)
            b.close()
    finally:
        try:
            srv.send_signal(signal.SIGTERM); srv.wait(timeout=5)
        except Exception:
            try: srv.kill()
            except Exception: pass
    with open(os.path.join(HERE, "probe_j9f_results.json"), "w", encoding="utf-8") as f:
        json.dump(RESULTS, f, ensure_ascii=False, indent=2)
    print("RESULTS WRITTEN", flush=True)

if __name__ == "__main__":
    main()
