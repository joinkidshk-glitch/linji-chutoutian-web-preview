# -*- coding: utf-8 -*-
"""v528 J7 作品牆搜尋＋典禮揭曉：index.html 編輯腳本（逐項錨點核實，唔中即停）。"""
import sys

P = "index.html"
src = open(P, encoding="utf-8").read()
orig_len = len(src.encode("utf-8"))

def rep_once(old, new, tag):
    global src
    n = src.count(old)
    assert n == 1, "ANCHOR %s: count=%d (want 1): %r" % (tag, n, old[:90])
    src = src.replace(old, new)
    print("OK", tag)

# ---- (g) CSS 變量：報紙紅共用 ----
rep_once(
  '  --print363:"Noto Serif CJK TC","Noto Serif TC",serif;\n}',
  '  --print363:"Noto Serif CJK TC","Noto Serif TC",serif;\n  --np528-red:#b32020; /* v528 J7 (g)：報紙紅共用變量——報頭＋舞台橫額同一隻紅 */\n}',
  "g-root-var")
rep_once(
  '  color:#b32020; text-indent:10px;',
  '  color:var(--np528-red); text-indent:10px;',
  "g-masthead-color")
rep_once(
  'background:linear-gradient(180deg,#a06a35,#7c4f22);',
  'background:linear-gradient(180deg,var(--np528-red),#8f1a1a); /* v528 J7 (g)：舞台橫額色板向報紙標題靠（報紙紅＋金邊，字體早已係 var(--print363)） */',
  "g-banner-red")

# ---- (g) 報頭元素共用：請柬 .awd-sheet 亦食 np214 報頭規則 ----
rep_once('.paper-sheet .np214-masthead{ text-align:center; }',
         '.paper-sheet .np214-masthead,.awd-sheet .np214-masthead{ text-align:center; }',
         "g-masthead-sel")
rep_once('.paper-sheet .np214-masthead .np214-name{',
         '.paper-sheet .np214-masthead .np214-name,.awd-sheet .np214-masthead .np214-name{',
         "g-name-sel")
rep_once('.paper-sheet .np214-masthead .np214-eng{',
         '.paper-sheet .np214-masthead .np214-eng,.awd-sheet .np214-masthead .np214-eng{',
         "g-eng-sel")
rep_once('.paper-sheet .np214-dateline{\n  display:flex; justify-content:space-between;\n  font-size:11px; letter-spacing:1px; margin-top:4px; color:#1a1a1a;\n}',
         '.paper-sheet .np214-dateline,.awd-sheet .np214-masthead .np214-dateline{\n  display:flex; justify-content:space-between;\n  font-size:11px; letter-spacing:1px; margin-top:4px; color:#1a1a1a;\n}',
         "g-dateline-sel")

# ---- (a) 搜尋框 CSS ----
rep_once(
  '.works-chip526.on{background:#84402e;border-color:#84402e;color:#fbf2da;font-weight:700}',
  '.works-chip526.on{background:#84402e;border-color:#84402e;color:#fbf2da;font-weight:700}\n'
  '.works-search528{flex:1 1 100%;box-sizing:border-box;font:inherit;font-size:.85rem;padding:7px 12px;border:1px solid #d9c491;border-radius:999px;background:#fffdf6;color:#6b4e2e} /* v528 J7 (a)：作品牆片名搜尋框 */',
  "a-search-css")

# ---- (d) 「？」卡獎項名小字 CSS（放喺 win::after display:none 之後，令同級後來者贏） ----
rep_once(
  '.awd63-card:not(.show).win::after{ display:none; }',
  '.awd63-card:not(.show).win::after{ display:none; }\n'
  '/* v528 J7 (d)：未揭曉「？」卡加獎項名小字——邊格未知，唔劇透得主；揭曉（.show）後本規則失效，得主金籤（.win::after）照舊。 */\n'
  '.awd63-card:not(.show)[data-cat528]::after{content:attr(data-cat528);position:absolute;left:6px;right:6px;bottom:7px;z-index:2;display:block;text-align:center;color:#f2c14e;font-size:10px;font-weight:700;line-height:1.3;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}',
  "d-qcard-css")

