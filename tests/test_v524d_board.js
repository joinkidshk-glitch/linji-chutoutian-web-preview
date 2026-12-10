// v524 D 通告欄決策體驗：真 gigReqSummary424／gigGapBits34（戲服有效數值）＋
// 紅印／排序／捲動還原接線靜態釘。實駕證據見 after_D/evidence.json（零播種第一日）。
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
/* 玩家演技底數 18，戲服 +4 → 有效 22（同 costume265EffStat 口徑） */
var S = { fame: 0, acting: 18, stage: 14 };
var STAT_LABEL = { fame: '幕前聲望', acting: '演技', stage: '台風' };
var GIG_REQ_KEYS88 = { acting: 1, stage: 1 };
function costume265EffStat(k){ return (Number(S[k]) || 0) + (k === 'acting' ? 4 : 0); }
function fameFloor(){ return 0; }
function canAudition(){ return { ok: true }; }
function gigLockReasonLine(){ return '條件未合'; }
function softIndustryCreditGate(){ return { ok: true }; } /* 閘未生效：信用唔列入門檻 */
function gigGapFar37(g){ return gigGapTotal34(g) > 80; }
eval(extractFn('gigGapBits34')); eval(extractFn('gigGapTotal34')); eval(extractFn('gigReqSummary424'));

const byCostume = { id: 'x1', req: { acting: 22 } };        /* 靠衫剛過閘 */
const stillShort = { id: 'x2', req: { acting: 25, stage: 20 } };
const far = { id: 'x3', req: { acting: 200 } };
const creditOff = { id: 'x4', req: { acting: 15 }, industryCreditMin: 90 };
ok('靠戲服過閘：門檻現值用有效數值，唔自相矛盾',
   gigReqSummary424(byCostume).text === '演技 22／22' && gigReqSummary424(byCostume).locked === false
   && gigGapBits34(byCostume).length === 0);
ok('未達標：尚欠最大一項＋現值／要求＋另有 N 項',
   gigReqSummary424(stillShort).text === '台風尚欠 6（14／20） · 另有1項' && gigReqSummary424(stillShort).locked === true);
ok('長遠目標照舊唔出嚇人數字', gigReqSummary424(far).text === '長遠目標 · 暫未及');
ok('業內信用閘未生效唔列門檻（可報名唔會同時顯示未夠）',
   gigReqSummary424(creditOff).text === '演技 22／15' && gigReqSummary424(creditOff).locked === false);
ok('無要求寫明', gigReqSummary424({ id: 'x5', req: {} }).text === '無額外要求');
ok('工程鍵唔入門檻', gigReqSummary424({ id: 'x6', req: { __y66w: 9 } }).text === '無額外要求');

/* 紅印規則（doScout 內聯）：所見清單、並列只印排序首張、零可報名無印、唔置頂重排 */
const scout = html.split('function doScout(L){')[1].split('function applyTrainLesson(')[0];
ok('紅印按篩選後可報名計、並列首張、零可報名無印',
   scout.includes('readyF392.filter(g=>gigPayExact(g)===maxPay524)')
   && scout.includes('topCard524 = ties524[0] || null')
   && scout.includes('if(maxPay524>0)')
   && scout.includes('合資格並列最高片酬') && scout.includes('合資格通告中總片酬最高')); /* v527 F1：印文只宣稱合資格候選池內最高 */
ok('取消置頂例外：可報名列原序出卡', !scout.includes('readyList392') && !scout.includes('featured392'));
ok('預設總片酬、折算降自選', html.includes('let _boardSort392 = "pay";')
   && scout.includes('["pay","chance","exp"]') && scout.includes('折算日酬'));
ok('板頭無解說行、footer 只留返回',
   !scout.includes('預期日薪已按獲聘機率折算') && !scout.includes('通告規則：獲聘後')
   && !scout.includes('board-more516') && !scout.includes('尚有 "'));
ok('拆底邊收縮、詳情返回還原捲動位',
   !scout.includes('shrink471') && scout.includes('_boardReturn524')
   && scout.includes('mi440.scrollTop=ret524.top') && scout.includes('ret524.lockedOpen'));
const teaser = html.split('function gigBoardTeaserHtml(')[1].split('function gigTypeCoarse(')[0];
ok('卡面：無折算／欄名／詳情掣／成品圖，身份＋片酬＋工期＋機率＋門檻齊',
   !teaser.includes('board392ExpDaily') && !teaser.includes('gt-lab424') && !teaser.includes('查看詳情')
   && !teaser.includes('bg_loc_') && teaser.includes('gt524-idtext') && teaser.includes('預計片酬 <b>')
   && teaser.includes('獲聘約 ') && teaser.includes('gt524-req'));
ok('折算只留詳情並改名', html.includes('按獲聘機率折算（每拍攝日，估算）') && html.includes('function board392ExpDaily(g)')); /* v526 E6b：精確算式收起，詳情只留整數折算值加「估算」 */
console.log(fails.length ? ('FAILURES: ' + fails.join(' | ')) : 'ALL PASS');
process.exit(fails.length ? 1 : 0);
