// v527 G4 鎖定／commit／BE 即場警告邏輯測試：抽 storyChoiceConsequence236＋
// rom159WouldLock527 純函數＋stub 跑行為（唔經 DOM／唔經完整 StoryPlay）。
// 用法：node tests/test_g4_lockwarn_logic.js
'use strict';
const fs = require('fs');
const path = require('path');
const INDEX = process.env.G4_INDEX || path.join(__dirname, '..', 'index.html');
const html = fs.readFileSync(INDEX, 'utf8');
let pass = 0, fail = 0;
function ok(name, cond) { if (cond) { pass++; } else { fail++; console.log('FAIL: ' + name); } }

function extractFn(sig) {
  const s = html.indexOf(sig);
  if (s < 0) return null;
  let i = html.indexOf('{', s), d = 0, inS = null, esc = false, k;
  for (k = i; k < html.length; k++) {
    const c = html[k];
    if (inS) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === inS) inS = null; continue; }
    if (c === '"' || c === "'" || c === '`') { inS = c; continue; }
    if (c === '{') d++; else if (c === '}') { d--; if (!d) break; }
  }
  return html.slice(s, k + 1);
}
function extractConst(name) {
  const s = html.indexOf('const ' + name);
  if (s < 0) return null;
  const eq = html.indexOf('=', s);
  let i = html.indexOf('{', eq), j = html.indexOf('[', eq);
  if (j >= 0 && (i < 0 || j < i)) i = j;
  const open = html[i], close = open === '{' ? '}' : ']';
  let d = 0, inS = null, esc = false, k;
  for (k = i; k < html.length; k++) {
    const c = html[k];
    if (inS) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === inS) inS = null; continue; }
    if (c === '"' || c === "'" || c === '`') { inS = c; continue; }
    if (c === open) d++; else if (c === close) { d--; if (!d) break; }
  }
  return 'const ' + name + ' = ' + html.slice(i, k + 1) + ';';
}
function extractScalar(name) {
  const s = html.indexOf('const ' + name);
  if (s < 0) return null;
  const e = html.indexOf(';', s);
  if (e < 0) return null;
  return html.slice(s, e + 1);
}

const CONSTS = ['ROM159_LOCK_REL', 'LOCK_WARN527', 'COMMIT_WARN527', 'BE_WARN527']
  .map(extractScalar)
  .concat([extractConst('ROM159_WOMEN')]);
const FNS = ['relDisplayName', 'scrubRelTokens', 'playerNotes',
  'storyChoiceConsequence236', 'rom159RelKeyWho', 'rom159RelOf', 'rom159WouldLock527']
  .map(n => extractFn('function ' + n + '('));
ok('抽到全部 const', CONSTS.every(Boolean));
ok('抽到全部函數', FNS.every(Boolean));
if (!CONSTS.every(Boolean) || !FNS.every(Boolean)) {
  console.log('TOTAL PASS ' + pass + ' FAIL ' + fail);
  process.exit(1);
}
// esc：storyChoiceConsequence236 嗰個係同檔案作用域嘅 escaper，測試環境自行提供同一寫法
// （測試用 notes 唔含 &<>"，兩邊行為一致）。
const ESC_DEF = 'function esc(s){ return String(s==null?"":s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;"); }';

let S = { flags: {}, story: { rel: {}, done: {} } };
const StoryOC = { getRel: k => Number((S.story.rel || {})[k]) || 0 };
const env = new Function('S', 'StoryOC', 'GIFT_PREFS',
  CONSTS.join('\n') + '\n' + ESC_DEF + '\n' + FNS.join('\n') +
  '\nreturn { storyChoiceConsequence236, rom159WouldLock527 };')
  (S, StoryOC, undefined);

function reset(rel, done, flags) {
  S.flags = flags || {};
  S.story.rel = rel || {};
  S.story.done = done || {};
}
function conseq(nodeId, choice) {
  return env.storyChoiceConsequence236({ id: nodeId }, choice);
}
const LOCK = '再進一步便會鎖定'; /* v535 P1-3：書面語 */
const COMMIT = '一旦正式成為情侶便不能更改'; /* v535 P1-3：書面語 */
const BE = '關係就此結束';

/* ---- A. 警告句原文喺檔入面 ---- */
ok('A 鎖定句原文', html.indexOf(LOCK) >= 0);
ok('A commit 句原文', html.indexOf(COMMIT) >= 0);
ok('A BE 句原文', html.indexOf(BE) >= 0);

/* ---- B. 劇情鎖定預判 ---- */
reset({ rel_hiu: 3 }, {});
ok('B push1 節點 rel 3＋2 衝上 5：有鎖定警告',
  conseq('R_hiu_push1', { label: '幫佢頂住', effects: { stats: { rel_hiu: 2 }, notes: '阿偉企出嚟幫佢頂住。' } }).indexOf(LOCK) >= 0);
reset({ rel_hiu: 3 }, {});
ok('B push1 節點 rel 3＋1 只到 4：無鎖定警告',
  conseq('R_hiu_push1', { label: '幫佢頂住', effects: { stats: { rel_hiu: 1 }, notes: '阿偉企出嚟幫佢頂住。' } }).indexOf(LOCK) < 0);
reset({ rel_hiu: 4 }, { R_hiu_push1: 1 });
ok('B push1 已完成 rel 4＋1：有鎖定警告',
  conseq('R_hiu_push2', { label: '陪佢練', effects: { stats: { rel_hiu: 1 }, notes: '阿偉陪佢練到收工。' } }).indexOf(LOCK) >= 0);
