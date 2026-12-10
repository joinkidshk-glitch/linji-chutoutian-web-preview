// v528 J7 (f)(g) 邏輯測試：
// (f) 入圍請柬獎項列＝全晚表（awardsTruth525().nightCats，電影 4 格），玩家格加「（你競逐）」；
//     請柬列嘅格數＝典禮播嘅格數（awards208NightCats 全表）。
// (g) 請柬共用維港日報報頭（名＋英文＋「娛樂快報 · 頒獎禮請柬」日期行）。
// 用法：node tests/test_j7_awards528_logic.js [path-to-index.html]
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

/* ---- 沙盒 stubs（跟 test_awards525_A2_logic.js 同款） ---- */
var START = { y: 1990, m: 1, d: 1 };
var NEWS82_IMGS = {};
function poster59Path(){ return ''; }
function venue99ForCeremony(){ return '金禧大酒店大禮堂'; }
function awardsCeremonyById(id){
  return { id: id, medium: 'film', displayName: '維港影藝獎', matchTypes: ['電影'], season: '秋' };
}
const FEL_SUP = [
  { starId: 'yip_manji', star: '葉敏芝', title: '渡輪燈火', gigId: 'gig_x1', poster: '' },
  { starId: 'chung_choning', star: '鍾楚凝', title: '星光夜', gigId: 'gig_x2', poster: '' }
];
const FEL_LEAD = [
  { starId: 'ko_chunkit', star: '高俊傑', title: '潮汐家庭', gigId: 'gig_x3', poster: '' },
  { starId: 'yip_manji', star: '葉敏芝', title: '渡輪燈火', gigId: 'gig_x1', poster: '' }
];
function awards63Fellows(ceremony, year, gender, catId){
  if(catId === 'cat_film_support_m') return FEL_SUP;
  if(catId === 'cat_film_lead_m') return FEL_LEAD;
  return FEL_SUP.slice(0, 1);
}
function awardsMvpCategories(id){
  return (typeof AWARDS188_CATEGORIES !== 'undefined' && AWARDS188_CATEGORIES) ? (AWARDS188_CATEGORIES[id] || []).slice() : [];
}

eval(extractConst('EMOJI_ICON112').replace('const EMOJI_ICON112 =', 'var EMOJI_ICON112 ='));
eval(extractConst('AWARDS188_CATEGORIES').replace('const AWARDS188_CATEGORIES =', 'var AWARDS188_CATEGORIES ='));
eval(extractFn('iconHtml112'));
for(const f of ['awardsCatsSorted184', 'awards63FocusCat', 'awards63FellowsHtml', 'awardWinner149',
  'awardWinLine149', 'awardsAwardLabel525', 'awardsTruth525', 'awards208CatRank',
  'awards208NightCats', 'renderAwardInviteHtml', 'awards62GateLineHtml', 'awards63InviteBitHtml'])
  eval(extractFn(f));

/* ---- fixture：影藝獎，男配角＋男主角兩格入圍（nominated），其餘兩格觀禮 ---- */
const CAT_SUP_NOM = { id: 'cat_film_support_m', label: '最佳男配角', outcome: 'nominated',
  line: '台上唱出阿偉的名字。', repWorkTitle: '新春大吉', weakHint62: '',
  fellows63: FEL_SUP, winner63: { star: '葉敏芝', title: '渡輪燈火' } };
const CAT_LEAD_NOM = { id: 'cat_film_lead_m', label: '最佳男主角', outcome: 'nominated',
  line: '台上唱出阿偉的名字。', repWorkTitle: '新春大吉', weakHint62: '',
  fellows63: FEL_LEAD, winner63: { star: '高俊傑', title: '潮汐家庭' } };
function invPack(cats, tier){
  return { ceremonyId: 'award_harbour_film', tier: tier,
    tierLabel: tier === 'gallery' ? '旁聽席' : '入圍／提名',
    displayName: '維港影藝獎', season: '秋', year: 1990, venue99: '金禧大酒店',
    inviteTitle: '維港影藝獎請柬', inviteDek: '你收到一封頒獎禮嘅請柬。', categories: cats,
    repWork62: '新春大吉', repGigId63: '',
    standing62: { tier: tier, wraps: 3, wrapMin: 2, dualOk: true, gapWorks: 0, gapWin: 0, repTitle: '' } };
}

/* ---- (f) 全晚表 ---- */
const truth = awardsTruth525(invPack([CAT_SUP_NOM, CAT_LEAD_NOM], 'nominee'));
ok('J7f truth nightCats＝典禮實播 4 格', truth.nightCount === 4);
ok('J7f truth 玩家格 2 格（男配角＋男主角）', truth.playerCount === 2);
const nomInvite = renderAwardInviteHtml(invPack([CAT_SUP_NOM, CAT_LEAD_NOM], 'nominee'));
ok('J7f 入圍請柬列全晚表（電影 4 格齊，典禮播出次序：男配角→女配角→女主角→男主角）',
  nomInvite.indexOf('今晚獎項：最佳男配角（你競逐）、最佳女配角、最佳女主角、最佳男主角（你競逐）</p>') >= 0);
ok('J7f 入圍請柬唔再淨列抽格（舊「你競逐的獎項」行唔出）',
  nomInvite.indexOf('你競逐的獎項：') < 0);
ok('J7f 入圍請柬全晚格數句仲在（四個獎項、競逐兩項）',
  nomInvite.indexOf('全晚共頒發四個獎項，你競逐其中兩項。') >= 0);
ok('J7f 請柬列嘅格數＝典禮播嘅格數（4＝4）',
  (nomInvite.match(/最佳男主角|最佳女主角|最佳男配角|最佳女配角/g) || []).length >= 4
  && truth.nightCount === 4);

/* ---- (g) 共用報頭 ---- */
ok('J7g 請柬有維港日報報頭名', nomInvite.indexOf('維港日報') >= 0);
ok('J7g 請柬報頭有英文行', nomInvite.indexOf('VICTORIA HARBOUR DAILY') >= 0);
ok('J7g 請柬報頭日期行寫「娛樂快報 · 頒獎禮請柬」', nomInvite.indexOf('娛樂快報 · 頒獎禮請柬') >= 0);

console.log(fails.length ? ('\nFAILED: ' + fails.length + ' -> ' + fails.join(' | ')) : '\nALL PASS');
process.exit(fails.length ? 1 : 0);
