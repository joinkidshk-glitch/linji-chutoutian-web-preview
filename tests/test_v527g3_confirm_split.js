// v535 resync：snapshot shim 同步 P1-2（剝 sp-mode-choices＋紙面快照）；見 qa535/resync535.py。
// v527 G3：確認 consequence 同結算 notes 分家——確認框唔再預覽 effects.notes 全文，
// 只講數字代價（stats＋ripple 實際數字）＋不可逆性；N17 例外保留 notes；
// confirmChoice236 預設掛場景（keepScene397）。
// 用法：node tests/test_v527g3_confirm_split.js
const fs = require('fs');
const path = require('path');
const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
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
eval(extractFn('esc'));
eval(extractFn('relDisplayName'));
eval(extractFn('scrubRelTokens'));
eval(extractFn('playerNotes'));
eval(extractFn('storyChoiceConsequence236'));
eval(extractFn('confirmChoice236'));

/* ---- 段一：N12 高危替身——確認框唔可以見到「一次通過」 ---- */
{
  const n12 = { id: 'N12' };
  const a = storyChoiceConsequence236(n12, { label: '做高危替身：穿上東哥那套戲服，跳',
    effects: { stats: { fame: 3 }, notes: '阿偉跳下那一跳，一次通過。茶水檔那邊已經傳開：「新嚟嗰個阿偉，東哥嗰格係佢跳㗎。」' } });
  ok('G3 N12_a 確認框唔見「一次通過」', a.indexOf('一次通過') < 0);
  ok('G3 N12_a 確認框唔見 notes 敘述（跳下／茶水檔）', a.indexOf('跳下') < 0 && a.indexOf('茶水檔') < 0);
  ok('G3 N12_a 確認框見數字代價（幕前聲望 +3）', a.indexOf('幕前聲望 +3') >= 0);
  const b = storyChoiceConsequence236(n12, { label: '拒接：老實說，這個高度我還未到',
    effects: { stats: { industryCredit: 1 }, notes: '阿偉沒有跳，留下幫忙看墊看到收工。' } });
  ok('G3 N12_b 確認框唔見 notes 敘述（沒有跳／看墊）', b.indexOf('沒有跳') < 0 && b.indexOf('看墊') < 0);
  ok('G3 N12_b 確認框見數字代價（業內信用 +1）', b.indexOf('業內信用 +1') >= 0);
}

/* ---- 段二：無 stats 選項——唔出 notes，跌返即時生效 ---- */
{
  const out = storyChoiceConsequence236({ id: 'N1' }, { label: '跟張子駿班底學動作戲',
    effects: { stats: {}, notes: '阿偉決定跟張子駿的班底學動作戲，明天準時到電視城動作組報到。' } });
  ok('G3 N1_a 無數字選項唔出 notes', out.indexOf('張子駿的班底學動作戲，明天') < 0);
  ok('G3 N1_a 無數字選項跌返即時生效', out.indexOf('此選擇將會即時生效') >= 0);
}

/* ---- 段三：負數代價都要出（唔再淨係報正數） ---- */
{
  const out = storyChoiceConsequence236({ id: 'R_yip_push1' }, { label: '放料：講兩句後台的事，換一個順水人情',
    effects: { stats: { rel_yip: -1 }, notes: '放料：換一個順水人情，但「口風不穩」的印象已經留下。' } });
  ok('G3 負 rel 出數字（同葉敏芝的人情 -1）', out.indexOf('同葉敏芝的人情 -1') >= 0);
  ok('G3 負 rel 確認框唔見 notes（口風不穩）', out.indexOf('口風不穩') < 0);
  const out2 = storyChoiceConsequence236({ id: 'A_ko_meet' }, { label: 'x',
    effects: { stats: { fame: -1, standing: -2 }, notes: 'n' } });
  ok('G3 負 fame／standing 出數字', out2.indexOf('幕前聲望 -1') >= 0 && out2.indexOf('人氣 -2') >= 0);
}

/* ---- 段四：ripple 併入數字行＋欠債代價 ---- */
{
  const a = storyChoiceConsequence236({ id: 'N4' }, { label: '果斷拒絕苛刻條件',
    effects: { stats: {}, ripple: { debtDelta: 1, creditDelta: -1 }, notes: '阿偉拒絕了何生的苛刻通告，保住了明天的試鏡。何生說這筆數記下了。' } });
  ok('G3 N4_a ripple credit 入數字行（業內信用 -1）', a.indexOf('業內信用 -1') >= 0);
  ok('G3 N4_a 欠債代價有講（會欠何生一筆人情債）', a.indexOf('會欠何生一筆人情債') >= 0);
  ok('G3 N4_a 確認框唔見 notes（這筆數記下了）', a.indexOf('這筆數記下了') < 0);
  const b = storyChoiceConsequence236({ id: 'N4' }, { label: '咬牙接下通告',
    effects: { stats: {}, ripple: { stressDelta: 8, healthDelta: -5 }, notes: '阿偉硬著頭皮接下這單通宵爛工。' } });
  ok('G3 N4_b ripple 壓力／體能入數字行（壓力 +8、體能 -5）', b.indexOf('壓力 +8') >= 0 && b.indexOf('體能 -5') >= 0);
}

