// v534 E4／E0／ID 可達性修復票 — 邏輯測試（抽 index.html 真函數喺沙盒行）。
// 守門：E3 強幕後排專長格之前／SS→CR→E2→ID 新次序／CR 信用主導＋雙軌≥150（刪 fame 上限）／
//   E2 信用主導守門／ID 聲望型兜底／1991 評核地板 120（E7 拉近）／ID、E2 加入 1992 floor 豁免。
// 邊界數字對照 v424 真玩路線（CR 229/269、SS 276/305、E2 260/301、E7 1991 dual 104、
//   E3 大導演/老闆職務 4/3/4、金牌監製指向局職務 2/2/2、正常 374/504）。
// 用法：node tests/test_v432_logic.js
const fs = require('fs');
const path = require('path');
const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');

let pass = 0, fail = 0;
function ok(name, cond){
  if(cond){ pass++; console.log('  ok - ' + name); }
  else { fail++; console.log('  FAIL - ' + name); }
}
function extractFn(decl){
  const i = html.indexOf(decl);
  if(i<0) throw new Error('fn not found: '+decl);
  let j = html.indexOf('{', i), depth = 0, k = j;
  for(; k<html.length; k++){
    if(html[k]==='{') depth++;
    else if(html[k]==='}'){ depth--; if(depth===0){ k++; break; } }
  }
  return html.slice(i, k);
}
function extractConst(name){
  const i = html.indexOf('const '+name+' =');
  if(i<0) throw new Error('const not found: '+name);
  let depth = 0, started = false;
  for(let k=i; k<html.length; k++){
    const ch = html[k];
    if(ch==='{'||ch==='['){ depth++; started = true; }
    else if(ch==='}'||ch===']'){ depth--; if(started && depth===0) return html.slice(i, k+1)+';'; }
    else if(ch===';' && !started) return html.slice(i, k+1);
  }
  throw new Error('const end not found: '+name);
}

var window = {};
var location = { search: "" };
var localStorage = { getItem: ()=>null, setItem: ()=>{}, removeItem: ()=>{} };
var S = null;
var saveQ = function(){};
var toast = function(){};
var modal = function(){};
var GIGS = [
  { id:'g_film_lead', type:'電影', title:'《龍虎風雲》男主角', workTitle:'龍虎風雲', roleLabel:'男主角', roleScale:'film_lead_big', genreLabel:'警匪片' },
  { id:'g_tv_long', type:'電視劇', title:'《大時代》男主角', workTitle:'大時代', roleLabel:'男主角', roleScale:'tv_lead_long', genreLabel:'時裝劇' },
  { id:'g_ad', type:'廣告', title:'《汽水》代言', workTitle:'汽水', roleLabel:'代言人', roleScale:'ad_lead', genreLabel:'' },
];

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
  'function endingAwardFact','function endingAward392TvSupport','function endingAward392WonLabel', // v525 B1：薄包裝新依賴
  'function resolveEnding410','function endingEveOptions410','function endingEsc410','function endingCareerScene410','function endingSummaryHtml410',
  'function ending361FloorExempt','function conseq61State','function conseq61DualOf','function conseq61Drift421Eligible','function conseq61SettleEval','function e474FirstLeadWarning'];
const CONST_LIST = ['ENDING410_CAREER_NAMES','ENDING410_T','ENDING_NEG_TAGS410','ENDING410_BACKSTAGE_KEYS','ENDING410_EXODUS_NAME_FALLBACK',
  'ENDING410_NPC_NAMES','ENDING95_T','END95_TYPE_MEDIUM','END95_LEAD_SCALES','END95_STRONG_LEAD','END95_GENRE_TYPE_NAMES',
  'END95_COMEDY_G','END95_ACTION_G','END95_COMEDY_KW','END95_ACTION_KW','ENDING410_ADJ_RUMOR','END229_LEAD_MEDIUM','SPINE95_REQUIRED',
  'DUTY392_KIND_BY_ID','DUTY392_GIGS','CONSEQ61_REVIEWS','CONSEQ61_CFG'];
let SRC = "var START = { y:1990, m:1, d:1 };\n" + FN_LIST.map(extractFn).join('\n') + '\n' + CONST_LIST.map(extractConst).join('\n');
CONST_LIST.forEach(n => { SRC = SRC.split('const '+n+' =').join('var '+n+' ='); });
eval(SRC);

ok('harness: v534 函數載入', typeof resolveEnding410 === 'function' && typeof conseq61SettleEval === 'function' && typeof ending361FloorExempt === 'function');
ok('常數：crDualMin 150／E3 強門檻 4/2/3／1991 地板 150 警告 190（v538）',
  ENDING95_T.crDualMin === 150 && ENDING95_T.e3StrongDuties === 4 && ENDING95_T.e3StrongKinds === 2 && ENDING95_T.e3StrongProductions === 3 &&
  CONSEQ61_REVIEWS[1991].floor === 150 && CONSEQ61_REVIEWS[1991].warnLine === 190 && CONSEQ61_REVIEWS[1990].floor === 60 && CONSEQ61_REVIEWS[1992].floor === 170);