# ---- (e) 跳格掣 CSS（放喺 .awd62-skip.glamour-hide 之後） ----
rep_once(
  '.awd62-skip.glamour-hide{display:none} /* v20a212 A1：glamour 期間收起跳過掣（見 syncGlamour） */',
  '.awd62-skip.glamour-hide{display:none} /* v20a212 A1：glamour 期間收起跳過掣（見 syncGlamour） */\n'
  '.awd62-skipmine528{position:absolute;bottom:52px;right:8px;background:#3a2a12;color:#ffd968;border:3px solid #8a6d2f;box-shadow:3px 3px 0 #0d0918;padding:6px 10px;font-weight:900;font-size:12px;cursor:pointer;z-index:3;border-radius:0;min-height:44px;display:inline-flex;align-items:center;justify-content:center} /* v528 J7 (e)：只睇我入圍嗰格——跳過掣上方 */\n'
  '.awd62-skipmine528.glamour-hide{display:none}',
  "e-jump-css")

# ---- (a)(b)(c) 作品牆狀態＋得獎集 helper ----
rep_once(
  'var worksWall526 = { type:"all", sort:"wrap" };',
  'var worksWall526 = { type:"all", sort:"wrap", q:"", won:false }; /* v528 J7 (a)(c)：q＝片名搜尋字串，won＝只睇得獎 */\n'
  '/* v528 J7 (c)：得獎片名集——唯讀 S.awardsLog（categories[].repTitle＋outcome won），唔改存檔。 */\n'
  'function worksWallWonTitles528(){\n'
  '  const set528 = {};\n'
  '  try{ const log528 = (typeof S!=="undefined" && S && Array.isArray(S.awardsLog)) ? S.awardsLog : []; log528.forEach(en528=>{ (en528.categories||[]).forEach(c528=>{ if(c528 && c528.outcome==="won" && c528.repTitle) set528[String(c528.repTitle)] = true; }); }); }catch(_e528){}\n'
  '  return set528;\n'
  '}',
  "abc-state")

# ---- 作品牆過濾：won 集＋搜尋＋得獎 ----
rep_once(
  '''  const counts526 = { all:es.length, film:0, tv:0, music:0, ad:0, other:0 };
  es.forEach(e=>{ counts526[typeOf526(e.type)]++; });''',
  '''  const counts526 = { all:es.length, film:0, tv:0, music:0, ad:0, other:0 };
  es.forEach(e=>{ counts526[typeOf526(e.type)]++; });
  const wonSet528 = (typeof worksWallWonTitles528==="function") ? worksWallWonTitles528() : {};
  const wonCount528 = es.filter(e=> wonSet528[String(e.work||"")]).length;''',
  "abc-wonset")
rep_once(
  '''  let list526 = es.slice();
  if(st526.type!=="all") list526 = list526.filter(e=>typeOf526(e.type)===st526.type);''',
  '''  let list526 = es.slice();
  if(st526.type!=="all") list526 = list526.filter(e=>typeOf526(e.type)===st526.type);
  const q528 = String(st526.q||"").trim();
  const qEsc528 = q528.replace(/&/g,"&amp;").replace(/"/g,"&quot;").replace(/</g,"&lt;");
  if(q528){ const ql528 = q528.toLowerCase(); list526 = list526.filter(e=> String(e.work||"").toLowerCase().indexOf(ql528)>=0); }
  if(st526.won) list526 = list526.filter(e=> wonSet528[String(e.work||"")]);''',
  "abc-filter")
