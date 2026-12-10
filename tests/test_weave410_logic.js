// WEAVE_PHASE4_10 邏輯測試（v20a33）：結局系統。
// 行真路徑——JSON pack N17 前夕節點（v20a234：內嵌覆寫表已刪，N17 由 pack 直出，唯一來源）
// ＋ ending410EveNode 動態重建（beats 加料＋choices 由 endingEveOptions410 生成）
// → StoryOC.listOpen 真閘（STORY_GATE_3Y N17：N16 done＋1992 冬）→ ending410EveNode 動態重建
// （choices＝endingEveOptions410 相鄰規則）→ StoryOC.applyChoice 真寫入
// → ending410AfterEveChoice 真組裝（resolveEnding410 判定＋S.ending410 落檔＋modal 逐頁呈現）。
// resolveEnding410 判定矩陣用合成狀態逐個命中；純函數深等驗證；
// endingFavor410／endingRomance410 同生產讀取口（favorLedgerCounts／endingRomanceState48）交叉對照。
// 用法：node tests/test_weave410_logic.js
const fs = require('fs');
const path = require('path');
const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const pack = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'content', 'story_detail_n1_to_n17.json'), 'utf8'));
const romVHC = JSON.parse(fs.readFileSync(path.join(__dirname, 'fixtures', 'story_detail_romance_vera_hiu_choi.json'), 'utf8'));
const romLX = JSON.parse(fs.readFileSync(path.join(__dirname, 'fixtures', 'story_detail_romance_lan_xu.json'), 'utf8'));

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
function extractIIFE(decl){
  const i = html.indexOf(decl);
  if(i<0) throw new Error('iife not found: '+decl);
  const end = html.indexOf('\n})();', i);
  if(end<0) throw new Error('iife end not found: '+decl);
  return html.slice(i, end) + '\n})();';
}

/* ---- 環境 stub ---- */
var window = {};
var location = { search: "" };
var localStorage = { getItem: ()=>null, setItem: ()=>{}, removeItem: ()=>{} };
var S = null;
var saveQ = function(){};
var toast = function(){};
var syncNotebookMirror = function(){};
var STORY_WIRE = { main: null, romance: { veraHiuChoi: null, lanXu: null, tang: null } };
var StoryPlay = { start(){ return true; } };
var FREEPLAY_FW = { newspaperStub: null };
var apply = function(delta){ Object.keys(delta||{}).forEach(k=>{ S[k] = (Number(S[k])||0) + delta[k]; }); return []; };
var applyCastingTags = function(labels){
  if(!Array.isArray(S.castingTags)) S.castingTags = [];
  const out = [];
  (labels||[]).forEach(lb=>{
    const s = String(lb||""); if(!s) return;
    if(!S.castingTags.some(t=>t && (t.id===s || t.label===s))) S.castingTags.push({ id:s, label:s });
    out.push({ id:s, label:s });
  });
  return out;
};
var modalPages410 = [];
var modal = function(htmlStr, buttons){ modalPages410.push({ html: htmlStr, buttons: buttons || [] }); };

