# -*- coding: utf-8 -*-
"""v528 J4 典禮開場實駕：baseline / after 兩用。
用法：pwenv49 python qa528-j4/drive_j4.py [tag] [width] [height]
  tag 預設 baseline；量黑帶＋開場頭三秒＋四場橫額色＋跳過掣成晚完。
  直接經 window.__awards.build/play62 播典禮（合成 pack，唔經存檔播種）。"""
import sys, os, json
from playwright.sync_api import sync_playwright

TAG = sys.argv[1] if len(sys.argv) > 1 else "baseline"
W = int(sys.argv[2]) if len(sys.argv) > 2 else 390
H = int(sys.argv[3]) if len(sys.argv) > 3 else 844
BASE = "http://127.0.0.1:8894/index.html"
EXE = "/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shots", TAG)
os.makedirs(OUT, exist_ok=True)

JS_BUILD = """() => {
  const b = window.__awards.build({ ceremonyId: 'award_harbour_film', year: 1990 });
  const n = window.__awards.night208(b);
  return { ok: !!b, best: b && b.bestOutcome, cats: (b && b.categories || []).map(c => c.id + ':' + c.outcome),
    night: n ? n.map(x => x.id + ':' + x.outcome + ':p' + (x.isPlayer?1:0) + ':f' + x.fellows.length) : null,
    displayName: b && b.displayName, venue: b && b.venue99, day: b && b.ceremonyDay213 };
}"""

JS_PLAY = """(cid) => {
  window.__j4done = false;
  const b = window.__awards.build({ ceremonyId: cid, year: 1990 });
  if (!b) return { ok: false };
  window.__awards.play62(b, () => { window.__j4done = true; });
  return { ok: true, best: b.bestOutcome, displayName: b.displayName,
    night: (window.__awards.night208(b) || []).length };
}"""

JS_GEOM = """() => {
  const st = document.querySelector('.awd62-stage');
  const fr = document.querySelector('.awd62-frame');
  const cv = document.querySelector('.awd62-canvas');
  const cap = document.querySelector('.awd62-caption');
  const cards = document.querySelector('.awd63-cards');
  const prog = document.querySelector('.awd418-progress');
  const ban = document.querySelector('.awd181-banner');
  const foot = document.querySelector('.awd528-foot');
  const r = el => el ? (() => { const b = el.getBoundingClientRect();
    return { top: Math.round(b.top), bottom: Math.round(b.bottom), h: Math.round(b.height) }; })() : null;
  const cs = ban ? getComputedStyle(ban) : null;
  return { ih: window.innerHeight, iw: window.innerWidth,
    docScrollH: document.documentElement.scrollHeight,
    stageScrollH: st ? st.scrollHeight : null, stageClientH: st ? st.clientHeight : null,
    stageScrollTop: st ? st.scrollTop : null,
    frame: r(fr), canvas: r(cv), caption: r(cap), cards: r(cards), progress: r(prog), foot: r(foot),
    bannerText: ban ? ban.textContent : null,
    bannerBg: cs ? cs.backgroundImage.slice(0, 120) : null,
    bannerBgColor: cs ? cs.backgroundColor : null,
    canvasH_attr: cv ? cv.getAttribute('height') : null,
    footText: foot ? foot.textContent : null,
    done: !!window.__j4done };
}"""

JS_PIXELS = """() => {
  const cv = document.querySelector('.awd62-canvas');
  if (!cv) return null;
  const ctx = cv.getContext('2d');
  const d = ctx.getImageData(0, 0, cv.width, cv.height).data;
  let nonDark = 0, total = 0;
  for (let i = 0; i < d.length; i += 400) {
    total++;
    if (d[i] + d[i+1] + d[i+2] > 90) nonDark++;
  }
  return { sampled: total, litFrac: +(nonDark / total).toFixed(3) };
}"""

CEREMONIES = [
    ("award_harbour_ad", "ad"),
    ("award_golddisc_music", "music"),
    ("award_harbour_film", "film"),
    ("award_singho_tv", "tv"),
]

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=EXE, args=[
        "--no-sandbox", "--proxy-server=http://127.0.0.1:18081",
        "--ignore-certificate-errors"])
    pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
    errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(BASE, wait_until="load")
    pg.wait_for_function("() => !!window.__awards", timeout=30000)
    pg.wait_for_timeout(800)
    print("build:", json.dumps(pg.evaluate(JS_BUILD), ensure_ascii=False))
    # --- 開場頭三秒：film 場，300ms / 1500ms / 2900ms ---
    print("play film:", json.dumps(pg.evaluate(JS_PLAY, "award_harbour_film"), ensure_ascii=False))
    for t, name in ((300, "open_300ms"), (1500, "open_1500ms"), (2900, "open_2900ms")):
        pg.wait_for_timeout(t if name == "open_300ms" else (1200 if name == "open_1500ms" else 1400))
        g = pg.evaluate(JS_GEOM)
        px = pg.evaluate(JS_PIXELS)
        print(name, "geom:", json.dumps(g, ensure_ascii=False), "pixels:", px)
        pg.screenshot(path=os.path.join(OUT, f"{W}x{H}_{name}.png"))
    # --- 跳過掣：成晚完 ---
    pg.click(".awd62-skip", timeout=5000)
    pg.wait_for_timeout(600)
    print("after skip: stage present =", pg.evaluate("() => !!document.querySelector('.awd62-stage')"),
          "done =", pg.evaluate("() => !!window.__j4done"))
    # --- 四場開場：每場 300ms 截圖＋橫額色 ---
    for cid, short in CEREMONIES:
        print("play", cid, ":", json.dumps(pg.evaluate(JS_PLAY, cid), ensure_ascii=False))
        pg.wait_for_timeout(300)
        g = pg.evaluate(JS_GEOM)
        print(short, "geom:", json.dumps(g, ensure_ascii=False))
        pg.screenshot(path=os.path.join(OUT, f"{W}x{H}_ceremony_{short}.png"))
        pg.click(".awd62-skip", timeout=5000)
        pg.wait_for_timeout(400)
    print("pageerrors:", errors)
    b.close()
print("shots in", OUT)
