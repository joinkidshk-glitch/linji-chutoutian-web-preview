// v525 C2：週結算紙＋限期可行性 helper＋書名號去重・邏輯測試
// 覆蓋：titled525 冪等去重、shootFeasibility525（含今日／多單累計／可救格）、
// shootFeasibilityText525 四態文案（無雙重《》）、救援掣＋消費、
// settleWeek 整合（錢數不變／分桶／里程碑獎金唔入下週 weekEarn／現金＋限期分段）、
// livingCostDayEndHint 換帶預告（週六 $145／週日空字串）。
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

/* ---------- 沙盒 ---------- */
var STAT_LABEL = { fame:'幕前聲望', popularity:'人氣', stress:'壓力', acting:'演技', stage:'台風', vocal:'歌藝', looks:'外貌', charm:'魅力', iq:'智商', stamina:'體能' };
var window = {};
var S = null;
var planDraft = null;
var planSelDay = 0;
var toastLog = [];
function toast(s){ toastLog.push(String(s)); }
function clamp(v, lo, hi){ return Math.max(lo, Math.min(hi, v)); }
function R(a, b){ return a; }
function softPreviewOn(){ return false; }
function calib60YearOfWeek(w){ return 1990; }
function syncDualTracks(s){ return s; }
function refreshMoneyHud(){}
function eventLine(){ return ""; }
function statHardMax(k){ return 999; }
function bumpNpc(){}
function b10Line(){ return ""; }
function gigBreachFee(){ return null; }
function shootWeekdayOk(sh, wd){ return (sh.shootWeekdays || []).indexOf(wd) >= 0; }
let STORE = null;
function saveQ(){ STORE = JSON.stringify(S); }
function baseSave(){
  return { dayIndex: 7, money: 13898, weekEarn: 1882, stress: 10, stamina: 75, fame: 7,
    popularity: 3, flags: {}, weekGigsDone: 1, weekTrainDone: 0, shoots: [], booked: [],
    weekPlan: ["scout_all","rest","scout_all","scout_all","street","cafe_gig","rest"],
    weekRestDone370: 1, weekEarnBuckets525: {}, moneyArrears: 0,
    giftMeta: { lastGiveDay:{}, weekGiftGain:{}, givenCount:{}, shopStock:{}, shopWeek: 0 } };
}
function mkShoot(id, remain, deadlineDay, breachFee){
  return { id: id, title: "《一家親》 固定配角", totalDays: remain, doneDays: 0, daysLeft: remain,
    deadlineDay: deadlineDay, shootWeekdays: [0,1,2,3,4,5,6], breachFee: breachFee || 300 };
}

eval(extractConst('CALIB60_FAME_BANDS').replace('const ', 'var '));
eval(extractConst('CALIB60_ATTR_BANDS').replace('const ', 'var '));
eval(extractConst('CALIB60_SCALED_KEYS').replace('const ', 'var '));
eval(extractFn('calib60BandScale'));
eval(extractFn('calib60ScaleFor'));
eval(extractFn('calib60BankedGain'));
eval(extractFn('calib60FameGain'));
eval(extractFn('calib60ScaleDelta'));
eval(extractFn('weekdayIdx'));
eval(extractFn('weekNumNow'));
eval(extractFn('weekdayName'));
eval(extractFn('shootRemain'));
eval(extractFn('defaultWeekPlan'));
eval(extractFn('livingCostWeekNum'));
eval(extractFn('livingCostBand'));
eval(extractFn('livingCostRoll'));
eval(extractFn('livingCostEstimate'));
eval(extractFn('stripSettleMoneyNoise'));
eval(extractFn('apply'));
eval(extractFn('applyCalib60'));
eval(extractFn('applyWithReceipt525'));
eval(extractFn('titled525'));
eval(extractFn('shootBreachFee525'));
eval(extractFn('shootFeasibilityAll525'));
eval(extractFn('shootFeasibility525'));
eval(extractFn('shootFeasibilityText525'));
eval(extractFn('weekSettlePaperHtml525'));
eval(extractFn('weekSettleHtml525'));
eval(extractFn('weekSettleRescueBtns525'));
eval(extractFn('weekSettleApplyRescue525'));
eval(extractFn('livingCostDayEndHint'));
eval(extractFn('settleWeek'));

