// v525 C5 確認成本（P1-44）・邏輯測試
// 合約：
//   H1 訓練成本讀定義處：TRAIN75_SPEC fee $20、levels75GainRange 現級壓力範圍（L1 +8–12）
//   H2 級別越高壓力範圍越高（L3 +12–16），學費不變
//   H3 現金不足：確認講「學費 $20（現金不足，實扣 $N）」，唔講假實數
//   H4 休息：成本行「需時 1 日 · 壓力清零」
//   H5 傾談：live「耗用一日，壓力 +1 至 +3」；soft「不耗用日子，壓力 +1 至 +3」
//   H6 confirmSpendDay 預設正文：有 costs 出成本行＋名義增益句；無 costs 照舊「需時 1 日」
//   H7 試鏡確認 bodyHtml：新加定性行，C4 尚餘口徑／E4 守門句原樣
//   H8 壓力 ≥70 第二重確認保留（test_stress163 釘住原文，C5 唔合併）
//   H9 名義增益標明「名義」＋遞減，唔重演 P1-39 名義冒充實際
const fs = require('fs');
const path = require('path');
const ROOT = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
function extractFn(name){
  const i = html.indexOf('function ' + name + '(');
  if (i < 0) throw new Error('fn not found: ' + name);
  /* 簽名右括號之後先係本體 '{'（簽名後註解可能含 '{'，唔可以直接搵第一個 '{'） */
  let pd = 0, p = html.indexOf('(', i);
  for (; p < html.length; p++){ if (html[p] === '(') pd++; else if (html[p] === ')'){ pd--; if (pd === 0) break; } }
  let depth = 0, j = html.indexOf('{', p);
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
var S = { money: 1000, stress: 0, dayIndex: 1, trainCount: {} };
var __modals = [];
var modal = function(body, btns, opts){ __modals.push({ body: String(body || ''), btns: btns || [], opts: opts || {} }); };
function weekdayName(i){ return ["一","二","三","四","五","六","日"][i]; }
function weekdayIdx(d){ return ((d % 7) + 7) % 7; }
function nextPlanPreviewAfterSpend(){ return { weekEnds: false, planName: "訓練" }; }
function dateLabel464(o){ return "1月2日（二）"; }
var __soft = false;
function softTalkCostsDay(){ return !__soft; }

/* 載入定義＋helpers（次序：常數 → 增益 → C5 helpers → confirmSpendDay；const 改 var 先至外洩到沙盒，跟 test_levels75 配方） */
for (const c of ['LEVELS75_STEP','LEVELS75_MAX','TRAIN75_SPEC','STAT_LABEL','TALK_STRESS525'])
  eval(extractConst(c).replace('const ' + c + ' =', 'var ' + c + ' ='));
eval(extractFn('levels75Count'));
eval(extractFn('levels75Level'));
eval(extractFn('levels75GainRange'));
eval(extractFn('talkConfirmConsequence525'));
eval(extractFn('trainConfirmCosts525'));
eval(extractFn('confirmCostLine525'));
eval(extractFn('confirmSpendDay'));

/* ---------- H1：L1 演技課成本 ---------- */
S.trainCount = {}; S.money = 1000;
var c1 = trainConfirmCosts525('train_acting');
ok('H1 訓練成本：學費 -20', c1 && c1.money === -20, JSON.stringify(c1));
ok('H1 訓練成本：壓力 [8,12]', c1 && c1.stress && c1.stress[0] === 8 && c1.stress[1] === 12, JSON.stringify(c1 && c1.stress));
ok('H1 訓練成本：日數 1', c1 && c1.days === 1);
ok('H9 名義增益標明名義＋遞減', c1 && c1.gain.indexOf('演技名義提升 +4 至 +6') >= 0 && c1.gain.indexOf('實際升幅會按現有數值遞減') >= 0, c1 && c1.gain);

/* ---------- H2：L3 壓力範圍升高，學費不變 ---------- */
S.trainCount = { train_acting: 10 };
var c3 = trainConfirmCosts525('train_acting');
ok('H2 L3 壓力 [12,16]', c3 && c3.stress && c3.stress[0] === 12 && c3.stress[1] === 16, JSON.stringify(c3 && c3.stress));
ok('H2 L3 學費仍 -20', c3 && c3.money === -20);
ok('H2 未知課程回 null（舊正文兜底）', trainConfirmCosts525('train_nope') === null);

/* ---------- H3：現金不足 ---------- */
S.money = 5; S.trainCount = {};
ok('H3 現金 $5：實扣 $5', confirmCostLine525(trainConfirmCosts525('train_acting')).indexOf('學費 $20（現金不足，實扣 $5）') >= 0, confirmCostLine525(trainConfirmCosts525('train_acting')));
S.money = 0;
ok('H3 現金 $0：實扣 $0', confirmCostLine525(trainConfirmCosts525('train_acting')).indexOf('實扣 $0') >= 0);
S.money = 1000;
ok('H3 現金充足：唔出實扣句', confirmCostLine525(trainConfirmCosts525('train_acting')).indexOf('現金不足') < 0);
ok('H3 成本行全文', confirmCostLine525(trainConfirmCosts525('train_acting')) === '需時 1 日 · 學費 $20 · 壓力 +8 至 +12', confirmCostLine525(trainConfirmCosts525('train_acting')));

/* ---------- H4：休息 ---------- */
ok('H4 休息成本行', confirmCostLine525({days:1, stress:"clear"}) === '需時 1 日 · 壓力清零', confirmCostLine525({days:1, stress:"clear"}));

/* ---------- H5：傾談 ---------- */
__soft = false;
ok('H5 live 傾談', talkConfirmConsequence525() === '傾談將會耗用一日，壓力 +1 至 +3。', talkConfirmConsequence525());
__soft = true;
ok('H5 soft 傾談不耗日但壓力照升', talkConfirmConsequence525() === '傾談不耗用日子，壓力 +1 至 +3。', talkConfirmConsequence525());
__soft = false;

/* ---------- H6：confirmSpendDay 預設正文 ---------- */
__modals = []; S.money = 1000; S.trainCount = {};
confirmSpendDay('鏡頭練習', function(){}, {costs: trainConfirmCosts525('train_acting')});
var b = __modals.length ? __modals[0].body : '';
ok('H6 有 costs：成本行入確認', b.indexOf('需時 1 日 · 學費 $20 · 壓力 +8 至 +12') >= 0, b);
ok('H6 有 costs：名義增益句入確認', b.indexOf('演技名義提升') >= 0);
ok('H6 有 costs：無舊寫死句', b.indexOf('需時 <span') < 0);
__modals = [];
confirmSpendDay('休息室', function(){}, {costs:{days:1, stress:"clear"}});
var br = __modals.length ? __modals[0].body : '';
ok('H6 休息確認：壓力清零', br.indexOf('需時 1 日 · 壓力清零') >= 0, br);
__modals = [];
confirmSpendDay('訓練', function(){});
var bn = __modals.length ? __modals[0].body : '';
ok('H6 無 costs：照舊「需時 1 日」', bn.indexOf('需時 <span class="nowrap426">1 日</span>') >= 0, bn);

/* ---------- H7：試鏡確認 bodyHtml（靜態） ---------- */
ok('H7 試鏡確認加定性行', html.indexOf('試鏡會消耗體力，結果公佈時壓力會上升。') >= 0);
ok('H7 C4 原定行程句原樣', html.indexOf('該日原定行程將改為試鏡。') >= 0);
ok('H7 C4 E4 守門 hook 原樣', html.indexOf('e474FirstLeadWarning') >= 0);
ok('H7 訓練呼叫點傳 costs', html.indexOf('confirmSpendDay(tr.name || "訓練", afterSpend, {costs:') >= 0);
ok('H7 休息呼叫點傳 costs', html.indexOf('{costs:{days:1, stress:"clear"}}') >= 0);
ok('H7 兩處傾談用 helper', (html.match(/talkConfirmConsequence525\(\)/g) || []).length >= 2);

/* ---------- H8：第二重確認保留 ---------- */
ok('H8 壓力偏高第二重確認原文保留', html.indexOf('modal(`<h3>壓力偏高</h3><p>現在壓力 ${Number(S.stress)||0}。全日訓練會再推高壓力，確定要練？</p>`') >= 0);

console.log(fails === 0 ? 'ALL PASS' : fails + ' FAIL');
process.exit(fails === 0 ? 0 : 1);
