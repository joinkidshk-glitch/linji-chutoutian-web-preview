// v525 C1：帳目收據薄層＋P1-39 殺青雙數字・邏輯測試
// 收據＝入帳前後快照差（自動涵蓋遞減帶、bank、clamp 0、現金不足實扣）；
// 事前承諾只講回報帶，唔寫「+N」；殺青反響／頒獎存實際值，0 唔列。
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
function clamp(v, lo, hi){ return Math.max(lo, Math.min(hi, v)); }
function statHardMax(k){ return 999; }
function syncDualTracks(s){ return s; }
function refreshMoneyHud(){}
var S = null;
function baseSave(fame, money){
  return { dayIndex: 100, fame: fame, popularity: 50, money: money, stress: 20, acting: 10, stage: 10, vocal: 10, looks: 10, charm: 10, iq: 10, stamina: 80, industryCreditDelta: 0, calib60Bank: {}, flags: {} };
}

eval(extractConst('CALIB60_FAME_BANDS').replace('const ', 'var '));
eval(extractConst('CALIB60_ATTR_BANDS').replace('const ', 'var '));
eval(extractConst('CALIB60_SCALED_KEYS').replace('const ', 'var '));
eval(extractFn('calib60BandScale'));
eval(extractFn('calib60ScaleFor'));
eval(extractFn('calib60BankedGain'));
eval(extractFn('calib60FameGain'));
eval(extractFn('calib60ScaleDelta'));
eval(extractFn('apply'));
eval(extractFn('applyCalib60'));
eval(extractFn('applyWithReceipt525'));
eval(extractFn('wrapReturnBand525'));
eval(extractFn('shootPendingLine38'));
eval(extractFn('applyPostShootRewardDual'));
eval(extractFn('applyAwardDual'));

/* ---------- A 回報分帶 ---------- */
ok('A 分帶：26／41 高', wrapReturnBand525(26) === '高' && wrapReturnBand525(41) === '高');
ok('A 分帶：15 中、5 一般、0／負空', wrapReturnBand525(15) === '中' && wrapReturnBand525(5) === '一般' && wrapReturnBand525(0) === '' && wrapReturnBand525(-3) === '');

/* ---------- B 收據：高聲望殺青（d561 對帳：名義 26 → 實際 +1） ---------- */
S = baseSave(262, 26164);
var rc = applyWithReceipt525({ money: 1165, fame: 26, popularity: 18, stress: 5 }, { kind: 'wrap', label: '《飛車追擊戰》' });
ok('B 高帶收據 fame 實際 +1（26×0.04＋bank）', rc.actual.fame === 1, JSON.stringify(rc.actual));
ok('B 高帶收據 money 實收 $1,165', rc.actual.money === 1165, JSON.stringify(rc.actual));
ok('B 高帶收據 kind／label／atDay', rc.receipt.kind === 'wrap' && rc.receipt.label === '《飛車追擊戰》' && rc.receipt.atDay === 100);
ok('B 數字格 notes 講實際值（聲望 +1、+$1,165），唔講名義 +26', rc.notes.join(' ').indexOf('聲望 +1') >= 0 && rc.notes.join(' ').indexOf('+$1,165') >= 0 && rc.notes.join(' ').indexOf('+26') < 0);
ok('B apply.lastActual525 同收據一致', apply.lastActual525 && apply.lastActual525.fame === 1 && apply.lastActual525.money === 1165);
ok('B 頂欄對帳：殺青後 fame 263', S.fame === 263);

/* ---------- C 收據：低聲望 ×1.0 帶，名義＝實際 ---------- */
S = baseSave(5, 1000); S.popularity = 5;
rc = applyWithReceipt525({ fame: 10, popularity: 7 }, { kind: 'wrap', label: 'x' });
ok('C 低帶收據 fame／人氣實際＝名義 10／7', rc.actual.fame === 10 && rc.actual.popularity === 7, JSON.stringify(rc.actual));

