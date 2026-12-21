// v525 B1 結局獎項事實（P1-24）・邏輯測試：
// 1. endingAwardFact：最近勝出（dayIndex 降序；缺 dayIndex 用 year＋原次序；
//    同屆多格取 categories 原次序第一勝出）；無 catId 時 won 優先、冇贏先取
//    最近提名；有 catId 時該格 won 優先、次 nominated；label 經 A2 查表。
// 2. 舊 endingAward392WonLabel／TvSupport 只係薄包裝（同一事實來源）。
// 3. 結局場景：E1 回望真典禮／年份／獎名／代表作（skipped 唔寫企台、無紀錄
//    零獎名零場次）、E2 電視男配 won／nominated／無、CR／E0／SS／CK 加閘、
//    林曉晴 commit 點名最近勝出（B08 兼容：有 win 有獎座、冇 win 冇獎座）。
//    路線旗故意揀電影邊（flag_side_film）而最近獎係電視——舊 hall 寫法必錯。
// 用法：node tests/test_ending525_B1_logic.js [path-to-index.html]
const fs = require('fs');
const path = require('path');
const htmlPath = process.argv[2] || path.join(__dirname, '..', 'index.html');
const html = fs.readFileSync(htmlPath, 'utf8');
let fails = [];
function ok(name, cond){ if(!cond) fails.push(name); console.log((cond ? 'PASS' : 'FAIL') + ' ' + name); }
function extractFn(name){
  const i = html.indexOf('function ' + name + '(');
  if(i < 0) throw new Error('fn not found: ' + name);
  let depth = 0, j = html.indexOf('{', i);
  for(; j < html.length; j++){
    if(html[j] === '{') depth++;
    else if(html[j] === '}'){ depth--; if(depth === 0) break; }
  }
  return html.slice(i, j + 1);
}
function extractConst(name){
  const i = html.indexOf('const ' + name + ' =');
  if(i < 0) throw new Error('const not found: ' + name);
  let depth = 0, started = false;
  for(let k = i; k < html.length; k++){
    const ch = html[k];
    if(ch === '{' || ch === '['){ depth++; started = true; }
    else if(ch === '}' || ch === ']'){ depth--; if(started && depth === 0) return html.slice(i, k + 1) + ';'; }
    else if(ch === ';' && !started) return html.slice(i, k + 1);
  }
  throw new Error('const end not found: ' + name);
}

eval(extractConst('AWARDS188_CATEGORIES').replace('const AWARDS188_CATEGORIES =', 'var AWARDS188_CATEGORIES ='));
for(const f of ['awardsAwardLabel525', 'endingAwardFact', 'endingAward392TvSupport',
  'endingAward392WonLabel', 'endingFlag410', 'end95Awards',
  'endingCareerScene410', 'endingRomanceScene410']) eval(extractFn(f));

let S = null;
function baseS(log){
  return { dayIndex: 1090, flags: { flag_side_film: 1 }, story: { flags: {}, done: {}, rel: {} },
    stars: {}, npcs: {}, awardsLog: log || [], mockCredits: [], mockDebts: [] };
}
/* v522 真局：最近勝出係 1992 星河台慶・最佳司儀《硬橋硬馬》；舊一屆另有電影獎。 */
const LOG_V522 = [
  { ceremonyId: 'award_singho_tv', displayName: '星河台慶・年度頒獎夜', year: 1992, dayIndex: 1065,
    venue99: '星河電視台', skipped: false,
    categories: [{ id: 'cat_tv_host', outcome: 'won', repTitle: '硬橋硬馬' }] },
  { ceremonyId: 'award_film', displayName: '維港影藝獎', year: 1991, dayIndex: 700,
    venue99: '', skipped: false,
    categories: [{ id: 'cat_film_lead_m', outcome: 'won', repTitle: '舊戲' }] }
];
/* 同屆多格：同一晚贏兩格，取 categories 原次序第一格。 */
const LOG_MULTI = [
  { ceremonyId: 'award_singho_tv', displayName: '星河台慶・年度頒獎夜', year: 1992, dayIndex: 1065,
    venue99: '', skipped: false,
    categories: [{ id: 'cat_tv_host', outcome: 'won', repTitle: '硬橋硬馬' },
                 { id: 'cat_tv_support_m', outcome: 'won', repTitle: '長劇' }] }
];

