/* v20a87 WF5 邏輯測試：觸達修復（巧遇節拍 store 錯配／getFlag alias）＋標籤衍生＋變體覆寫。
   反證行法：WF5_INDEX=~/workspace/linji-work86/index.html node tests/test_wf5_87_logic.js
   → F1/F2/F3/變體段應該 FAIL（v86 冇修復）；預設行 work87 index 應該全 PASS。 */
'use strict';
const fs = require('fs');
const path = require('path');
const INDEX = process.env.WF5_INDEX || path.join(__dirname, '..', 'index.html');
const ROOT = path.join(__dirname, '..');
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
  return html.slice(i, k + 1);
}
function loadPack(f) { return JSON.parse(fs.readFileSync(path.join(ROOT, 'content', f), 'utf8')); }

/* ================= F2：巧遇節拍 store 錯配（ching_after_*／chai_repay） ================= */
(function () {
  const helper = extractFn('function enc87StoryFlag');
  ok('F2 enc87StoryFlag 存在', !!helper);
  const chingSrc = (() => {
    const s = html.indexOf('ENC79_BEATS.ching_tinlok = [');
    if (s < 0) return null;
    let i = html.indexOf('[', s), d = 0, inS = null, esc = false, k;
    for (k = i; k < html.length; k++) {
      const c = html[k];
      if (inS) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === inS) inS = null; continue; }
      if (c === '"' || c === "'") { inS = c; continue; }
      if (c === '[') d++; else if (c === ']') { d--; if (!d) break; }
    }
    return html.slice(i, k + 1);
  })();
  ok('F2 ching beats 抽到', !!chingSrc);
  if (!helper || !chingSrc) return;
  const doneSet = new Set(['N15']);
  const sandbox = {
    S: { flags: {}, story: { flags: { flag_vocal_train: 1 }, done: { N15: true } } },
    enc83NodeDone: (id) => doneSet.has(id),
    enc79TierOf: (fav) => (fav >= 70 ? 4 : 0),
  };
  const beats = new Function('S', 'enc83NodeDone', 'enc79TierOf',
    helper + '\nreturn ' + chingSrc + ';')(sandbox.S, sandbox.enc83NodeDone, sandbox.enc79TierOf);
  const byId = {}; beats.forEach(b => byId[b.id] = b);
  const st = { fav: 30 };
  /* N15 揀苦練（flag 只入 story.flags——真實 play 嘅寫入 store）→ after_train 要開 */
  ok('F2 after_train：story.flags 有 flag_vocal_train → 開', byId.ching_after_train.when(st) === true);
  ok('F2 after_polish：冇 polish 旗 → 唔開', byId.ching_after_polish.when(st) === false);
  /* 旗喺 S.flags（舊存檔／其他寫入路）都要開（雙 store 兼容） */
  sandbox.S.story.flags = {}; sandbox.S.flags = { flag_vocal_polish: 1 };
  ok('F2 after_polish：S.flags 有旗 → 開', byId.ching_after_polish.when(st) === true);
  ok('F2 after_train：兩邊都冇旗 → 唔開', byId.ching_after_train.when(st) === false);
  /* N15 未完成 → 點都唔開 */
  doneSet.delete('N15'); sandbox.S.story.flags = { flag_vocal_train: 1 };
  ok('F2 after_train：N15 未 done → 唔開', byId.ching_after_train.when(st) === false);
})();

/* ================= F1：StoryOC.getFlag alias ================= */
(function () {
  const src = extractFn('function getFlag(');
  ok('F1 getFlag 抽到', !!src);
  if (!src) return;
  ok('F1 getFlag 含 alias 修復', src.indexOf('前綴 alias') >= 0);
  const st = { flags: { choi_honest: true }, routes: { route_tv: true } };
  const S = { flags: {} };
  const getFlag = new Function('ensure', 'S', 'return ' + src + ';')(() => st, S);
  ok('F1 裸名 choi_honest 接通 flag_choi_honest', getFlag('flag_choi_honest') === true);
  ok('F1 本名 choi_honest 照開', getFlag('choi_honest') === true);
  ok('F1 未有嘅旗唔好誤開', getFlag('flag_choi_spin') === false);
  ok('F1 route_tv 照舊', getFlag('route_tv') === true);
  st.flags = { flag_tang_open: 1 };
  ok('F1 反向：flag_ 旗接通裸名查詢', getFlag('tang_open') === true);
})();

