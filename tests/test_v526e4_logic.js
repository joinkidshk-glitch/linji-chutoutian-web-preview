// v526 E4 玩家階段適配：紅印候選／空欄／報紙稱呼／winLine／請柬 dek 呈現層分支。
// 只驗呈現層：排序／門檻／贏線／數值唔郁。實駕證據見 qa526_E4/。
const fs = require('fs'); const path = require('path');
const html = fs.readFileSync(process.argv[2] || path.join(__dirname, '..', 'index.html'), 'utf8');
let fails = [];
function ok(name, cond){ if(!cond) fails.push(name); console.log((cond ? 'PASS' : 'FAIL') + ' ' + name); }
function extractFn(name){
  const i = html.indexOf('function ' + name + '(');
  if(i < 0) throw new Error('fn not found: ' + name);
  let depth = 0, j = html.indexOf('{', i);
  for(; j < html.length; j++){ if(html[j] === '{') depth++; else if(html[j] === '}'){ depth--; if(depth === 0) break; } }
  return html.slice(i, j + 1);
}
var S = { fame: 0, awardsLog: [] };
eval(extractFn('board526SealEligible'));
eval(extractFn('board526EmptyLine'));
eval(extractFn('newspaperPlayerRef'));
eval(extractFn('awards526PriorMediumWins'));
eval(extractFn('awards526PriorCeremonyCount'));
eval(extractFn('awards526WinLine'));
(function(){ const m = html.match(/const VENUE99_INVITE_DEK_AGAIN526 = (\{[\s\S]*?\n\});/); if(!m) throw new Error('const not found: VENUE99_INVITE_DEK_AGAIN526'); globalThis.VENUE99_INVITE_DEK_AGAIN526 = eval('(' + m[1] + ')'); })();
eval(extractFn('awards526InviteDek'));

const EXTRA = { id: 'gig_1992_tv_202', category: '臨記通告', tier: '稀有' };
const WORK = { id: 'gig_1992_variety_103', category: '作品', tier: '中級' };

/* E4a：紅印候選——聲望≥100 先剔臨記通告；tier 稀有都唔放過（category 先係準則） */
S = { fame: 150, awardsLog: [] };
ok('E4a fame150 臨記通告唔入紅印候選', board526SealEligible(EXTRA) === false);
ok('E4a fame150 作品照入候選', board526SealEligible(WORK) === true);
S = { fame: 50, awardsLog: [] };
ok('E4a fame50 臨記通告照入候選（早期唔影響）', board526SealEligible(EXTRA) === true);
ok('E4a fame99 臨記通告照入候選（門檻係 100）', (S.fame = 99, board526SealEligible(EXTRA) === true));

/* E4a：空欄三版 */
S = { fame: 0, awardsLog: [] };
ok('E4a 空欄早期版', board526EmptyLine().indexOf('早期可先去訓練') >= 0);
S = { fame: 45, awardsLog: [] };
ok('E4a 空欄中期版（唔講早期）', board526EmptyLine().indexOf('中段可先去訓練') >= 0 && board526EmptyLine().indexOf('早期') < 0);
S = { fame: 150, awardsLog: [] };
ok('E4a 空欄後期版（高級通告唔係日日有）', board526EmptyLine().indexOf('高級通告唔係日日有') >= 0 && board526EmptyLine().indexOf('早期') < 0);

/* E4b：報紙稱呼——titled 之上再分級 */
S = { fame: 45, awardsLog: [] };
ok('E4b titled fame45 留返人氣新人', newspaperPlayerRef('titled') === '人氣新人阿偉');
S = { fame: 150, awardsLog: [] };
ok('E4b titled fame150 升做當紅紅星', newspaperPlayerRef('titled') === '當紅紅星阿偉');
S = { fame: 45, awardsLog: [{ ceremonyId: 'award_harbour_ad', medium: 'ad', categories: [{ id: 'cat_ad_support_m', outcome: 'won' }] }] };
ok('E4b titled fame45 有得獎紀錄升做得獎小生', newspaperPlayerRef('titled') === '得獎小生阿偉');
S = { fame: 45, awardsLog: [{ ceremonyId: 'award_harbour_ad', medium: 'ad', categories: [{ id: 'cat_ad_support_m', outcome: 'nominated' }] }] };
ok('E4b 淨提名唔升做得獎', newspaperPlayerRef('titled') === '人氣新人阿偉');
ok('E4b anon／named 不變', newspaperPlayerRef('anon') === '一名臨記' && newspaperPlayerRef('named') === '阿偉');

/* E4b：winLine——同媒介贏過先用再度版 */
const AD_LEAD = { id: 'cat_ad_lead_m', winLine: '品牌席上掌聲響起。阿偉的名字第一次與「街招」一同被念出。', winLineRepeat: '品牌席上掌聲響起。阿偉的名字再度與「街招」一同被念出。' };
const CER_AD = { medium: 'ad' };
S = { fame: 45, awardsLog: [] };
ok('E4b winLine 未贏過用首次版', awards526WinLine(AD_LEAD, AD_LEAD, CER_AD).indexOf('第一次') >= 0);
S = { fame: 45, awardsLog: [{ ceremonyId: 'award_harbour_ad', medium: 'ad', categories: [{ id: 'cat_ad_support_m', outcome: 'won' }] }] };
ok('E4b winLine 同媒介贏過用再度版', awards526WinLine(AD_LEAD, AD_LEAD, CER_AD).indexOf('再度') >= 0);
S = { fame: 45, awardsLog: [{ ceremonyId: 'award_harbour_film', medium: 'film', categories: [{ id: 'cat_film_lead_m', outcome: 'won' }] }] };
ok('E4b winLine 唔同媒介贏過都用首次版', awards526WinLine(AD_LEAD, AD_LEAD, CER_AD).indexOf('第一次') >= 0);
ok('E4b winLine 無再度版欄位唔變', awards526WinLine({ id: 'cat_film_lead_m', winLine: '影藝獎台上唱出阿偉的名字。' }, { id: 'cat_film_lead_m' }, { medium: 'film' }).indexOf('影藝獎台上') === 0);

/* E4b：請柬 dek——同一典禮往屆結算過先用再度版 */
const BASE_MUSIC = '唱片年中有金碟夜，阿偉收到一張席位信，誰上台領獎，席上見分曉。';
S = { fame: 45, awardsLog: [] };
ok('E4b inviteDek 未去過用首次版', awards526InviteDek('award_golddisc_music', BASE_MUSIC) === BASE_MUSIC);
S = { fame: 45, awardsLog: [{ ceremonyId: 'award_golddisc_music', medium: 'music', categories: [{ id: 'cat_music_singer_m', outcome: 'nominated' }] }] };
ok('E4b inviteDek 去過用再度版', awards526InviteDek('award_golddisc_music', BASE_MUSIC).indexOf('再度收到席位信') >= 0);
S = { fame: 45, awardsLog: [{ ceremonyId: 'award_harbour_film', medium: 'film', categories: [{ id: 'cat_film_lead_m', outcome: 'won' }] }] };
ok('E4b inviteDek 唔同典禮唔用再度版', awards526InviteDek('award_golddisc_music', BASE_MUSIC) === BASE_MUSIC);

console.log(fails.length ? ('FAILURES: ' + fails.join(' | ')) : 'ALL PASS');
process.exit(fails.length ? 1 : 0);