/* ---------- A titled525 ---------- */
ok('A 去重：「《一家親》 固定配角」→「一家親 固定配角」', titled525('《一家親》 固定配角') === '一家親 固定配角');
ok('A 裸名原樣返回', titled525('一家親') === '一家親' && titled525('') === '' && titled525('《劇名》') === '劇名');
ok('A 雙重《》一次清晒', titled525('《《劇名》》') === '劇名');

/* ---------- B 可行性：含今日／累計／可救格 ---------- */
S = baseSave();
var shOk = mkShoot('sh_ok', 5, 13);
S.shoots = [shOk];
var f = shootFeasibility525(shOk, 7);
ok('B 夠拍：尚欠 5／可拍 7／slack 2／feasible', f && f.remain === 5 && f.supply === 7 && f.slack === 2 && f.feasible === true, JSON.stringify(f));
ok('B 夠拍唔出聲（left 6 > 3）', shootFeasibilityText525(f, {}).state === 'ok');

S = baseSave();
var shTight = mkShoot('sh_tight', 6, 13);
S.shoots = [shTight];
f = shootFeasibility525(shTight, 7);
ok('B 緊：尚欠 6／可拍 7／slack 1／tight', f && f.remain === 6 && f.supply === 7 && f.slack === 1 && f.tight === true, JSON.stringify(f));
ok('B 緊：可救格係週日（第 2 週底稿只剩週日休息）', f && f.rescueWeekday === 6);
var t = shootFeasibilityText525(f, { rescue: true });
ok('B 緊文案：單層書名號＋「一日也不能錯」＋「週日休息改為拍攝」',
  t.state === 'tight' && t.html.indexOf('《一家親 固定配角》') >= 0 && t.html.indexOf('《《') < 0
  && t.html.indexOf('一日也不能錯') >= 0 && t.html.indexOf('週日休息改為拍攝') >= 0, t.html);
ok('B 緊 short mode：短句無 HTML', shootFeasibilityText525(f, { mode: 'short' }).html.indexOf('一日也不能錯') >= 0
  && shootFeasibilityText525(f, { mode: 'short' }).html.indexOf('<') < 0);

S = baseSave();
var shDoom = mkShoot('sh_doom', 8, 13);
S.shoots = [shDoom];
f = shootFeasibility525(shDoom, 7);
ok('B 救不返：尚欠 8／可拍 7／slack −1／唔 feasible', f && f.remain === 8 && f.supply === 7 && f.slack === -1 && f.feasible === false, JSON.stringify(f));
t = shootFeasibilityText525(f, { rescue: true });
ok('B 救不返文案：「已經趕不及」＋違約金 $300＋無雙重《》',
  t.state === 'doom' && t.html.indexOf('已經趕不及') >= 0 && t.html.indexOf('違約金 $300') >= 0 && t.html.indexOf('《《') < 0, t.html);
ok('B 救不返 short mode', shootFeasibilityText525(f, { mode: 'short' }).html.indexOf('已經趕不及') >= 0);

/* 含今日：週一可拍、限期就係今日，舊 today+1 計法會得 0 日 */
S = baseSave();
var shToday = { id: 'sh_today', title: '《一家親》 固定配角', totalDays: 1, doneDays: 0, daysLeft: 1,
  deadlineDay: 7, shootWeekdays: [0], breachFee: 100 };
S.shoots = [shToday];
f = shootFeasibility525(shToday, 7);
ok('B 含今日：限期今日、週一可拍 → supply 1（唔係 0）', f && f.supply === 1 && f.feasible === true, JSON.stringify(f));

/* 多單累計：逐單夠拍，兩單一齊唔夠 */
S = baseSave();
var shA = mkShoot('sh_a', 4, 13), shB = mkShoot('sh_b', 4, 13);
S.shoots = [shA, shB];
var fA = shootFeasibility525(shA, 7), fB = shootFeasibility525(shB, 7);
ok('B 累計：先限期單夠拍（demand 4／supply 7）', fA && fA.feasible === true && fA.demand === 4, JSON.stringify(fA));
ok('B 累計：後限期單計埋前單唔夠（demand 8／supply 7）', fB && fB.feasible === false && fB.demand === 8 && fB.supply === 7, JSON.stringify(fB));

/* soon 態：限期 ≤3 日但夠拍 */
S = baseSave();
var shSoon = mkShoot('sh_soon', 1, 9);
S.shoots = [shSoon];
f = shootFeasibility525(shSoon, 7);
t = shootFeasibilityText525(f, {});
ok('B soon 態：限期 2 日、尚欠 1 → 輕句「足夠完成」', t.state === 'soon' && t.html.indexOf('足夠完成') >= 0, t.html);

