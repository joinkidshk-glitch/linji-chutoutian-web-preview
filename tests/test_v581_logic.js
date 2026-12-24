// v581 修復票2 ID／E2／E0 三格窗口 — 邏輯測試（抽 index.html 真函數喺沙盒行）。
// 證據：2026-12-22 全結局真玩 final state——ID 468／470 lead+42／+50 自選偶像擔正20／22 被 CR 截；
//   E2 386／400 殺青46 擔正≤1 idle 仍升穿雙軌<300 被 CR 截；E0 drift fame≤45 五試全破、
//   hea 358／殺青24／擔正1 原判定落 ID。守門：CR 498 擔正7／SS 526 偶像擔正9／E5 369 殺青36 不變。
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
var S = null; var saveQ = function(){}; var toast = function(){}; var modal = function(){}; var GIGS = [];
const FN_LIST = ['function dateObj','function calendarSeason','function dualTrackNumbers','function readDualTracks','function syncDualTracks',
  'function endingFlag410','function endingDual410','function endingNegTagCount410','function endingBackstageTagCount410','function favorCreditCountsAsHeld','function endingFavor410',
  'function endingRomance410','function endingE2Eligible410','function endingE3Eligible410','function endingBackstageClose410',
  'function end95GenreOf','function end95IsLead','function end95ClassifyWrap','function end95EmptyStats','function end95StatsAddOne',
  'function end95DeriveStats','function careerStats95Of','function end95AddWrap','function end95Awards','function end95EverHeldCredit',
  'function end95StoryDone','function end95ChainsDone','function end95SpineDone','function end95PangProgress','function end95E3Variant','function end95BuildGaps',
  'function end229IsLead','function end229ClassifyLead','function end229EmptyLeadStats','function end229DeriveLeadStats','function leadStats229Of','function end229AddWrap',
  'function isForcedGig392','function day392YearMonth','function end392SelDeriveStats','function careerStats392SelOf',
  'function exposure392Of','function activity392Of','function isLowActivity392','function duty392GigById','function backstageDuties392Of',
  'function forcedCredit392ReplayWraps','function forcedCredit392Of','function forcedCredit392CounterCredit','function cr536SustainedOf',
  'function endingAwardFact','function endingAward392TvSupport','function endingAward392WonLabel','function resolveEnding410'];
const CONST_LIST = ['ENDING410_CAREER_NAMES','ENDING410_T','ENDING_NEG_TAGS410','ENDING410_BACKSTAGE_KEYS','ENDING410_EXODUS_NAME_FALLBACK',
  'ENDING410_NPC_NAMES','ENDING95_T','END95_TYPE_MEDIUM','END95_LEAD_SCALES','END95_STRONG_LEAD','END95_GENRE_TYPE_NAMES',
  'END95_COMEDY_G','END95_ACTION_G','END95_COMEDY_KW','END95_ACTION_KW','SPINE95_REQUIRED','DUTY392_KIND_BY_ID','DUTY392_GIGS'];
let SRC = "var START = { y:1990, m:1, d:1 };\n" + FN_LIST.map(extractFn).join('\n') + '\n' + CONST_LIST.map(extractConst).join('\n');
CONST_LIST.forEach(n => { SRC = SRC.split('const '+n+' =').join('var '+n+' ='); });
eval(SRC);
ok('harness: v581 函數載入', typeof resolveEnding410 === 'function');
ok('常數：idIdolLeads15／e2 440・35・3／e0 260・400・120・30・3',
  ENDING95_T.idIdolLeads===15 && ENDING95_T.e2DualMax===440 && ENDING95_T.e2WrapsMin===35 && ENDING95_T.e2LeadMax===3 && ENDING95_T.e2CreditLeadMax===38 &&
  ENDING95_T.e0DualMin===260 && ENDING95_T.e0DualMax===400 && ENDING95_T.e0FameMin===120 && ENDING95_T.e0WrapsMax===30 && ENDING95_T.e0LeadMax===3);
