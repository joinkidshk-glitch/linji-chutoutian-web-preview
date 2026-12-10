// v525 C3（P1-41）今日事實：行真 todayFact525＋dayEndContinueButtons＋
//   nextDayLabel202＋storyResultDestLine202＋weekSettleHtml525＋dayEndSickLabel525。
//   病假日排程格仍係原本嘅 shoot:/job:/訓練／休息／逛逛格，但事實係病假——
//   安排行同主掣必須讀同一份事實，掣文案按將會發生嘅事講。
// 用法：node tests/test_dayend525_c3_logic.js [path-to-index.html]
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

/* ---- stubs（只 stub 邊界；被測函數全部係真碼） ---- */
var S = { dayIndex: 1, weekPlan: [], shoots: [] };
var FREEPLAY_FW = {};
var _weekAccel = false;
var remStub = 0;
var schedCalls = 0;
function goRunSchedule(){ schedCalls++; }
function reset(){
  schedCalls = 0; remStub = 0; _weekAccel = false;
  FREEPLAY_FW = {};
  S = { dayIndex: 1, weekPlan: [], shoots: [], conseq61: {} };
}
function setPlan(id){ S.weekPlan = ['rest', id, 'scout_all', 'scout_all', 'scout_all', 'scout_all', 'scout_all']; }
function setSick(from, to, treated){
  S.conseq61 = { sick: { from: from, to: to, days: to - from + 1, hosp96Treated: !!treated } };
}
function todayPlanId(){ return (S.weekPlan || [])[weekdayIdx(S.dayIndex)] || null; }
function isMapDay(id){ return !!id && (id === 'scout_all' || id === 'scout_nt' || id === 'scout_kln' || id === 'scout_island'); }
function planLabel(id){
  return ({ rest:'休息睡覺', train_acting:'演技課', 'shoot:live1':'拍攝日：探測片', 'job:g1':'探測通告' })[id] || String(id);
}
function countRemainingAutoDays(){ return remStub; }
function confirmWeekAccel(thenGo){ if(typeof thenGo === 'function') thenGo(); }
function labels(btns){ return (btns || []).map(b => b.label); }

/* ---- 真碼入作用域 ---- */
eval(extractFn('weekdayIdx'));
eval(extractFn('conseq61State'));
eval(extractFn('conseq61IsSickDay'));
eval(extractFn('conseq61IsSickToday'));
eval(extractFn('todayFact525'));
eval(extractFn('dayEndSickLabel525'));
eval(extractFn('esc202'));
eval(extractFn('nextDayLabel202'));
eval(extractFn('storyResultDestLine202'));
eval(extractFn('nextDayIsMap'));
eval(extractFn('dayEndContinueButtons'));
eval(extractFn('weekSettleHtml525'));

/* ---- (a) 病假＋拍攝格：安排行講真話，主掣唔再講「開始拍攝」 ---- */
(function(){
  reset();
  setPlan('shoot:live1'); S.shoots = [{ id: 'live1' }];
  setSick(1, 3, false);
  const f = todayFact525();
  ok('a fact sick+shoot: kind sick, needsTreat, remaining 3',
    f.kind === 'sick' && f.needsTreat === true && f.remaining === 3 && f.buttonLabel === '處理病假安排');
  const d = nextDayLabel202();
  ok('a nextDayLabel sick+shoot still 病假休養', d.kind === 'schedule' && d.label === '病假休養');
  const btns = dayEndContinueButtons(false, goRunSchedule);
  ok('a sick+shoot main button is 處理病假安排 only (not 開始拍攝)',
    JSON.stringify(labels(btns)) === JSON.stringify(['處理病假安排']));
  ok('a sick button still runs goRunSchedule (morning-chain sick gate takes over)',
    btns[0].on === goRunSchedule);
})();

/* ---- (b) 病假日快進說明改寫 ---- */
(function(){
  reset();
  setPlan('shoot:live1'); S.shoots = [{ id: 'live1' }];
  setSick(1, 3, false);
  remStub = 2;
  const btns = dayEndContinueButtons(false, goRunSchedule);
  ok('b sick accel note says sick days rest as usual, shoot-leave days stop',
    JSON.stringify(labels(btns)) === JSON.stringify(['處理病假安排', '快進至多 3 日（包括今日）',
      '快進何時停止\n病假日照常休養，拍攝告假日會停下。\n快進期間跳過地圖操作。']));
})();