rep_once(
  '''  const nav526 = '<div class="works-nav526"><div class="works-navrow526">' + chip526("all","全部") + chip526("film","電影") + chip526("tv","電視") + chip526("music","唱片") + chip526("ad","廣告") + '</div><div class="works-navrow526">' + sort526("wrap","殺青次序") + sort526("yearDesc","年份新→舊") + sort526("yearAsc","年份舊→新") + sort526("title","片名") + '</div></div>';
  const head526 = '<h3 class="jobs72-h" style="margin-top:14px">作品牆 · ' + es.length + ' 部' + ((st526.type!=="all" || st526.sort!=="wrap") ? ('（現顯示 ' + list526.length + ' 部）') : "") + '</h3>';
  const wall526 = list526.length
    ? ('<div class="works-wall59">' + list526.map(workCard59Html).join("") + '</div>')
    : '<p class="works-note59">呢個媒介暫時未有作品入牆。轉返「全部」，就見到晒。</p>';''',
  '''  const wonChip528 = '<button type="button" class="works-chip526' + (st526.won ? " on" : "") + '" data-works526-won="1" aria-pressed="' + (!!st526.won) + '">得獎 ' + wonCount528 + '</button>';
  const nav526 = '<div class="works-nav526"><div class="works-navrow526"><input type="search" class="works-search528" data-works528-q placeholder="搜尋片名…" value="' + qEsc528 + '" aria-label="搜尋片名"></div><div class="works-navrow526">' + chip526("all","全部") + chip526("film","電影") + chip526("tv","電視") + chip526("music","唱片") + chip526("ad","廣告") + chip526("other","其他") + wonChip528 + '</div><div class="works-navrow526">' + sort526("wrap","殺青次序") + sort526("yearDesc","年份新→舊") + sort526("yearAsc","年份舊→新") + sort526("title","片名") + '</div></div>';
  const head526 = '<h3 class="jobs72-h" style="margin-top:14px">作品牆 · ' + es.length + ' 部' + ((st526.type!=="all" || st526.sort!=="wrap" || st526.won || q528) ? ('（現顯示 ' + list526.length + ' 部）') : "") + '</h3>';
  const wall526 = list526.length
    ? ('<div class="works-wall59">' + list526.map(workCard59Html).join("") + '</div>')
    : '<p class="works-note59">' + (q528 ? ('搜尋「' + qEsc528 + '」暫時未有作品入牆。') : (st526.won ? '暫時未有得獎作品入牆。' : '呢個媒介暫時未有作品入牆。轉返「全部」，就見到晒。')) + '</p>';''',
  "abc-nav")

# ---- 作品牆委派：得獎掣＋搜尋 input ----
rep_once(
  '''      const s526 = ev.target && ev.target.closest ? ev.target.closest("[data-works526-sort]") : null;
      if(s526){ if(typeof worksWall526!=="undefined" && worksWall526){ worksWall526.sort = s526.getAttribute("data-works526-sort") || "wrap"; renderWorksPane(); } return; }''',
  '''      const s526 = ev.target && ev.target.closest ? ev.target.closest("[data-works526-sort]") : null;
      if(s526){ if(typeof worksWall526!=="undefined" && worksWall526){ worksWall526.sort = s526.getAttribute("data-works526-sort") || "wrap"; renderWorksPane(); } return; }
      const w528 = ev.target && ev.target.closest ? ev.target.closest("[data-works526-won]") : null;
      if(w528){ if(typeof worksWall526!=="undefined" && worksWall526){ worksWall526.won = !worksWall526.won; renderWorksPane(); } return; }''',
  "abc-wonbtn")
rep_once(
  '''      const card = ev.target && ev.target.closest ? ev.target.closest(".work-card59[data-work-gig]") : null;
      if(!card) return;
      openWorkDetail372(card.getAttribute("data-work-gig"));
    }catch(_e){}
  };
}''',
  '''      const card = ev.target && ev.target.closest ? ev.target.closest(".work-card59[data-work-gig]") : null;
      if(!card) return;
      openWorkDetail372(card.getAttribute("data-work-gig"));
    }catch(_e){}
  };
  /* v528 J7 (a)：搜尋框即時過濾——打字改 worksWall526.q 再重 render，之後還原 focus＋caret 去字尾。 */
  el.oninput = (ev)=>{
    try{
      const inp528 = ev.target && ev.target.closest ? ev.target.closest("[data-works528-q]") : null;
      if(!inp528) return;
      if(typeof worksWall526!=="undefined" && worksWall526){ worksWall526.q = inp528.value || ""; renderWorksPane(); const ni528 = el.querySelector("[data-works528-q]"); if(ni528){ ni528.focus(); const v528 = ni528.value || ""; try{ ni528.setSelectionRange(v528.length, v528.length); }catch(_e528){} } }
    }catch(_e){}
  };
}''',
  "abc-input")

