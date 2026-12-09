# -*- coding: utf-8 -*-
"""v523 A 回歸 probe：唯讀手帳未覆電留言（intel381 msg）留話簿入口。

實駕本 repo index.html，逐項核實：
  1. 可編輯＋msg：留話簿＋「新留言」紙角顯示，點擊開啟留話簿。
  2. 唯讀＋msg：按鈕＋紙角顯示，點擊開啟；覆電後轉 kept、keptDay=當日，
     並核實 localStorage 存檔同步。
  3. 唯讀＋無 slot／kept／expired／used：按鈕隱藏。
  4. 結局鎖定＋msg：按鈕隱藏。
  5. 390x844／430x932 整屏量度：留話簿、睡覺、開始今日行程互不重疊，
     尺寸／hit-test／橫向溢出合格，並留截圖。

用法：
  /home/hatch/pwenv49/bin/python qa523/probe523a_intel381.py
輸出：qa523/out/v523a_intel381.json＋qa523/out/*.png
播種只寫 S 與 localStorage `starVolunteer_map_v19w`，不呼叫 saveQ。
主 script 係 IIFE：可編輯態經 reload＋「繼續」真讀檔路徑入屋；唯讀態用
既有 QA 鉤 `window.__phase2.enterHome()`（即 enterHome(null,false)）渲染，
留話簿／覆電一律 Playwright 真點擊。
"""
import json
import os
import socket
import subprocess
import sys
import time
import urllib.request

os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", "/home/hatch/pw-browsers")
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "qa523", "out")
os.makedirs(OUT, exist_ok=True)
EXE = ("/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/"
       "chrome-headless-shell-linux64/chrome-headless-shell")
SAVE_KEY = "starVolunteer_map_v19w"

RESULTS = {"checks": [], "cases": {}, "screenshots": {}, "page_errors": []}


def check(name, cond, detail=None):
    ok = bool(cond)
    RESULTS["checks"].append({"name": name, "ok": ok, "detail": detail})
    print(("PASS " if ok else "FAIL ") + name, flush=True)
    return ok


def ensure_proxy():
    def alive():
        try:
            with socket.create_connection(("127.0.0.1", 18081), timeout=1):
                return True
        except OSError:
            return False
    if alive():
        return
    proxy = "/home/hatch/workspace/local_proxy.py"
    if not os.path.exists(proxy):
        raise RuntimeError("local proxy 127.0.0.1:18081 not running and helper missing")
    log = open("/tmp/local_proxy.log", "ab")
    subprocess.Popen(["python3", proxy], stdout=log, stderr=subprocess.STDOUT,
                     start_new_session=True)
    for _ in range(20):
        time.sleep(0.25)
        if alive():
            return
    raise RuntimeError("local proxy did not start on 127.0.0.1:18081")


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


def click_modal_text(pg, pat):
    return pg.evaluate("""(pat) => {
      const m=document.getElementById('modal'); if(!m) return false;
      const b=[...m.querySelectorAll('button')]
        .filter(x=>x.offsetParent!==null && !x.disabled)
        .find(x=>new RegExp(pat).test(x.textContent||''));
      if(!b) return false; b.click(); return (b.textContent||'').trim();
    }""", pat)


def skip_tutorial(pg):
    for _ in range(12):
        if not pg.evaluate("() => !!document.getElementById('mask')?.classList.contains('on')"):
            break
        clicked = pg.evaluate("""() => {
          const bs=[...document.querySelectorAll('#modal-btns button')]
            .filter(b=>b.offsetParent!==null && !b.disabled);
          const b=bs.find(x=>/跳過教學/.test(x.textContent||''))
               || bs.find(x=>/下一步|我知道了/.test(x.textContent||''));
          if(!b) return false; b.click(); return true;
        }""")
        if not clicked:
            break
        pg.wait_for_timeout(450)


def new_game(pg, url):
    pg.goto(url)
    pg.wait_for_timeout(2500)
    for _ in range(12):
        pg.click("#btn-new")
        pg.wait_for_timeout(1000)
        st = pg.evaluate("""() => ({s: !!(typeof S!=='undefined' && S),
          mask: !!document.getElementById('mask')?.classList.contains('on'),
          view: (document.querySelector('.view.on')||{}).id || ''})""")
        if st.get("s") or st.get("mask") or st.get("view") != "v-start":
            break
    # 有存檔時可能先出存檔位選擇；fresh context 通常直入，仍保留相容路徑。
    picked = pg.evaluate("""() => {
      const b=[...document.querySelectorAll('#modal-btns button, #slot-list button, .slot-row')]
        .find(x=>x.offsetParent!==null && /(槽|存檔位) 1/.test(x.textContent||''));
      if(!b) return false; b.click(); return true;
    }""")
    if picked:
        pg.wait_for_timeout(1000)
        click_modal_text(pg, "覆蓋開新局|確定")
        pg.wait_for_timeout(800)
    skip_tutorial(pg)
    click_modal_text(pg, "開始寫手帳")
    pg.wait_for_timeout(1000)
    pg.wait_for_function("() => typeof S !== 'undefined' && !!S", timeout=20000)


