// v432 結局修復票 — 邏輯測試（抽 index.html 真函數喺沙盒行）。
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
  'function ending361FloorExempt','function conseq61State','function conseq61DualOf','function conseq61Drift421Eligible','function conseq61SettleEval'];
const CONST_LIST = ['ENDING410_CAREER_NAMES','ENDING410_T','ENDING_NEG_TAGS410','ENDING410_BACKSTAGE_KEYS','ENDING410_EXODUS_NAME_FALLBACK',
  'ENDING410_NPC_NAMES','ENDING95_T','END95_TYPE_MEDIUM','END95_LEAD_SCALES','END95_STRONG_LEAD','END95_GENRE_TYPE_NAMES',
  'END95_COMEDY_G','END95_ACTION_G','END95_COMEDY_KW','END95_ACTION_KW','ENDING410_ADJ_RUMOR','END229_LEAD_MEDIUM','SPINE95_REQUIRED',
  'DUTY392_KIND_BY_ID','DUTY392_GIGS','CONSEQ61_REVIEWS','CONSEQ61_CFG'];
let SRC = "var START = { y:1990, m:1, d:1 };\n" + FN_LIST.map(extractFn).join('\n') + '\n' + CONST_LIST.map(extractConst).join('\n');
CONST_LIST.forEach(n => { SRC = SRC.split('const '+n+' =').join('var '+n+' ='); });
eval(SRC);

ok('harness: v432 函數載入', typeof resolveEnding410 === 'function' && typeof conseq61SettleEval === 'function' && typeof ending361FloorExempt === 'function');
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
const balanced = stats95({ total: 60, byMedium: { film: 15, tv: 15, music: 12, variety: 8, ad: 10 }, leadByMedium: { film: 1, tv: 1 }, genreIdentified: 20, genreComedy: 4, genreAction: 4 });

/* ============ (1) SS——領先未達 +30 嘅高分局照成績落 SS（v448：CR 排 SS 之前） ============ */
{
  /* v448 核實：v424 正常局 374/504（credit−fame +130）改落 CR——信用大幅領先屬具體實力身份，
     合「有具體身份先過 SS」；SS 仍由領先 <+30 嘅高分局自然到達（下行 SS 指向局 +29）。 */
  ok('SS→CR 翻格交代：正常路線 374/504（+130）→ CR', R(arc(374, 504, { careerStats95: balanced })).career === 'CR');
  ok('SS：SS 指向局 276/305（+29，原落 ID）→ SS', R(arc(276, 305, { careerStats95: balanced })).career === 'SS');
  ok('ID：聲望主導 dual 320 → ID（v534 聲望主導帶排 SS 前）', R(arc(170, 150, { careerStats95: balanced })).career === 'ID');
  ok('E2：覆驗 CR 第二局 205/223 殺青60 擔正2（v581 配角證據擴帶，唔再靠 lead≤20 落 ID）', R(arc(205, 223, { careerStats95: balanced })).career === 'E2');
}

/* ============ (2) CR——信用明顯領先 +30＋雙軌≥150，排 SS 之前（v448） ============ */
{
  ok('CR：fame 100／credit 150（dual 250）→ CR', R(arc(100, 150, { careerStats95: balanced })).career === 'CR');
  ok('CR：覆驗 CR 第一局 243/311（+68）→ CR（高雙軌 CR 可達）', R(arc(243, 311, { careerStats95: balanced })).career === 'CR');
  ok('CR：CR 指向局 229/269（+40）→ CR', R(arc(229, 269, { careerStats95: balanced })).career === 'CR');
  ok('CR：E2 指向局 260/301（+41、dual 561）→ CR', R(arc(260, 301, { careerStats95: balanced })).career === 'CR');
  ok('CR：fame 50／credit 260（dual 310、SS 聲望未到 60）→ CR', R(arc(50, 260, { careerStats95: balanced })).career === 'CR');
  ok('CR：負標籤 2＋dual 400 信用領先 +40 → CR', R(arc(180, 220, { careerStats95: balanced, castingTags: ['八卦', '耍大牌'] })).career === 'CR');
  ok('CR 邊界：領先 +29（fame 85／credit 114）→ E2', R(arc(85, 114, { careerStats95: balanced })).career === 'E2');
  ok('CR 邊界：領先 +30（fame 70／credit 100）→ CR', R(arc(70, 100, { careerStats95: balanced })).career === 'CR');
  ok('CR 守門：領先 −6（fame 111／credit 105）→ E2', R(arc(111, 105, { careerStats95: balanced })).career === 'E2');
  ok('CR 守門：聲望主導 fame 130／credit 85 → 唔入 CR（落 ID）', R(arc(130, 85, { careerStats95: balanced })).career === 'ID');
}

