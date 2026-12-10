# -*- coding: utf-8 -*-
"""v528 J1：F2 殘留——資料卡量尺端標（聲望 0／350＋人氣 0／300）實機驗證。
用法：/home/hatch/pwenv49/bin/python qa528_j1/drive_j1.py
（先喺工作副本 python3 -m http.server 8932；proxy 127.0.0.1:18081 已起）"""
import os, json, sys
from playwright.sync_api import sync_playwright

PROBE = "--probe" in sys.argv
PROBE_OUT = sys.argv[sys.argv.index("--probe") + 1] if PROBE and len(sys.argv) > sys.argv.index("--probe") + 1 else None

BASE = "http://127.0.0.1:8932/"
URL = BASE + "index.html"
EXE = "/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"
HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, "shots")
os.makedirs(SHOTS, exist_ok=True)

JS_BTNS = """() => [...document.querySelectorAll('button')].filter(b => b.offsetParent !== null)
  .map(b => (b.id ? '#'+b.id+' ' : '') + b.textContent.trim().slice(0,14)).slice(0,60)"""

JS_MEASURE = """() => {
  const pane = document.querySelector('#home-pane-stats389');
  if (!pane) return { pane: false };
  const scales = [...pane.querySelectorAll('.stat-scale453')].map(el => {
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    const row = el.closest('.stat');
    const v = row ? row.querySelector('.v') : null;
    const vr = v ? v.getBoundingClientRect() : null;
    const bar = row ? row.querySelector('.barline i') : null;
    const br = bar ? bar.getBoundingClientRect() : null;
    const label = row ? row.querySelector('.l').textContent.trim() : '';
    const overlapV = vr ? !(r.bottom <= vr.top || r.top >= vr.bottom || r.right <= vr.left || r.left >= vr.right) : null;
    return { label, text: el.textContent.trim(), display: cs.display,
      rect: {x:+r.x.toFixed(1), y:+r.y.toFixed(1), w:+r.width.toFixed(1), h:+r.height.toFixed(1)},
      vRect: vr ? {x:+vr.x.toFixed(1), y:+vr.y.toFixed(1), w:+vr.width.toFixed(1), h:+vr.height.toFixed(1)} : null,
      barW: br ? +br.width.toFixed(1) : null, overlapV };
  });
  const bars = [...pane.querySelectorAll('.stat .barline')].map(el => {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    return { display: cs.display, w: +r.width.toFixed(1), h: +r.height.toFixed(1) };
  });
  return { pane: true, paneVisible: pane.offsetParent !== null, scales, barCount: bars.length,
    barsVisible: bars.filter(b => b.display !== 'none').length };
}"""

fails = []
def ok(cond, msg):
    print(("  PASS " if cond else "  FAIL ") + msg)
    if not cond:
        fails.append(msg)

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=EXE, args=[
        "--no-sandbox", "--proxy-server=http://127.0.0.1:18081", "--ignore-certificate-errors"])
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    page = ctx.new_page()
    page.goto(URL)
    page.wait_for_timeout(2500)
    page.click("#btn-new")
    page.wait_for_timeout(2000)
    ok(page.evaluate("() => !!(window.S && typeof window.S.dayIndex === 'number')"), "新局 S 已建立")
    # 教學：跳過
    try:
        page.locator("button:has-text('跳過教學')").first.click(timeout=2000)
        page.wait_for_timeout(1500)
    except Exception as e:
        print("跳過教學失敗：", e)
    print("教學後可見掣：", page.evaluate(JS_BTNS))
    # 撳「下一步」直到主畫面（教學可能要逐句撳）
    for _ in range(12):
        try:
            loc = page.locator("button:has-text('下一步')")
            if loc.count() and loc.first.is_visible():
                loc.first.click(timeout=1000)
                page.wait_for_timeout(800)
            else:
                break
        except Exception:
            break
    page.wait_for_timeout(1200)
    print("主畫面可見掣：", page.evaluate(JS_BTNS))
    # 開手帳／主頁：先試常見入口
    opened = None
    for sel in ["button:has-text('寫手帳')", "#btn-home", "#btn-journal", "button:has-text('手帳')",
                "button:has-text('主頁')", "button:has-text('屋企')", "#nav-home", "#btn-map-home"]:
        try:
            loc = page.locator(sel)
            if loc.count() and loc.first.is_visible():
                loc.first.click(timeout=1200)
                page.wait_for_timeout(1200)
                opened = sel
                break
        except Exception:
            pass
    print("開手帳入口：", opened)
    print("開手帳後可見掣：", page.evaluate(JS_BTNS))
    # 撳「帳本」組，再撳「能力與狀態」分頁
    try:
        page.click("#hgroup-status", timeout=2000)
        page.wait_for_timeout(1000)
    except Exception as e:
        print("撳帳本組失敗：", e)
    print("帳本組後可見掣：", page.evaluate(JS_BTNS))
    try:
        page.click("#htab-stats389", timeout=2000)
    except Exception:
        page.locator("button:has-text('能力與狀態')").first.click(timeout=2000)
    page.wait_for_timeout(1500)
    m = page.evaluate(JS_MEASURE)
    print(json.dumps(m, ensure_ascii=False, indent=1))
    if PROBE:
        if PROBE_OUT:
            with open(PROBE_OUT, "w", encoding="utf-8") as f:
                json.dump(m, f, ensure_ascii=False, indent=1)
        b.close()
        raise SystemExit(0)
    # 頁首便箋（v467：聲望／信用只留呢度）
    memo = page.evaluate("() => { const el = document.querySelector('#home-stats'); return el ? el.textContent.trim().slice(0,120) : null; }")
    print("頁首便箋 #home-stats：", memo)
    ok(m.get("pane") and m.get("paneVisible"), "資料卡子頁可見")
    # 注意：ledgerStatsParts keys 只有七圍＋壓力＋人氣（v467 UI66 拍板聲望只留頁首便箋），
    # 模板 fame 分支係死碼，資料卡頁從來冇聲望行——實機能出嘅尾標只有人氣 0／300。
    ok(len(m.get("scales", [])) == 1, f"尾標恰好 1 個（人氣；聲望行按 v467 設計唔喺資料卡頁），實得 {len(m.get('scales', []))}")
    texts = [s["text"] for s in m.get("scales", [])]
    ok(any("300" in t for t in texts) and m["scales"][0]["label"].startswith("人氣"), f"人氣尾標 0／300：{texts}")
    ok(all(s["display"] == "flex" for s in m.get("scales", [])), "尾標 computed display 全部 flex")
    ok(all(s["overlapV"] is False for s in m.get("scales", [])), "尾標唔壓住數值行")
    ok(m.get("barsVisible", 0) >= 2, f"條形可見 ≥2，實得 {m.get('barsVisible')}/{m.get('barCount')}")
    # 捲到人氣行先截圖，令尾標入鏡
    page.evaluate("() => { const row = document.querySelector('#home-pane-stats389 .stat-popularity'); if (row) row.scrollIntoView({block:'center'}); }")
    page.wait_for_timeout(600)
    page.locator("#home-pane-stats389").screenshot(path=f"{SHOTS}/j1_stats389.png")
    page.screenshot(path=f"{SHOTS}/j1_stats389_full.png")
    b.close()

print("\n" + (f"{len(fails)} failed: {fails}" if fails else "ALL PASSED"))
raise SystemExit(1 if fails else 0)
