# -*- coding: utf-8 -*-
"""v528 J4 開場第一幀取證：播 gallery 典禮，150ms／600ms 即刻經 canvas.toDataURL()
取幀（唔經 Playwright 截圖延遲），證 beat 0（open 1200ms）內台上已有人。
用法：pwenv49 python qa528-j4/probe_firstframe.py"""
import sys, os, base64
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8894/index.html"
EXE = "/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shots", "firstframe")
os.makedirs(OUT, exist_ok=True)

JS_PLAY = """() => {
  const b = window.__awards.build({ ceremonyId: 'award_harbour_film', year: 1990 });
  window.__t0 = performance.now();
  window.__awards.play62(b, () => {});
  return true;
}"""

JS_FRAME = """() => {
  const cv = document.querySelector('.awd62-canvas');
  if (!cv) return null;
  const ctx = cv.getContext('2d');
  // 人物帶：邏輯 y 200-320（地板上），三個企位 x 75/240/405 附近 ±25
  let dark = 0, total = 0;
  for (const cx of [75, 240, 405]) {
    const d = ctx.getImageData(cx * 1.5 - 30, 200 * 1.5, 60, 120 * 1.5).data;
    for (let i = 0; i < d.length; i += 16) {
      total++;
      const r = d[i], g = d[i+1], bl = d[i+2];
      if (r < 90 && g < 90 && bl < 110) dark++;
    }
  }
  return { elapsed: Math.round(performance.now() - window.__t0),
    darkFrac: +(dark / total).toFixed(3), dataUrl: cv.toDataURL('image/png') };
}"""

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=EXE, args=[
        "--no-sandbox", "--proxy-server=http://127.0.0.1:18081",
        "--ignore-certificate-errors"])
    pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
    pg.goto(BASE, wait_until="load")
    pg.wait_for_function("() => !!window.__awards", timeout=30000)
    pg.wait_for_timeout(500)
    pg.evaluate(JS_PLAY)
    for name, wait in (("ff_150ms", 150), ("ff_600ms", 450)):
        pg.wait_for_timeout(wait)
        r = pg.evaluate(JS_FRAME)
        print(name, "elapsed:", r["elapsed"], "ms  darkFrac(figure band):", r["darkFrac"])
        with open(os.path.join(OUT, name + ".png"), "wb") as f:
            f.write(base64.b64decode(r["dataUrl"].split(",", 1)[1]))
    b.close()
print("saved in", OUT)