/* ============ (3) E2——信用主導守門＋雙軌<300 中段帶（v448） ============ */
{
  ok('E2：fame 55／credit 75（dual 130）→ E2', R(arc(55, 75, { careerStats95: balanced })).career === 'E2');
  ok('E2：fame 59／credit 70（dual 129）→ E2', R(arc(59, 70, { careerStats95: balanced })).career === 'E2');
  ok('E2：覆驗 E2 守門局 139/155（+16、dual 294）→ E2', R(arc(139, 155, { careerStats95: balanced })).career === 'E2');
  ok('E2 守門：聲望主導 fame 75／credit 61（61<65）→ 唔入 E2（落 ID）', R(arc(75, 61, { careerStats95: balanced })).career === 'ID');
  ok('E2 邊界：fame 68／credit 61（61≥58 信用主導帶）→ E2', R(arc(68, 61, { careerStats95: balanced })).career === 'E2');
  ok('E2 邊界：dual 300（fame 145／credit 155 lead+10）殺青60 擔正2 → E2（v581 擴帶）', R(arc(145, 155, { careerStats95: balanced })).career === 'E2');
}

/* ============ (4) ID——聲望型兜底，排 SS／CR／E2 之後 ============ */
{
  ok('ID：fame 130／credit 85（dual 215）→ ID', R(arc(130, 85, { careerStats95: balanced })).career === 'ID');
  ok('ID：fame 65／credit 40（dual 105）→ ID', R(arc(65, 40, { careerStats95: balanced })).career === 'ID');
  ok('ID：dual 320 聲望主導 → ID（v534 唔再俾 SS 截）', R(arc(170, 150, { careerStats95: balanced })).career === 'ID');
  ok('ID：負標籤 2＋dual 400 聲望主導 → ID', R(arc(260, 140, { careerStats95: balanced, castingTags: ['八卦', '高冷'] })).career === 'ID');
  ok('ID：覆驗 ID 第一局 401/425（+24、負標籤 2、對照信用 274）→ ID', R(arc(401, 425, { careerStats95: balanced, castingTags: ['八卦', '高冷'], forcedCredit392: { direct: 16, fame: 260 } })).career === 'ID');
  ok('ID：覆驗 ID 第二局 377/390（+13、負標籤 2）→ ID', R(arc(377, 390, { careerStats95: balanced, castingTags: ['八卦', '高冷'], forcedCredit392: { direct: 16, fame: 260 } })).career === 'ID');
}

/* ============ (5) E3 強幕後——排專長格之前 ============ */
{
  const d4 = [
    { kind: '副導演助理', production: '碼頭風雲', gigId: 'duty392_ad_a', day: 14 },
    { kind: '場記', production: '廟街夜話', gigId: 'duty392_clapper_a', day: 43 },
    { kind: '場記', production: '獅子山下情', gigId: 'duty392_clapper_b', day: 71 },
    { kind: '剪接助理', production: '海港之夜', gigId: 'duty392_editor_b', day: 91 }];
  const filmHeavy = stats95({ total: 80, byMedium: { film: 48, tv: 12, music: 10, variety: 5, ad: 5 }, leadByMedium: { film: 3 }, genreIdentified: 30, genreComedy: 5, genreAction: 5 });
  const rDir = R(arc(280, 433, { backstageDuties392: d4, careerStats95: filmHeavy }));
  ok('E3強：大導演指向局（職務 4/3/4＋電影 60%）→ E3 大導演，唔再被 FK 截', rDir.career === 'E3' && rDir.careerVariant === '大導演');
  const rBoss = R(arc(298, 476, { backstageDuties392: d4, careerStats95: filmHeavy, favorLedger: { settled: 6, credits: 2, exodus: [], counted: {} } }));
  ok('E3強：製片老闆指向局（職務 4/3/4＋人情達標）→ E3 製片老闆', rBoss.career === 'E3' && rBoss.careerVariant === '製片老闆');
  const tvHeavy = stats95({ total: 80, byMedium: { film: 10, tv: 48, music: 8, variety: 8, ad: 6 }, leadByMedium: { tv: 3 }, tvLongLeads: 2, genreIdentified: 30, genreComedy: 5, genreAction: 5 });
  const d2 = d4.slice(0, 2);
  ok('E3強守門：金牌監製指向局職務 2/2/2＋電視 60% → TK（證據薄，維持專長格）',
    R(arc(363, 498, { backstageDuties392: d2, careerStats95: tvHeavy })).career === 'TK');
  const d4tv = [
    { kind: '副導演助理', production: '香江歲月', gigId: 'duty392_ad_b', day: 56 },
    { kind: '剪接助理', production: '電視城長劇', gigId: 'duty392_editor_a', day: 133 },
    { kind: '場記', production: '廟街夜話', gigId: 'duty392_clapper_a', day: 160 },
    { kind: '場記', production: '獅子山下情', gigId: 'duty392_clapper_b', day: 190 }];
  const rProd = R(arc(363, 498, { backstageDuties392: d4tv, careerStats95: tvHeavy }));
  ok('E3強：電視向＋職務 4/3/4 → E3 金牌監製（明確入格路徑）', rProd.career === 'E3' && rProd.careerVariant === '金牌監製');
  ok('E3強守門：職務 3 宗＋電影 60% → FK（未達強門檻）',
    R(arc(280, 433, { backstageDuties392: d4.slice(0, 3), careerStats95: filmHeavy })).career === 'FK');
  ok('E3強守門：職務 0＋電影 60% → FK（專長格不受影響）',
    R(arc(280, 433, { careerStats95: filmHeavy })).career === 'FK');
  ok('E3強守門：聲望主導（credit<fame−10）＋職務 4/3/4 → 唔入 E3強（落 FK）',
    R(arc(433, 280, { backstageDuties392: d4, careerStats95: filmHeavy })).career === 'FK');
  const rE5coll = R(arc(280, 433, { backstageDuties392: d4, careerStats95: filmHeavy,
    favorLedger: { settled: 8, credits: 2, exodus: [], counted: {} }, npcs: { agent: 80, director: 0, colleague: 0, reporter: 0, stylist: 0, rival: 0 } }));
  ok('E3強碰撞：強幕後＋E5 條件齊 → E3（幕後身份優先，老闆變體）', rE5coll.career === 'E3' && rE5coll.careerVariant === '製片老闆');
  ok('E3 普通入口不變：職務 2/2/2＋佔比未過半 → E3',
    R(arc(150, 160, { backstageDuties392: d2, careerStats95: balanced })).career === 'E3');
}