# ---- (f) 請柬獎項列改讀全晚表 ----
rep_once(
  '''  if(!catsBit182){
    catsBit182 = (Array.isArray(pack.categories) && pack.categories.length) ? `<p class="psr-sub">你競逐的獎項：${awardsCatsSorted184(pack).map(c=> (c && c.label) || "").filter(Boolean).join("、")}</p>` : "";
  }''',
  '''  if(!catsBit182){
    /* v528 J7 (f)：入圍／得獎請柬改列全晚表——讀 awardsTruth525().nightCats（典禮實播格數），玩家格加「（你競逐）」標記；truth 讀唔到（舊沙盒／合成 pack）先跌返 pack 抽格舊寫法。 */
    let night528 = null;
    try{ const t528 = (typeof awardsTruth525==="function") ? awardsTruth525(pack) : null; night528 = (t528 && Array.isArray(t528.nightCats)) ? t528.nightCats : null; }catch(_e528){ night528 = null; }
    if(night528 && night528.length){
      catsBit182 = `<p class="psr-sub">今晚獎項：${night528.map(n528=> (n528 && n528.label) ? (n528.label + (n528.isPlayer ? "（你競逐）" : "")) : "").filter(Boolean).join("、")}</p>`;
    } else {
      catsBit182 = (Array.isArray(pack.categories) && pack.categories.length) ? `<p class="psr-sub">你競逐的獎項：${awardsCatsSorted184(pack).map(c=> (c && c.label) || "").filter(Boolean).join("、")}</p>` : "";
    }
  }''',
  "f-invite-nightcats")

# ---- (g) 請柬報頭：共用維港日報 masthead（名＋英文＋日期行），取代純 eyebrow ----
rep_once(
  '''    <p class="psr-eyebrow">頒獎禮</p>
    <h3 class="psr-h">${pack.inviteTitle||"頒獎夜請柬"}</h3>''',
  '''    ${(()=>{ try{ const d528 = (pack && pack.ceremonyDay213!=null && typeof fmtNewspaperDate==="function") ? fmtNewspaperDate(pack.ceremonyDay213) : ""; return `<header class="np214-masthead"><div class="np214-name">維港日報</div><div class="np214-eng">VICTORIA HARBOUR DAILY</div><div class="np214-dateline"><span>${d528 || (pack.displayName||"頒獎夜")}</span><span>娛樂快報 · 頒獎禮請柬</span></div></header>`; }catch(_e){ return `<p class="psr-eyebrow">頒獎禮</p>`; } })()}
    <h3 class="psr-h">${pack.inviteTitle||"頒獎夜請柬"}</h3>''',
  "g-invite-masthead")

# ---- (d) 卡片數據帶獎項名 ----
rep_once(
  '''      if(showPlayer && repT) cd.push({ me: true, title: repT, star: "阿偉", poster: posterOf(pack && pack.repGigId63), win: night208 ? !!(cs && cs.outcome === "won") : (best === "won") });
      if(night208 || best !== "gallery"){
        fl.forEach(f=> cd.push({ me: false, title: f.title || "", star: f.star || "", poster: f.poster || posterOf(f.gigId), win: !!(wf && f.star === wf.star && f.title === wf.title) }));
      }''',
  '''      const cat528 = (cs && cs.label) || "";
      if(showPlayer && repT) cd.push({ me: true, title: repT, star: "阿偉", poster: posterOf(pack && pack.repGigId63), win: night208 ? !!(cs && cs.outcome === "won") : (best === "won"), cat: cat528 });
      if(night208 || best !== "gallery"){
        fl.forEach(f=> cd.push({ me: false, title: f.title || "", star: f.star || "", poster: f.poster || posterOf(f.gigId), win: !!(wf && f.star === wf.star && f.title === wf.title), cat: cat528 }));
      }''',
  "d-cardsdata")