const SRC = [
  extractConst('START'),  // v20a136：唔再 hardcode 舊 1990-03-07 epoch——抽真 const（v20a67 START＝1990-01-01），否則 weekMin:153 永遠唔啱（舊 epoch week 短 9）
  extractFn('function dateObj'),
  extractFn('function calendarSeason'),
  extractFn('function weekNumNow'),
  extractFn('function dualTrackNumbers'),
  extractFn('function readDualTracks'),
  extractFn('function syncDualTracks'),
  extractFn('function yearSeasonNow'),
  extractFn('function storyHintPack'),
  extractFn('function storyNodeLocId'),
  extractFn('function ensureFavorLedger'),
  extractFn('function favorCreditCountsAsHeld'), // v259 R1＋R2：favorLedgerCounts／endingFavor410 共用 filter
  extractFn('function favorLedgerCounts'),
  extractFn('function choice47StoryFlag'),
  extractFn('function choice47StoryDone'),
  extractFn('function commit48Rel'),
  extractFn('function endingRomanceState48'),
  extractFn('function newspaperNameTier'),
  extractFn('function trajTagCounts49'),
  extractFn('function trajectoryOf49'),
  extractFn('function newspaperTrajRef49'),
  extractFn('function newspaperStoryLists'),
  extractFn('function newspaperStoryResolve'),
  extractFn('function endingFlag410'),
  extractFn('function endingDual410'),
  extractFn('function endingNegTagCount410'),
  extractFn('function endingBackstageTagCount410'),
  extractFn('function endingFavor410'),
  extractFn('function endingRomance410'),
  extractFn('function endingE2Eligible410'),
  extractFn('function endingE3Eligible410'),
  extractFn('function endingBackstageClose410'),
  /* v20a95 LADDER95：resolveEnding410 新梯依賴 */
  extractFn('function end95GenreOf'),
  extractFn('function end95IsLead'),
  extractFn('function end95ClassifyWrap'),
  extractFn('function end95EmptyStats'),
  extractFn('function end95StatsAddOne'),
  extractFn('function end95DeriveStats'),
  extractFn('function careerStats95Of'),
  extractFn('function end95AddWrap'),
  extractFn('function end95Awards'),
  extractFn('function end95EverHeldCredit'),
  extractFn('function end95StoryDone'),
  extractFn('function end95ChainsDone'),
  extractFn('function end95SpineDone'),
  extractFn('function end95PangProgress'),
  extractFn('function end95E3Variant'),
  extractFn('function end95BuildGaps'),
  /* v20a229 B4 LEAD229：resolveEnding410 擔正改讀新計數器 */
  extractFn('function end229IsLead'),
  extractFn('function end229ClassifyLead'),
  extractFn('function end229EmptyLeadStats'),
  extractFn('function end229DeriveLeadStats'),
  extractFn('function leadStats229Of'),
  extractFn('function end229AddWrap'),
  /* v20a392：自選履歷／曝光／活動量／幕後職務／對照信用／獎項句憑據 */
  extractFn('function isForcedGig392'),
  extractFn('function day392YearMonth'),
  extractFn('function end392SelDeriveStats'),
  extractFn('function careerStats392SelOf'),
  extractFn('function exposure392Of'),
  extractFn('function activity392Of'),
  extractFn('function isLowActivity392'),
  extractFn('function duty392GigById'),
  extractFn('function backstageDuties392Of'),
  extractFn('function forcedCredit392ReplayWraps'),
  extractFn('function forcedCredit392Of'),
  extractFn('function forcedCredit392CounterCredit'),
  extractFn('function endingAwardFact'),
  extractFn('function endingAward392TvSupport'),
  extractFn('function endingAward392WonLabel'),
  extractFn('function resolveEnding410'),
  extractFn('function endingEveOptions410'),
  extractFn('function ending410EveNode'),
  extractFn('function endingEsc410'),
  extractFn('function endingCareerScene410'),
  extractFn('function endingRomanceScene410'),
  extractFn('function endingExodusScene410'),
  extractFn('function endingInserts410'),
  extractFn('function endingSummaryHtml410'),
  extractFn('function showEndingSummary410'),
  extractFn('function endingShowPages526'), /* v526 E1b：結局真分頁 helper（插入段獨立成頁） */
  extractFn('function ending410AfterEveChoice'),
  /* v20a253：湯場 hook——ending410AfterEveChoice 而家只記 pending＋起 N17_epi，
     判定要等 ending410AfterEpi410（湯場播完）先行。 */
  extractFn('function ending410AfterEpi410'),
  extractFn('function ending410ResolvePresent410'),
  extractConst('STORY_GATE_3Y'),
  extractConst('STORY_LOC_SOFT'),
  extractConst('STORY_HINT_SOFT'),
  extractConst('STORY_TITLE_SOFT'),
  extractConst('STORY_FLAG_EVENT'),
  extractConst('STORY_PAPER_SKIP'),
  extractConst('TRAJ49_TAG_SETS'),
  "var TRAJ49_IDOL_GAP=15, TRAJ49_IDOL_FAME=30, TRAJ49_CREDIT_GAP=10, TRAJ49_TAG_LEAD=2, TRAJ49_SUPER_FAME=55, TRAJ49_SUPER_CREDIT=50, TRAJ49_CRAFT_FAME=40, TRAJ49_CRAFT_CREDIT=35, TRAJ49_CRAFT_GAP=15, TRAJ49_DIRECTOR_REL=60;",
  extractConst('TRAJ_PAPER_REF49'),
  extractConst('ENDING410_CAREER_NAMES'),
  extractConst('ENDING410_T'),
  extractConst('ENDING95_T'),
  extractConst('END95_TYPE_MEDIUM'),
  extractConst('END95_LEAD_SCALES'),
  extractConst('END95_STRONG_LEAD'),
  extractConst('END95_GENRE_TYPE_NAMES'),
  extractConst('END95_COMEDY_G'),
  extractConst('END95_ACTION_G'),
  extractConst('END95_COMEDY_KW'),
  extractConst('END95_ACTION_KW'),
  extractConst('SPINE95_REQUIRED'),
  extractConst('END229_LEAD_MEDIUM'),
  extractConst('ENDING_NEG_TAGS410'),
  extractConst('ENDING410_BACKSTAGE_KEYS'),
  extractConst('ENDING410_EXODUS_NAME_FALLBACK'),
  extractConst('ENDING410_NPC_NAMES'),
  extractConst('ENDING410_CHOICE_IDS'),
  extractConst('ENDING410_ADJ_RUMOR'),
  extractConst('DUTY392_KIND_BY_ID'), // v20a392 職務表
  extractConst('DUTY392_GIGS'), // v20a392 職務通告表
  /* v20a136：awardResolved 檢查行真 awardsGetFlag（＋ensureAwardsFlags／awardsFlagKey），唔 stub */
  extractFn('function ensureAwardsFlags'),
  extractFn('function awardsFlagKey'),
  extractFn('function awardsGetFlag'),
  extractIIFE('const BehaviorGate = (function(){'),
  extractIIFE('const StoryOC = (()=>{'),
].join('\n')
 .replace('const STORY_GATE_3Y =', 'var STORY_GATE_3Y =')
 .replace('const STORY_LOC_SOFT =', 'var STORY_LOC_SOFT =')
 .replace('const STORY_HINT_SOFT =', 'var STORY_HINT_SOFT =')
 .replace('const STORY_TITLE_SOFT =', 'var STORY_TITLE_SOFT =')
 .replace('const STORY_FLAG_EVENT =', 'var STORY_FLAG_EVENT =')
 .replace('const STORY_PAPER_SKIP =', 'var STORY_PAPER_SKIP =')
 .replace('const TRAJ49_TAG_SETS =', 'var TRAJ49_TAG_SETS =')
 .replace('const TRAJ_PAPER_REF49 =', 'var TRAJ_PAPER_REF49 =')
 .replace('const ENDING410_CAREER_NAMES =', 'var ENDING410_CAREER_NAMES =')
 .replace('const ENDING410_T =', 'var ENDING410_T =')
 .replace('const ENDING95_T =', 'var ENDING95_T =')
 .replace('const END95_TYPE_MEDIUM =', 'var END95_TYPE_MEDIUM =')
 .replace('const END95_LEAD_SCALES =', 'var END95_LEAD_SCALES =')
 .replace('const END95_STRONG_LEAD =', 'var END95_STRONG_LEAD =')
 .replace('const END95_GENRE_TYPE_NAMES =', 'var END95_GENRE_TYPE_NAMES =')
 .replace('const END95_COMEDY_G =', 'var END95_COMEDY_G =')
 .replace('const END95_ACTION_G =', 'var END95_ACTION_G =')
 .replace('const END95_COMEDY_KW =', 'var END95_COMEDY_KW =')
 .replace('const END95_ACTION_KW =', 'var END95_ACTION_KW =')
 .replace('const ENDING_NEG_TAGS410 =', 'var ENDING_NEG_TAGS410 =')
 .replace('const ENDING410_BACKSTAGE_KEYS =', 'var ENDING410_BACKSTAGE_KEYS =')
 .replace('const ENDING410_EXODUS_NAME_FALLBACK =', 'var ENDING410_EXODUS_NAME_FALLBACK =')
 .replace('const ENDING410_NPC_NAMES =', 'var ENDING410_NPC_NAMES =')
 .replace('const ENDING410_CHOICE_IDS =', 'var ENDING410_CHOICE_IDS =')
 .replace('const ENDING410_ADJ_RUMOR =', 'var ENDING410_ADJ_RUMOR =')
 .replace('const DUTY392_KIND_BY_ID =', 'var DUTY392_KIND_BY_ID =')
 .replace('const DUTY392_GIGS =', 'var DUTY392_GIGS =')
 .replace('const START =', 'var START =')
 .replace('const BehaviorGate =', 'var BehaviorGate =')
 .replace('const StoryOC =', 'var StoryOC =');