def slot(state, msg_day, kept_day=0, **extra):
    out = {"state": state, "msgDay": msg_day, "keptDay": kept_day}
    out.update(extra)
    return out


def seed_home(pg, *, day, editable, intel=None, ending=False, settle_ms=800):
    """播種一個安靜、可重跑的手帳狀態，再真渲染手帳。

    day 38（週四）今日排演技訓練：唯讀時睡覺與「開始今日行程」同時存在，
    可直接量度留話簿有否遮擋／擠走既有操作。day 35（週一）用於可編輯態。
    """
    state = pg.evaluate("""(a) => {
      const day=a.day;
      S.dayIndex=day;
      S.weekPlanWeek37=Math.floor(day/7)+1;
      S.weekPlan=['scout_all','train_acting','scout_all','train_acting','scout_all','rest','scout_all'];
      S.enrolled=Object.assign({}, S.enrolled||{}, {train_acting:true});
      S.acting=70; S.stage=60; S.vocal=45; S.looks=55; S.charm=50; S.iq=45;
      S.stamina=80; S.fame=120; S.money=9000; S.stress=20;
      S.shoots=[]; S.booked=[]; S.pendingAud=[]; S.aud91Log=[]; S.grant229Queue=[];
      S.travel114={day:day, used:0};
      S.weekBoundary105=null;
      S.homeEditable=!!a.editable;
      if(!S.story) S.story={done:{},flags:{},rel:{},routes:{},phase:'P5'};
      ['N1','N2','N3','N4','N5'].forEach(id=>{ S.story.done[id]=true; });
      S.story.flags=Object.assign({}, S.story.flags||{}, {route_tv:true});
      S.flags=Object.assign({}, S.flags||{}, {route_tv:true});
      delete S.flags.pendingEnding410Epi;
      S.story.routes={route_tv:true};
      if(S.conseq61) delete S.conseq61.pendingEnding;
      delete S.ending410;
      if(a.ending){
        S.ending410={career:'E0', careerVariant:'', gaps95:[], romanceLine:'',
          romanceKind:'solo', exodus:'stay', title:'浮沉', eveKey:'probe523a',
          day:day, fame:120, credit:80, dual:200, settled:0, creditsHeld:0,
          exodusNames:[]};
      }
      if(a.intel){
        const gigs=(typeof GIGS!=='undefined' && Array.isArray(GIGS))
          ? GIGS.filter(g=>g && g.id && g.loc && g.title && !g.trigger && !g.duty392)
                .slice().sort((x,y)=>String(x.id).localeCompare(String(y.id))) : [];
        const gig=gigs[0] || {id:'probe523a_gig', loc:'tvb_longmen', title:'補位試鏡'};
        /* IIFE 內 intel381MonthKey／Price 不在全域；按同一公式由留言日推導，
           令播種 slot 同真購買寫入格式一致（1990-01-01 + msgDay）。 */
        const msgDate=new Date(1990, 0, 1 + (a.intel.msgDay|0));
        const mk=msgDate.getFullYear()*12 + msgDate.getMonth();
        S.intel381=Object.assign({
          mk:mk,
          gigId:String(gig.id), locId:String(gig.loc), title:String(gig.title),
          price:60 + ((mk*7) % 16)
        }, a.intel);
      } else {
        delete S.intel381;
      }
      localStorage.setItem(a.saveKey, JSON.stringify(S));
      return {day:S.dayIndex, editable:!!S.homeEditable,
              slot:S.intel381 || null, endingLocked:!!S.ending410};
    }""", {"day": day, "editable": editable, "intel": intel,
            "ending": ending, "saveKey": SAVE_KEY})
    if editable:
        # IIFE 內 enterHome 不在全域；存檔 homeEditable=true 時，reload＋繼續
        # 會經 contFromSlot 真行 enterHome(null,true)。
        pg.reload()
        pg.wait_for_timeout(2500)
        pg.locator("#btn-cont").click(timeout=10000)
        pg.wait_for_function(
            "() => typeof S !== 'undefined' && !!S && "
            "(document.querySelector('.view.on')||{}).id === 'v-home'",
            timeout=20000)
    else:
        pg.evaluate("() => window.__phase2.enterHome()")
    pg.wait_for_timeout(settle_ms)
    return state


