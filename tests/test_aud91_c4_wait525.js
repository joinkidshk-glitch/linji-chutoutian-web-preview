// v525 C4 試鏡時序（P1-42）・邏輯測試
// 合約：
//   H1 尚餘口徑：等消息文案以呈現當刻尚餘日數計（revealDay-dayIndex），與手帳 hint 同源；
//      wait=1 翻日後尚餘 0，講「回音今日到」＋確實開會日期，唔再講翻日前嘅「明日」
//   H2 doAudition wait=1 卡：卡面交代試鏡日已完＋今日日期，公佈日即今日
//   H3 首次落選：教學句併入何生來電卡（唔再截走成卡），delta 列明、無「系統」
//   H4 第二次落選：教學句唔再出，原卡＋delta 照出
//   H5 tutToastById 呈現層映射：「系統」講者唔出玩家面，JSON 原文檔唔變
// 反證：舊版 doAudition 卡印 aud91WaitPhrase(rec.wait)（翻日前口徑）；
//   舊版 presentAudFailSettlement 回 true＋獨立教學卡，落選 delta 隱形。
const fs = require('fs');
const path = require('path');
const ROOT = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
function extractFn(name){
  const i = html.indexOf('function ' + name + '(');
  if (i < 0) throw new Error('fn not found: ' + name);
  let depth = 0, j = html.indexOf('{', i);
  for (; j < html.length; j++){ if (html[j] === '{') depth++; else if (html[j] === '}'){ depth--; if (depth === 0) break; } }
  return html.slice(i, j + 1);
}
function extractConst(name){
  const i = html.indexOf('const ' + name + ' =');
  if (i < 0) throw new Error('const not found: ' + name);
  let depth = 0, started = false;
  for (let k = i; k < html.length; k++){
    const ch = html[k];
    if (ch === '{' || ch === '['){ depth++; started = true; }
    else if (ch === '}' || ch === ']'){ depth--; if (started && depth === 0) return html.slice(i, k + 1) + ';'; }
    else if (ch === ';' && !started) return html.slice(i, k + 1);
  }
  throw new Error('const end not found: ' + name);
}
let fails = 0;
function ok(name, cond, extra){
  console.log((cond ? 'PASS ' : 'FAIL ') + name + (extra ? ' :: ' + extra : ''));
  if (!cond) fails++;
}

/* ---------- 沙盒（跟 test_aud91_logic.js 同一套 stub 慣例） ---------- */
var window = {};
var location = { search: '' };
var localStorage = { getItem: ()=>null, setItem: ()=>{}, removeItem: ()=>{} };
function makeEl(){ return { innerHTML:'', textContent:'', style:{}, classList:{ add(){}, remove(){}, toggle(){} }, setAttribute(){}, appendChild(){}, querySelector(){ return makeEl(); }, querySelectorAll(){ return []; } }; }
var __els = {};
var document = {
  getElementById(id){ return __els[id] || (__els[id] = makeEl()); },
  querySelector(){ return makeEl(); }, querySelectorAll(){ return []; },
  createElement(){ return makeEl(); }, body: makeEl(), addEventListener(){},
};
var __modals = [], __toasts = [];
var modal = function(body, btns, opts){
  __modals.push({ body: String(body || ''), btns: btns || [], opts: opts || {} });
  const p = (btns || []).find(b => b && b.role === 'p' && typeof b.on === 'function');
  if (p){ try{ p.on(); }catch(_e){} }
};
var toast = function(m){ __toasts.push(String(m || '')); };
var saveQ = function(){}; var paintBar = function(){}; var drawMap = function(){}; var closeSheet = function(){};
var enterHome = function(){}; var runScheduleFromToday = function(){}; var goToMapForBrowse = function(){};
var openCastingNoticeDetail = function(){}; var openLoc = function(){};
var maybeShowTutToast = function(k, t, cb){ if (typeof cb === 'function') cb(); };
var softPreviewOn = function(){ return false; };
var phase3CastCopy = function(){ return { successToast: '', failToast: '', lockedTag: '', readyTag: '' }; };
var dayEndContinueButtons = function(){ return [{ label: '返回地圖', role: 'g', on: function(){} }]; };
var livingCostDayEndHint = function(){ return ''; };
var presentRestSleepDayEnd = function(){};
var flushWeekAccelSummary = function(){};
var FREEPLAY_FW = { _pendingPostShootReward: null, postShootRewards: null };
var _weekAccel = false;
var planSelDay = 0; var planCat = 'browse'; var planDraft = null; var planBackup = null;
var EVENTS = JSON.parse(fs.readFileSync(path.join(ROOT, 'content', 'events_zh_HK.json'), 'utf8'));
var GIGS = [];
var S = null;
var tickDay = function(){ S.dayIndex += 1; return { ended: false, summary: null }; };
/* v525 C4：教學 JSON 沙盒版（原文檔 speaker 係「系統」，呈現層先映射） */
var TUTORIAL = { ui: { gotIt: '我知道了' }, toasts: {
  TUT_AUD_FAIL: { speaker: '系統', title: '本次未獲聘', body: ['今次未獲聘，這一場不能再參加。', '回去訓練，或另選一張通告。'] },
  TUT_SHOOT: { speaker: '系統', title: '開工看行程', body: ['獲聘之後，拍攝日已經排進了行程。'] },
}};