/* ================= F3：標籤衍生（v525 B3 重寫） ================= */
/* v525 B3 P1-29：spPlayerMeta／soft 路徑全部改行 storyHeaderFact525 單一來源——
   分類由 id 定死（N*／closeup39／F4_／G4_＝主線；R_／CMT_＝感情線·女角名；A_＝人物線），
   時間＝實際播放日期（START＋S.dayIndex）。eraTag／when／seed／calendar／playerMeta 一律唔再影響頁首；
   舊 helper（spSoftLane／spSoftSeasonChar／spSoftSeasonLine／dualMeetChromePrefersSeed）已刪；
   F3d 強制播短路問題隨舊函數一併消失（新函數根本無短路分支）。 */
(function () {
  const names = ['storyHeaderFact525(node, pack, label)', 'spPlayerMeta_softSeasonFrom(node, src)', 'spPlayerMeta(node, pack, label)', 'spPlayerMeta_softSeasonSelfCheck()'];
  const srcs = names.map(n => extractFn('function ' + n));
  const girl = extractConst('STORY_HEADER_GIRL525');
  ok('F3 標籤函數齊', srcs.every(Boolean) && !!girl);
  const shift = extractFn('function years66ShiftYear');
  ok('F3 years66ShiftYear 抽到', !!shift);
  if (!srcs.every(Boolean) || !shift || !girl) return;
  const S = { dayIndex: 0 };
  const env = new Function('START', 'S', 'BehaviorGate',
    'const YEARS66_SHIFT = 2, YEARS66_OLD_MIN = 1988, YEARS66_OLD_MAX = 1992;\n' +
    shift + '\nconst STORY_HEADER_GIRL525 = ' + girl + ';\n' + srcs.join('\n') +
    '\nreturn { spPlayerMeta, spPlayerMeta_softSeasonFrom, spPlayerMeta_softSeasonSelfCheck };'
  )({ y: 1990, m: 1, d: 1 }, S, { featureFlag_softBehaviorGatePreview: () => false });
  const LIVE = (node) => env.spPlayerMeta(node, null, null);
  const SOFT = (node) => env.spPlayerMeta_softSeasonFrom(node, {});
  /* LIVE：分類＋實際日期（dayIndex 0 → 1990 年 1 月），唔讀 eraTag／when */
  ok('F3 LIVE N10 = 主線 · 1990 年 1 月', LIVE({ id: 'N10', eraTag: 'era_1989_winter_pressure', when: '1991冬' }) === '主線 · 1990 年 1 月');
  ok('F3 LIVE N16 = 主線 · 1990 年 1 月', LIVE({ id: 'N16', eraTag: 'era_1990_winter_newyear', when: '1992冬' }) === '主線 · 1990 年 1 月');
  ok('F3 LIVE N7 = 主線 · 1990 年 1 月', LIVE({ id: 'N7', eraTag: 'era_1989_summer_action', when: '1991夏' }) === '主線 · 1990 年 1 月');
  ok('F3 LIVE N1 = 主線 · 1990 年 1 月', LIVE({ id: 'N1' }) === '主線 · 1990 年 1 月');
  ok('F3 LIVE closeup39 = 主線 · 1990 年 1 月', LIVE({ id: 'closeup39' }) === '主線 · 1990 年 1 月');
  ok('F3 LIVE R_hiu_push1 = 感情線 · 林曉晴 · 1990 年 1 月', LIVE({ id: 'R_hiu_push1' }) === '感情線 · 林曉晴 · 1990 年 1 月');
  ok('F3 LIVE R_choi_meet = 感情線 · 周采兒 · 1990 年 1 月', LIVE({ id: 'R_choi_meet' }) === '感情線 · 周采兒 · 1990 年 1 月');
  ok('F3 LIVE CMT_lan_commit = 感情線 · 藍若曦 · 1990 年 1 月', LIVE({ id: 'CMT_lan_commit' }) === '感情線 · 藍若曦 · 1990 年 1 月');
  ok('F3 LIVE A_tsijun_crisis = 人物線 · 1990 年 1 月', LIVE({ id: 'A_tsijun_crisis' }) === '人物線 · 1990 年 1 月');
  ok('F3 LIVE F4_stay_mind = 主線 · 1990 年 1 月', LIVE({ id: 'F4_stay_mind' }) === '主線 · 1990 年 1 月');
  /* LIVE：日期跟 dayIndex 走（N14 同屏矛盾嗰日 1992-06-02＝day 883；d744 R_hiu_push1＝1992-01-15） */
  S.dayIndex = 883;
  ok('F3 LIVE N14 day883 = 主線 · 1992 年 6 月（唔係 eraTag 1992春）', LIVE({ id: 'N14', eraTag: 'era_1990_spring_music', when: '1990夏末' }) === '主線 · 1992 年 6 月');
  ok('F3 LIVE R_hiu_push1 day883 = 感情線 · 林曉晴 · 1992 年 6 月', LIVE({ id: 'R_hiu_push1' }) === '感情線 · 林曉晴 · 1992 年 6 月');
  S.dayIndex = 744;
  ok('F3 LIVE R_hiu_push1 day744 = 感情線 · 林曉晴 · 1992 年 1 月', LIVE({ id: 'R_hiu_push1' }) === '感情線 · 林曉晴 · 1992 年 1 月');
  S.dayIndex = 0;
  /* soft：同一事實來源，seed／calendar／playerMeta 唔再影響 */
  ok('F3 soft N10 = 主線 · 1990 年 1 月', SOFT({ id: 'N10', when: '1991冬', eraTag: 'era_1989_winter_pressure' }) === '主線 · 1990 年 1 月');
  ok('F3 soft R_choi_meet seed 春都係實際日期', env.spPlayerMeta_softSeasonFrom({ id: 'R_choi_meet', playerMeta: '主線 · 1988夏' }, { seedSeason: 'spring', preferSeedSeason: true }) === '感情線 · 周采兒 · 1990 年 1 月');
  /* 內置 selfCheck：零失敗 */
  const chk = env.spPlayerMeta_softSeasonSelfCheck();
  ok('F3 selfCheck 全過（fails: ' + (chk.fails || []).join(',') + '）', chk.ok && (chk.fails || []).length === 0);
})();