MEASURE_JS = """() => {
  const r1=n=>Math.round(n*10)/10;
  const info=el=>{
    if(!el) return null;
    const r=el.getBoundingClientRect(), cs=getComputedStyle(el);
    return {tag:el.tagName, id:el.id||'', text:(el.textContent||'').trim().replace(/\\s+/g,' '),
      display:cs.display, visibility:cs.visibility, hidden:!!el.hidden,
      disabled:!!el.disabled, x:r1(r.x), y:r1(r.y), w:r1(r.width), h:r1(r.height),
      right:r1(r.right), bottom:r1(r.bottom), clientW:el.clientWidth,
      scrollW:el.scrollWidth, clientH:el.clientHeight, scrollH:el.scrollHeight,
      offsetParent:!!el.offsetParent,
      visible:cs.display!=='none' && cs.visibility!=='hidden' && r.width>0 && r.height>0 && !!el.offsetParent};
  };
  const overlap=(a,b)=>{
    if(!a || !b) return null;
    const x=Math.max(0, Math.min(a.right,b.right)-Math.max(a.x,b.x));
    const y=Math.max(0, Math.min(a.bottom,b.bottom)-Math.max(a.y,b.y));
    return {x:r1(x), y:r1(y), area:r1(x*y)};
  };
  const hit=el=>{
    if(!el) return null;
    const r=el.getBoundingClientRect();
    if(!(r.width>0 && r.height>0)) return {inside:false, id:null, text:null};
    const x=r.x+r.width/2, y=r.y+r.height/2, e=document.elementFromPoint(x,y);
    return {x:r1(x), y:r1(y), id:e ? (e.id||'') : null,
      text:e ? (e.textContent||'').trim().replace(/\\s+/g,' ').slice(0,40) : null,
      inside:!!(e && (e===el || el.contains(e)))};
  };
  const intel=document.getElementById('btn-intel381');
  const corner=document.getElementById('intel381-corner');
  const sleep=document.getElementById('btn-sleep265');
  const start=document.getElementById('home-back-map');
  const nb=document.getElementById('notebook');
  const ii=info(intel), si=info(sleep), ti=info(start);
  let saved=null;
  try{ saved=JSON.parse(localStorage.getItem('starVolunteer_map_v19w') || 'null'); }catch(e){}
  return {
    viewport:{w:innerWidth, h:innerHeight, dpr:devicePixelRatio},
    view:(document.querySelector('.view.on')||{}).id || '',
    day:S.dayIndex, editable:!!S.homeEditable, todayPlan:(S.weekPlan||[])[((S.dayIndex%7)+7)%7] || null,
    slot:S.intel381 || null, savedSlot:saved ? (saved.intel381 || null) : null,
    endingLocked:!!S.ending410, maskOn:!!document.getElementById('mask')?.classList.contains('on'),
    intel:ii, corner:info(corner), sleep:si, start:ti,
    confirm:info(document.getElementById('btn-confirm-plan')),
    row:info(document.getElementById('home265-row')),
    actions:info(document.getElementById('nb-actions')),
    notebook:nb ? {scrollTop:r1(nb.scrollTop), scrollH:nb.scrollHeight,
      clientH:nb.clientHeight, scrollW:nb.scrollWidth, clientW:nb.clientWidth} : null,
    docOverflowX:document.documentElement.scrollWidth-innerWidth,
    bodyOverflowX:document.body.scrollWidth-innerWidth,
    overlaps:{intelSleep:overlap(ii,si), intelStart:overlap(ii,ti), sleepStart:overlap(si,ti)},
    hits:{intel:hit(intel), sleep:hit(sleep), start:hit(start)}
  };
}"""


def measure(pg):
    return pg.evaluate(MEASURE_JS)


def reveal_controls(pg):
    pg.evaluate("""() => {
      const el=document.getElementById('home265-row');
      if(el) el.scrollIntoView({block:'center', inline:'nearest'});
      return true;
    }""")
    pg.wait_for_timeout(500)


def shot(pg, key, filename):
    path = os.path.join(OUT, filename)
    pg.screenshot(path=path)
    RESULTS["screenshots"][key] = path
    print("SHOT", path, flush=True)
    return path


