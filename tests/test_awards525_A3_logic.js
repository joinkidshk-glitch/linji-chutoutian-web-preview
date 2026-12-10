// v525 A3 典禮日期框架・邏輯測試：
// 1. 全日期標籤 awards525FullDateLabel525（連年份＋星期；四場季節首日＋1992 閏年 3/1）。
// 2. 地圖提示 awards213MapCue213 三態：之前「已預約：X（9月1日晚上）」／典禮日「今晚：X」／
//    過期未播「典禮夜：X（9月1日晚上）」，過期唔准再講「今晚」。
// 3. 典禮日日結板例外：awards525CeremonyTonight213 只限 ceremonyDay＝dayIndex−1；
//    awards525TonightCue213 只喺嗰刻回「今晚：X」；dayResDateLine396 第三參數寫「今日結算」。
// 唔郁：典禮日、播出槽位、報紙 publishDay、贏線 0.875。
// 用法：node tests/test_awards525_A3_logic.js [path-to-index.html]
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

/* ---- 沙盒 stubs ---- */
var START = { y: 1990, m: 1, d: 1 };
var S = { dayIndex: 240, awardBooked213: null };
var FREEPLAY_FW = { _awardBooked213: null };
let displayDateObj = () => new Date(1990, 8, 2); /* 日結板出嗰陣 dayIndex 已翻到典禮日＋1（1990-09-02） */

for(const f of ['awards213DateObj', 'awards213DateLabel', 'awards213DateLabelShort',
  'awards525FullDateLabel525', 'awards213Booked',
  'awards213MapCue213', 'awards525CeremonyTonight213', 'awards525TonightCue213',
  'settledDateObj396', 'fmtShortDate396', 'dayResDateLine396'])
  eval(extractFn(f));

function book(day, decision){
  const b = { ceremonyId: 'award_harbour_film', year: 1990, ceremonyDay: day,
    decision: decision || 'attend', pack: { displayName: '維港影藝獎' } };
  S.awardBooked213 = b; FREEPLAY_FW._awardBooked213 = b;
  return b;
}
function clearBook(){ S.awardBooked213 = null; FREEPLAY_FW._awardBooked213 = null; }

/* ---- 1. 全日期標籤 ---- */
ok('1：1990-03-01＝「1990年3月1日（星期四）」', awards525FullDateLabel525(59) === '1990年3月1日（星期四）');
ok('1：1990-06-01＝「1990年6月1日（星期五）」', awards525FullDateLabel525(151) === '1990年6月1日（星期五）');
ok('1：1990-09-01＝「1990年9月1日（星期六）」', awards525FullDateLabel525(243) === '1990年9月1日（星期六）');
ok('1：1990-12-01＝「1990年12月1日（星期六）」', awards525FullDateLabel525(334) === '1990年12月1日（星期六）');
ok('1：1992-03-01（閏年）＝「1992年3月1日（星期日）」', awards525FullDateLabel525(790) === '1992年3月1日（星期日）');

/* ---- 2. 地圖提示三態 ---- */
book(243, 'attend');
S.dayIndex = 240;
ok('2：典禮日之前「已預約：維港影藝獎（9月1日晚上）」', awards213MapCue213() === '已預約：維港影藝獎（9月1日晚上）');
S.dayIndex = 243;
ok('2：典禮日當日「今晚：維港影藝獎」', awards213MapCue213() === '今晚：維港影藝獎');
S.dayIndex = 244;
ok('2：過期一日未播「典禮夜：維港影藝獎（9月1日晚上）」，唔講「今晚」',
  awards213MapCue213() === '典禮夜：維港影藝獎（9月1日晚上）' && awards213MapCue213().indexOf('今晚') < 0);
S.dayIndex = 250;
ok('2：過期多日未播一樣錨典禮日，唔講「今晚」',
  awards213MapCue213() === '典禮夜：維港影藝獎（9月1日晚上）' && awards213MapCue213().indexOf('今晚') < 0);
book(243, 'decline');
S.dayIndex = 240;
ok('2：推辭唔出提示', awards213MapCue213() === '');
clearBook();
ok('2：冇預約唔出提示', awards213MapCue213() === '');

/* ---- 3. 典禮日日結板例外 ---- */
book(243, 'attend');
S.dayIndex = 244;
ok('3：ceremonyDay＝dayIndex−1 先係典禮夜（tonight true）', awards525CeremonyTonight213() === true);
ok('3：收工提示「今晚：維港影藝獎」', awards525TonightCue213() === '今晚：維港影藝獎');
S.dayIndex = 243;
ok('3：典禮日朝早唔係收工嗰刻（tonight false）', awards525CeremonyTonight213() === false);
ok('3：典禮日朝早日結板唔出今晚提示', awards525TonightCue213() === '');
S.dayIndex = 245;
ok('3：過咗典禮夜唔再係 tonight', awards525CeremonyTonight213() === false);
ok('3：過咗典禮夜唔出今晚提示', awards525TonightCue213() === '');
book(243, 'decline');
S.dayIndex = 244;
ok('3：推辭嗰晚 tonight 照計（晚間一樣播電視版）', awards525CeremonyTonight213() === true);
ok('3：推辭唔出「今晚」收工提示（地圖提示只限出席）', awards525TonightCue213() === '');
clearBook();
S.dayIndex = 244;
ok('3：冇預約 tonight false', awards525CeremonyTonight213() === false);

/* ---- 4. 日結日期行：典禮日寫「今日結算」，其他日子唔郁 ---- */
const doneFull = '1990年9月1日（六）· 第36週';
ok('4：典禮日「今日結算 · 9月1日（六）」',
  dayResDateLine396('完成日', doneFull, true) === '今日結算 · 9月1日（六）');
ok('4：非典禮日照舊「昨日結算 · 9月1日（六）」',
  dayResDateLine396('完成日', doneFull, false) === '昨日結算 · 9月1日（六）');
ok('4：第三參數省略照舊「昨日結算」',
  dayResDateLine396('完成日', doneFull) === '昨日結算 · 9月1日（六）');
ok('4：休息卡標籤「結算」＋典禮日一樣寫「今日結算」',
  dayResDateLine396('結算', null, true) === '今日結算 · 9月1日（六）');

console.log(fails.length ? ('\nFAILED: ' + fails.length) : '\nALL PASS');
process.exit(fails.length ? 1 : 0);