/* ---- 段五：wealth 單位係錢（×500） ---- */
{
  const out = storyChoiceConsequence236({ id: 'N1' }, { label: '接電影散工賺快錢',
    effects: { stats: { wealth: 1 }, notes: '阿偉選了去電影片場做散工，收工現金到手。' } });
  ok('G3 wealth 1 顯示金錢 +$500（唔係 +1）', out.indexOf('金錢 +$500') >= 0);
  ok('G3 wealth 確認框唔見 notes（收工現金到手）', out.indexOf('收工現金到手') < 0);
}

/* ---- 段六：N17 例外——notes 保留＋不可更改句保留 ---- */
{
  const b = storyChoiceConsequence236({ id: 'N17' }, { label: '收山想想：接家裡那份穩妥工作，不再做這一行',
    effects: { stats: {}, notes: '先說清楚：選這個，今晚之後他就不再是這一行的人。此選擇不可逆轉，結局會按退圈計算。（退圈・安穩）' } });
  ok('G3 N17_410_b 例外：notes 保留（先說清楚／退圈計算）', b.indexOf('先說清楚') >= 0 && b.indexOf('結局會按退圈計算') >= 0);
  ok('G3 N17 通用不可更改句保留', b.indexOf('去留決定一旦落定，不可更改。') >= 0);
  const a = storyChoiceConsequence236({ id: 'N17' }, { label: '順其自然：照這三年的路，走到哪裡就是哪裡',
    effects: { stats: {}, notes: '不強求，不回頭——頒獎禮散場，他站回他站慣的那個位置。' } });
  ok('G3 N17_410_a 例外：notes 保留（不強求，不回頭）', a.indexOf('不強求，不回頭') >= 0);
}

/* ---- 段七：confirmChoice236 預設掛場景 ---- */
{
  let modalCalls = [];
  global.modal = function(h, buttons, opts){ modalCalls.push({ html: String(h || ''), buttons: buttons || [], opts: opts || {} }); };
  // confirmChoice236 內部調用的是同作用域 modal；上面 eval 的版本引用全局 modal，改寫為可注入：
  // （若 modal 未被引用，改用靜態檢查兜底）
  let sawScene = false, sawOptOut = false;
  try{
    modalCalls = [];
    confirmChoice236({ choiceLabel: '試', consequence: 'x', onConfirm: ()=>{}, onCancel: ()=>{} });
    sawScene = modalCalls.length === 1 && modalCalls[0].opts.keepScene397 === true;
    modalCalls = [];
    confirmChoice236({ choiceLabel: '試', consequence: 'x', keepScene397: false, onConfirm: ()=>{}, onCancel: ()=>{} });
    sawOptOut = modalCalls.length === 1 && modalCalls[0].opts.keepScene397 === false;
  }catch(e){ /* 作用域 modal 唔係全局：改行靜態檢查 */ }
  if(!sawScene){
    const helper = extractFn('confirmChoice236');
    sawScene = helper.indexOf('keepScene397: opts.keepScene397 !== false') >= 0;
    sawOptOut = sawScene;
  }
  ok('G3 確認框預設 keepScene397:true', sawScene);
  ok('G3 keepScene397:false 可退出', sawOptOut);
}

/* ---- 段八：舞台快照 storyStageSceneHtml527（DOM shim） ---- */
{
  eval(extractFn('storyStageSceneHtml527'));
  const removedCls = [];
  const fakeClone = { outerHTML: '<div class="sp-stage">STAGE</div>', style: {},
    classList: { remove: (c)=>removedCls.push(c) }, querySelectorAll: (sel)=>[] };
  const fakeStage = { cloneNode: ()=>fakeClone };
  const fakeRoot = { querySelector: (sel)=> sel === '.sp-stage' ? fakeStage : null };
  const savedDoc = global.document;
  global.document = { querySelector: (sel)=> sel === '#story-play-root' ? fakeRoot : null,
    getElementById: ()=>null };
  ok('G3 snapshot 有舞台回 outerHTML', storyStageSceneHtml527().indexOf('sp-stage') >= 0);
  ok('G3 snapshot 剝 sp-mode-choices（v535 P1-2 撕邊唔漏落確認掣）',
    removedCls.indexOf('sp-mode-choices') >= 0);
  global.document = { querySelector: ()=>null };
  ok('G3 snapshot 無舞台回空字串', storyStageSceneHtml527() === '');
  global.document = savedDoc;
}

/* ---- 段九：快照接線（靜態） ---- */
{
  const pick = html.slice(html.indexOf('function pickChoice(choiceId){'), html.indexOf('function pickChoice(choiceId){') + 3000);
  ok('G3 pickChoice 傳 sceneHtml 去確認框', pick.indexOf('sceneHtml: storyStageSceneHtml527()') >= 0);
  const modalFn = extractFn('modal');
  ok('G3 modal() 掛 sceneHtml 做 #mask 底層', modalFn.indexOf('modal-scene527') >= 0 && modalFn.indexOf('opts.sceneHtml') >= 0);
  ok('G3 modal() 開新 modal 先清舊場景底', modalFn.indexOf('querySelectorAll(".modal-scene527")') >= 0);
  const closeFn = extractFn('closeModal');
  ok('G3 closeModal() 清場景底', closeFn.indexOf('modal-scene527') >= 0);
  ok('G3 CSS 有場景底規則（全屏＋遮罩漸變 dim）', html.indexOf('#mask .modal-scene527') >= 0 && html.indexOf('#mask .modal-scene527::after') >= 0);
}

console.log(`\nV527G3 confirm split: ${fails.length ? 'FAIL ' + fails.length : 'ALL PASS'}`);
process.exit(fails.length ? 1 : 0);