/* ---------- C 救援掣＋消費 ---------- */
S = baseSave();
var shR = mkShoot('sh_r', 6, 13);
S.shoots = [shR];
var sumR = settleWeek();
ok('C 週結 warnItems 有 deadline tight', sumR.warnItems525.some(w => w.kind === 'deadline' && w.state === 'tight' && w.shootId === 'sh_r'));
var went = false;
var btns = weekSettleRescueBtns525(sumR, () => { went = true; });
ok('C 救援掣一粒：「改週日為拍攝」', btns.length === 1 && btns[0].label === '改週日為拍攝', JSON.stringify(btns.map(b => b.label)));
btns[0].on();
ok('C 撳掣：記旗＋行原本去編排嘅路', S.flags.rescueShoot525 && S.flags.rescueShoot525.shootId === 'sh_r'
  && S.flags.rescueShoot525.weekday === 6 && went === true);
planDraft = defaultWeekPlan();
ok('C 消費前底稿週日係休息', planDraft[6] === 'rest');
toastLog = [];
ok('C 消費：週日格改為拍攝＋daysLeft −1＋旗清走', weekSettleApplyRescue525() === true
  && planDraft[6] === 'shoot:sh_r' && S.weekPlan[6] === 'shoot:sh_r' && shR.daysLeft === 5
  && S.flags.rescueShoot525 === null, JSON.stringify(planDraft));
ok('C 消費：有 toast 交代', toastLog.join(' ').indexOf('週日休息改為拍攝') >= 0, toastLog.join(' '));
ok('C 消費第二次：無旗回 false', weekSettleApplyRescue525() === false);
/* 救不返 slack −2：唔出掣（唔叫玩家排唔到嘅嘢） */
S = baseSave();
S.shoots = [mkShoot('sh_d2', 9, 13)];
var sumD2 = settleWeek();
ok('C slack −2 救不返唔出救援掣', weekSettleRescueBtns525(sumD2, () => {}).length === 0);
/* 無警告：唔出掣 */
S = baseSave();
var sumN = settleWeek();
ok('C 無警告唔出掣', weekSettleRescueBtns525(sumN, () => {}).length === 0);
ok('C weekSettleHtml525(null) 回空', weekSettleHtml525(null) === '');
ok('C 無紙 summary 退返舊 html', weekSettleHtml525({ html: 'OLD' }) === 'OLD');

/* ---------- D settleWeek 整合：錢數不變（week105 口徑） ---------- */
S = baseSave();
var sum = settleWeek();
ok('D 週 1 錢數不變：13898 → 13778（生活費 $120 只扣一次）', S.money === 13778, '實得 ' + S.money);
ok('D summary 含「生活費 $120」（等式行原字面）', sum && sum.weekNum === 1 && /生活費 \$120/.test(sum.html));
ok('D settle525 結構：earned 1882／living 120／paid 120／cashAfter 13778／bonus 0',
  sum.settle525 && sum.settle525.earned === 1882 && sum.settle525.living === 120 && sum.settle525.paid === 120
  && sum.settle525.cashAfter === 13778 && sum.settle525.bonus === 0, JSON.stringify(sum.settle525));
ok('D 紙面：標題「本週結算 · 第 1 週」＋「本週收入」＋實扣行，唔再叫「通告收入」',
  sum.paper525.indexOf('本週結算 · 第 1 週') >= 0 && sum.paper525.indexOf('本週收入') >= 0
  && sum.paper525.indexOf('生活費（實扣 $120）') >= 0 && sum.paper525.indexOf('通告收入') < 0, sum.paper525.slice(0, 400));
ok('D weekSettleHtml525 回紙面＋記已呈現旗', weekSettleHtml525(sum) === sum.paper525 && sum._settlePresented525 === true);
ok('D weekEarn＋分桶歸零', S.weekEarn === 0 && S.weekEarnBuckets525 && Object.keys(S.weekEarnBuckets525).length === 0);

/* 分桶：合約週糧／通告片酬／其餘收入各一行 */
S = baseSave();
S.weekEarnBuckets525 = { contract: 800, gig: 900 };
sum = settleWeek();
ok('D 分桶：合約 $800／通告 $900／其餘 $182', sum.paper525.indexOf('其中：合約週糧') >= 0
  && sum.paper525.indexOf('$800') >= 0 && sum.paper525.indexOf('其中：通告片酬') >= 0
  && sum.paper525.indexOf('$900') >= 0 && sum.paper525.indexOf('其中：其餘收入') >= 0
  && sum.paper525.indexOf('$182') >= 0 && sum.settle525.other === 182, sum.paper525.slice(0, 600));