/* ---- (1) endingAwardFact 排序／查表 ---- */
{
  const f = endingAwardFact(baseS(LOG_V522));
  ok('1：最近勝出係 1992 星河台慶（唔係 log 次序／舊電影獎）', f && f.ceremonyId === 'award_singho_tv' && f.year === 1992 && f.dayIndex === 1065);
  ok('1：獎名＋代表作齊（最佳司儀／硬橋硬馬）', f && f.label === '最佳司儀' && f.repTitle === '硬橋硬馬' && f.catId === 'cat_tv_host' && f.outcome === 'won');
  ok('1：場地＋出席齊（星河電視台／未推辭）', f && f.venue99 === '星河電視台' && f.skipped === false);
  const m = endingAwardFact(baseS(LOG_MULTI));
  ok('1：同屆多格取原次序第一勝出（最佳司儀先過男配）', m && m.catId === 'cat_tv_host');
  const noDay = endingAwardFact(baseS([
    { ceremonyId: 'a', displayName: '舊典禮', year: 1990, categories: [{ id: 'cat_tv_host', outcome: 'won', repTitle: '舊' }] },
    { ceremonyId: 'b', displayName: '新典禮', year: 1992, categories: [{ id: 'cat_tv_host', outcome: 'won', repTitle: '新' }] }
  ]));
  ok('1：缺 dayIndex 用 year 取最近（1992 先過 1990）', noDay && noDay.year === 1992 && noDay.displayName === '新典禮');
  const nomOnly = endingAwardFact(baseS([
    { ceremonyId: 'award_singho_tv', displayName: '星河台慶・年度頒獎夜', year: 1992, dayIndex: 1065,
      categories: [{ id: 'cat_tv_host', outcome: 'nominated', repTitle: '硬橋硬馬' }] }
  ]));
  ok('1：零勝出取最近提名（outcome nominated）', nomOnly && nomOnly.outcome === 'nominated' && nomOnly.label === '最佳司儀');
  ok('1：無紀錄回 null', endingAwardFact(baseS([])) === null && endingAwardFact(baseS(null)) === null);
  ok('1：label 查唔到唔估（未知 catId 回 ""）', (()=>{ const u = endingAwardFact(baseS([
    { ceremonyId: 'x', displayName: 'X', year: 1992, dayIndex: 1, categories: [{ id: 'cat_nope', outcome: 'won', repTitle: '' }] }
  ])); return u && u.label === '' && u.catId === 'cat_nope'; })());
}

/* ---- (2) catId 查詢：E2 電視男配 won 優先、次 nominated ---- */
{
  const won = endingAwardFact(baseS([
    { ceremonyId: 'award_singho_tv', displayName: '星河台慶・年度頒獎夜', year: 1992, dayIndex: 1065,
      categories: [{ id: 'cat_tv_support_m', outcome: 'nominated', repTitle: '長劇' }] },
    { ceremonyId: 'award_singho_tv', displayName: '星河台慶・年度頒獎夜', year: 1991, dayIndex: 700,
      categories: [{ id: 'cat_tv_support_m', outcome: 'won', repTitle: '舊長劇' }] }
  ]), 'cat_tv_support_m');
  ok('2：同格舊贏優先過新提名（won 先）', won && won.outcome === 'won' && won.year === 1991 && won.repTitle === '舊長劇');
  const nom = endingAwardFact(baseS([
    { ceremonyId: 'award_singho_tv', displayName: '星河台慶・年度頒獎夜', year: 1992, dayIndex: 1065,
      categories: [{ id: 'cat_tv_support_m', outcome: 'nominated', repTitle: '長劇' }] }
  ]), 'cat_tv_support_m');
  ok('2：該格只有提名就回提名', nom && nom.outcome === 'nominated' && nom.label === '最佳男配角');
  ok('2：該格零紀錄回 null', endingAwardFact(baseS(LOG_V522), 'cat_tv_support_m') === null);
}

/* ---- (3) 舊函數係薄包裝 ---- */
{
  S = baseS(LOG_V522);
  ok('3：WonLabel 薄包裝（最近勝出獎名）', endingAward392WonLabel(S) === '最佳司儀');
  ok('3：TvSupport 薄包裝（無該格回 ""）', endingAward392TvSupport(S) === '');
  S = baseS([{ ceremonyId: 'award_singho_tv', displayName: '星河台慶・年度頒獎夜', year: 1992, dayIndex: 1065,
    categories: [{ id: 'cat_tv_support_m', outcome: 'nominated', repTitle: '長劇' }] }]);
  ok('3：TvSupport 薄包裝（提名回 nominated）', endingAward392TvSupport(S) === 'nominated');
  ok('3：WonLabel 零勝出回 ""', endingAward392WonLabel(S) === '');
}