def modal_info(pg):
    return pg.evaluate("""() => ({
      maskOn:!!document.getElementById('mask')?.classList.contains('on'),
      h3:(document.querySelector('#modal h3')||{}).textContent?.trim() || null,
      text:(document.getElementById('modal-inner')||{}).innerText || '',
      buttons:[...document.querySelectorAll('#modal-btns button')]
        .filter(b=>b.offsetParent!==null && !b.disabled)
        .map(b=>(b.textContent||'').trim())
    })""")


def assert_layout(label, m):
    vp, intel, sleep, start = m["viewport"], m["intel"], m["sleep"], m["start"]
    check(f"{label} 留話簿／紙角／睡覺／開始今日行程同時可見",
          intel["visible"] and m["corner"]["visible"] and not m["corner"]["hidden"]
          and sleep["visible"] and start["visible"] and start["text"] == "開始今日行程",
          {"intel": intel, "corner": m["corner"], "sleep": sleep, "start": start})
    check(f"{label} 三個操作互不重疊",
          all(m["overlaps"][k]["area"] == 0 for k in ("intelSleep", "intelStart", "sleepStart")),
          m["overlaps"])
    check(f"{label} 觸控尺寸合格（高>=44、留話簿／睡覺寬>=120）",
          intel["h"] >= 44 and sleep["h"] >= 44 and start["h"] >= 44
          and intel["w"] >= 120 and sleep["w"] >= 120,
          {"intel": [intel["w"], intel["h"]], "sleep": [sleep["w"], sleep["h"]],
           "start": [start["w"], start["h"]]})
    check(f"{label} 操作全在整屏內",
          all(0 <= x["x"] and x["right"] <= vp["w"] and 0 <= x["y"] and x["bottom"] <= vp["h"]
              for x in (intel, sleep, start)),
          {"viewport": vp, "intel": intel, "sleep": sleep, "start": start})
    check(f"{label} 中心點 hit-test 無遮擋",
          all(m["hits"][k]["inside"] for k in ("intel", "sleep", "start")), m["hits"])
    check(f"{label} 無橫向溢出、睡覺文字無溢出",
          m["docOverflowX"] <= 0 and m["bodyOverflowX"] <= 0
          and m["notebook"]["scrollW"] <= m["notebook"]["clientW"] + 1
          and sleep["scrollW"] <= sleep["clientW"] + 1,
          {"docOverflowX": m["docOverflowX"], "bodyOverflowX": m["bodyOverflowX"],
           "notebook": m["notebook"], "sleep": sleep})


