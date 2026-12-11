# -*- coding: utf-8 -*-
"""v529 F3 播種探針：作品牆／殺青／拍攝簿三數自洽（實機 Playwright）。
播種：直接寫 localStorage（key starVolunteer_map_v19w，slot 1＝SAVE 本身），唔經 saveQ。
主 script 係 IIFE，函數唔係 global——只可 evaluate window.S／window.GIGS／window.STORY_WIRE，
導航一律撳真 UI（新遊戲／繼續／手帳／#hgroup-career／#htab-works／chips）。
用法：/home/hatch/pwenv49/bin/python qa529-f3/probe529_f3.py
"""
import json, os, shutil, subprocess, sys, time, signal, urllib.request, hashlib

ROOT = "/home/hatch/workspace/linji-work529-f3"
HERE = os.path.join(ROOT, "qa529-f3")
os.makedirs(HERE, exist_ok=True)
EXE = "/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"
PORT = 8979
URL = f"http://127.0.0.1:{PORT}/index.html"
OUT = os.path.join(HERE, "probe529_f3.json")
PROFILE = "/tmp/pw529f3-profile"

SEED_JS = r"""
() => {
  const gigs = (typeof GIGS !== "undefined" && Array.isArray(GIGS)) ? GIGS : [];
  const pick = (pred, n) => gigs.filter(pred).slice(0, n);
  const named = g => g && g.category === "作品" && !g.entryTier && !g.softBridge;
  const byType = (t) => (g) => named(g) && String(g.type || "") === t;
  const film = pick(byType("電影"), 2), tv = pick(byType("電視劇"), 2),
        vari = pick(byType("綜藝"), 2), musi = pick(g => named(g) && (String(g.type||"").indexOf("唱片")>=0 || String(g.type||"").indexOf("音樂")>=0), 1),
        ad = pick(byType("廣告"), 1);
  const entry = pick(g => g && !!g.entryTier, 1);
  const soft = pick(g => g && !!g.softBridge, 1);
  const unnamed = pick(g => g && g.category && g.category !== "作品", 1);
  const mk = (g, extra) => Object.assign({
    gigId: g.id, title: "《" + (g.workTitle || g.title || g.id) + "》臨記",
    type: g.type || "", category: g.category || "",
    workTitle: g.workTitle || g.title || g.id, roleLabel: "配角",
    year: g.year || 1990, totalDays: 2, pay: 1000, fame: 2,
    rating: "表現穩妥", wrappedDay: 100
  }, extra || {});
  const hist = [];
  film.forEach(g => hist.push(mk(g))); tv.forEach(g => hist.push(mk(g)));
  vari.forEach(g => hist.push(mk(g))); musi.forEach(g => hist.push(mk(g)));
  ad.forEach(g => hist.push(mk(g)));
  entry.forEach(g => hist.push(mk(g, { entryTier: true })));
  soft.forEach(g => hist.push(mk(g, { softBridge: true })));
  unnamed.forEach(g => hist.push(mk(g)));
  // fallback 對照：GIGS 查唔到、殺青紀錄自帶 category＝作品 → 應入牆
  hist.push({ gigId: "gig_1990_probe_999", title: "《探針假戲》主角", type: "電影",
    category: "作品", workTitle: "探針假戲", roleLabel: "主角", year: 1990,
    totalDays: 3, pay: 2000, fame: 5, rating: "表現穩妥", wrappedDay: 101 });
  // fallback 排除對照：GIGS 查唔到但自帶 softBridge → 唔入牆（1990 庫無真 softBridge gig）
  hist.push({ gigId: "gig_1990_probe_998", title: "《探針散工》常駐", type: "電影",
    category: "作品", softBridge: true, workTitle: "探針散工", roleLabel: "臨記", year: 1990,
    totalDays: 1, pay: 300, fame: 0, rating: "表現穩妥", wrappedDay: 102 });
  const bookedGig = gigs.find(g => g && g.id) || null;
  const seed = {
    wrapHistory: hist,
    booked: bookedGig ? [{ gigId: bookedGig.id, title: bookedGig.title || bookedGig.id, type: bookedGig.type || "" }] : [],
    shoots: [],
    pendingAud: [{ title: "《等消息探針》試鏡", locId: "", type: "電影" }],
    aud91Log: [{ title: "《試鏡留底探針》", ok: false, signPay: 0, balance: 0 }]
  };
  Object.assign(window.S, seed);
  try { window.S.dayIndex = 0; } catch(_e) {}
  localStorage.setItem("starVolunteer_map_v19w", JSON.stringify(window.S));
  return {
    picked: { film: film.map(g=>g.id), tv: tv.map(g=>g.id), variety: vari.map(g=>g.id),
      music: musi.map(g=>g.id), ad: ad.map(g=>g.id),
      entryTier: entry.map(g=>g.id), softBridge: soft.map(g=>g.id),
      unnamed: unnamed.map(g=>g.id + ":" + g.category) },
    histLen: hist.length, bookedLen: seed.booked.length
  };
}
"""