eval(SRC);
var displayDateObj = function(){ return dateObj(); };

ok('harness: 結局系統函數載入', typeof resolveEnding410 === 'function' && typeof endingEveOptions410 === 'function' && typeof ending410EveNode === 'function');

function dayIndexOf(y, m, d){ return Math.round((Date.UTC(y, m-1, d) - Date.UTC(1990, 0, 1)) / 86400000); }  // v20a136：epoch 跟真 START 1990-01-01（舊 1990-03-07 令 week 短 9）
function baseSave(over){
  return Object.assign({
    dayIndex: dayIndexOf(1992, 12, 15), money: 900, fame: 20, stage: 0, acting: 8, popularity: 30,
    stress: 0, industryCredit: 0, industryCreditDelta: 0,
    flags: {}, routes: {}, mockCredits: [], mockDebts: [], mockRumors: [], inventory: {},
    castingTags: [], npcs: { agent: 0, director: 0, colleague: 0, reporter: 0, stylist: 0, rival: 0 },
    favorLedger: { settled: 0, credits: 0, exodus: [], counted: {} },
    story: { flags: {}, rel: {}, done: {}, choices: {} },
  }, over || {});
}
function loadGame(save){
  S = save;
  STORY_WIRE.main = JSON.parse(JSON.stringify(pack));
  STORY_WIRE.romance.veraHiuChoi = JSON.parse(JSON.stringify(romVHC));
  STORY_WIRE.romance.lanXu = JSON.parse(JSON.stringify(romLX));
  StoryOC.ensure();
  return S;
}
function openIds(){ return StoryOC.listOpen({ player: true }).open.map(r => r.id); }
function node(id){ return StoryOC.findNodeRaw(id); }
function canon(o){
  if(Array.isArray(o)) return '[' + o.map(canon).join(',') + ']';
  if(o && typeof o === 'object') return '{' + Object.keys(o).sort().map(k => JSON.stringify(k) + ':' + canon(o[k])).join(',') + '}';
  return JSON.stringify(o);
}
function R(over){ S = baseSave(over); return resolveEnding410(S); }
/* v20a392：E4 曝光履歷——6 宗自選廣告／綜藝殺青，橫跨 3 個月（wrappedDay 10／15＝1 月、
   40／45＝2 月、70／75＝3 月；START＝1990-01-01）。 */
const EXPO392 = [
  { gigId: 'e_ad1', type: '廣告', wrappedDay: 10 }, { gigId: 'e_ad2', type: '廣告', wrappedDay: 15 },
  { gigId: 'e_var1', type: '綜藝', wrappedDay: 40 }, { gigId: 'e_var2', type: '綜藝', wrappedDay: 45 },
  { gigId: 'e_ad3', type: '廣告', wrappedDay: 70 }, { gigId: 'e_ad4', type: '廣告', wrappedDay: 75 },
];