eval("var START = { y:1990, m:1, d:1 };");
for (const c of ['STAT_LABEL','STAT_MAX','STRESS_MAX','SHOOT_DAY_BY_TYPE','TRAIN_EVENTS_35','SET_CHOICES_35','COURSE_DEFS','PLAN_ITEMS'])
  eval(extractConst(c).replace('const ' + c + ' =', 'var ' + c + ' ='));
eval(extractConst('AUD91_CAP').replace('const AUD91_CAP =', 'var AUD91_CAP ='));
eval("var _aud91Presenting = false;");
eval("var _audFailTutLine525 = '';");
const FNS = ['R','clamp','statHardMax','apply','bumpNpc','planMeta','isGigWrapped','isGigInProduction','planCatForId','shootDeadlineHud','shootRemain','reqGap','gigActiveShoot','weekdayIdx','weekdayName','dateObj','fmtDate',
  'fillTpl','pick','eventLine','shootDayLine','formatResultNotes','shootDailyDelta','maybeUnlockMidCourses',
  'maybeTrainEvent35','setChoiceOffer35','applySetChoice35','resolvePlannedDay',
  'shootSpanFor','effectiveShootDays','effectiveShootWeekdays','effectiveShootDeadlineDays','newShootId','scheduleShoot',
  'defaultWeekPlan','lockShootsIntoDraft','placeShootOnPlan','previewShootPlacement','confirmPlaceShoot',
  'weekNumNow','stampWeekPlan37','writeTodayPlan','clearJobFromPlans',
  'shootBandFor','resolveRoleScale','shootWeekdayOk','shootWeekdaySet0','isFreePlanSlot','isMapDay','isRecordGig','shootWeekdayLabel','gigScheduleVerb','displayDateObj','isCriticalPlanDay','planDayWouldWrap','enrollCourse','fameFloor','canAudition','chance','rollAuditionPay','chanceVarianceNote','payContractNote','doAudition',
  'aud91Ensure','aud91PendingOf','aud91WaitDays','aud91WaitPhrase','aud91CreatePending','aud91LogPush','aud91DueList','aud91PendingHint','aud91PresentDue','aud91PresentOne','payWrapNote','shootPendingLine38',
  'esc202','nextDayLabel202','dayEndNextLine202','storyResultDestLine202','settledDateObj396','fmtShortDate396','dayResDateLine396','dayResHead454',
  /* v525 C4 */
  'aud91Remaining525','aud91WaitWhen525','aud91WaitLine525','aud91RevealDate525','audFailTutLine525','presentAudFailSettlement','tutToastById'];
eval(extractConst('EMOJI_ICON112').replace('const EMOJI_ICON112 =', 'var EMOJI_ICON112 ='));
eval(extractFn('iconHtml112'));
eval(extractFn('favDots112'));
for (const f of FNS) eval(extractFn(f));
ok('harness: C4 函數全載入', typeof aud91WaitLine525 === 'function' && typeof presentAudFailSettlement === 'function' && typeof tutToastById === 'function');

