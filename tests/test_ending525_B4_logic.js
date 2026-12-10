// v525 B4 無選項流程＋debug 字串・邏輯／靜態測試：
// 1. finishEmptyNode525 單一完成流程——skipToChoices（「跳過這節」）、render 入口防禦
//    （advance 播完入選項屏後即由防禦接手，玩家面唔見選項屏）、finish-empty 舊 handler
//    三處共用；N17_epi 經 ending410AfterEpi410 直入結局，唔經結算；其餘經 showResult 無選項版。
// 2. showResult 無選項版——「《標題》——這一節完了。」＋真影響（如有）＋下一節提示；
//    唔出「你的選擇」「選擇已記下」／進度數字；fake label 係內部 id __empty525__，永不顯示。
// 3. playerNotes 最後防線——「無選項」「標記完成」「遊戲期外」「將直接標記完成」一律過濾；
//    真 notes（包括 rel_ 翻譯）保留；applyChoice 空參數唔再回「無選項」notes。
// 4. 靜態：紙面 fallback、modal 第二粒掣、舊 fake label「（無選項）」全部消失；
//    「跳至選項」喺無選項節點改「跳過這節」（有選項節點保留原名）。
// 用法：node tests/test_ending525_B4_logic.js [path-to-index.html]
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
function blockBetween(start, end){
  const i = html.indexOf(start);
  if(i < 0) return '';
  const j = html.indexOf(end, i);
  return j > i ? html.slice(i, j) : '';
}

/* ---- (1) finishEmptyNode525：定義＋四處共用 ---- */
const fin = extractFn('finishEmptyNode525');
ok('1：finishEmptyNode525 已定義', fin.length > 0);
ok('1：N17_epi 經 ending410AfterEpi410 直入結局', fin.indexOf('ending410AfterEpi410') >= 0 && fin.indexOf('node.id==="N17_epi"') >= 0);
ok('1：其餘經 applyChoice＋showResult 無選項版', fin.indexOf('StoryOC.applyChoice(node, fake)') >= 0 && fin.indexOf('showResult(node, fake, result)') >= 0);
ok('1：fake label 係內部 id，永不顯示', fin.indexOf('label:"__empty525__"') >= 0 && fin.indexOf('（無選項）') < 0);
ok('1：完成後清 _sess', fin.indexOf('_sess = null') >= 0);
ok('1：無確認（得一個出口、無實質抉擇）', fin.indexOf('confirmChoice236') < 0);
const adv = extractFn('advance');
ok('1：advance 保持原形（唔直呼 finish，text125_logic eval 安全）', adv.indexOf('finishEmptyNode525()') < 0 && adv.indexOf('_sess.mode = "choices"') >= 0);
ok('1：advance 播完入選項屏後由 render 防禦接手完成', adv.indexOf('render()') >= 0);
const skip = extractFn('skipToChoices');
ok('1：skipToChoices 無選項直入 finish', skip.indexOf('finishEmptyNode525()') >= 0);
const render = blockBetween('  function render(){', '  function playOpenPicker(){');
ok('1：render 入口防禦空 choices 直入 finish', render.indexOf('finishEmptyNode525()') >= 0 && render.indexOf('_sess.mode==="choices"') >= 0);
ok('1：finish-empty 舊 handler 行單一流程', html.indexOf('act==="finish-empty"') >= 0 && blockBetween('act==="finish-empty"', '});').indexOf('finishEmptyNode525()') >= 0);

/* ---- (2) showResult 無選項版 ---- */
const sr = extractFn('showResult');
ok('2：showResult 簽名唔郁（guidance34／verify37 釘住三參）', sr.indexOf('function showResult(node, choice, result){') >= 0);
ok('2：無選項版標題「《標題》——這一節完了。」', sr.indexOf('這一節完了') >= 0);
ok('2：無選項版行先出，唔出「你的選擇」', sr.indexOf('這一節完了') < sr.indexOf('<p>你的選擇'));
ok('2：無選項版真影響先出 list（無 notes 就唔出 list）', sr.indexOf('notes.length ? `<p class="sp-impact492">') >= 0);
ok('2：無選項版憑 __empty525__ 內部 label 識別', sr.indexOf('choice.label === "__empty525__"') >= 0);
ok('2：有選項版「你的選擇」保留（v526 E8 D2-7：系統味 fallback「選擇已記下」已刪，有選項版同無選項版看齊，零 notes 唔出 list）', sr.indexOf('<p>你的選擇') >= 0 && sr.indexOf('選擇已記下') < 0);
ok('2：有選項版零 notes 唔出影響 list（兩版皆以 notes.length 把關）', (sr.split('notes.length ? `<p class="sp-impact492">').length - 1) === 2);

/* ---- (3) playerNotes 防線（邏輯） ---- */
eval(extractFn('relDisplayName'));
eval(extractFn('scrubRelTokens'));
eval(extractFn('playerNotes'));
ok('3：過濾「無選項」', JSON.stringify(playerNotes({ notes: ['無選項'] })) === '[]');
ok('3：過濾紙面舊句', JSON.stringify(playerNotes({ notes: ['（無選項 — 將直接標記完成）'] })) === '[]');
ok('3：過濾期外開發說明', JSON.stringify(playerNotes({ notes: ['遊戲期外，結局文案交代'] })) === '[]');
ok('3：過濾「標記完成」', JSON.stringify(playerNotes({ notes: ['標記完成'] })) === '[]');
ok('3：真 notes 保留', JSON.stringify(playerNotes({ notes: ['業內信用提升'] })) === '["業內信用提升"]');
ok('3：rel_ 翻譯保留', JSON.stringify(playerNotes({ notes: ['rel_hiu +3'] })) === '["同林曉晴的人情 +3"]');
ok('3：applyChoice 空參數唔再回「無選項」notes', html.indexOf('notes:["無選項"]') < 0);

/* ---- (4) 靜態：舊字串消失＋掣改名 ---- */
ok('4：紙面 fallback 全句消失', html.indexOf('（無選項 — 將直接標記完成）') < 0);
ok('4：舊 fake label「（無選項）」消失', html.indexOf('（無選項）') < 0);
ok('4：modal 舊掣 label 消失', html.indexOf('label:"完成這一節"') < 0);
ok('4：紙面舊掣 markup 消失', html.indexOf('data-sp="finish-empty"') < 0);
ok('4：無選項節點「跳過這節」', html.indexOf('"跳過這節"') >= 0);
ok('4：有選項節點「跳至選項」保留', render.indexOf('"跳至選項"') >= 0);
ok('4：ending410AfterEpi410 共用 __empty525__ 內部 id', blockBetween('function ending410AfterEpi410(node){', 'function ending410ResolvePresent410').indexOf('label:"__empty525__"') >= 0);

if(fails.length){ console.log('\nFAILURES: ' + fails.length); process.exit(1); }
console.log('\nALL PASS');