/* ---- (4) E1：回望真紀錄，路線旗唔再拼場次 ---- */
{
  S = baseS(LOG_V522);
  const e1 = endingCareerScene410({ career: 'E1' });
  ok('4：E1 講真典禮＋年份＋獎名＋代表作', e1.indexOf('1992 年星河台慶・年度頒獎夜') >= 0 && e1.indexOf('最佳司儀') >= 0 && e1.indexOf('硬橋硬馬') >= 0);
  ok('4：E1 唔再寫電影頒獎禮（路線旗電影邊）', e1.indexOf('電影頒獎禮') < 0 && e1.indexOf('電視台頒獎禮') < 0);
  ok('4：E1 唔扮結局當晚派獎（無「司儀叫到你名字」／「今晚」）', e1.indexOf('司儀叫到你名字') < 0 && e1.indexOf('今晚') < 0);
  ok('4：E1 回望口吻（埋單那晚＋想起）', e1.indexOf('埋單那晚，你想起') >= 0);
  S = baseS([{ ceremonyId: 'award_singho_tv', displayName: '星河台慶・年度頒獎夜', year: 1992, dayIndex: 1065,
    venue99: '', skipped: true, categories: [{ id: 'cat_tv_host', outcome: 'won', repTitle: '硬橋硬馬' }] }]);
  const e1s = endingCareerScene410({ career: 'E1' });
  ok('4：E1 skipped 唔寫企台中央（獎座轉交事務所）', e1s.indexOf('沒有到場，獎座由大會轉交事務所') >= 0 && e1s.indexOf('站在台中央') < 0);
  S = baseS([]);
  const e1n = endingCareerScene410({ career: 'E1' });
  ok('4：E1 舊檔無紀錄零獎名零場次', e1n.indexOf('最佳司儀') < 0 && e1n.indexOf('頒獎禮') < 0 && e1n.indexOf('天王這個稱號') >= 0);
  /* v530：E1 一格有結局 CG（得獎／無獎兩版共用同一 return 尾段）；非 E1 格無圖 */
  ok('4：E1 得獎版有結局 CG', e1.indexOf('assets/story/ending/cg_e1_solo.webp') >= 0 && e1.indexOf('<figure class="ending-cg-e1 cg556">') >= 0);
  ok('4：E1 無獎版同樣有結局 CG', e1n.indexOf('assets/story/ending/cg_e1_solo.webp') >= 0);
  ok('4：E1 結局 CG 在第三段之後', e1.indexOf('獎座不重') < e1.indexOf('cg_e1_solo.webp'));
}

/* ---- (5) E2：電視男配三態 ---- */
{
  S = baseS([{ ceremonyId: 'award_singho_tv', displayName: '星河台慶・年度頒獎夜', year: 1992, dayIndex: 1065,
    categories: [{ id: 'cat_tv_support_m', outcome: 'won', repTitle: '長劇' }] }]);
  const e2w = endingCareerScene410({ career: 'E2' });
  ok('5：E2 贏講真典禮＋獎名＋代表作', e2w.indexOf('1992 年星河台慶・年度頒獎夜') >= 0 && e2w.indexOf('最佳男配角') >= 0 && e2w.indexOf('長劇') >= 0);
  ok('5：E2 開場無場次斷言', e2w.indexOf('電影頒獎禮') < 0 && e2w.indexOf('電視台頒獎禮') < 0 && e2w.indexOf('評審致辭') < 0);
  S = baseS([{ ceremonyId: 'award_singho_tv', displayName: '星河台慶・年度頒獎夜', year: 1992, dayIndex: 1065,
    categories: [{ id: 'cat_tv_support_m', outcome: 'nominated', repTitle: '長劇' }] }]);
  const e2n = endingCareerScene410({ career: 'E2' });
  ok('5：E2 提名講入圍唔講攞獎', e2n.indexOf('入圍了') >= 0 && e2n.indexOf('拿下了') < 0);
  S = baseS([]);
  const e2o = endingCareerScene410({ career: 'E2' });
  ok('5：E2 無憑據只出主文（無最佳男配角）', e2o.indexOf('最佳男配角') < 0 && e2o.indexOf('金牌甘草') >= 0);
  /* v551：E2 有自己格結局 CG（cg_e2_solo），唔係 E1 張 */
  ok('5：E2 有結局 CG cg_e2_solo', e2w.indexOf('cg_e2_solo.webp') >= 0 && e2o.indexOf('cg_e2_solo.webp') >= 0 && e2w.indexOf('cg_e1_solo.webp') < 0);
}