/* ================= (a) 判定矩陣 ================= */
{
  const r = R({ fame: 70, stage: 45, acting: 40, industryCreditDelta: 4 });
  /* v20a95 LADDER95 改版：E1 收緊（雙軌 ≥350＋質性閘）——舊 E1 命中狀態（雙軌 131、
     冇獎／冇擔正／冇鏈）按新梯落 E2（信用 61／聲望 70 過 ID 上限同 CR 聲望帶，落返 E2）。 */
  ok('v95：舊 E1 狀態（聲量70/台風45/演技40/delta4 → 信用61、雙軌131）→ E2（v432：61≥60 信用主導帶）', r.career === 'E2' && r.snapshot.credit === 61 && r.snapshot.dual === 131);
}
{
  const r = R({ fame: 70, stage: 45, acting: 40, industryCreditDelta: 4, castingTags: [{ id: '八卦', label: '八卦' }, { id: '高冷', label: '高冷' }] });
  ok('E1 被負標籤 2 擋下（八卦＋高冷）→ 落 E2（v432：信用主導帶，E2 無負標籤上限）', r.career === 'E2' && r.snapshot.negTags === 2);
}
{
  const r = R({ fame: 60, stage: 0, acting: 0, story: { flags: { flag_miss_leak: true }, rel: {}, done: {}, choices: {} } });
  ok('負標籤兜底：只有 flag_miss_leak（無標籤）都計 1', r.snapshot.negTags === 1);
}
{
  const held5 = [1,2,3,4,5].map(i=>({ id: 'c'+i, debtor: '甲', title: '人情'+i, status: '未收' }));
  /* v20a392：E4 新判定——fame≥50、credit−0.5×fame<45（55／28 → 28−27.5＝0.5）＋6 宗自選曝光橫跨 3 個月 */
  const r = R({ fame: 55, stage: 0, acting: 0, mockCredits: held5, wrapHistory: EXPO392.slice() });
  ok('E4 沉唔死版：聲量55/信用28＋債權持有 5＋曝光 6 宗／3 個月 → E4 rescued（v20a373 門檻 2→5）', r.career === 'E4' && r.careerVariant === 'rescued' && r.snapshot.credit === 28);
  const r2 = R({ fame: 55, stage: 0, acting: 0, mockCredits: held5.slice(0, 4), wrapHistory: EXPO392.slice() });
  ok('E4 真沉版：債權持有 4（<5，全脊骨被動債權量）→ E4 sunk（v20a373）', r2.career === 'E4' && r2.careerVariant === 'sunk');
  const rNoExpo = R({ fame: 55, stage: 0, acting: 0, mockCredits: held5 });
  ok('E4 守門：零曝光 → 唔入 E4（落 E0：信用 28 唔夠 E2／CR 線）', rNoExpo.career === 'E0');
  const rExpo5 = R({ fame: 55, stage: 0, acting: 0, mockCredits: held5, wrapHistory: EXPO392.slice(0, 5) });
  ok('E4 守門：曝光得 5 宗 → 唔入 E4', rExpo5.career === 'E0');
}
{
  /* v20a392：呢個係「持續工作嘅正常 E2」——補訓練紀錄（trainCount 5 堂），唔係低投入閒置者 */
  const r = R({ fame: 40, stage: 50, acting: 35, trainCount: { train_acting: 3, train_stage: 2 } });
  ok('E2：信用42＋聲量40＋訓練 5 堂 → E2', r.career === 'E2' && r.snapshot.credit === 42);
}
{
  /* v20a392：E3 導演關係入口加職務門檻——rel 65＋3 宗職務／2 個製作先入 E3 */
  const duties3 = [{ kind: '場記', production: '甲組', gigId: 'duty392_clapper_a', day: 100 }, { kind: '剪接助理', production: '乙組', gigId: 'duty392_editor_a', day: 200 }, { kind: '副導演助理', production: '丙組', gigId: 'duty392_ad_a', day: 300 }];
  const r = R({ fame: 30, stage: 60, acting: 50, backstageDuties392: duties3, npcs: { agent: 0, director: 65, colleague: 0, reporter: 0, stylist: 0, rival: 0 } });
  ok('E3（導演線）：信用43＋聲量30（唔夠 E2）＋導演 rel 65＋3 宗職務 → E3', r.career === 'E3');
  const rRelOnly = R({ fame: 30, stage: 60, acting: 50, npcs: { agent: 0, director: 65, colleague: 0, reporter: 0, stylist: 0, rival: 0 } });
  ok('E3 守門：導演 rel 65 但 0 職務 → 唔入 E3（落 E0）', rRelOnly.career === 'E0');
  /* v20a392：E3 標籤入口改讀明確職務類別——2 種職務／2 個製作先開；舊 keyword 標籤唔再開入口 */
  const r2 = R({ fame: 30, stage: 60, acting: 50, backstageDuties392: duties3.slice(0, 2) });
  ok('E3（職務線）：2 種職務／2 個製作 → E3', r2.career === 'E3');
  const rKwOnly = R({ fame: 30, stage: 60, acting: 50, castingTags: [{ id: '編劇', label: '編劇' }, { id: '剪接', label: '剪接' }] });
  ok('E3 守門：2 個幕後關鍵字標籤而無職務 → 唔入 E3（落 E0）；診斷計數照計 2', rKwOnly.career === 'E0' && rKwOnly.snapshot.backstageTags === 2);
}
{
  const r = R({ fame: 20, stage: 30, acting: 30,
    favorLedger: { settled: 4, credits: 5, exodus: [], counted: {} },
    mockCredits: [{ id: 'c1', debtor: '甲', title: '人情一', status: '未收' }, { id: 'c2', debtor: '乙', title: '人情二', status: '未收' }],
    npcs: { agent: 70, director: 0, colleague: 0, reporter: 0, stylist: 0, rival: 0 } });
  ok('E5：已清4＋持有2＝6＋何生 rel 70 → E5', r.career === 'E5');
  const r2 = R({ fame: 20, stage: 30, acting: 30,
    favorLedger: { settled: 4, credits: 5, exodus: [], counted: {} },
    mockCredits: [{ id: 'c1', debtor: '甲', title: '人情一', status: '未收' }, { id: 'c2', debtor: '乙', title: '人情二', status: '未收' }],
    npcs: { agent: 50, director: 0, colleague: 0, reporter: 0, stylist: 0, rival: 0 } });
  ok('E5 差何生 rel（50<60）→ E0', r2.career === 'E0');
}
{
  const r = R({ fame: 10 });
  ok('E0 預設：低數值 → E0', r.career === 'E0');
}
{
  /* E6：旗本身唔觸發；只有 opts 主動入口先入 */
  const st = { fame: 70, stage: 45, acting: 40, industryCreditDelta: 4,
    story: { flags: { flag_family_job_accept: true }, rel: {}, done: {}, choices: {} } };
  const rNo = R(st);
  ok('E6 唔會自己觸發：有 flag_family_job_accept 都照計事業軸（v432 新梯下呢個狀態＝E2）', rNo.career === 'E2');
  S = baseSave(st);
  ok('E6 安穩版：opts.quit=job → E6／安穩', resolveEnding410(S, { quit: 'job' }).career === 'E6' && resolveEnding410(S, { quit: 'job' }).careerVariant === '安穩');
  ok('E6 遠走版：opts.quit=leave → E6／遠走／exodus=leave', (()=>{ const q = resolveEnding410(S, { quit: 'leave' }); return q.career === 'E6' && q.careerVariant === '遠走' && q.exodus === 'leave'; })());
  const rE4 = R({ fame: 55, stage: 0, acting: 0, wrapHistory: EXPO392.slice() });
  S = baseSave({ fame: 55, stage: 0, acting: 0, wrapHistory: EXPO392.slice() });
  ok('E6 心灰版：原判定 E4＋quit=job → 心灰', resolveEnding410(S, { quit: 'job' }).careerVariant === '心灰' && rE4.career === 'E4');
}
{
  /* 純函數深等：判定前後狀態逐字不變 */
  S = baseSave({ fame: 70, stage: 45, acting: 40, industryCreditDelta: 4,
    mockCredits: [{ id: 'credit_fen_rescue', debtor: '副導演芬姐', title: '芬姐人情', status: '絕響' }],
    favorLedger: { settled: 3, credits: 4, exodus: ['credit_fen_rescue'], counted: { x: { kind: 'settled' } } },
    story: { flags: { flag_stay_mind: true }, rel: { rel_hiu: 5 }, done: { R_hiu_meet: true }, choices: {} } });
  const before = canon(S);
  resolveEnding410(S); resolveEnding410(S, { quit: 'job' }); endingEveOptions410(S);
  ok('純函數：resolveEnding410＋endingEveOptions410 唔改狀態（deep equal）', canon(S) === before);
}
{
  /* 讀取口交叉對照：唯讀鏡像 vs 生產 favorLedgerCounts／endingRomanceState48 */
  loadGame(baseSave({
    mockCredits: [{ id: 'credit_fen_rescue', debtor: '副導演芬姐', title: '芬姐人情', status: '絕響' }, { id: 'c9', debtor: '場務', title: '出頭人情', status: '未收' }],
    favorLedger: { settled: 3, credits: 4, exodus: ['credit_fen_rescue'], counted: {} },
    story: { flags: { flag_hiu_commit: true }, rel: { rel_hiu: 7, rel_vera: 5 }, done: { R_hiu_meet: true, R_hiu_crisis: true, R_vera_meet: true }, choices: {} }
  }));
  const mine = endingFavor410(S), prod = favorLedgerCounts();
  ok('favor 鏡像對照：settled/creditsHeld/exodus 一致', mine.settled === prod.settled && mine.creditsHeld === prod.creditsHeld && mine.exodusNames.join() === '副導演芬姐');
  const mr = endingRomance410(S), pr = endingRomanceState48();
  ok('romance 鏡像對照：hiu commit／rel／crisisDone 一致（v297：vera 線已刪，唔再對照）', mr.hiu.committed === pr.hiu.committed && mr.hiu.rel === pr.hiu.rel && mr.hiu.crisisDone === pr.hiu.crisisDone);
  const rr = resolveEnding410(S);
  ok('感情軸：hiu commit → romance commit/hiu', rr.romance.kind === 'commit' && rr.romance.line === 'hiu');
}
{
  /* v297：vera 半線已刪——舊存檔帶 flag_vera_commit／rel_vera 行 resolveEnding410
     唔會返 line 'vera'、唔 crash（endingRomance410／resolveEnding410 揀序已無 vera，感情軸落 solo） */
  let noCrash = true, r = null, r2 = null;
  try{
    r = R({ story: { flags: { flag_vera_commit: true }, rel: { rel_vera: 5 }, done: { R_vera_meet: true, R_vera_crisis: true }, choices: {} } });
    r2 = R({ story: { flags: {}, rel: { rel_vera: 3 }, done: { R_vera_meet: true }, choices: {} } });
  }catch(_e){ noCrash = false; }
  ok('v297 舊檔 vera 半線已刪：flag_vera_commit＋rel 5 → 唔 crash、唔返 vera 線（solo）', noCrash && r && r.romance.kind === 'solo' && r.romance.line !== 'vera');
  ok('v297 舊檔 vera 半線已刪：rel_vera 3 → solo、唔返 vera 線', noCrash && r2 && r2.romance.kind === 'solo' && r2.romance.line !== 'vera');
}