# 播種後、讀檔後即場重計期望值（跟 work59IsNamed＋新 typeOf526 同邏輯）
EXPECT_JS = r"""
() => {
  const hist = (window.S && window.S.wrapHistory) || [];
  const gigs = (typeof GIGS !== "undefined" && Array.isArray(GIGS)) ? GIGS : [];
  const lookup = (id) => gigs.find(x => x && x.id === id) || null;
  const isNamed = (h) => { const g = lookup(h.gigId);
    if (g) return !!(g.category === "作品" && !g.entryTier && !g.softBridge);
    return h.category === "作品" && !h.entryTier && !h.softBridge; };
  const typeOf = (t) => { const s = String(t||"");
    if (s.indexOf("電影")>=0) return "film"; if (s.indexOf("綜藝")>=0) return "variety";
    if (s.indexOf("電視")>=0) return "tv"; if (s.indexOf("唱片")>=0 || s.indexOf("音樂")>=0) return "music";
    if (s.indexOf("廣告")>=0) return "ad"; return "other"; };
  const named = hist.filter(isNamed);
  const counts = { all: named.length, film: 0, tv: 0, variety: 0, music: 0, ad: 0, other: 0 };
  named.forEach(h => { const g = lookup(h.gigId); counts[typeOf((g && g.type) || h.type || "")]++; });
  return { histLen: hist.length, wallLen: named.length, rest: hist.length - named.length,
    counts, bookedLen: (window.S.booked||[]).length,
    pendLen: (window.S.pendingAud||[]).length, logLen: (window.S.aud91Log||[]).length };
}
"""

READ_JS = r"""
() => {
  const el = document.getElementById("works-list");
  if (!el) return { error: "no #works-list" };
  const txt = el.innerText || "";
  const chips = [...el.querySelectorAll("[data-works526-filter]")].map(b => (b.innerText||"").trim());
  const wonChip = el.querySelector("[data-works526-won]");
  if (wonChip) chips.push((wonChip.innerText||"").trim());
  const cards = [...el.querySelectorAll(".work-card59")].map(c => (c.innerText||"").replace(/\n/g, " | ").slice(0, 80));
  const summary = (el.querySelector(".works-jobs528 summary") || {}).innerText || "";
  const totalLine = [...el.querySelectorAll(".works-note59")].map(p => (p.innerText||"").trim());
  const histRows = [...el.querySelectorAll(".works-jobs528 .wrap-clip375")].map(r => (r.innerText||"").replace(/\n/g, " | ").slice(0, 60));
  return { txt, chips, cardCount: cards.length, cards, summary, totalLine,
    histRowCount: histRows.length, histRows,
    wallHead: (el.querySelector(".jobs72-h") || {}).innerText || "" };
}
"""

EMPTY_SEED_JS = r"""
() => {
  window.S.wrapHistory = []; window.S.booked = []; window.S.shoots = [];
  window.S.pendingAud = []; window.S.aud91Log = [];
  localStorage.setItem("starVolunteer_map_v19w", JSON.stringify(window.S));
  return true;
}
"""