function stats(total, lead){
  const byM = { film: Math.round(total*0.3), tv: Math.round(total*0.3), music: Math.round(total*0.15), variety: Math.round(total*0.15), ad: 0 };
  byM.ad = Math.max(0, total - byM.film - byM.tv - byM.music - byM.variety);
  return { total: total, byMedium: byM,
    leadByMedium: Object.assign({ film:0, tv:0, music:0, variety:0, ad:0 }, lead||{}),
    tvLongLeads: (lead&&lead.tv)||0, genreIdentified: total, genreComedy: Math.round(total*0.2), genreAction: Math.round(total*0.2), backstageWorks: 0 };
}
function mk(fame, credit, o){
  o = o || {};
  const total = o.total==null?80:o.total, lead = o.lead||{};
  const selTotal = o.selTotal==null?total:o.selTotal, selLead = o.selLead||lead;
  return { dayIndex:1066, money:9000, fame:fame, stage:0, acting:0, popularity:0, stress:0,
    industryCreditDelta: credit - Math.round(fame*0.5), flags:{}, mockCredits:o.credits||[], mockDebts:[],
    castingTags:[], npcs:{ agent:o.agent||0, director:0 },
    favorLedger:{ settled:o.settled||0, credits:0, exodus:[], counted:{} },
    story:{ flags:{}, rel:{}, done:{}, choices:{} }, awardsLog:[], wrapHistory:[], trainCount:{},
    stars:{}, intelFlags:{}, wf3:{}, careerStats95:stats(total,lead), careerStats392Sel:stats(selTotal,selLead),
    leadStats229:{ byMedium:Object.assign({film:0,tv:0,music:0,variety:0,ad:0},lead) },
    backstageDuties392:[], crLead536:{ weeks:o.crWeeks==null?52:o.crWeeks } };
}
function R(save, opts){ S = save; return resolveEnding410(S, opts||{}); }
/* ID：偶像證據 */
ok('ID 真玩 id-b 213/255 lead+42 偶像擔正20 → ID（唔再被 CR 截）',
  R(mk(213,255,{total:119,selTotal:93,lead:{film:4,music:4,variety:2,ad:14},selLead:{film:4,music:4,variety:2,ad:14},crWeeks:16})).career==='ID');
ok('ID 真玩 id 210/260 lead+50 偶像擔正22 → ID',
  R(mk(210,260,{total:109,selTotal:80,lead:{film:7,music:6,variety:3,ad:14},selLead:{film:7,music:5,variety:3,ad:14},crWeeks:39})).career==='ID');
ok('ID 邊界：偶像擔正15 lead+42 → ID', R(mk(213,255,{total:90,lead:{film:2,music:5,variety:2,ad:8},selLead:{film:2,music:5,variety:2,ad:8}})).career==='ID');
ok('CR 守門：偶像擔正14 lead+42 持續 → CR', R(mk(213,255,{total:90,lead:{film:2,music:5,variety:2,ad:7},selLead:{film:2,music:5,variety:2,ad:7}})).career==='CR');
ok('SS 守門真玩 ss-b 248/278 lead+30 偶像擔正9 CR持續0週 → SS 不變',
  R(mk(248,278,{total:124,selTotal:99,lead:{film:3,music:1,variety:2,ad:6},selLead:{film:3,music:1,variety:2,ad:6},crWeeks:0})).career==='SS');
ok('CR 守門真玩 cr3 221/277 lead+56 偶像擔正0 擔正7 → CR 不變',
  R(mk(221,277,{total:63,selTotal:27,lead:{tv:3,music:2,ad:2},selLead:{}})).career==='CR');
ok('ID 聲望帶不變：245/259 lead+14 → ID', R(mk(245,259,{total:80,lead:{film:1,tv:1,music:1,variety:1,ad:1}})).career==='ID');
/* E2：配角證據擴帶 */
ok('E2 真玩 e2-b 177/209 lead+32 殺青46 擔正1 → E2（唔再被 CR 截）',
  R(mk(177,209,{total:46,selTotal:27,lead:{music:1},selLead:{},crWeeks:13})).career==='E2');