function baseSave(over){
  return Object.assign({
    dayIndex: 30, fame: 17, popularity: 10, acting: 50, stage: 30, vocal: 20, looks: 30, iq: 30, charm: 20,
    stress: 12, money: 5000, stamina: 80, industryCreditDelta: 0,
    flags: {}, npcs: { colleague: 8, director: 4, stylist: 5, rival: 6, reporter: 3, agent: 12 },
    board: {}, booked: [], shoots: [], pendingAud: [], aud91Log: [],
    weekPlan: ['rest','rest','rest','rest','rest','rest','rest'],
    weekGigsDone: 0, weekTrainDone: 0, trainCount: {}, mockRumors: [], story: { gigCount: 0, flags: {}, done: {} },
  }, over || {});
}
function mkGig(over){
  return Object.assign({
    id: 'a91_gig', title: '《測試片》配角', workTitle: '測試片', roleLabel: '配角', type: '電視劇', loc: 'tvb_longmen',
    req: {}, pay: [900, 900], payExact: 900, fame: [5, 5], popularity: [17, 17], hard: 0.1, tier: '初',
    shootDaysHint: 3, shootBand: [3, 3], shootWeekdays: [1, 2, 3, 4, 5, 6], shootDeadlineDays: 12,
    limits: { gender: 'any', licenses: [], groupOnly: false, notes: [] },
  }, over || {});
}
const L91 = { id: 'tvb_longmen', name: '星河電視台' };

/* ---------- H1 尚餘口徑 ---------- */
(function(){
  S = baseSave({ dayIndex: 11 });
  const rec = { audDay: 11, revealDay: 13, wait: 2, via: 'board' };
  ok('H1 尚餘＝revealDay-dayIndex（11→2／12→1／13→0）',
    aud91Remaining525(rec) === 2 && aud91Remaining525(rec, 12) === 1 && aud91Remaining525(rec, 13) === 0);
  ok('H1 相對講法：0 今日／1 明日／2 兩日後／3 三日後',
    aud91WaitWhen525(0) === '今日應該有回音' && aud91WaitWhen525(1) === '明日應該有回音' &&
    aud91WaitWhen525(2) === '兩日後應該有回音' && aud91WaitWhen525(3) === '3日後應該有回音');
  const line2 = aud91WaitLine525(rec);
  ok('H1 尚餘 2：講確實開會日期（1月14日（日））＋何生口吻',
    line2.indexOf('1月14日（日）') >= 0 && line2.indexOf('何生說') >= 0 && line2.indexOf('開會') >= 0, line2);
  S.dayIndex = 13;
  const line0 = aud91WaitLine525(rec);
  ok('H1 尚餘 0：講「回音今日到」，唔再講明日',
    line0.indexOf('回音今日到') >= 0 && line0.indexOf('明日') < 0, line0);
  ok('H1 舊口徑 aud91WaitPhrase 保留不變（只作舊口徑對照）', aud91WaitPhrase(1) === '明日應該就有回音');
  S.dayIndex = 12;
  const hint = aud91PendingHint(rec);
  ok('H1 手帳 hint 同源：試鏡咗 1 日 · 明日應該有回音', hint.indexOf('試鏡咗 1 日') >= 0 && hint.indexOf('明日應該有回音') >= 0, hint);
  S.dayIndex = 13;
  ok('H1 手帳 hint 尚餘 0：今日應該有回音', aud91PendingHint(rec).indexOf('今日應該有回音') >= 0);
})();

/* ---------- H2 doAudition wait=1 卡 ---------- */
(function(){
  S = baseSave({ dayIndex: 11 }); const gig = mkGig({ entryTier: true }); GIGS = [gig]; S.board = { tvb_longmen: [gig.id] };
  const realRandom = Math.random;
  Math.random = () => 0.05; /* 必獲聘；entryTier 帶 R(1,2)=1 → wait=1 */
  __modals = [];
  doAudition(gig, L91);
  Math.random = realRandom;
  const body = __modals.map(m => m.body).join('\n');
  const rec = (S.pendingAud || [])[0];
  ok('H2 wait=1：公佈日即今日（revealDay＝翻日後 dayIndex）', !!rec && rec.wait === 1 && rec.revealDay === 12 && S.dayIndex === 12);
  ok('H2 卡面交代試鏡日已完（1月12日（五））＋今日（1月13日（六））',
    body.indexOf('試鏡已於1月12日（五）完成') >= 0 && body.indexOf('今日已是1月13日（六）') >= 0, body.slice(0, 300));
  ok('H2 卡面講「回音今日到」，唔再講翻日前嘅「明日應該就有回音」',
    body.indexOf('回音今日到') >= 0 && body.indexOf('明日應該就有回音') < 0);
  ok('H2 卡面仍係等消息（未揭曉）', body.indexOf('等消息') >= 0 && body.indexOf('獲聘！') < 0);
})();