rep_once(
  '''        return '<div class="awd63-card' + (c.me ? " me" : "") + (c.win ? " win" : "") + '">' + media + '<div class="t">《' + ((typeof titled525==="function"?titled525(c.title):c.title)) + '》</div><div class="s">' + c.star + "</div></div>";''',
  '''        return '<div class="awd63-card' + (c.me ? " me" : "") + (c.win ? " win" : "") + '" data-cat528="' + esc(c.cat || "") + '">' + media + '<div class="t">《' + ((typeof titled525==="function"?titled525(c.title):c.title)) + '》</div><div class="s">' + c.star + "</div></div>"; /* v528 J7 (d)：卡帶 data-cat528 獎項名，未揭曉嗰陣 CSS ::after 出小字 */''',
  "d-cardattr")

# ---- (e) 跳格掣：stage HTML＋接線＋同步 ----
rep_once(
  '''+ '<img class="awd62-m5fx149 b" src="assets/fx/awd_confetti_m5.gif?v=20a149" alt=""/>' + awd181Html + '<div class="awd62-tap">輕點畫面揭曉第一張</div><button type="button" class="awd62-skip">跳過揭曉</button>' + "</div>" + glamHtml''',
  '''+ '<img class="awd62-m5fx149 b" src="assets/fx/awd_confetti_m5.gif?v=20a149" alt=""/>' + awd181Html + '<div class="awd62-tap">輕點畫面揭曉第一張</div><button type="button" class="awd62-skip">跳過揭曉</button>' + (((night208 && best !== "gallery" && !pack.declined165 && !pack.skipped) && night208.some(function(n){ return n && n.isPlayer; }) && night208.some(function(n){ return n && !n.isPlayer; })) ? '<button type="button" class="awd62-skipmine528">只睇我入圍嗰格</button>' : "") + "</div>" + glamHtml /* v528 J7 (e)：有玩家格＋有非玩家格先出跳格掣；觀禮／推辭之夜（best gallery／declined）唔出 */''',
  "e-jump-html")
rep_once(
  '''    skipBtn.addEventListener("click", (ev)=>{ try{ ev.stopPropagation(); }catch(_e){} finish(); });''',
  '''    skipBtn.addEventListener("click", (ev)=>{ try{ ev.stopPropagation(); }catch(_e){} finish(); });
    /* v528 J7 (e)：跳格——跳去下一格玩家格嘅 catTitle beat（跳過嘅非玩家格 beats 唔播，結果卡照出）；冇下一格玩家格嗰陣收起掣。 */
    const jumpBtn528 = stage.querySelector(".awd62-skipmine528");
    const nextPlayerBeat528 = ()=>{ try{ for(let j528 = beatIdx + 1; j528 < beats.length; j528++){ const b528 = beats[j528]; if(b528 && b528.id === "catTitle" && b528.catIdx >= 0 && night208 && night208[b528.catIdx] && night208[b528.catIdx].isPlayer) return j528; } }catch(_e528){} return -1; };
    const syncJump528 = ()=>{ if(!jumpBtn528) return; jumpBtn528.style.display = (nextPlayerBeat528() >= 0) ? "" : "none"; };
    if(jumpBtn528) jumpBtn528.addEventListener("click", (ev)=>{ try{ ev.stopPropagation(); }catch(_e528){} try{ const t528 = nextPlayerBeat528(); if(t528 >= 0){ beatIdx = t528 - 1; advance(); syncJump528(); } }catch(_e528){} });''',
  "e-jump-wire")
rep_once(
  '''      syncBoardSub392(beats[beatIdx], 0); /* v20a392 UI392 ⑤：格／beat 轉換嗰刻同步吊牌副行 */
    };''',
  '''      syncBoardSub392(beats[beatIdx], 0); /* v20a392 UI392 ⑤：格／beat 轉換嗰刻同步吊牌副行 */
      try{ syncJump528(); }catch(_e528){}
    };''',
  "e-jump-sync-advance")
rep_once(
  '''      if(skipBtn) skipBtn.classList.toggle("glamour-hide", isGlam212);''',
  '''      if(skipBtn) skipBtn.classList.toggle("glamour-hide", isGlam212);
      if(jumpBtn528) jumpBtn528.classList.toggle("glamour-hide", isGlam212);''',
  "e-jump-glamour")

open(P, "w", encoding="utf-8").write(src)
new_len = len(src.encode("utf-8"))
print("BYTES %d -> %d (delta %+d)" % (orig_len, new_len, new_len - orig_len))