/* ---- (6) CR／E0／SS／CK 加閘 ---- */
{
  S = baseS(LOG_V522);
  const cr = endingCareerScene410({ career: 'CR' });
  ok('6：CR 有獎唔再寫「未念到你的名字」', cr.indexOf('未念到你的名字') < 0 && cr.indexOf('最佳司儀') >= 0 && cr.indexOf('硬橋硬馬') >= 0);
  S = baseS([]);
  const crn = endingCareerScene410({ career: 'CR' });
  ok('6：CR 無獎改唔可證偽寫法', crn.indexOf('未念到你的名字') < 0 && crn.indexOf('好戲') >= 0);
  S = baseS(LOG_V522);
  const e0 = endingCareerScene410({ career: 'E0' });
  ok('6：E0 有獎唔再寫「未有你份」', e0.indexOf('未有你份') < 0 && e0.indexOf('最佳司儀') >= 0);
  S = baseS([]);
  const e0n = endingCareerScene410({ career: 'E0' });
  ok('6：E0 無獎保留原句（有憑據先改）', e0n.indexOf('暫時未有你份') >= 0);
  S = baseS(LOG_V522);
  const ss = endingCareerScene410({ career: 'SS' });
  ok('6：SS 有獎講真典禮（唔係硬編碼頒獎禮）', ss.indexOf('1992 年星河台慶・年度頒獎夜') >= 0 && ss.indexOf('那晚頒獎禮') < 0);
  S = baseS([]);
  const ssn = endingCareerScene410({ career: 'SS' });
  ok('6：SS 無獎唔寫司儀叫名／站台', ssn.indexOf('司儀叫名字') < 0 && ssn.indexOf('站在台上') < 0 && ssn.indexOf('一線') >= 0);
  S = baseS(LOG_V522);
  const ck = endingCareerScene410({ career: 'CK' });
  ok('6：CK 有獎講真典禮', ck.indexOf('1992 年星河台慶・年度頒獎夜') >= 0 && ck.indexOf('那晚頒獎禮') < 0);
  S = baseS([]);
  const ckn = endingCareerScene410({ career: 'CK' });
  ok('6：CK 無獎唔寫司儀念名', ckn.indexOf('司儀念到你的名字') < 0 && ckn.indexOf('泰斗') >= 0);
}

/* ---- (7) 林曉晴 commit：點名最近勝出（B08 兼容） ---- */
{
  S = baseS(LOG_V522);
  const hiu = endingRomanceScene410({ career: 'E1', romance: { line: 'hiu', kind: 'commit' } });
  ok('7：曉晴點名最近勝出（場次／年份／獎名／代表作）', hiu.indexOf('1992 年星河台慶・年度頒獎夜') >= 0 && hiu.indexOf('最佳司儀') >= 0 && hiu.indexOf('硬橋硬馬') >= 0);
  ok('7：曉晴唔再寫「那晚贏到的」', hiu.indexOf('那晚贏到的') < 0 && hiu.indexOf('獎座如今放在事務所') >= 0);
  S = baseS([{ ceremonyId: 'award_singho_tv', displayName: '星河台慶・年度頒獎夜', year: 1992, dayIndex: 1065,
    skipped: true, categories: [{ id: 'cat_tv_host', outcome: 'won', repTitle: '' }] }]);
  const hius = endingRomanceScene410({ career: 'E1', romance: { line: 'hiu', kind: 'commit' } });
  ok('7：曉晴 skipped 獎座轉交事務所', hius.indexOf('沒有到場，獎座由大會轉交事務所') >= 0);
  S = baseS([]);
  const hiun = endingRomanceScene410({ career: 'E2', romance: { line: 'hiu', kind: 'commit' } });
  ok('7：曉晴冇 win 冇獎座（B08）', hiun.indexOf('獎座') < 0);
  S = baseS([{ categories: [{ outcome: 'won' }] }]);
  const hiuf = endingRomanceScene410({ career: 'E1', romance: { line: 'hiu', kind: 'commit' } });
  ok('7：曉晴舊檔有 win 有獎座（B08，無 label 都唔崩）', hiuf.indexOf('獎座') >= 0);
}

console.log(fails.length ? ('\nFAILED: ' + fails.length + ' -> ' + fails.join(' | ')) : '\nALL PASS');
process.exit(fails.length ? 1 : 0);