/* ================= 變體覆寫 ================= */
(function () {
  const ovSrc = extractConst('WF5_VARIANT_OVERRIDES87');
  const fnSrc = extractFn('function applyVariantWf5Overrides87');
  ok('變體 覆寫表存在', !!ovSrc);
  ok('變體 apply 函數存在', !!fnSrc);
  if (!ovSrc || !fnSrc) return;
  const applyVariantWf5Overrides87 = new Function('var WF5_VARIANT_OVERRIDES87 = ' + ovSrc + ';\n' + fnSrc + '\nreturn applyVariantWf5Overrides87;')();
  const OV_KEYS = Object.keys(eval('(' + ovSrc + ')'));
  const files = ['MOCK_STORY_DUAL_MEET_THICKEN_SOFT_v1.json']; /* v20a358：兩個 DengLine mock 已刪，WF5 只剩 DualMeet 兩節 */
  const orig = files.map(loadPack);
  const work = JSON.parse(JSON.stringify(orig));
  const applied = applyVariantWf5Overrides87(work[0]);
  ok('變體 套用節點數 = 2（v20a358：R_tang_* 四節已刪，只剩 hiu／choi）', applied === 2);
  const nodesOf = (packs) => packs.flatMap(p => [].concat(p.beats || [], p.nodes || [])).filter(n => n && n.id && Array.isArray(n.beats));
  const before = nodesOf(orig), after = nodesOf(work);
  const CANTO = ['嘅', '喺', '唔', '佢', '哋', '咗', '冇', '畀', '嚟', '㗎', '嗰', '呢', '先', '返', '埋', '攞', '睇', '講'];
  const density = (ns) => { let tot = 0, hit = 0; for (const n of ns) { const t = JSON.stringify(n.beats) + (n.synopsis || ''); tot += t.length; for (const c of CANTO) hit += t.split(c).length - 1; } return hit / Math.max(1, tot); };
  ok('變體 廣東話標記密度顯著上升（' + density(before).toFixed(4) + ' → ' + density(after).toFixed(4) + '）', density(after) > density(before) * 3);
  const byId = {}; after.forEach(n => byId[n.id] = n);
  const byId0 = {}; before.forEach(n => byId0[n.id] = n);
  /* 結構不變量：beat 數／行數／speaker／choice id+flags+stats／chrome／playerMeta／openConditions 逐一冇郁 */
  let structOk = true;
  for (const id of OV_KEYS) {
    const a = byId0[id], b = byId[id];
    if (!a || !b) { structOk = false; break; }
    if (a.beats.length !== b.beats.length) structOk = false;
    a.beats.forEach((bt, i) => { if (bt.speaker !== b.beats[i].speaker || bt.lines.length !== b.beats[i].lines.length) structOk = false; });
    if (JSON.stringify((a.choices || []).map(c => [c.id, (c.effects || {}).flags, (c.effects || {}).stats])) !==
        JSON.stringify((b.choices || []).map(c => [c.id, (c.effects || {}).flags, (c.effects || {}).stats]))) structOk = false;
    if (a.playerMeta !== b.playerMeta || a.chromeSeason !== b.chromeSeason) structOk = false;
    if (JSON.stringify(a.openConditions || null) !== JSON.stringify(b.openConditions || null)) structOk = false;
  }
  ok('變體 結構不變量全保', structOk);
  /* v20a358：鄧麗萍 soft 層全刪——WF5 表冇任何 R_tang_* 條目，只留 hiu／choi */
  ok('變體 WF5 表冇 R_tang_ending（v20a152）', !('R_tang_ending' in eval('(' + ovSrc + ')')));
  ok('變體 WF5 表冇鄧麗萍業務節點（v20a358 全刪）', ['R_tang_meet', 'R_tang_push1', 'R_tang_push2', 'R_tang_crisis'].every(k => !(k in eval('(' + ovSrc + ')'))));
  ok('變體 WF5 表留返 hiu／choi', ['R_hiu_meet', 'R_choi_meet'].every(k => k in eval('(' + ovSrc + ')')));
  /* 禁詞（DualMeet 覆寫後口徑） */
  const dualAll = JSON.stringify([byId.R_hiu_meet, byId.R_choi_meet]);
  for (const b of ['關海媚', '陳淑芬', '施南生', 'Ho哥', 'nextHint']) ok('變體 雙線冇禁詞「' + b + '」', dualAll.indexOf(b) < 0);
  /* 采兒 meet：週刊正字＋M33 口徑 */
  const choi = byId.R_choi_meet, choiVis = JSON.stringify({ t: choi.title, s: choi.setting, y: choi.synopsis, b: choi.beats });
  ok('變體 采兒 meet 用《星訊週刊》', choiVis.indexOf('《星訊週刊》') >= 0);
  ok('變體 采兒 meet 玩家可見文本冇簡體「周刊」', choiVis.indexOf('周刊') < 0);
  ok('變體 采兒 meet 有 M33 口徑（唔害人／獨家）', choiVis.indexOf('唔害人') >= 0 && choiVis.indexOf('獨家') >= 0);
})();

/* ================= N6 閘 + verify37 fixture ================= */
(function () {
  const gate = eval('(' + extractConst('STORY_GATE_3Y') + ')');
  ok('N6 閘 = route_tv + weekMin 15', gate.N6 && gate.N6.route === 'route_tv' && gate.N6.weekMin === 15);
  const main = loadPack('story_detail_n1_to_n17.json');
  const c1 = main.nodes.find(n => n.id === 'N1');
  ok('N1_a 寫 route_tv（N6 有生產者）', c1.choices.some(c => ((c.effects || {}).flags || []).indexOf('route_tv') >= 0));
  const v37 = fs.readFileSync(path.join(ROOT, 'tests', 'test_verify37_logic.js'), 'utf8');
  ok('verify37 fixture 已改 route_tv', v37.indexOf('routes: { route_tv: true }') >= 0 && v37.indexOf('routes: { tv: true }') < 0);
})();

console.log('test_wf5_87_logic: PASS ' + pass + ' / FAIL ' + fail + '（index: ' + INDEX + '）');
process.exit(fail ? 1 : 0);