/* ---------- H3＋H4 首次／第二次落選 ---------- */
(function(){
  S = baseSave({ dayIndex: 11 }); const gig = mkGig({ id: 'a91_c4fail' }); GIGS = [gig]; S.board = { tvb_longmen: [gig.id] };
  const realRandom = Math.random;
  Math.random = () => 0.99; /* 必落選；一般製作帶 R(2,3)=3 → wait=3 */
  doAudition(gig, L91);
  Math.random = realRandom;
  const rec = (S.pendingAud || [])[0];
  ok('H3 落選定死（ok=false・wait=3・revealDay=14）', !!rec && rec.ok === false && rec.wait === 3 && rec.revealDay === 14);
  S.dayIndex = rec.revealDay;
  __modals = [];
  aud91PresentDue(() => {});
  const body = __modals.map(m => m.body).join('\n');
  ok('H3 首次落選出何生來電卡（唔再係獨立教學卡）', body.indexOf('何生來電') >= 0, body.slice(0, 200));
  ok('H3 落選 delta 列明（幕前聲望 -2・壓力 +10，讀 C1 收據）',
    body.indexOf('幕前聲望') >= 0 && body.indexOf('壓力') >= 0 && S.fame === 15 && S.stress === 22, body.slice(0, 600));
  ok('H3 教學句併入來電卡（原文照錄）',
    body.indexOf('今次未獲聘，這一場不能再參加。') >= 0 && body.indexOf('回去訓練，或另選一張通告。') >= 0);
  ok('H3 來電卡無「系統」二字', body.indexOf('系統') < 0);
  ok('H3 首次落選記旗', S.flags.sawTutAudFail === true);
  /* 第二次落選：同一存檔，教學句唔再出 */
  const gig2 = mkGig({ id: 'a91_c4fail2' }); GIGS = [gig2]; S.board = { tvb_longmen: [gig2.id] };
  Math.random = () => 0.99;
  doAudition(gig2, L91);
  Math.random = realRandom;
  const rec2 = (S.pendingAud || [])[0];
  S.dayIndex = rec2.revealDay;
  __modals = [];
  aud91PresentDue(() => {});
  const body2 = __modals.map(m => m.body).join('\n');
  ok('H4 第二次落選：教學句唔再出，來電卡＋delta 照出',
    body2.indexOf('不能再參加') < 0 && body2.indexOf('何生來電') >= 0 && body2.indexOf('幕前聲望') >= 0);
  ok('H4 第二次落選後 tut 行已清', audFailTutLine525() === '');
})();

/* ---------- H5 呈現層映射 ---------- */
(function(){
  const e = tutToastById('TUT_AUD_FAIL');
  ok('H5 tutToastById 映射「系統」→無講者', !!e && e.speaker === '');
  ok('H5 JSON 原文檔唔變（speaker 仍係「系統」）', TUTORIAL.toasts.TUT_AUD_FAIL.speaker === '系統');
  ok('H5 未知 id 回 null', tutToastById('TUT_NOPE') === null);
  S = baseSave({ dayIndex: 30 });
  ok('H5 presentAudFailSettlement 一律回 false（唔截走原卡）', presentAudFailSettlement({}) === false);
  ok('H5 第一次呼叫記低教學句', audFailTutLine525().indexOf('不能再參加') >= 0);
  ok('H5 第二次呼叫 tut 行已清（已記旗）', presentAudFailSettlement({}) === false && audFailTutLine525() === '');
  S = baseSave({ dayIndex: 30, flags: { sawTutAudFail: true } });
  ok('H5 已記旗嗰陣 tut 行係空', presentAudFailSettlement({}) === false && audFailTutLine525() === '');
})();

console.log('\nAUD91 C4 WAIT525 LOGIC: ' + (fails ? fails + ' FAIL' : 'ALL PASS'));
process.exit(fails ? 1 : 0);