function baseSave(over){
  return Object.assign({
    dayIndex: 1060, money: 9000, fame: 20, stage: 0, acting: 0, popularity: 30, stress: 0,
    industryCredit: 0, industryCreditDelta: 0,
    flags: {}, routes: {}, mockCredits: [], mockDebts: [], mockRumors: [], inventory: {},
    castingTags: [], npcs: { agent: 0, director: 0, colleague: 0, reporter: 0, stylist: 0, rival: 0 },
    favorLedger: { settled: 0, credits: 0, exodus: [], counted: {} },
    story: { flags: {}, rel: {}, done: {}, choices: {} },
    awardsLog: [], wrapHistory: [], trainCount: {}, stars: {}, intelFlags: {}, wf3: {},
  }, over || {});
}
function stats95(o){
  const base = { total: 0, byMedium: { film:0, tv:0, music:0, variety:0, ad:0 },
    leadByMedium: { film:0, tv:0, music:0, variety:0, ad:0 },
    tvLongLeads: 0, genreIdentified: 0, genreComedy: 0, genreAction: 0, backstageWorks: 0 };
  if(o){
    Object.keys(o).forEach(k => {
      if(k === 'byMedium' || k === 'leadByMedium') Object.assign(base[k], o[k]);
      else base[k] = o[k];
    });
  }
  return base;
}
function arc(fame, credit, over){
  const delta = credit - Math.round(fame * 0.5);
  const o = Object.assign({ fame: fame, industryCreditDelta: delta }, over || {});
  if(o.careerStats95 && o.careerStats95.leadByMedium && !o.leadStats229){
    o.leadStats229 = { byMedium: Object.assign({ film: 0, tv: 0, music: 0, variety: 0, ad: 0 }, o.careerStats95.leadByMedium) };
  }
  return baseSave(o);
}
function R(save){ S = save; return resolveEnding410(S); }

ok('常數：idLeadMax 20／driftFinalDualMax 240', ENDING95_T.idLeadMax === 20 && ENDING95_T.driftFinalDualMax === 240);
const balanced = stats95({ total: 80, byMedium: { film: 16, tv: 16, music: 16, variety: 16, ad: 16 },
  leadByMedium: { film: 1, tv: 1, music: 1, variety: 1, ad: 1 }, genreIdentified: 30, genreComedy: 5, genreAction: 5 });

/* ============ E4：自選擔正口徑 ============ */
{
  const expo = [];
  for(let i=0;i<10;i++) expo.push({ gigId:'ad'+i, type:'廣告', wrappedDay: 30+i*30 });
  for(let i=0;i<6;i++) expo.push({ gigId:'var'+i, type:'綜藝', wrappedDay: 45+i*30 });
  const forcedTv = [0,1,2].map(i=>({ gigId:'g_tv_long', type:'電視劇', wrappedDay: 380+i*200, roleScale:'tv_lead_long', roleLabel:'男主角' }));
  const flags = { grant229_delivered_g_tv_long: 1 };
  const credits5 = [1,2,3,4,5].map(i=>({ id:'credit_x'+i, debtor:'某人' }));
  const r = R(arc(451, 529, { wrapHistory: expo.concat(forcedTv), flags: flags, mockCredits: credits5,
    careerStats95: stats95({ total: 124, byMedium:{ film:11, tv:31, music:42, variety:9, ad:31 }, leadByMedium:{ tv:3, music:4, ad:14 }, genreIdentified: 60, genreComedy: 10, genreAction: 10 }) }));
  ok('E4：試玩局 451/529 曝光達標＋強制電視擔正3＋自選0 → E4 rescued', r.career==='E4' && r.careerVariant==='rescued');
  const selTv = expo.concat([{ gigId:'g_tv_long', type:'電視劇', wrappedDay: 500, roleScale:'tv_lead_long', roleLabel:'男主角' }]);
  const r2 = R(arc(451, 529, { wrapHistory: selTv, careerStats95: balanced }));
  ok('E4 守門：自選電視擔正1 → 唔入 E4（落 CR）', r2.career==='CR');
  const r3 = R(arc(200, 150, { wrapHistory: expo.slice(0,5) }));
  ok('E4 守門：曝光5宗未達標 → 唔入 E4', r3.career!=='E4');
  S = arc(100, 80, { wrapHistory: expo.concat(forcedTv), flags: flags });
  ok('E4 警告：只有強制擔正時自選試鏡警告仍出（自選口徑）', e474FirstLeadWarning(GIGS[1]).indexOf('自選')>=0);
  S = arc(100, 80, { wrapHistory: selTv });
  ok('E4 警告：已有自選擔正就唔再警告', e474FirstLeadWarning(GIGS[1])==='');
}

