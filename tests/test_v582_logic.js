// v582 修復票3 欠費後果＋AK 動作供應 — 邏輯測試。
// 證據：全結局真玩 E5 arrears $14,901 現金見底 335 日照攞結局（欠費無後果）；
// AK board 動作目擊 696/2,983（23%）但自選殺青得 8 宗、現金 $1,294——根源係
// 動作集中 harbour/cotton/kowloon（lion 得 3 張、longmen/harbour-tv 各 1 張）、
// 初級動作演技門檻中位 28（喜劇 16）、替身崗位喺靈異片唔計動作片種。
const fs = require('fs');
const path = require('path');
const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const gigs = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'content', 'gigs_new.json'), 'utf8')).gigs;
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
  let k = html.indexOf(';', i);
  return html.slice(i, k+1).replace('const '+name, 'var '+name);
}
eval(['END95_GENRE_TYPE_NAMES','END95_COMEDY_G','END95_ACTION_G','END95_COMEDY_KW','END95_ACTION_KW'].map(extractConst).join('\n')
  + '\n' + extractFn('function end95GenreOf'));

// AK 分類：動作崗位計動作，唔理片種標籤
ok('靈異片動作替身計 action', end95GenreOf({genre:'靈異驚慄', roleLabel:'動作替身'}) === 'action');
ok('武師計 action', end95GenreOf({genre:'靈異驚慄', roleLabel:'武師'}) === 'action');
ok('武打配角計 action', end95GenreOf({genre:'武俠', roleLabel:'武打配角'}) === 'action');
ok('喜劇替身雜務唔計 action（照喜劇）', end95GenreOf({genre:'喜劇', roleLabel:'喜劇替身雜務'}) === 'comedy');
ok('喜劇小配角照 comedy', end95GenreOf({genre:'喜劇', roleLabel:'小配角・新入職夥計'}) === 'comedy');
ok('時裝處境照 other', end95GenreOf({genre:'時裝處境', roleLabel:'特約・修喉工人'}) === 'other');

// AK 供應：每間電影／電視機構都有動作通告存量，初級演技門檻封頂
const ACT = ['動作','武俠','警匪','江湖黑幫'];
const act = gigs.filter(g => (g.type==='電影'||g.type==='電視劇') && ACT.includes(g.genre));
ok('動作通告存量 47 張不變', act.length === 47);
for(const loc of ['film_lion','film_harbour','film_cotton','tvb_longmen','tvb_kowloon','tvb_harbour']){
  const n = act.filter(g => g.loc===loc).length;
  ok(loc+' 動作存量 ≥3（實 '+n+'）', n >= 3);
}
ok('初級動作（非擔正）演技門檻 ≤36', act.filter(g=>g.tier==='初級'&&g.roleScale!=='film_lead_big').every(g=>(g.req.acting||0)<=36));
ok('中級動作演技門檻 ≤80', act.filter(g=>g.tier==='中級').every(g=>(g.req.acting||0)<=80));
ok('喜劇存量不變 48', gigs.filter(g=>g.genre==='喜劇'&&(g.type==='電影'||g.type==='電視劇')).length === 48);
ok('綜藝存量不變 39', gigs.filter(g=>g.type==='綜藝').length === 39);
ok('唱片存量不變 63', gigs.filter(g=>g.type==='唱片通告').length === 63);

// 欠費機制靜態釘：自動還欠保留額、信用扣減門檻同封頂、玩家面說明
ok('自動還欠保留一週生活費＋$200', html.includes('Math.max(0, (Number(S.money)||0) - living - 200)'));
ok('累欠 ≥$1,000 先扣信用', html.includes('if(arr582 >= 1000'));
ok('信用扣減三年上限 12', html.includes('(Number(S.flags.arrLost582)||0) < 12'));
ok('經 industryCreditDelta 入帳', html.includes('S.industryCreditDelta = (Number(S.industryCreditDelta)||0) - 1'));
ok('結算紙講明還欠同代價', html.includes('本週自動還欠') && html.includes('欠費代價：每週盈餘先自動還欠'));
ok('記欠當刻警告先行', html.includes('累欠達 $1,000 起，每週扣業內信用 −1；盈餘會先自動還欠'));
ok('SAVE key 不變', html.includes('starVolunteer_map_v19w'));

console.log('TOTAL PASS ' + pass + ' FAIL ' + fail);
process.exit(fail ? 1 : 0);