reset({ rel_hiu: 3 }, {});
ok('B meet 節點封頂 3：rel 3＋1 無鎖定警告（分段封頂，唔會升）',
  conseq('R_hiu_meet', { label: '打招呼', effects: { stats: { rel_hiu: 1 }, notes: '阿偉同佢打招呼。' } }).indexOf(LOCK) < 0);
reset({ rel_choi: 4 }, { R_choi_push1: 1 }, { flag_romance_locked: true, romance_locked_who: 'hiu' });
ok('B 已鎖第二個：加分凍結，無鎖定警告',
  conseq('R_choi_push2', { label: '幫佢', effects: { stats: { rel_choi: 1 }, notes: '阿偉幫佢一把。' } }).indexOf(LOCK) < 0);

/* ---- C. commit／BE ---- */
reset({ rel_hiu: 6 }, { R_hiu_crisis: 1 }, { flag_romance_locked: true, romance_locked_who: 'hiu' });
ok('C CMT_hiu_commit：有 commit 警告',
  conseq('CMT_hiu_commit', { label: '向她表明', effects: { flags: ['flag_hiu_commit'], notes: '你向曉晴表明了心意。' } }).indexOf(COMMIT) >= 0);
reset({ rel_lan: 4 }, { R_lan_crisis: 1 }, { flag_romance_locked: true, romance_locked_who: 'lan' });
ok('C R_lan_ending HE（commit 旗＋rel +3）：只出 commit 句，唔疊鎖定句',
  (() => { const c = conseq('R_lan_ending', { label: '講明心意', effects: { flags: ['flag_lan_he', 'flag_lan_commit'], stats: { rel_lan: 3 }, notes: '正式成為情侶。' } }); return c.indexOf(COMMIT) >= 0 && c.indexOf(LOCK) < 0; })());
reset({ rel_choi: 6 }, { R_choi_crisis: 1 });
ok('C R_choi_ending BE：有 BE 警告',
  conseq('R_choi_ending', { label: '分道揚鑣', effects: { flags: ['flag_choi_be'], stats: { rel_choi: -2 }, notes: '兩個人始終沒有行埋那一步。' } }).indexOf(BE) >= 0);
reset({ rel_choi: 5 }, { R_choi_push2: 1 });
ok('C R_choi_crisis 公關切割（flag_choi_deny_romance）：有 BE 警告',
  conseq('R_choi_crisis', { label: '公關切割', effects: { flags: ['flag_choi_deny_romance'], stats: { rel_choi: -2 }, notes: '阿偉公關切割，否認關係，保護事業。' } }).indexOf(BE) >= 0);
reset({ rel_yip: 5 }, { R_yip_push2: 1 });
ok('C R_yip_crisis 認錯（flag_yip_be_route）：有 BE 警告',
  conseq('R_yip_crisis', { label: '認錯', effects: { flags: ['flag_yip_be_route'], stats: { rel_yip: -1 }, notes: '他承認自己一時嘴快。' } }).indexOf(BE) >= 0);
reset({ rel_so: 5 }, { R_so_push2: 1 });
ok('C R_so_crisis 安全（flag_so_played_safe）：有 BE 警告',
  conseq('R_so_crisis', { label: '勸她安全', effects: { flags: ['flag_so_played_safe'], stats: { rel_so: -1 }, notes: '勸她安全。' } }).indexOf(BE) >= 0);
reset({ rel_lan: 4 }, { R_lan_push2: 1 });
ok('C R_lan_crisis 退後（flag_lan_stepback，唔斷線）：無任何 G4 警告',
  (() => { const c = conseq('R_lan_crisis', { label: '勸她為前途著想', effects: { flags: ['flag_lan_stepback'], stats: { rel_lan: -1 }, notes: '阿偉勸她為前途著想。' } }); return c.indexOf(BE) < 0 && c.indexOf(COMMIT) < 0 && c.indexOf(LOCK) < 0; })());

/* ---- D. 無關選項唔受影響 ---- */
reset({}, {});
ok('D N17 原句保留，唔加 G4 警告',
  (() => { const c = conseq('N17', { label: '留低', effects: { notes: '阿偉決定留低。' } }); return c.indexOf('去留決定一旦落定，不可更改。') >= 0 && c.indexOf(LOCK) < 0 && c.indexOf(COMMIT) < 0 && c.indexOf(BE) < 0; })());
reset({}, {});
ok('D 普通選項：無 G4 警告',
  (() => { const c = conseq('N1', { label: '跟班底學動作戲', effects: { stats: { fame: 1 }, notes: '阿偉決定跟班底學動作戲。' } }); return c.indexOf(LOCK) < 0 && c.indexOf(COMMIT) < 0 && c.indexOf(BE) < 0; })());

/* ---- E. rom159WouldLock527 直測 ---- */
reset({ rel_hiu: 4 }, { R_hiu_push1: 1 });
ok('E rel 4＋1：會鎖', env.rom159WouldLock527('rel_hiu', 1, null) === true);
reset({ rel_hiu: 4 }, { R_hiu_push1: 1 });
ok('E rel 4＋0：唔鎖', env.rom159WouldLock527('rel_hiu', 0, null) === false);
reset({ rel_hiu: 5 }, { R_hiu_push1: 1 });
ok('E rel 5 已鎖：唔再警告', env.rom159WouldLock527('rel_hiu', 1, null) === false);
reset({ rel_hiu: 3 }, {});
ok('E 非感情 rel：唔鎖', env.rom159WouldLock527('rel_ho', 1, null) === false);

console.log('TOTAL PASS ' + pass + ' FAIL ' + fail);
process.exit(fail ? 1 : 0);