ok('D 舊檔缺桶：分桶行唔出，總數照出', (() => { S = baseSave(); delete S.weekEarnBuckets525; var s2 = settleWeek(); return s2.paper525.indexOf('其中：') < 0 && s2.paper525.indexOf('本週收入') >= 0; })());

/* 里程碑獎金：入帳＋列明，唔入下週 weekEarn */
S = baseSave();
S.fame = 55; S.money = 5000; S.weekEarn = 1000; S.weekEarnBuckets525 = {};
sum = settleWeek();
ok('D 獎金：實收 $500（5000−120＋500＝5380）', S.money === 5380 && sum.settle525.bonus === 500, '實得錢 ' + S.money + ' bonus ' + sum.settle525.bonus);
ok('D 獎金：weekEarn 歸零，唔帶 $500 落下週', S.weekEarn === 0);
ok('D 獎金：紙面明列「聲望里程碑獎金 +$500」', sum.paper525.indexOf('聲望里程碑獎金') >= 0 && sum.paper525.indexOf('+$500') >= 0);

/* 現金見底：分段警告＋記欠 */
S = baseSave();
S.money = 0; S.weekEarn = 0;
sum = settleWeek();
ok('D 見底：實扣 $0、記欠 $120', sum.settle525.paid === 0 && sum.settle525.arrears === 120 && S.moneyArrears === 120);
ok('D 見底：warnItems 有 cash broke', sum.warnItems525.some(w => w.kind === 'cash' && w.state === 'broke'));
ok('D 見底：紙面有「口袋見底」＋下週生活費實數（週 1 結算 → 下週第 2 週帶 $120）', sum.paper525.indexOf('口袋見底') >= 0 && sum.paper525.indexOf('下週生活費預估 $120') >= 0, sum.paper525.slice(0, 900));
ok('D 見底：翻身提示行唔喺紙面出兩次', (sum.paper525.match(/先接初階臨記通告翻身/g) || []).length <= 1);

/* 限期警告入紙：分段＋救援掣一齊出 */
S = baseSave();
S.shoots = [mkShoot('sh_p', 6, 13)];
sum = settleWeek();
ok('D 限期入紙：warnItems deadline tight＋紙面「限期緊迫」',
  sum.warnItems525.some(w => w.kind === 'deadline' && w.state === 'tight')
  && sum.paper525.indexOf('限期緊迫') >= 0 && sum.paper525.indexOf('需要注意') >= 0);
ok('D 限期入紙：救援掣出到', weekSettleRescueBtns525(sum, () => {}).length === 1);

/* ---------- E livingCostDayEndHint：換帶預告 ---------- */
S = baseSave(); S.dayIndex = 27; /* 完成日 26＝週六 */
var hint = livingCostDayEndHint();
ok('E 週六板：預告實扣週次 $145（第 5 週帶，唔係第 4 週 $120）', hint.indexOf('−$145') >= 0 && hint.indexOf('將扣') >= 0, hint);
S = baseSave(); S.dayIndex = 28; /* 完成日 27＝週日 */
ok('E 週日板：空字串（實扣由結算段講）', livingCostDayEndHint() === '');
S = baseSave(); S.dayIndex = 10; /* 完成日 9＝週三 */
ok('E 平日板：空字串', livingCostDayEndHint() === '');

/* ---------- F 靜態 ---------- */
ok('F settleWeek return 保留字面 warnHtml: warnHtml345', html.indexOf('warnHtml: warnHtml345') >= 0);
ok('F 呈現過即抑壓 modal：_settlePresented525 多處在場', (html.match(/_settlePresented525/g) || []).length >= 3);
ok('F 五個呈現點全部掛 weekSettleHtml525', (html.match(/weekSettleHtml525\(summary\)/g) || []).length >= 5);
ok('F 限期 helper 三處共用（settleWeek／aud378／手帳卡）', (html.match(/shootFeasibility525\(/g) || []).length >= 3);
ok('F 獲聘＋編排檢查在場', html.indexOf('拍攝限期警告') >= 0 && html.indexOf('編排前提醒') >= 0);

console.log(fails === 0 ? 'settle525: ALL PASS' : 'settle525: ' + fails + ' FAIL');
process.exit(fails ? 1 : 0);