/* ---- (c) 病程最後一日／已治療 →「休養並過日」 ---- */
(function(){
  reset();
  setPlan('shoot:live1'); S.shoots = [{ id: 'live1' }];
  setSick(1, 1, false);
  ok('c last sick day -> 休養並過日',
    JSON.stringify(labels(dayEndContinueButtons(false, goRunSchedule))) === JSON.stringify(['休養並過日']));
  reset();
  setPlan('shoot:live1'); S.shoots = [{ id: 'live1' }];
  setSick(1, 3, true);
  ok('c treated sick day -> 休養並過日',
    JSON.stringify(labels(dayEndContinueButtons(false, goRunSchedule))) === JSON.stringify(['休養並過日']));
})();

/* ---- (d) 其餘格類型一樣以病假為準（試鏡／訓練／休息／逛逛） ---- */
(function(){
  const cases = [
    ['job:g1', 'sick+job not 前往試鏡'],
    ['train_acting', 'sick+train not 執行今日行程'],
    ['rest', 'sick+rest not 休息並過日'],
    ['scout_all', 'sick+map not 返回地圖'],
  ];
  cases.forEach(([plan, name])=>{
    reset();
    setPlan(plan);
    setSick(1, 3, false);
    ok('d ' + name, JSON.stringify(labels(dayEndContinueButtons(false, goRunSchedule))) === JSON.stringify(['處理病假安排']));
  });
})();

/* ---- (e) 非病假：試鏡格改「前往試鏡」，拍攝格唔郁 ---- */
(function(){
  reset();
  setPlan('job:g1');
  ok('e non-sick job -> 前往試鏡 (not 開始工作)',
    JSON.stringify(labels(dayEndContinueButtons(false, goRunSchedule))) === JSON.stringify(['前往試鏡']));
  const f = todayFact525();
  ok('e fact job kind/button', f.kind === 'job' && f.buttonLabel === '前往試鏡');
  reset();
  setPlan('shoot:live1'); S.shoots = [{ id: 'live1' }];
  ok('e non-sick shoot -> 開始拍攝',
    JSON.stringify(labels(dayEndContinueButtons(false, goRunSchedule))) === JSON.stringify(['開始拍攝']));
  reset();
  setPlan('rest');
  ok('e fact rest kind/button', todayFact525().kind === 'rest' && todayFact525().buttonLabel === '休息並過日');
  reset();
  setPlan('scout_all');
  ok('e fact map kind/button', todayFact525().kind === 'map' && todayFact525().buttonLabel === '返回地圖');
})();

/* ---- (f) 病假＋ended：掣維持編排 ---- */
(function(){
  reset();
  setPlan('shoot:live1'); S.shoots = [{ id: 'live1' }];
  setSick(1, 3, false);
  ok('f sick+ended still 回家編排新一週行程',
    JSON.stringify(labels(dayEndContinueButtons(true, goRunSchedule))) === JSON.stringify(['回家編排新一週行程']));
})();

/* ---- (g) 故事結果去向行：病假唔講「繼續執行今日行程」 ---- */
(function(){
  reset();
  setPlan('shoot:live1'); S.shoots = [{ id: 'live1' }];
  setSick(1, 3, false);
  FREEPLAY_FW._story165AfterCont = 'schedule';
  const line = storyResultDestLine202();
  ok('g story dest line sick says 處理病假安排',
    line.indexOf('處理病假安排') >= 0 && line.indexOf('繼續執行今日行程') < 0);
})();

/* ---- (h) 週結算紙：病假跨週講尚餘日數 ---- */
(function(){
  reset();
  setPlan('shoot:live1'); S.shoots = [{ id: 'live1' }];
  setSick(1, 3, false);
  const paper = weekSettleHtml525({ paper525: '<div class="settle-block">紙</div>' });
  ok('h settle paper sick says 病假尚餘 3 日', paper.indexOf('病假尚餘 3 日') >= 0);
  reset();
  const paper2 = weekSettleHtml525({ paper525: '<div class="settle-block">紙</div>' });
  ok('h settle paper non-sick has no sick line', paper2.indexOf('病假尚餘') < 0);
})();

/* ---- (i) degraded 共用 helper ---- */
(function(){
  reset();
  setPlan('shoot:live1'); S.shoots = [{ id: 'live1' }];
  setSick(1, 3, false);
  ok('i dayEndSickLabel525 sick -> 處理病假安排', dayEndSickLabel525() === '處理病假安排');
  reset();
  setPlan('shoot:live1'); S.shoots = [{ id: 'live1' }];
  ok('i dayEndSickLabel525 non-sick -> null', dayEndSickLabel525() === null);
})();

if(fails.length){ console.log('FAILURES: ' + fails.join(' | ')); process.exit(1); }
console.log('ALL PASS');