def serve(cwd):
    p = subprocess.Popen(["python3", "-m", "http.server", str(PORT)], cwd=cwd,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(20):
        time.sleep(0.3)
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{PORT}/index.html", timeout=3) as r:
                body = r.read()
            assert hashlib.sha256(body).hexdigest() == hashlib.sha256(
                open(os.path.join(cwd, "index.html"), "rb").read()).hexdigest()
            print("serve ok", flush=True)
            return p
        except Exception:
            if p.poll() is not None:
                raise RuntimeError("http.server died")
    raise RuntimeError("http.server never came up")


def click_first(pg, texts, wait=1000):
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


def open_works(pg):
    for attempt in range(3):
        click_first(pg, ["手帳"], 1400)
        try:
            pg.locator("#hgroup-career").click(timeout=3000); pg.wait_for_timeout(900)
        except Exception:
            # 可能有劇情／提示 modal 擋住（例如 seeded pendingAud 觸發「何生來電」落選通知，
            # 掣係「繼續」）：撳走再試
            click_first(pg, ["繼續", "確定", "確認", "好", "知道了", "關閉", "跳過"], 800)
            pg.wait_for_timeout(800)
            continue
        try:
            pg.locator("#htab-works").click(timeout=3000); pg.wait_for_timeout(1200)
        except Exception as e:
            return "htab-works click fail: " + str(e)
        return None
    try:
        pg.screenshot(path=os.path.join(HERE, "probe529_f3_open_fail.png"))
    except Exception:
        pass
    vis = pg.evaluate("() => ({career: !!document.querySelector('#hgroup-career') && !!document.querySelector('#hgroup-career').offsetParent, works: !!document.querySelector('#htab-works') && !!document.querySelector('#htab-works').offsetParent, bodyTxt: (document.body.innerText||'').slice(0, 400)})")
    return "hgroup-career not visible after 3 tries: " + json.dumps(vis, ensure_ascii=False)


def new_game(pg):
    pg.goto(URL); pg.wait_for_timeout(3000)
    click_first(pg, ["新遊戲"], 1500)
    pg.evaluate("""() => { const b = document.querySelector('[data-slot="1"]');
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
    pg.wait_for_timeout(1500)
    return pg.evaluate("() => (typeof window.S !== 'undefined' && !!window.S)")


def main():
    from playwright.sync_api import sync_playwright
    shutil.rmtree(PROFILE, ignore_errors=True)
    srv = serve(ROOT)
    res = {"errors": [], "checks": {}}
    def chk(name, cond, extra=None):
        res["checks"][name] = {"pass": bool(cond), "extra": extra}
        print(("PASS " if cond else "FAIL ") + name + ((" :: " + str(extra)) if extra is not None else ""), flush=True)
    try:
        with sync_playwright() as pw:
            ctx = pw.chromium.launch_persistent_context(
                PROFILE, executable_path=EXE, headless=True,
                viewport={"width": 390, "height": 844}, device_scale_factor=2,
                args=["--no-sandbox", "--proxy-server=http://127.0.0.1:18081",
                      "--ignore-certificate-errors"])
            pg = ctx.new_page()
            pg.on("pageerror", lambda e: res["errors"].append(str(e)))
            pg.on("console", lambda m: res["errors"].append("console." + m.type + ": " + m.text)
                  if m.type == "error" and "assets/posters/" not in m.text and "404" not in m.text else None)
            # 海報 404 係已知 P2 資產債（v528 驗收：117 URL），onerror 降級做片名卡屬預期行為——另記，唔計 pageerror
            pg.on("response", lambda r: res.setdefault("http404", []).append(r.url)
                  if r.status == 404 else None)
            ok = new_game(pg)
            chk("新遊戲後 S 在位", ok is True, ok)
            seed = pg.evaluate(SEED_JS)
            res["seed"] = seed
            print("seed:", json.dumps(seed, ensure_ascii=False), flush=True)
            chk("播種組成齊（有名8＋entry／soft 對照＋無名1＋fallback1）",
                seed["histLen"] >= 10 and len(seed["picked"]["film"]) == 2
                and len(seed["picked"]["tv"]) == 2 and len(seed["picked"]["variety"]) == 2
                and len(seed["picked"]["music"]) == 1 and len(seed["picked"]["ad"]) == 1
                and len(seed["picked"]["unnamed"]) == 1,
                seed["picked"])
            # 經真實讀檔路徑入 game，再開作品頁
            pg.reload()
            pg.wait_for_timeout(3000)
            click_first(pg, ["繼續"], 1500)
            pg.evaluate("""() => { const b = document.querySelector('[data-slot="1"]');
              if (b && b.offsetParent !== null) { b.click(); return true; } return false; }""")
            pg.wait_for_timeout(1500)
            for _ in range(3):
                if not click_first(pg, ["繼續", "確定", "確認", "好", "知道了"], 900):
                    break
            pg.wait_for_timeout(1000)
            exp = pg.evaluate(EXPECT_JS)
            res["expected"] = exp
            print("expected:", json.dumps(exp, ensure_ascii=False), flush=True)
            chk("讀檔後 wrapHistory 長度不變（ensureWrapHistory 無加料）",
                exp["histLen"] == seed["histLen"], exp["histLen"])
            err = open_works(pg)
            chk("手帳→作品頁開到", err is None, err)
            r = pg.evaluate(READ_JS)
            res["works"] = r
            c = exp["counts"]
            exp_chips = ["全部 %d" % c["all"], "電影 %d" % c["film"], "電視 %d" % c["tv"],
                         "綜藝 %d" % c["variety"], "唱片 %d" % c["music"],
                         "廣告 %d" % c["ad"], "其他 %d" % c["other"], "得獎 0"]
            chk("牆頭＝作品牆 · %d 部" % exp["wallLen"],
                r.get("wallHead", "").startswith("作品牆 · %d 部" % exp["wallLen"]), r.get("wallHead"))
            chk("總帳行：牆 %d＝簿 %d 有名、其餘 %d" % (exp["wallLen"], exp["histLen"], exp["rest"]),
                ("作品牆 %d 部 ＝ 拍攝簿 %d 部殺青紀錄中有名製作；其餘 %d 部係臨記／散工等，只記入拍攝簿。" % (
                    exp["wallLen"], exp["histLen"], exp["rest"]) in (r.get("txt") or "")),
                r.get("totalLine"))
            chk("chips 數＝期望（綜藝獨立）", r.get("chips") == exp_chips,
                {"got": r.get("chips"), "exp": exp_chips})
            chk("拍攝簿摘要＝%d 部殺青紀錄（舊口徑會係 %d）" % (
                    exp["histLen"], exp["histLen"] + exp["bookedLen"] + exp["pendLen"] + exp["logLen"]),
                r.get("summary") == "拍攝簿（%d 部殺青紀錄）" % exp["histLen"], r.get("summary"))
            chk("腳註單一句 honest 文案",
                "作品圖繪製中，殺青作品先以片名卡留位。點擊片名卡可查看作品詳情。" in (r.get("txt") or ""),
                r.get("totalLine"))
            chk("無假話殘句", all(s not in (r.get("txt") or "") for s in
                ["電視特輯", "沒有海報的製作", "有圖的製作會出真海報", "不會上牆"]))
            chk("牆卡數＝%d" % exp["wallLen"], r.get("cardCount") == exp["wallLen"], r.get("cardCount"))
            pg.evaluate("() => { const b=[...document.querySelectorAll('[data-works526-filter=\"variety\"]')]; if(b[0]) b[0].click(); }")
            pg.wait_for_timeout(800)
            r2 = pg.evaluate(READ_JS)
            chk("綜藝 chip 篩出 %d 張" % c["variety"], r2.get("cardCount") == c["variety"], r2.get("cardCount"))
            pg.evaluate("() => { const b=[...document.querySelectorAll('[data-works526-filter=\"tv\"]')]; if(b[0]) b[0].click(); }")
            pg.wait_for_timeout(800)
            r3 = pg.evaluate(READ_JS)
            chk("電視 chip 篩出 %d 張（綜藝已拆出）" % c["tv"], r3.get("cardCount") == c["tv"], r3.get("cardCount"))
            pg.evaluate("() => { const b=[...document.querySelectorAll('[data-works526-filter=\"all\"]')]; if(b[0]) b[0].click(); }")
            pg.wait_for_timeout(800)
            pg.evaluate("() => { const d=document.querySelector('.works-jobs528'); if(d) d.open = true; }")
            pg.wait_for_timeout(800)
            r4 = pg.evaluate(READ_JS)
            chk("已殺青履歷全列 %d 部（無 slice 截斷）" % exp["histLen"],
                r4.get("histRowCount") == exp["histLen"], r4.get("histRowCount"))
            res["works_filtered"] = {"variety": r2.get("cardCount"), "tv": r3.get("cardCount"),
                                     "histRows": r4.get("histRowCount")}
            # 空牆 pass
            pg.evaluate(EMPTY_SEED_JS)
            pg.reload()
            pg.wait_for_timeout(3000)
            click_first(pg, ["繼續"], 1500)
            pg.evaluate("""() => { const b = document.querySelector('[data-slot="1"]');
              if (b && b.offsetParent !== null) { b.click(); return true; } return false; }""")
            pg.wait_for_timeout(1200)
            err2 = open_works(pg)
            re_ = pg.evaluate(READ_JS)
            res["empty"] = re_
            chk("空牆開到", err2 is None, err2)
            chk("空牆新文案（有名製作先上牆／片名卡留位）",
                "有名製作殺青之後就會上牆" in (re_.get("txt") or "") and
                "片名卡會黐在這裡；有圖嗰陣先換真海報。" in (re_.get("txt") or ""))
            chk("空牆無假話殘句", all(s not in (re_.get("txt") or "") for s in
                ["電視特輯", "沒有海報的製作", "它的作品圖會黐在這裡"]))
            chk("pageerror 0（海報 404 除外，見 http404）", len(res["errors"]) == 0, res["errors"][:3])
            chk("http404 全部係已知海報資產債（assets/posters/）",
                all("assets/posters/" in u for u in res.get("http404", [])),
                res.get("http404", [])[:5])
            ctx.close()
    finally:
        try:
            srv.send_signal(signal.SIGTERM); srv.wait(timeout=5)
        except Exception:
            try: srv.kill()
            except Exception: pass
    res["allPass"] = all(c["pass"] for c in res["checks"].values())
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=2)
    print("ALL PASS" if res["allPass"] else "SOME FAIL", "->", OUT, flush=True)
    return 0 if res["allPass"] else 1


if __name__ == "__main__":
    sys.exit(main())