/* ================= (b) 觸發閘＋pack N17 ================= */
{
  loadGame(baseSave({ dayIndex: dayIndexOf(1991, 12, 15), story: { flags: {}, rel: {}, done: { N16: true }, choices: {} } }));
  ok('閘：1991 冬（yearEq 唔中）→ N17 唔開', !openIds().includes('N17'));
  loadGame(baseSave({ story: { flags: {}, rel: {}, done: {}, choices: {} } }));
  ok('閘：1992 冬但 N16 未 done → N17 唔開', !openIds().includes('N17'));
  loadGame(baseSave({ awardsFlags: { "1992/award_singho_tv": "done" }, story: { flags: {}, rel: {}, done: { N16: true }, choices: {} } }));
  ok('閘：1992 冬＋N16 done → N17 開', openIds().includes('N17'));
  loadGame(baseSave({ story: { flags: {}, rel: {}, done: { N16: true }, choices: {} } }));
  ok('閘：1992 冬＋N16 done 但台慶未有結果 → N17 唔開（v20a136 awardResolved）', !openIds().includes('N17'));
  const n = node('N17');
  ok('N17 由 pack 直出：標題「意向」＋locId tvb_longmen＋有 playerOffer', n.title === '意向' && n.locId === 'tvb_longmen' && !!n.playerOffer);
  ok('N17 pack synopsis 對齊 v235 新規則：冇「六個意向」／「只鎖事業」殘留，今晚只問走定留',
     !n.synopsis.includes('六個意向') && !n.synopsis.includes('只鎖事業') && n.synopsis.includes('今晚只問一題：走，還是留'));
  ok('N17 pack flags_written 冇死旗（to_backstage／to_support／leave_follow 已清）',
     !(n.flags_written || []).some(f => f === 'flag_ending410_to_backstage' || f === 'flag_ending410_to_support' || f === 'flag_ending410_leave_follow')
     && (n.flags_written || []).includes('flag_ending410_quit_leave'));
  ok('舊十檔清零（冇 endingId choices／冇 E01 字串／冇 ending_e 旗）',
     (n.choices || []).every(c => !c.endingId) && !JSON.stringify(n).includes('E01') && !JSON.stringify(n).includes('ending_e'));
  ok('N17 pack 靜態 choices 係保底兩則（natural／quit_job）',
     JSON.stringify((n.choices || []).map(c => c.ending410Key)) === '["natural","quit_job"]');
}