/* ============ (6) E0／E4 不退化 ============ */
{
  const drift = { conseq61: { reviews: { 1991: { dual: 70, floor: 120, passed: true, week: 104, drift421: true } }, pendingEnding: null } };
  ok('E0：浮沉標記＋dual 77（真玩 E0 局）→ E0', R(arc(19, 58, Object.assign({ careerStats95: balanced }, drift))).career === 'E0');
  ok('E0：浮沉標記＋sum 129 → E0（免 ID／CR／E2 截走）', R(arc(68, 61, Object.assign({ careerStats95: balanced }, drift))).career === 'E0');
  const expo6 = [
    { gigId: 'e1', type: '廣告', wrappedDay: 10 }, { gigId: 'e2', type: '廣告', wrappedDay: 15 },
    { gigId: 'e3', type: '綜藝', wrappedDay: 40 }, { gigId: 'e4', type: '綜藝', wrappedDay: 45 },
    { gigId: 'e5', type: '廣告', wrappedDay: 70 }, { gigId: 'e6', type: '廣告', wrappedDay: 75 }];
  ok('E4：真玩 E4 局 205/199＋曝光 6 宗 → E4', R(arc(205, 199, { wrapHistory: expo6.slice() })).career === 'E4');
  ok('E4 先過 ID／SS：曝光達標＋冇影視擔正 → E4', R(arc(200, 150, { wrapHistory: expo6.slice() })).career === 'E4');
}

/* ============ (7) E7——1991 地板 120 ============ */
{
  function settle(fame, credit, week){
    const st = arc(fame, credit, {});
    conseq61SettleEval(st, week, 0);
    return st.conseq61;
  }
  const c1 = settle(49, 55, 104);
  ok('E7：真玩 E7 局 1991 dual 104／fame 49 → 觸發強制收場', !!(c1.pendingEnding && c1.pendingEnding.kind === 'review' && c1.pendingEnding.year === 1991));
  const c2 = settle(19, 51, 104);
  ok('E7 守門：浮沉態 dual 70／fame 19 → 安全線通過，唔收場', !c2.pendingEnding && c2.reviews[1991].drift421 === true);
  const c3 = settle(150, 149, 104);
  ok('E7 守門：活躍局 dual 299 → 通過', !c3.pendingEnding && c3.reviews[1991].passed === true);
  const c4 = settle(60, 89, 104);
  ok('E7 邊界：dual 149／fame 60 → 觸發（v538）', !!c4.pendingEnding);
  const c5 = settle(60, 90, 104);
  ok('E7 邊界：dual 150／fame 60 → 通過（v538）', !c5.pendingEnding && c5.reviews[1991].passed === true);
  const c6 = settle(28, 32, 52);
  ok('E7：1990 dual 60 → 通過（＝v538 地板 60）', !c6.pendingEnding && c6.reviews[1990].passed === true);
  const c7 = settle(20, 20, 52);
  ok('E7：1990 dual 40 → 第一年觸發', !!c7.pendingEnding);
}

/* ============ (8) 1992 floor 豁免 ============ */
{
  ok('豁免：ID／E2 加入豁免', ending361FloorExempt('ID') === true && ending361FloorExempt('E2') === true);
  ok('豁免不變：E0／E3／E4／E5／E6 豁免', ['E0','E3','E4','E5','E6'].every(c => ending361FloorExempt(c) === true));
  ok('豁免不變：SS／CR／E1／FK 唔豁免', ['SS','CR','E1','FK'].every(c => ending361FloorExempt(c) === false));
}

console.log('\nTOTAL pass=' + pass + ' fail=' + fail);
process.exit(fail ? 1 : 0);
