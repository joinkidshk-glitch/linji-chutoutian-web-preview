// v536 回報來源分流＋SS／CK／AK 分流 — 判定層矩陣測試（抽 index.html 真函數喺沙盒行）。
// 守門：SS 拆 lead 上限（21／29／35／49 入格）／ID lead≤20 優先／CR lead≥30 未持續跌 SS、
//   持續夠入 CR／E2 低帶唔爛／CK·AK 自選佔比（強制稀釋唔封死、純強制唔入格）／
//   參評資格（cameo 唔入池、support 入池）／唱片 vocal 下限 40／短通告 fame 定刻。
const fs = require('fs');
const path = require('path');
const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
let pass = 0, fail = 0;
function ok(name, cond){ if(cond){ pass++; console.log('  ok - ' + name); } else { fail++; console.log('  FAIL - ' + name); } }
function extractFn(decl){
  const i = html.indexOf(decl); if(i<0) throw new Error('fn not found: '+decl);
  let j = html.indexOf('{', i), depth = 0, k = j;
  for(; k<html.length; k++){ if(html[k]==='{') depth++; else if(html[k]==='}'){ depth--; if(depth===0){ k++; break; } } }
  return html.slice(i, k);
}
function extractConst(name){
  const i = html.indexOf('const '+name+' ='); if(i<0) throw new Error('const not found: '+name);
  let depth = 0, started = false;
  for(let k=i; k<html.length; k++){
    const ch = html[k];
    if(ch==='{'||ch==='['){ depth++; started = true; }
    else if(ch==='}'||ch===']'){ depth--; if(started && depth===0) return html.slice(i, k+1)+';'; }
    else if(ch===';' && !started) return html.slice(i, k+1);
  }
  throw new Error('const end not found: '+name);
}
var window = {}; var location = { search: "" };
var localStorage = { getItem: ()=>null, setItem: ()=>{}, removeItem: ()=>{} };
var S = null; var saveQ = function(){}; var toast = function(){}; var modal = function(){};
var GIGS = [];
function looksLikeEraId(){ return false; }
function humanizeEraId(x){ return x; }
function work59GigLookup(){ return null; }
function work59WorkOf(h){ return (h && (h.workTitle || h.title)) || ""; }
function awards62YearOf(h){ return (h && h.year) || 1991; }
const FN_LIST = ['function dateObj','function calendarSeason','function dualTrackNumbers','function readDualTracks','function syncDualTracks',
  'function endingFlag410','function endingDual410','function endingNegTagCount410','function endingBackstageTagCount410','function favorCreditCountsAsHeld','function endingFavor410',
  'function endingRomance410','function endingE2Eligible410','function endingE3Eligible410','function endingBackstageClose410',
  'function end95GenreOf','function end95IsLead','function end95ClassifyWrap','function end95EmptyStats','function end95StatsAddOne',
  'function end95DeriveStats','function careerStats95Of','function end95AddWrap','function end95Awards','function end95EverHeldCredit',
  'function end95StoryDone','function end95ChainsDone','function end95SpineDone','function end95PangProgress','function end95E3Variant','function end95BuildGaps',
  'function end229IsLead','function end229ClassifyLead','function end229EmptyLeadStats',
  'function end229DeriveLeadStats','function leadStats229Of','function end229AddWrap',
  'function isForcedGig392','function day392YearMonth','function end392SelDeriveStats','function careerStats392SelOf',
  'function exposure392Of','function activity392Of','function isLowActivity392',
  'function duty392GigById','function backstageDuties392Of',
  'function forcedCredit392ReplayWraps','function forcedCredit392Of','function forcedCredit392CounterCredit',
  'function endingAwardFact','function endingAward392TvSupport','function endingAward392WonLabel',
  'function fame536DayFactor','function fame536Scale','function fame536Nominal','function fame536Range',
  'function cr536SustainedOf','function cr536WeekTick',
  'function award536ScaleOf','function award536VocalOk','function award536WorkEligible',
  'function awards188IsLead','function awards188PlayerCastSlot','function awards188IsSupport','function awards188WorkRole',
  'function awards188HadEarlierWork','function awards188CatEligible','function awards65IsLeadWork',
  'function awards62WorkQuality','function awards62YearWorks','function normalizeGigRecord',
  'function resolveEnding410'];