/* ================= (c) 去留規則（v20a235：結局由三年數值計出，前夕唯一問題係去留） ================= */
function eveKeys(over){
  S = baseSave(over);
  return endingEveOptions410(S).map(o => o.key);
}
{
  /* v20a95 LADDER95 改版：E4 同 E3 新梯唔再相鄰（中間隔住 SS＋專長格＋E2），
     E4→E3 前夕轉幕後選項取消——差少少幕後都唔再出 to_backstage，E4 只行 natural／quit。 */
  const keys = eveKeys({ fame: 55, stage: 0, acting: 0, npcs: { agent: 0, director: 40, colleague: 0, reporter: 0, stylist: 0, rival: 0 } });
  ok('相鄰（v95）：E4＋債權0＋導演 rel 40（差少少）→ 唔再出 to_backstage（新梯唔相鄰）', !keys.includes('to_backstage'));
  const keys2 = eveKeys({ fame: 55, stage: 0, acting: 0, npcs: { agent: 0, director: 39, colleague: 0, reporter: 0, stylist: 0, rival: 0 } });
  ok('相鄰：E4＋導演 rel 39＋零幕後標籤 → 唔出 to_backstage', !keys2.includes('to_backstage'));
  const keys3 = eveKeys({ fame: 55, stage: 0, acting: 0,
    mockCredits: [{ id: 'a', debtor: '甲', title: '一', status: '未收' }, { id: 'b', debtor: '乙', title: '二', status: '未收' }],
    npcs: { agent: 0, director: 60, colleague: 0, reporter: 0, stylist: 0, rival: 0 } });
  ok('相鄰：E4 已有債權 2（沉唔死版）→ 唔出 to_backstage', !keys3.includes('to_backstage'));
  const keys4 = eveKeys({ fame: 40, stage: 50, acting: 35, npcs: { agent: 0, director: 60, colleague: 0, reporter: 0, stylist: 0, rival: 0 } });
  ok('v235：E2 同時合 E3 資格 → 唔再出 to_backstage（結局唔畀臨尾揀格）', !keys4.includes('to_backstage'));
  const keys5 = eveKeys({ fame: 30, stage: 60, acting: 50, npcs: { agent: 0, director: 65, colleague: 0, reporter: 0, stylist: 0, rival: 0 } });
  ok('相鄰：E3 但聲量 30 唔合 E2 → 唔出 to_support', !keys5.includes('to_support'));
  const keys6 = eveKeys({ fame: 10, story: { flags: { flag_leave_mind: true }, rel: {}, done: {}, choices: {} } });
  ok('v235：leave_mind＋E0 → 唔出 leave_follow，只留 quit_leave（走）', !keys6.includes('leave_follow') && keys6.includes('quit_leave'));
  /* v20a235：leave_follow 成個刪除——下面 E1 狀態只係覆核「任何狀態都有 natural＋quit_job、
     冇 leave_mind 就唔出 quit_leave」，唔再係 leave_follow 嘅出唔出前提。
     v20a249：呢個 fixture 嘅 story.done 係空，E1 質性閘 ③（主線脊骨）唔齊，嚴格講唔係「真 E1」；
     選項生成唔讀 career，所以斷言不變，只改註解，唔好將佢當 E1 狀態用。 */
  const keys7 = eveKeys({ fame: 200, industryCreditDelta: 110,
    awardsLog: [{ medium: 'film', categories: [{ id: 'best', outcome: 'won', repTitle: '某片' }] }],
    careerStats95: { total: 40, byMedium: { film: 20, tv: 20, music: 0, variety: 0, ad: 0 }, leadByMedium: { film: 2, tv: 1, music: 0, variety: 0, ad: 0 }, tvLongLeads: 1, genreIdentified: 0, genreComedy: 0, genreAction: 0, backstageWorks: 0 },
    /* v20a229 B4：E1 擔正讀新計數器——fixture 要帶埋 leadStats229（同舊計數器一致） */
    leadStats229: { byMedium: { film: 2, tv: 1, music: 0, variety: 0, ad: 0 } },
    story: { flags: { flag_leave_mind: true }, rel: {}, done: {}, choices: {} } });
  ok('v235：leave_mind＋高數值狀態 → 選項得返 natural／quit_job／quit_leave 三則', JSON.stringify(keys7) === '["natural","quit_job","quit_leave"]');
  ok('相鄰：任何狀態都有 natural＋quit_job', keys7.includes('natural') && keys7.includes('quit_job'));
  ok('相鄰：冇 leave_mind → 唔出 quit_leave', !eveKeys({ fame: 10 }).includes('quit_leave'));
}