ok('E2 真玩 e2 184/216 lead+32 殺青46 擔正0 → E2',
  R(mk(184,216,{total:46,selTotal:26,lead:{},selLead:{},crWeeks:13})).career==='E2');
ok('E2 邊界：雙軌439 殺青35 擔正3 → E2', R(mk(203,236,{total:35,lead:{music:1,variety:1,ad:1},selLead:{music:1,variety:1,ad:1}})).career==='E2');
ok('E2 守門：雙軌440 殺青35 擔正3 lead+34 → CR', R(mk(203,237,{total:35,lead:{music:1,variety:1,ad:1},selLead:{music:1,variety:1,ad:1}})).career==='CR');
ok('E2 守門：殺青34 雙軌400 lead+32 → CR', R(mk(184,216,{total:34,lead:{music:1},selLead:{}})).career==='CR');
ok('E2 守門：擔正4 雙軌400 殺青46 lead+32 → CR', R(mk(184,216,{total:46,lead:{film:2,music:1,ad:1},selLead:{music:1,ad:1}})).career==='CR');
ok('E2 舊低帶不變：128/133 雙軌261 → E2', R(mk(128,133,{total:80,lead:{film:1,tv:1,music:1,variety:1,ad:1}})).career==='E2');
ok('E2 邊界：信用領先38 雙軌400 殺青46 → E2', R(mk(181,219,{total:46,lead:{music:1},selLead:{}})).career==='E2');
ok('CR 守門：信用領先39 雙軌400 殺青46 → CR（實力派證據強過配角量）', R(mk(180,220,{total:46,lead:{music:1},selLead:{}})).career==='CR');
/* E0：浮沉證據帶 */
ok('E0 hea 真玩 170/188 雙軌358 殺青24 擔正1 → E0（原落 ID）',
  R(mk(170,188,{total:24,selTotal:10,lead:{music:1},selLead:{music:1}})).career==='E0');
ok('E6 守門：同一 hea 局揀收山 → E6 覆蓋（base E0）',
  (()=>{ const r=R(mk(170,188,{total:24,lead:{music:1},selLead:{music:1}}),{quit:'job'}); return r.career==='E6' && r.baseCareer==='E0'; })());
ok('E0 邊界：雙軌399 殺青30 擔正3 → E0', R(mk(170,229,{total:30,lead:{music:1,variety:1,ad:1},selLead:{music:1,variety:1,ad:1}})).career==='E0');
ok('E0 守門：雙軌400 殺青30 擔正3 lead+60 → CR', R(mk(170,230,{total:30,lead:{music:1,variety:1,ad:1},selLead:{music:1,variety:1,ad:1}})).career==='CR');
ok('E0 守門：殺青31 雙軌358 lead+18 → ID（聲望帶）', R(mk(170,188,{total:31,lead:{music:1},selLead:{music:1}})).career==='ID');
ok('E0 守門：擔正4 雙軌358 lead+18 → ID', R(mk(170,188,{total:24,lead:{film:1,music:1,variety:1,ad:1},selLead:{film:1,music:1,variety:1,ad:1}})).career==='ID');
ok('E0 守門：聲望119 雙軌358 lead+120 → CR', R(mk(119,239,{total:24,lead:{music:1},selLead:{music:1}})).career==='CR');
ok('E5 守門真玩 172/197 殺青36 人情13 何生99 → E5 不變',
  R(mk(172,197,{total:36,lead:{},selLead:{},settled:9,agent:99,credits:[1,2,3,4].map(i=>({id:'credit_x'+i,debtor:'某人'}))})).career==='E5');
ok('snapshot：idWindow 帶 idol／wraps581／leads581',
  (()=>{ const r=R(mk(213,255,{total:119,selTotal:93,lead:{film:4,music:4,variety:2,ad:14},selLead:{film:4,music:4,variety:2,ad:14}}));
    const iw=r.snapshot.idWindow474; return iw.idol===20 && iw.idolMin===15 && iw.wraps581===119 && iw.leads581===24; })());
console.log('TOTAL pass '+pass+' fail '+fail);
process.exit(fail?1:0);