const CONST_LIST = ['ENDING410_CAREER_NAMES','ENDING410_T','ENDING_NEG_TAGS410','ENDING410_BACKSTAGE_KEYS','ENDING410_EXODUS_NAME_FALLBACK',
  'ENDING410_NPC_NAMES','ENDING95_T','END95_TYPE_MEDIUM','END95_LEAD_SCALES','END95_STRONG_LEAD','END95_GENRE_TYPE_NAMES',
  'END95_COMEDY_G','END95_ACTION_G','END95_COMEDY_KW','END95_ACTION_KW','ENDING410_ADJ_RUMOR','END229_LEAD_MEDIUM','SPINE95_REQUIRED',
  'DUTY392_KIND_BY_ID','FAME536_W','VOCAL536_FLOOR','AWARD536_EXCLUDE_SCALES','AWARD536_ACTING_SCALES',
  'AWARDS188_PLAYER_GENDER','AWARDS65_LEAD_SCALES','AWARDS62_ROLE_Q','GIG_REQ_KEYS88'];
let SRC = "var START = { y:1990, m:1, d:1 };\n" + FN_LIST.map(extractFn).join('\n') + '\n' + CONST_LIST.map(extractConst).join('\n');
CONST_LIST.forEach(n => { SRC = SRC.split('const '+n+' =').join('var '+n+' ='); });
eval(SRC);
ok('harness: v536 函數載入', typeof resolveEnding410 === 'function' && typeof fame536Nominal === 'function' && typeof award536WorkEligible === 'function');
ok('常數：vocal 下限 40／CR 持續 8 週／SS dual 300 不變', VOCAL536_FLOOR === 40 && ENDING95_T.crSustainWeeks === 8 && ENDING95_T.ssDual === 300);

function baseSave(over){
  return Object.assign({ dayIndex: 1060, money: 9000, fame: 20, stage: 0, acting: 0, vocal: 14, popularity: 30, stress: 0,
    industryCredit: 0, industryCreditDelta: 0, flags: {}, routes: {}, mockCredits: [], mockDebts: [], inventory: {},
    castingTags: [], npcs: { agent: 0, director: 0, colleague: 0, reporter: 0, stylist: 0, rival: 0 },
    favorLedger: { settled: 0, credits: 0, exodus: [], counted: {} },
    story: { flags: {}, rel: {}, done: {}, choices: {} }, awardsLog: [], wrapHistory: [], trainCount: {} }, over || {});
}
function stats95(o){
  const base = { total: 0, byMedium: { film:0, tv:0, music:0, variety:0, ad:0 },
    leadByMedium: { film:0, tv:0, music:0, variety:0, ad:0 },
    tvLongLeads: 0, genreIdentified: 0, genreComedy: 0, genreAction: 0, backstageWorks: 0 };
  if(o) Object.keys(o).forEach(k => { if(k==='byMedium'||k==='leadByMedium') Object.assign(base[k], o[k]); else base[k]=o[k]; });
  return base;
}
const balanced = stats95({ total: 80, byMedium: { film:16, tv:16, music:16, variety:16, ad:16 },
  leadByMedium: { film:1, tv:1, music:1, variety:1, ad:1 }, genreIdentified: 30, genreComedy: 5, genreAction: 5 });
function arc(fame, credit, over){
  const o = Object.assign({ fame: fame, industryCreditDelta: credit - Math.round(fame*0.5),
    careerStats95: balanced, leadStats229: { byMedium: { film:1, tv:1, music:1, variety:1, ad:1 } } }, over || {});
  return baseSave(o);
}
function R(save){ S = save; return resolveEnding410(S); }

/* SS／ID／CR 分流矩陣 */
ok('ID：lead +20 優先過 SS（dual 320）', R(arc(150,170,{crLead536:{weeks:0}})).career === 'ID');
[21,29].forEach(lead => {
  ok('SS：lead +'+lead+' 入格', R(arc(150,150+lead,{crLead536:{weeks:0}})).career === 'SS');
});
[35,49].forEach(lead => {
  ok('SS：lead +'+lead+' 未持續唔入 CR、跌 SS', R(arc(150,150+lead,{crLead536:{weeks:0}})).career === 'SS');
  ok('CR：lead +'+lead+' 持續 8 週入 CR', R(arc(150,150+lead,{crLead536:{weeks:8}})).career === 'CR');
});
ok('CR：持續 7 週未夠、跌 SS', R(arc(150,185,{crLead536:{weeks:7}})).career === 'SS');
ok('CR：舊檔無計數器按現 lead（唔追溯剝奪）', R(arc(150,185,{})).career === 'CR');
ok('E2：低帶 dual 200 唔爛', R(arc(90,110,{crLead536:{weeks:8}})).career === 'E2');
/* CR 週結累計／衰減 */
{ const st = arc(100,140,{crLead536:{weeks:0}}); for(let i=0;i<8;i++) cr536WeekTick(st);
  ok('CR tick：lead≥30 八週累計滿格', st.crLead536.weeks === 8 && cr536SustainedOf(st,40));
  const st2 = arc(100,110,{crLead536:{weeks:8}}); cr536WeekTick(st2);
  ok('CR tick：跌穿衰減 2／週', st2.crLead536.weeks === 6); }

