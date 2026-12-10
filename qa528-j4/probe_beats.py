# -*- coding: utf-8 -*-
"""v528 J4 逐 beat 溢出探測：播一晚 gallery 典禮，逐 beat 點按快進，記錄每 beat
stage scrollHeight / frame bottom / caption 高 / phase 文案，搵最爆嗰拍。
用法：pwenv49 python qa528-j4/probe_beats.py [width] [height]"""
import sys, os, json
from playwright.sync_api import sync_playwright

W = int(sys.argv[1]) if len(sys.argv) > 1 else 390
H = int(sys.argv[2]) if len(sys.argv) > 2 else 844
BASE = "http://127.0.0.1:8894/index.html"
EXE = "/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"

JS_PLAY = """(cid) => {
  window.__j4done = false;
  const b = window.__awards.build({ ceremonyId: cid, year: 1990 });
  window.__awards.play62(b, () => { window.__j4done = true; });
  return { ok: true, night: (window.__awards.night208(b) || []).length };
}"""

JS_GEOM = """() => {
  const st = document.querySelector('.awd62-stage');
  const fr = document.querySelector('.awd62-frame');
  const cap = document.querySelector('.awd62-caption');
  const ph = document.querySelector('.awd419-phase');
  const prog = document.querySelector('.awd418-progress');
  const foot = document.querySelector('.awd528-foot');
  const r = el => el ? Math.round(el.getBoundingClientRect().bottom) : null;
  return { scrollH: st ? st.scrollHeight : null, clientH: st ? st.clientHeight : null,
    frameBottom: r(fr), capH: cap ? Math.round(cap.getBoundingClientRect().height) : null,
    capTxt: cap ? cap.textContent.slice(0, 24) : null,
    phase: ph ? ph.textContent : null,
    progBottom: r(prog), footBottom: r(foot), done: !!window.__j4done };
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
    print("play:", pg.evaluate(JS_PLAY, "award_harbour_film"))
    worst = 0
    for i in range(40):
        pg.wait_for_timeout(250)
        g = pg.evaluate(JS_GEOM)
        over = (g["scrollH"] or 0) - (g["clientH"] or 0)
        worst = max(worst, over)
        print(f"beat {i:2d} over={over:+4d} frameBot={g['frameBottom']} capH={g['capH']} phase={g['phase']!r} cap={g['capTxt']!r} done={g['done']}")
        if g["done"]:
            break
        # 點舞台快進（避開跳過掣：點 canvas 中央）
        try:
            pg.mouse.click(W // 2, 200)
        except Exception as e:
            print("click fail", e)
            break
        pg.wait_for_timeout(120)
        if pg.evaluate("() => !document.querySelector('.awd62-stage')"):
            print("stage gone (done)")
            break
    print("WORST overflow:", worst, "pageerrors:", errs)
    b.close()