def main():
    ensure_proxy()
    port = free_port()
    srv = subprocess.Popen(
        ["python3", "-m", "http.server", str(port), "--bind", "127.0.0.1"],
        cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        url = f"http://127.0.0.1:{port}/index.html"
        for _ in range(30):
            time.sleep(0.5)
            try:
                urllib.request.urlopen(url, timeout=5).read()
                break
            except Exception:
                continue
        print("serve", url, flush=True)
        with sync_playwright() as pw:
            browser = pw.chromium.launch(
                executable_path=EXE,
                args=["--no-sandbox", "--proxy-server=http://127.0.0.1:18081",
                      "--ignore-certificate-errors"])
            ctx = browser.new_context(viewport={"width": 390, "height": 844},
                                      device_scale_factor=2)
            pg = ctx.new_page()
            pg.on("pageerror", lambda e: RESULTS["page_errors"].append(str(e)[:300]))
            new_game(pg, url)

            # 1) 可編輯＋msg
            seed_home(pg, day=35, editable=True, intel=slot("msg", 34), settle_ms=2800)
            reveal_controls(pg)
            m = measure(pg)
            RESULTS["cases"]["editable_msg_390x844"] = m
            shot(pg, "editable_msg_390x844", "v523a_editable_msg_390x844.png")
            check("1 可編輯＋msg 按鈕與新留言紙角顯示",
                  m["editable"] and m["slot"]["state"] == "msg" and m["intel"]["visible"]
                  and m["corner"]["visible"] and not m["corner"]["hidden"], m)
            pg.locator("#btn-intel381").click(timeout=5000)
            pg.wait_for_timeout(600)
            modal = modal_info(pg)
            RESULTS["cases"]["editable_book"] = modal
            check("1 可編輯＋msg 點擊開啟留話簿",
                  modal["maskOn"] and modal["h3"] == "留話簿"
                  and "覆電保留資格" in modal["buttons"], modal)
            click_modal_text(pg, "^稍後覆電$")
            pg.wait_for_timeout(500)

            # 5a) 390x844 唯讀整屏量度；同一狀態接住做 2) 覆電。
            seed_home(pg, day=38, editable=False, intel=slot("msg", 36), settle_ms=2800)
            reveal_controls(pg)
            m = measure(pg)
            RESULTS["cases"]["readonly_msg_390x844"] = m
            shot(pg, "readonly_msg_390x844", "v523a_readonly_msg_390x844.png")
            check("2 唯讀＋msg 按鈕與新留言紙角顯示",
                  not m["editable"] and m["slot"]["state"] == "msg" and m["intel"]["visible"]
                  and m["corner"]["visible"] and not m["corner"]["hidden"], m)
            assert_layout("5 390x844", m)
            pg.locator("#btn-intel381").click(timeout=5000)
            pg.wait_for_timeout(600)
            modal = modal_info(pg)
            RESULTS["cases"]["readonly_book"] = modal
            shot(pg, "readonly_book_390x844", "v523a_readonly_book_390x844.png")
            check("2 唯讀＋msg 點擊開啟留話簿",
                  modal["maskOn"] and modal["h3"] == "留話簿"
                  and "覆電保留資格" in modal["buttons"], modal)
            pg.locator("#modal-btns button", has_text="覆電保留資格").click(timeout=5000)
            pg.wait_for_timeout(800)
            m = measure(pg)
            RESULTS["cases"]["readonly_after_reply"] = m
            check("2 覆電後轉 kept、keptDay=當日、存檔同步、唯讀入口收起",
                  m["day"] == 38 and m["slot"]["state"] == "kept"
                  and m["slot"]["keptDay"] == 38
                  and m["savedSlot"]["state"] == "kept"
                  and m["savedSlot"]["keptDay"] == 38
                  and not m["intel"]["visible"] and m["intel"]["display"] == "none", m)

            # 3) 唯讀隱藏矩陣
            hidden_cases = [
                ("none", None),
                ("kept", slot("kept", 36, 37)),
                ("expired", slot("expired", 30, 0, expiredFrom="msg")),
                ("used", slot("used", 28, 30)),
            ]
            for name, intel in hidden_cases:
                seed_home(pg, day=38, editable=False, intel=intel, settle_ms=800)
                m = measure(pg)
                RESULTS["cases"][f"readonly_{name}"] = m
                check(f"3 唯讀＋{name} 按鈕隱藏",
                      not m["editable"] and not m["intel"]["visible"]
                      and m["intel"]["display"] == "none"
                      and ((m["slot"] is None) if name == "none" else m["slot"]["state"] == name), m)

            # 4) 結局鎖定＋msg
            seed_home(pg, day=38, editable=False, intel=slot("msg", 36),
                      ending=True, settle_ms=1200)
            m = measure(pg)
            RESULTS["cases"]["ending_msg"] = m
            shot(pg, "ending_msg_390x844", "v523a_ending_msg_390x844.png")
            check("4 結局鎖定＋msg 按鈕隱藏",
                  m["endingLocked"] and m["slot"]["state"] == "msg"
                  and not m["intel"]["visible"] and m["intel"]["display"] == "none"
                  and not m["start"]["visible"], m)

            # 5b) 430x932 唯讀整屏量度
            pg.set_viewport_size({"width": 430, "height": 932})
            pg.wait_for_timeout(500)
            seed_home(pg, day=38, editable=False, intel=slot("msg", 36), settle_ms=2800)
            reveal_controls(pg)
            m = measure(pg)
            RESULTS["cases"]["readonly_msg_430x932"] = m
            shot(pg, "readonly_msg_430x932", "v523a_readonly_msg_430x932.png")
            check("5 430x932 唯讀＋msg 按鈕與紙角顯示",
                  m["viewport"] == {"w": 430, "h": 932, "dpr": 2}
                  and m["intel"]["visible"] and m["corner"]["visible"], m)
            assert_layout("5 430x932", m)

            check("無 pageerror", not RESULTS["page_errors"], RESULTS["page_errors"])
            browser.close()
    finally:
        srv.terminate()
        try:
            srv.wait(timeout=5)
        except subprocess.TimeoutExpired:
            srv.kill()

    RESULTS["summary"] = {
        "passed": sum(1 for c in RESULTS["checks"] if c["ok"]),
        "failed": sum(1 for c in RESULTS["checks"] if not c["ok"]),
        "total": len(RESULTS["checks"]),
    }
    out_json = os.path.join(OUT, "v523a_intel381.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(RESULTS, f, ensure_ascii=False, indent=1)
    print("RESULT", json.dumps(RESULTS["summary"], ensure_ascii=False), out_json, flush=True)
    return 1 if RESULTS["summary"]["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