/* ================= (d) 全流程真呈現 ================= */
{
  modalPages410 = [];
  loadGame(baseSave({
    fame: 40, stage: 50, acting: 35,
    trainCount: { train_acting: 3, train_stage: 2 }, /* v20a392：持續工作嘅正常 E2（唔係低投入） */
    npcs: { agent: 30, director: 10, colleague: 0, reporter: 0, stylist: 0, rival: 0 },
    mockCredits: [{ id: 'credit_fen_rescue', debtor: '副導演芬姐', title: '芬姐人情', status: '絕響' }, { id: 'credit_c9_crew', debtor: '劇組場務', title: '年尾出頭人情', status: '未收' }],
    favorLedger: { settled: 3, credits: 4, exodus: ['credit_fen_rescue'], counted: {} },
    story: { flags: { flag_hiu_commit: true, flag_stay_mind: true }, rel: { rel_hiu: 7 }, done: { N16: true, R_hiu_meet: true, R_hiu_crisis: true }, choices: {} }
  }));
  const base = node('N17');
  const eve = ending410EveNode(base);
  ok('前夕節點：choices 由狀態生成（natural/quit_job 在列）', eve.choices.some(c => c.ending410Key === 'natural') && eve.choices.some(c => c.ending410Key === 'quit_job'));
  ok('前夕節點：eve choices 唔生報紙（newspaperStoryResolve 全 null）', eve.choices.every(c => newspaperStoryResolve(eve, c) === null));
  const natural = eve.choices.find(c => c.ending410Key === 'natural');
  const result = StoryOC.applyChoice(eve, natural);
  ok('真 applyChoice：N17 落 done＋旗寫入', StoryOC.isDone('N17') && StoryOC.getFlag('flag_ending410_natural'));
  const handled = ending410AfterEveChoice(eve, natural, result);
  ok('組裝接管：ending410AfterEveChoice 回 true', handled === true);
  /* v20a253：湯場先播——前夕揀完 pending 已記、結局未揭盅；播完先埋單。 */
  ok('v253 湯場：前夕揀完 pending 已記（結局未揭盅）', S.flags.pendingEnding410Epi === 'natural' && !S.ending410);
  ending410AfterEpi410(node('N17_epi'));
  ok('v253 湯場：播完 pending 已清＋N17_epi 落 done', !S.flags.pendingEnding410Epi && StoryOC.isDone('N17_epi'));
  ok('落檔：S.ending410 career=E2／romance commit hiu／exodus stay／稱號含甘草王',
     S.ending410 && S.ending410.career === 'E2' && S.ending410.romanceKind === 'commit' && S.ending410.romanceLine === 'hiu'
     && S.ending410.exodus === 'stay' && S.ending410.title.indexOf('甘草王') === 0);
  ok('呈現第一頁：事業場景（金牌甘草）', modalPages410.length >= 1 && modalPages410[0].html.includes('金牌甘草'));
  modalPages410[0].buttons[0].on();
  ok('呈現第二頁：感情段（曉晴 commit）＋去留段（v526 E1b：插入段已拆去第三頁——去留名單提芬姐，但「一筆勾銷」插入句唔喺呢頁）',
     modalPages410.length >= 2 && modalPages410[1].html.includes('林曉晴') && modalPages410[1].html.indexOf('一筆勾銷') < 0);
  modalPages410[1].buttons[0].on();
  ok('呈現第三頁：個人化插入（芬姐絕響）',
     modalPages410.length >= 3 && modalPages410[2].html.includes('芬姐'));
  ok('v253 ECHO89：flag_stay_mind 新回望句在第三頁（插陣列最前＋上限 4，先睇到）',
     modalPages410[2].html.includes('何生問你走定留那個黃昏，你說不走'));
  modalPages410[2].buttons[0].on();
  const sum = modalPages410[modalPages410.length - 1].html;
  ok('總結頁五元素齊：稱號卡／雙軌／人情總帳／走咗名單（芬姐）／感情＋去留行',
     sum.includes('甘草王・留下來的人') && sum.includes('幕前聲望') && sum.includes('人情總帳') && sum.includes('已經離開') && sum.includes('副導演芬姐') && sum.includes('感情') && sum.includes('繼續開工'));
  ok('總結頁：差啲嗰條路傳聞句在場', sum.includes('茶餐廳傳聞') && sum.includes('話唔定')); /* v491 UI89：傳聞改「如果」行頭，唔再以「聽講」疊假設 */
  const pagesBefore = modalPages410.length;
  const again = ending410AfterEveChoice(eve, natural, result);
  ok('冪等：重入只重開總結頁、唔重複成個流程', again === true && modalPages410.length === pagesBefore + 1 && S.ending410.career === 'E2');
  ok('收科後唔再開 N17（done）', !openIds().includes('N17'));
}
{
  /* v20a253：N16 債權 credit_c13_newyear 結局頁兌現——副導嗰句＋1993 優先試鏡位＋redeemedBy 標示；
     標示喺判定之後先生效：snapshot creditsHeld 照計 c13（c13 嗰陣未兌現；v20a259 R2 之後，
     判定之前已經兌現嘅債權唔再計 creditsHeld）。 */
  modalPages410 = [];
  loadGame(baseSave({
    fame: 40, stage: 50, acting: 35,
    trainCount: { train_acting: 3, train_stage: 2 }, /* v20a392：持續工作嘅正常 E2（唔係低投入） */
    npcs: { agent: 30, director: 10, colleague: 0, reporter: 0, stylist: 0, rival: 0 },
    mockCredits: [{ id: 'credit_c13_newyear', debtor: '賀歲片場務組', title: '賀歲片頂場人情', status: '未收' }],
    story: { flags: { flag_newyear_improv: true }, rel: {}, done: { N16: true }, choices: {} }
  }));
  const eve = ending410EveNode(node('N17'));
  const nat = eve.choices.find(c => c.ending410Key === 'natural');
  const result = StoryOC.applyChoice(eve, nat);
  ending410AfterEveChoice(eve, nat, result);
  ok('v253 N16 兌現：湯場播緊嗰陣未揭盅', !S.ending410 && S.flags.pendingEnding410Epi === 'natural');
  ending410AfterEpi410(node('N17_epi'));
  modalPages410[0].buttons[0].on();
  modalPages410[1].buttons[0].on(); /* v526 E1b：c13 兌現行係插入段，喺第三頁 */
  const c13 = S.mockCredits.find(c => c.id === 'credit_c13_newyear');
  ok('v253 N16 兌現：副導嗰句＋1993 優先試鏡位在第三頁', modalPages410.length >= 3 && modalPages410[2].html.includes('出年賀歲片開拍，第一個打俾你') && modalPages410[2].html.includes('1993 年賀歲片優先試鏡位'));
  ok('v253 N16 兌現：redeemedBy 已標示（ending_c13_newyear）', c13 && c13.redeemedBy === 'ending_c13_newyear');
  ok('v253 N16 兌現：snapshot creditsHeld 照計 c13（標示唔反改計數）', S.ending410 && S.ending410.creditsHeld === 1);
  ok('v253 N16 兌現：通用已兌現行唔會重複出 c13（濾除）', modalPages410[2].html.indexOf('那次引薦試鏡，是他開聲') < 0);
}
{
  /* v20a95 改版：E4 前夕——危機 beats 照插，但 to_backstage 取消（新梯 E4／E3 唔相鄰）；
     v20a235：E2⇄E3 分流成個刪除，由 (c) 段 keys4／keys5 守住唔出。揀 natural 落 E4 真沉版呈現（債權 0）。 */
  modalPages410 = [];
  loadGame(baseSave({
    fame: 55, stage: 0, acting: 0,
    wrapHistory: EXPO392.slice(), /* v20a392：E4 要 6 宗曝光先入格 */
    npcs: { agent: 0, director: 45, colleague: 0, reporter: 0, stylist: 0, rival: 0 },
    story: { flags: {}, rel: {}, done: { N16: true }, choices: {} }
  }));
  const eve = ending410EveNode(node('N17'));
  ok('E4 前夕：beats 插入形象危機拍', JSON.stringify(eve.beats).includes('頭版'));
  const pick = eve.choices.find(c => c.ending410Key === 'to_backstage');
  ok('E4 前夕（v95）：to_backstage 唔再喺選項列（新梯唔相鄰）', !pick);
  const nat = eve.choices.find(c => c.ending410Key === 'natural');
  const result = StoryOC.applyChoice(eve, nat);
  ending410AfterEveChoice(eve, nat, result);
  ending410AfterEpi410(node('N17_epi'));  /* v253：湯場播完先埋單 */
  ok('E4 順其自然：落檔 career=E4／sunk（債權 0）', S.ending410.career === 'E4' && S.ending410.careerVariant === 'sunk');
  ok('E4 呈現：泡沫場景（頭版出街嗰朝）', modalPages410[0].html.includes('頭版出街'));
}
{
  /* v20a235 去留軸修復：諗過走（flag_leave_mind）但前夕揀留低（natural）→ exodus 必須係 stay，
     唔再係 undecided（舊行為：得 flag_stay_mind 先兜底，留低嗰個會出「未說出口的人」）。
     狀態：E2（聲量40／信用42）＋flag_leave_mind，刻意唔帶 flag_stay_mind。 */
  modalPages410 = [];
  loadGame(baseSave({
    fame: 40, stage: 50, acting: 35,
    trainCount: { train_acting: 3, train_stage: 2 }, /* v20a392：持續工作嘅正常 E2（唔係低投入） */
    npcs: { agent: 30, director: 10, colleague: 0, reporter: 0, stylist: 0, rival: 0 },
    story: { flags: { flag_leave_mind: true }, rel: {}, done: { N16: true }, choices: {} }
  }));
  const eve = ending410EveNode(node('N17'));
  ok('v235 去留：leave_mind 玩家嘅前夕選項得返 natural／quit_job／quit_leave', JSON.stringify(eve.choices.map(c => c.ending410Key)) === '["natural","quit_job","quit_leave"]');
  ok('v235 CHOICE_IDS：三個動態選項照順序映射 N17_410_a／b／c（唔會錯位／唔會索取 ids[5]）',
     JSON.stringify(eve.choices.map(c => c.id)) === '["N17_410_a","N17_410_b","N17_410_c"]');
  const nat = eve.choices.find(c => c.ending410Key === 'natural');
  const result = StoryOC.applyChoice(eve, nat);
  ending410AfterEveChoice(eve, nat, result);
  ending410AfterEpi410(node('N17_epi'));  /* v253：湯場播完先埋單 */
  ok('v235 去留：揀留低 → exodus=stay／稱號「留下來的人」／career 照 E2（事業唔郁）',
     S.ending410.exodus === 'stay' && S.ending410.title.indexOf('留下來的人') >= 0 && S.ending410.career === 'E2');
  modalPages410[0].buttons[0].on();
  ok('v235 去留：第二頁去留段寫留低，唔出「未說出口」／「未表態」',
     modalPages410[1].html.includes('1993') && !JSON.stringify(modalPages410.map(p => p.html)).includes('未說出口') && !JSON.stringify(modalPages410.map(p => p.html)).includes('未表態'));
}
{
  /* v20a235：quit_leave（走）——E6 遠走版；leave_follow 已刪，事業不變＋去留轉 leave 嗰條舊路唔再存在 */
  modalPages410 = [];
  loadGame(baseSave({
    fame: 10,
    story: { flags: { flag_leave_mind: true }, rel: {}, done: { N16: true }, choices: {} }
  }));
  const eve = ending410EveNode(node('N17'));
  ok('v235：leave_follow 唔再喺選項列', !eve.choices.some(c => c.ending410Key === 'leave_follow'));
  const pick = eve.choices.find(c => c.ending410Key === 'quit_leave');
  const result = StoryOC.applyChoice(eve, pick);
  ending410AfterEveChoice(eve, pick, result);
  ending410AfterEpi410(node('N17_epi'));  /* v253：湯場播完先埋單 */
  modalPages410[0].buttons[0].on();
  ok('quit_leave：career=E6／遠走版／exodus=leave、呈現有啟德', S.ending410.career === 'E6' && S.ending410.careerVariant === '遠走' && S.ending410.exodus === 'leave' && JSON.stringify(modalPages410.map(p => p.html)).includes('啟德'));
}

