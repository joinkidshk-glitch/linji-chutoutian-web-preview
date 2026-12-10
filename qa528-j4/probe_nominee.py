# -*- coding: utf-8 -*-
"""v528 J4 入圍夜探測：合成一格 nominated pack（玩家＋3 對手），驗 enter 短行入
（開場企位 → enter 台上行入，唔跳返台側）、逐 beat 幾何、跳過掣成晚完。
用法：pwenv49 python qa528-j4/probe_nominee.py [width] [height]"""
import sys, os, json
from playwright.sync_api import sync_playwright

W = int(sys.argv[1]) if len(sys.argv) > 1 else 390
H = int(sys.argv[2]) if len(sys.argv) > 2 else 844
BASE = "http://127.0.0.1:8894/index.html"
EXE = "/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shots", "nominee")
os.makedirs(OUT, exist_ok=True)

JS_PLAY_NOM = """() => {
  window.__j4done = false;
  const base = window.__awards.build({ ceremonyId: 'award_harbour_film', year: 1990 });
  const night = window.__awards.night208(base) || [];
  const cat0 = night[0];
  const fellows = (cat0 ? cat0.fellows : []).slice(0, 3).map(f => ({
    star: f.star, title: f.title, starId: f.starId, gigId: f.gigId, poster: f.poster }));
  const pack = Object.assign({}, base, {
    bestOutcome: 'nominated', repWork62: '《寒江雪》',
    categories: [{ id: 'cat_film_lead_m', label: '最佳男主角', outcome: 'nominated',
      repWorkTitle: '《寒江雪》', fellows63: fellows,
      winner63: fellows[0] ? { star: fellows[0].star, title: fellows[0].title } : null }]
  });
  const n2 = window.__awards.night208(pack) || [];
  window.__awards.play62(pack, () => { window.__j4done = true; });
  return { night: n2.map(x => x.id + ':' + x.outcome + ':p' + (x.isPlayer?1:0) + ':f' + x.fellows.length),
    beats: window.__awards.beats62(pack).map(b => b.id + ':' + b.ms) };
}"""

JS_GEOM = """() => {
  const st = document.querySelector('.awd62-stage');
  const cap = document.querySelector('.awd62-caption');
  const foot = document.querySelector('.awd528-foot');
  return { scrollH: st ? st.scrollHeight : null, clientH: st ? st.clientHeight : null,
    capTxt: cap ? cap.textContent.slice(0, 40) : null,
    footTxt: foot ? foot.textContent : null, done: !!window.__j4done,
    stage: !!st };
}"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=EXE, args=[
        "--no-sandbox", "--proxy-server=http://127.0.0.1:18081",
        "--ignore-certificate-errors"])
    pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(BASE, wait_until="load")
    pg.wait_for_function("() => !!window.__awards", timeout=30000)
    pg.wait_for_timeout(500)
    print("play:", json.dumps(pg.evaluate(JS_PLAY_NOM), ensure_ascii=False))
    for t, name in ((200, "nom_open_200ms"), (1400, "nom_enter_1400ms"),
                    (2600, "nom_cattitle_2600ms"), (5000, "nom_nominee_5000ms")):
        pg.wait_for_timeout(t if name == "nom_open_200ms" else (1200 if name == "nom_enter_1400ms" else (1200 if name == "nom_cattitle_2600ms" else 2400)))
        g = pg.evaluate(JS_GEOM)
        print(name, json.dumps(g, ensure_ascii=False))
        pg.screenshot(path=os.path.join(OUT, f"{W}x{H}_{name}.png"))
    pg.click(".awd62-skip", timeout=5000)
    pg.wait_for_timeout(500)
    print("after skip: stage =", pg.evaluate("() => !!document.querySelector('.awd62-stage')"),
          "done =", pg.evaluate("() => !!window.__j4done"))
    print("pageerrors:", errs)
    b.close()