/* CK／AK 自選佔比 */
function wraps536(selfGenre, forcedGenre, nSelf, nForced){
  const hist = [], flags = {};
  for(let i=0;i<nSelf;i++) hist.push({ gigId:'self'+i, type:'電影', roleScale:'film_support_main', roleLabel:'男配角', genreLabel:selfGenre, wrappedDay:100+i });
  for(let i=0;i<nForced;i++){ hist.push({ gigId:'forced'+i, type:'電影', roleScale:'film_support_main', roleLabel:'男配角', genreLabel:forcedGenre, wrappedDay:200+i }); flags['grant229_delivered_forced'+i]=1; }
  return { wrapHistory: hist, flags: flags, careerStats95: null, careerStats392Sel: null,
    leadStats229: { byMedium:{film:0,tv:0,music:0,variety:0,ad:0} } };
}
ok('CK：自選喜劇 6／6＋強制非喜劇 10 稀釋唔封死',
  R(arc(100,90,wraps536('喜劇片','警匪片',6,10))).career === 'CK');
ok('CK：純強制喜劇唔入 CK',
  R(arc(100,90,wraps536('警匪片','喜劇片',6,6))).career !== 'CK');
ok('AK：自選動作 6／6＋武師班 5 堂入 AK（強制喜劇唔稀釋）',
  R(arc(100,90,Object.assign(wraps536('警匪片','喜劇片',6,10),{trainCount:{train_stamina:5}}))).career === 'AK');
ok('AK：純強制動作唔入 AK',
  R(arc(100,90,Object.assign(wraps536('喜劇片','警匪片',6,6),{trainCount:{train_stamina:5}}))).career !== 'AK');

/* 參評資格 */
S = baseSave({ vocal: 20 });
const wCameo = { h:{ type:'電視劇', roleScale:'tv_cameo_short', roleLabel:'特約演員' }, g:null };
const wSupport = { h:{ type:'電影', roleScale:'film_support_main', roleLabel:'男配角' }, g:null };
const wSmall = { h:{ type:'電影', roleScale:'film_support_small', roleLabel:'小配角' }, g:null };
const wRec = { h:{ type:'唱片通告', roleScale:'rec_album', roleLabel:'配唱歌手' }, g:null };
ok('資格：cameo 唔入演技池', award536WorkEligible(wCameo,'support') === false && award536WorkEligible(wCameo,'') === false);
ok('資格：support_main／support_small 入池', award536WorkEligible(wSupport,'support') === true && award536WorkEligible(wSmall,'support') === true);
ok('資格：歌手 vocal 20 唔入池', award536WorkEligible(wRec,'singer') === false);
S = baseSave({ vocal: 45 });
ok('資格：歌手 vocal 45 入池', award536WorkEligible(wRec,'singer') === true);
ok('資格：新人獎同歌手資格（vocal 45）', award536WorkEligible(wRec,'newcomer') === true);
{ const cat = { role:'support', gender:'m' };
  ok('資格：catEligible cameo-only 唔入圍', awards188CatEligible(cat, {matchTypes:['電視劇']}, 1991, [wCameo]) === false);
  ok('資格：catEligible support 入圍', awards188CatEligible(cat, {matchTypes:['電影']}, 1991, [wSupport]) === true); }

/* vocal 下限（載入層） */
ok('vocal：rec_album req 12 抬至 40', normalizeGigRecord({ id:'gig_1990_rec_101', year:1990, roleScale:'rec_album', req:{vocal:12} }).req.vocal === 40);
ok('vocal：music_lead req 45 不變', normalizeGigRecord({ id:'gig_1990_rec_110', year:1990, roleScale:'music_lead', req:{vocal:45,stage:30} }).req.vocal === 45);
ok('vocal：mtv req 15 不變（入口保留）', normalizeGigRecord({ id:'gig_1990_rec_201', year:1990, roleScale:'mtv', req:{vocal:15} }).req.vocal === 15);

/* 短通告 fame 定刻 */
ok('定刻：平面廣告名義 18（1 日）→ 4', fame536Nominal({roleScale:'ad_print',days:1},18) === 4);
ok('定刻：電視臨記名義 18（3 日）→ 6', fame536Nominal({roleScale:'tv_cameo_short',days:3},18) === 6);
ok('定刻：擔正電影名義 46（24 日）保留 46', fame536Nominal({roleScale:'film_lead_big',days:24},46) === 46);
ok('定刻：主要配角名義 36（12 日）→ 32', fame536Nominal({roleScale:'film_support_main',days:12},36) === 32);
ok('定刻：range 同源', JSON.stringify(fame536Range({roleScale:'ad_print',days:1,fame:[13,24]})) === '[3,5]');

console.log('TOTAL PASS ' + pass + ' FAIL ' + fail);
process.exit(fail ? 1 : 0);
