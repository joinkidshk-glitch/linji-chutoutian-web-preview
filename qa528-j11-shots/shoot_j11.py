# -*- coding: utf-8 -*-
"""J11 實機截圖 v2：行真實流程——新遊戲 → 播種 S.starDay.presence → 撳入地點 → enc79TryIntercept 觸發初遇。
4 場（全部係改寫後嘅初遇首句）：ngai@film_harbour（維港電影門口）、chung@rec_star（天星音樂大堂）、
chai@tvb_longmen（星河電視台廠景）、ching@rec_star（天星音樂排練室）。
hon／kong 係 ENC423_NO_ART，正常流程唔觸發，故唔入截圖（以靜態 grep 核實）。
用法：/home/hatch/pwenv49/bin/python qa528-j11-shots/shoot_j11.py
"""
import sys, os, json, subprocess, time
ROOT = "/home/hatch/workspace/linji-work528-j11"
OUT = os.path.join(ROOT, "qa528-j11-shots")
EXE = "/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"
PORT = 8965
URL = f"http://127.0.0.1:{PORT}/index.html?softPreview=1"
sys.path.insert(0, "/home/hatch/pwenv49/lib/python3.11/site-packages")

from playwright.sync_api import sync_playwright

CASES = [
    ("ngai_wingnaam", "film_harbour", "維港電影", "j11_ngai_film_harbour.png"),
    ("chung_choning", "rec_star", "天星音樂", "j11_chung_rec_star.png"),
    ("chai_zanhoi", "tvb_longmen", "星河電視台", "j11_chai_tvb_longmen.png"),
    ("ching_tinlok", "rec_star", "天星音樂", "j11_ching_rec_star.png"),
]

def click_first(pg, texts, wait=900):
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

def main():
    srv = subprocess.Popen(["python3", "-m", "http.server", str(PORT)], cwd=ROOT,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    results = {}
    try:
        with sync_playwright() as pw:
            b = pw.chromium.launch(executable_path=EXE, args=["--no-sandbox"])
            ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
            pg = ctx.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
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
            print("S:", pg.evaluate("() => window.S ? ('day ' + S.dayIndex) : 'no S'"), flush=True)
            # 去地圖：home 畫面撳「去何生事務所」會入地圖；等 v-map:on
            for _ in range(10):
                on = pg.evaluate("() => { const m = document.getElementById('v-map'); return !!(m && m.classList.contains('on')); }")
                if on: break
                try: pg.locator('button:has-text("去何生事務所")').first.click(timeout=1500)
                except Exception: pass
                pg.wait_for_timeout(1000)
            print("map on:", pg.evaluate("() => { const m = document.getElementById('v-map'); return !!(m && m.classList.contains('on')); }"), flush=True)
            for star, loc, locname, fn in CASES:
                pg.evaluate("(a) => { S.starDay = {day: S.dayIndex|0, presence: {[a.loc]: [a.star]}, triggered: 0, doneToday: {}}; }",
                            {"star": star, "loc": loc})
                pg.evaluate("(sel) => { const p = document.querySelector(sel); if (p) p.click(); }", '.pin[data-loc="' + loc + '"]')
                r = "js-pin:" + loc
                pg.wait_for_timeout(2000)
                info = pg.evaluate("""() => {
                  const ov = document.getElementById('enc79-overlay');
                  const line = document.querySelector('.e79-line');
                  const name = document.querySelector('.e79-name');
                  const bg = document.querySelector('.e79-bg');
                  return {clicked: true, enc: !!ov, line: line ? line.textContent : '', name: name ? name.textContent : '',
                          bg: bg ? (bg.getAttribute('src')||'').split('/').pop() : ''};
                }""")
                print(star, "@", loc, "click=", r, "->", json.dumps(info, ensure_ascii=False), flush=True)
                results[fn] = info
                if info["enc"]:
                    pg.screenshot(path=os.path.join(OUT, fn))
                pg.evaluate("""() => { const o = document.getElementById('enc79-overlay'); if (o) o.remove();
                  try { const sh = document.getElementById('loc-sheet'); if (sh) sh.classList.remove('on'); } catch(e){}
                  try { if (typeof closeSheet === 'function') closeSheet(); } catch(e){} }""")
                pg.wait_for_timeout(800)
                # 遇完直接清 overlay 返地圖（攔截發生喺 sheet 之前，v-map 仍在）
                pg.evaluate("() => { const sh = document.getElementById('loc-sheet'); if (sh) sh.classList.remove('on'); }")
                pg.wait_for_timeout(800)
            print("PAGEERRORS:", errs, flush=True)
            b.close()
    finally:
        srv.terminate()
    json.dump(results, open(os.path.join(OUT, "shots.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print("DONE", flush=True)

if __name__ == "__main__":
    main()