/* ============ ID／SS／CR／E2 分工 ============ */
{
  ok('ID：試玩局 245/259 lead+14 dual504 → ID（唔再俾 SS 截）', R(arc(245,259,{careerStats95:balanced})).career==='ID');
  ok('ID 邊界：lead+20（240/260）→ ID', R(arc(240,260,{careerStats95:balanced})).career==='ID');
  ok('SS 邊界：lead+21（240/261）→ SS', R(arc(240,261,{careerStats95:balanced})).career==='SS');
  ok('SS：均衡 fixture 276/305 lead+29 → SS 不變', R(arc(276,305,{careerStats95:balanced})).career==='SS');
  ok('CR 邊界：lead+30（240/270）→ CR', R(arc(240,270,{careerStats95:balanced})).career==='CR');
  ok('CR：試玩局 312/416 lead+104 → CR 不變', R(arc(312,416,{careerStats95:balanced})).career==='CR');
  ok('E2：試玩局 128/133 lead+5 dual261 → E2 唔俾 ID 搶', R(arc(128,133,{careerStats95:balanced})).career==='E2');
  ok('ID 低帶：130/85 → ID', R(arc(130,85,{careerStats95:balanced})).career==='ID');
  ok('ID 負標籤2＋lead+24＋對照窗內 → ID（舊窗只作 SS 失格兜底）', R(arc(401,425,{careerStats95:balanced,castingTags:['八卦','高冷'],forcedCredit392:{direct:16,fame:260}})).career==='ID');
  ok('正常守衛：407/553 lead+146 → 唔入 ID（CR/E3 方向）', R(arc(407,553,{careerStats95:balanced})).career==='CR');
  ok('hea 守衛：385/453 lead+68 → 唔入 ID', R(arc(385,453,{careerStats95:balanced})).career==='CR');
}

/* ============ E0／E7 ============ */
{
  const drift = { conseq61: { reviews: { 1991: { dual: 91, floor: 120, passed: true, week: 104, drift421: true } }, pendingEnding: null } };
  ok('E0：drift＋83/100 dual183（第四局停局數）→ E0', R(arc(83,100,Object.assign({careerStats95:balanced},drift))).career==='E0');
  ok('E0：drift＋dual239 → E0', R(arc(110,129,Object.assign({careerStats95:balanced},drift))).career==='E0');
  ok('E0 守門：drift＋dual240 → 唔再擋（落 E2）', R(arc(110,130,Object.assign({careerStats95:balanced},drift))).career==='E2');
  ok('E0 守門：無 drift＋83/100 → E2（正常低帶身份）', R(arc(83,100,{careerStats95:balanced})).career==='E2');
  function settle(fame, credit, over){
    const st = arc(fame, credit, over||{});
    conseq61SettleEval(st, 104, 0);
    return st.conseq61;
  }
  const c1 = settle(41, 51, { forcedCredit392: { direct: 4, fame: 18 } });
  ok('E0 評核：fame41 強制+18 dual92 → drift 通過唔收場', !c1.pendingEnding && c1.reviews[1991].drift421===true);
  const c2 = settle(50, 59, { forcedCredit392: { direct: 4, fame: 18 } });
  ok('E7 守門：fame50 dual109 → 維持 E7', !!(c2.pendingEnding && c2.pendingEnding.kind==='review'));
  const c3 = settle(44, 50, {});
  ok('E7 守門：fame44 無強制貢獻 dual94 → E7（對照41>40）', !!c3.pendingEnding);
  const c4 = settle(30, 10, {});
  ok('E7 守門：dual40<45 → E7', !!c4.pendingEnding);
  const c5 = settle(39, 61, {});
  ok('E0 評核：fame39 dual100 → drift 通過', !c5.pendingEnding && c5.reviews[1991].drift421===true);
}

/* ============ E1 守衛 ============ */
{
  const done = {}; ['N1','N2','N3','N4','N5','N6','N7','N8','N9','N10','N11','N12','N13','N14','N15','N16','N17'].forEach(id=>done[id]=true);
  const r = R(arc(386,523,{ careerStats95: stats95({ total:95, byMedium:{film:20,tv:20,music:20,variety:20,ad:15}, leadByMedium:{film:1,tv:1,music:1,variety:3,ad:1}, genreIdentified:40, genreComedy:5, genreAction:5 }),
    story:{ flags:{}, rel:{}, done:done, choices:{} },
    awardsLog:[{ medium:'film', dayIndex:900, categories:[{ outcome:'won' }] }] }));
  ok('E1：386/523 五媒介齊＋獎＋脊骨 → E1 不變', r.career==='E1');
}

ok('SS 守衛：lead+29＋neg0＋對照窗內（ID4 真玩數 380/409）→ SS 唔俾 ID 食窗', R(arc(380,409,{careerStats95:balanced,forcedCredit392:{direct:16,fame:120}})).career==='SS');
console.log('TOTAL pass '+pass+' fail '+fail);
process.exit(fail?1:0);