/* ================= (f) 舊存檔相容 ================= */
{
  /* 舊檔 A：舊 pack N16 已 done、N17 未播（offer 狀態）→ 行到新流程 */
  loadGame(baseSave({
    awardsFlags: { "1992/award_singho_tv": "done" },
    story: { flags: { gossip_vague: true }, rel: { rel_choi: 2 }, done: { N16: true }, choices: { N16: 'N16_c' } }
  }));
  ok('舊檔 A：N17 以新節點開到、唔 crash', openIds().includes('N17') && node('N17').title === '意向');
  /* 舊檔 B：舊十檔已揀（N17 done＋ending_e01＋career_lock）→ 唔重播、判定／總結唔 crash */
  loadGame(baseSave({
    story: { flags: { ending_e01: true, career_lock: true }, rel: {}, done: { N16: true, N17: true }, choices: { N17: 'N17_e01' } }
  }));
  ok('舊檔 B：N17 已 done 唔再開', !openIds().includes('N17'));
  let noCrash = true;
  try{ resolveEnding410(S); endingSummaryHtml410(); }catch(_e){ noCrash = false; }
  ok('舊檔 B：resolve／總結頁唔 crash（未有 S.ending410 照出未埋單版）', noCrash && endingSummaryHtml410().includes('未埋單'));
}

console.log('\nweave410 logic: ' + pass + ' passed, ' + fail + ' failed');
process.exit(fail ? 1 : 0);