/* ---------- D 收據：clamp／現金不足實扣 ---------- */
S = baseSave(10, 100);
var n = apply({ fame: -50 });
ok('D clamp：fame 要求 −50，實際只扣到 0（−10）', apply.lastActual525.fame === -10 && S.fame === 0);
n = apply({ money: -500 });
ok('D 現金不足：實扣 −$100（唔係 −$500）', apply.lastActual525.money === -100 && S.money === 0, JSON.stringify(apply.lastActual525));

/* ---------- E 事前承諾：拍攝中卡講帶，唔寫 +N ---------- */
var pend = shootPendingLine38({ pay: 900, signedPaid: 270, fame: 26, popularity: 18 });
ok('E 拍攝中卡：餘額 $630 在位', pend.indexOf('餘額 $630') >= 0, pend);
ok('E 拍攝中卡：聲望回報：高／人氣回報：中', pend.indexOf('聲望回報：高') >= 0 && pend.indexOf('人氣回報：中') >= 0, pend);
ok('E 拍攝中卡：無「聲望 +」／「人氣 +」', pend.indexOf('聲望 +') < 0 && pend.indexOf('人氣 +') < 0, pend);

/* ---------- F 殺青獎勵：存實際值，0 唔列 ---------- */
S = baseSave(300, 5000);
var pack = { cards: [{ meta: { stageVolumeDelta: 20, industryCreditDelta: 2 } }], dualApplied: false };
applyPostShootRewardDual(pack);
ok('F 高帶殺青獎勵：名義 sv 21 → 實際 0', pack.dualDelta.stageVolume === 0, JSON.stringify(pack.dualDelta));
ok('F 高帶殺青獎勵：信用照實 2', pack.dualDelta.industryCredit === 2);
S = baseSave(10, 5000);
pack = { cards: [{ meta: { stageVolumeDelta: 20, industryCreditDelta: 2 } }], dualApplied: false };
applyPostShootRewardDual(pack);
ok('F 低帶殺青獎勵：實際＝名義 21', pack.dualDelta.stageVolume === 21, JSON.stringify(pack.dualDelta));

/* ---------- G 頒獎：存實際值 ---------- */
S = baseSave(300, 5000);
var apack = { rewardsApplied: { stageVolume: 5, industryCredit: 3, money: 0, tags: [] }, dualApplied: false };
applyAwardDual(apack);
ok('G 高帶頒獎：名義 5 → 實際 0', apack.rewardsApplied.stageVolume === 0, JSON.stringify(apack.rewardsApplied));
ok('G 高帶頒獎：信用照實 3', apack.rewardsApplied.industryCredit === 3);
S = baseSave(10, 5000);
apack = { rewardsApplied: { stageVolume: 5, industryCredit: 3, money: 0, tags: [] }, dualApplied: false };
applyAwardDual(apack);
ok('G 低帶頒獎：實際＝名義 5', apack.rewardsApplied.stageVolume === 5);

/* ---------- H 靜態：殺青分支唔再用 SHOOT_WRAP 名義模板；獲聘唔寫 +N ---------- */
ok('H 殺青分支唔再呼叫 SHOOT_WRAP', html.indexOf('eventLine("SHOOT_WRAP"') < 0);
var audSeg = html.slice(html.indexOf('function aud91PresentOne'), html.indexOf('/* 落選'));
ok('H 獲聘結算行講回報帶', audSeg.indexOf('聲望回報') >= 0 && audSeg.indexOf('殺青按當時聲望結算') >= 0);
ok('H 獲聘結算行無「+${rec.fame}」', audSeg.indexOf('+${rec.fame}') < 0 && audSeg.indexOf('+${rec.pop}') < 0);
ok('H 履歷顯示改「作品聲望值」', html.indexOf('作品聲望值') >= 0 && html.indexOf('聲望 +${h.fame') < 0);
ok('H 殺青敘事行講片酬餘額／尾糧（自砌行）', html.indexOf('片酬餘額') >= 0 && html.indexOf('合約糧已於週糧付清') >= 0);

console.log(fails === 0 ? 'c1 receipt525: ALL PASS' : 'c1 receipt525: ' + fails + ' FAIL');
process.exit(fails ? 1 : 0);
