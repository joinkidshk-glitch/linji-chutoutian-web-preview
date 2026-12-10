/* v525 B3 P1-29 劇情頁首事實：storyHeaderFact525 單一來源＋CMT 1994 豁免＋載入層剝絕對時間。
   用法：node tests/test_story_header525_logic.js [path-to-index.html]
   - 頁首分類由 id 定死（N系／closeup39／F4_／G4_＝主線；R_／CMT_＝感情線·女角名；A_＝人物線），
     時間＝實際播放日期（START＋S.dayIndex），eraTag／when 永不直出，零 1993/1994 標籤。
   - CMT_lan/xu/yip/so 寫 1992（顯示年）：無豁免行 years66Walk → 1994秋（反證）；有豁免 → 1992秋。
   - 載入層 stripper：18 節點 24 處絕對年月季節前綴剝走，closeup39「約第 39 週」→「入秋之後」，
     N6F「第15週起」→「四月上旬起」；content JSON 唔郁。 */
'use strict';
const fs = require('fs');
const path = require('path');
const htmlPath = process.argv[2] || path.join(__dirname, '..', 'index.html');
const html = fs.readFileSync(htmlPath, 'utf8');
const rootDir = path.dirname(htmlPath);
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
  const semi = html.indexOf(';', eq);
  let i = html.indexOf('{', eq), j = html.indexOf('[', eq);
  if ((i < 0 || i > semi) && (j < 0 || j > semi)) return html.slice(s, semi + 1);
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
/* COMMIT48_NODES：const 字面＋其後四個賦值（CMT_lan/xu/yip/so）逐個抽。 */
function extractCommit48() {
  const parts = [extractConst('COMMIT48_NODES')];
  for (const id of ['CMT_lan_commit', 'CMT_xu_commit', 'CMT_yip_commit', 'CMT_so_commit']) {
    const sig = 'COMMIT48_NODES.' + id + ' = {';
    const s = html.indexOf(sig);
    if (s < 0) return null;
    let i = html.indexOf('{', s), d = 0, inS = null, esc = false, k;
    for (k = i; k < html.length; k++) {
      const c = html[k];
      if (inS) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === inS) inS = null; continue; }
      if (c === '"' || c === "'" || c === '`') { inS = c; continue; }
      if (c === '{') d++; else if (c === '}') { d--; if (!d) break; }
    }
    parts.push('COMMIT48_NODES.' + id + ' = ' + html.slice(i, k + 1) + ';');
  }
  return parts.join('\n');
}

const START = { y: 1990, m: 1, d: 1 };
let S = { dayIndex: 0 };
var BehaviorGate = { featureFlag_softBehaviorGatePreview: function () { return false; } };
eval([
  extractConst('YEARS66_SHIFT'), extractConst('YEARS66_OLD_MIN'), extractConst('YEARS66_TOKEN_RE'),
  extractConst('YEARS66_SKIP_KEYS'), extractConst('YEARS66_YEAR_KEYS'),
  extractFn('function years66ShiftYear'), extractFn('function years66ShiftText'), extractFn('function years66Walk'),
  extractConst('STORY_HEADER_GIRL525'), extractFn('function storyHeaderFact525'),
  extractFn('function spPlayerMeta_softSeasonFrom(node, src)'), extractFn('function spPlayerMeta_softSeason(node, pack, label)'),
  extractFn('function spPlayerMeta_softSeasonSelfCheck'), extractFn('function spPlayerMeta(node, pack, label)'),
  extractFn('function commit48YearExempt525'), extractFn('function storyHeaderTimeStrip525'),
  extractCommit48(),
  'globalThis.__B3_COMMIT48 = COMMIT48_NODES;',
  'globalThis.__B3 = { storyHeaderFact525, spPlayerMeta, spPlayerMeta_softSeasonFrom, spPlayerMeta_softSeason, spPlayerMeta_softSeasonSelfCheck, storyHeaderTimeStrip525, years66Walk };',
].join('\n'));
const { storyHeaderFact525, spPlayerMeta, spPlayerMeta_softSeasonFrom, spPlayerMeta_softSeasonSelfCheck, storyHeaderTimeStrip525, years66Walk } = globalThis.__B3;

/* ---- (1) 頁首分類＋實際日期：全庫 92＋8 節點 ---- */
function loadPack(name) {
  return JSON.parse(fs.readFileSync(path.join(rootDir, 'content', name), 'utf8'));
}
const mainPack = loadPack('story_detail_n1_to_n17.json');
const rom1 = loadPack('story_detail_romance_vera_hiu_choi.json');
const rom2 = loadPack('story_detail_romance_lan_xu.json');
const rom3 = loadPack('story_detail_romance_yip_so.json');
const rival = loadPack('story_detail_rival_mentor.json');
const packNodes = []
  .concat(mainPack.nodes || []).concat(rom1.nodes || []).concat(rom2.nodes || [])
  .concat(rom3.nodes || []).concat(rival.nodes || []);
ok('全庫 pack 節點數＝92（剔 stub 前 93，含 R_tang_meet_stub）', packNodes.length === 93);
const live = packNodes.filter(n => n.id !== 'R_tang_meet_stub');
ok('live 節點數＝92', live.length === 92);

const GIRL = { hiu: '林曉晴', choi: '周采兒', lan: '藍若曦', xu: '徐寶珊', yip: '葉敏芝', so: '蘇芷茵' };
S.dayIndex = 0;
let laneCount = { '主線': 0, '感情線': 0, '人物線': 0 };
let badLane = [];
live.forEach(n => {
  const f = storyHeaderFact525(n);
  const id = n.id;
  let want;
  if (/^R_/.test(id)) {
    const g = GIRL[id.split('_')[1]];
    want = g ? ('感情線 · ' + g) : '感情線';
  } else if (/^A_/.test(id)) want = '人物線';
  else want = '主線';
  if (f.lane !== want) badLane.push(id + ':' + f.lane + ' want ' + want);
  if (f.lane === '主線') laneCount['主線']++;
  else if (f.lane === '人物線') laneCount['人物線']++;
  else laneCount['感情線']++;
  if (f.line !== f.lane + ' · 1990 年 1 月') badLane.push(id + ':line=' + f.line);
  if (/era_|1988|1993|1994/.test(f.line)) badLane.push(id + ':leak=' + f.line);
});
ok('92 節點分類全對（主線 22／感情 30／人物 40）',
  laneCount['主線'] === 22 && laneCount['感情線'] === 30 && laneCount['人物線'] === 40);
if (badLane.length) console.log('   badLane:', badLane.slice(0, 8).join(' | '));
ok('92 節點頁首零 eraTag／1993／1994 洩漏', badLane.length === 0);

/* 內嵌 8 節點：CHOICE47 2 個＋COMMIT48 6 個 */
['F4_stay_mind', 'G4_family_job'].forEach(id => {
  ok(id + '＝主線', storyHeaderFact525({ id }).lane === '主線');
});
Object.keys(GIRL).forEach(g => {
  ok('CMT_' + g + '＝感情線 · ' + GIRL[g],
    storyHeaderFact525({ id: 'CMT_' + g + '_commit' }).lane === '感情線 · ' + GIRL[g]);
});
ok('R_tang_meet_stub 無名只出「感情線」', storyHeaderFact525({ id: 'R_tang_meet_stub' }).lane === '感情線');

/* 實際日期跟 dayIndex 走，唔跟 eraTag／when */
S.dayIndex = 883; /* 1992-06-02：N14 同屏矛盾嗰日 */
ok('N14 day883＝主線 · 1992 年 6 月（唔係 eraTag 1992春）',
  spPlayerMeta({ id: 'N14', eraTag: 'era_1990_spring_music', when: '1990夏末' }) === '主線 · 1992 年 6 月');
ok('R_hiu_push1 day883＝感情線 · 林曉晴 · 1992 年 6 月（遲播一樣真日期）',
  spPlayerMeta({ id: 'R_hiu_push1', eraTag: 'era_1988_autumn', when: '1990秋' }) === '感情線 · 林曉晴 · 1992 年 6 月');
S.dayIndex = 744; /* 1992-01-15：d744 R_hiu_push1 舊標「主線・1990秋」 */
ok('R_hiu_push1 day744＝感情線 · 林曉晴 · 1992 年 1 月',
  spPlayerMeta({ id: 'R_hiu_push1' }) === '感情線 · 林曉晴 · 1992 年 1 月');
S.dayIndex = 0;
ok('N1 day0＝主線 · 1990 年 1 月', spPlayerMeta({ id: 'N1' }) === '主線 · 1990 年 1 月');
ok('soft 路徑同 live 一致（seed／calendar 唔再影響）',
  spPlayerMeta_softSeasonFrom({ id: 'R_choi_meet', playerMeta: '主線 · 1988夏' }, { seedSeason: 'spring', preferSeedSeason: true }) === '感情線 · 周采兒 · 1990 年 1 月');
ok('soft 路徑 N5＝主線 · 1990 年 1 月',
  spPlayerMeta_softSeasonFrom({ id: 'N5', playerMeta: '主線 · 1988夏' }, { calendarSeason: 'autumn', preferSeedSeason: true }) === '主線 · 1990 年 1 月');
const chk = spPlayerMeta_softSeasonSelfCheck();
ok('內置 selfCheck 全過（fails: ' + (chk.fails || []).join(',') + ')', chk.ok);

/* ---- (2) CMT 1994：反證＋豁免 ---- */
function freshCommit48() { return JSON.parse(JSON.stringify(globalThis.__B3_COMMIT48)); }
/* 豁免函數讀全域 COMMIT48_NODES：用 new Function 將 fresh copy 以參數傳入，唔改全域。 */
const exemptOn = new Function('COMMIT48_NODES', extractFn('function commit48YearExempt525') + '\ncommit48YearExempt525();');
{
  const bare = freshCommit48();
  years66Walk(bare, null);
  ok('反證：無豁免 walk 後 CMT_lan when＝1994秋起', bare.CMT_lan_commit.when === '1994秋起');
  ok('反證：無豁免 walk 後 CMT_xu／yip／so setting 全部 1994 年秋',
    bare.CMT_xu_commit.setting.indexOf('1994 年秋') >= 0 &&
    bare.CMT_yip_commit.setting.indexOf('1994 年秋') >= 0 &&
    bare.CMT_so_commit.setting.indexOf('1994 年秋') >= 0);
  ok('反證：無豁免 walk 後 CMT_lan 首句旁白 1994 年秋',
    bare.CMT_lan_commit.beats[0].text.indexOf('1994 年秋') === 0);
  ok('對照：無豁免 walk 後 CMT_hiu／choi 正確變 1992秋起',
    bare.CMT_hiu_commit.when === '1992秋起' && bare.CMT_choi_commit.when === '1992秋起');
}
{
  const fixed = freshCommit48();
  exemptOn(fixed);
  years66Walk(fixed, null);
  ok('豁免：walk 後 CMT_lan when＝1992秋起', fixed.CMT_lan_commit.when === '1992秋起');
  ok('豁免：walk 後四線 setting／首句旁白全部 1992 年秋',
    ['CMT_lan_commit', 'CMT_xu_commit', 'CMT_yip_commit', 'CMT_so_commit'].every(id =>
      fixed[id].setting.indexOf('1992 年秋') >= 0 &&
      fixed[id].beats[0].text.indexOf('1992 年秋') === 0));
  ok('豁免：walk 後 CMT_hiu／choi 仍正確變 1992秋起',
    fixed.CMT_hiu_commit.when === '1992秋起' && fixed.CMT_choi_commit.when === '1992秋起');
  ok('豁免：四線 when 唔再有 1994', ['CMT_lan_commit', 'CMT_xu_commit', 'CMT_yip_commit', 'CMT_so_commit']
    .every(id => fixed[id].when.indexOf('1994') < 0));
  // 冪等：再行一次豁免＋walk，唔會變 1990／1996
  exemptOn(fixed);
  years66Walk(fixed, null);
  ok('冪等：覆跑豁免＋walk，CMT_lan 仍 1992秋起', fixed.CMT_lan_commit.when === '1992秋起');
}

/* ---- (3) 載入層 stripper：18 節點 24 處 ---- */
function stripCopy(pack) {
  const c = JSON.parse(JSON.stringify(pack));
  years66Walk(c, null); /* 模擬 refresh：先 walk 成 display 年 */
  storyHeaderTimeStrip525([c]);
  return c;
}
const stripped = stripCopy(mainPack);
const byId = {};
stripped.nodes.forEach(n => { byId[n.id] = n; });
const STRIP18 = ['N2', 'N3', 'N4', 'N5', 'N7', 'N8', 'N9', 'N10', 'N11', 'N12', 'N13', 'N14', 'N15', 'N16', 'N17', 'N17_epi', 'N18', 'N19'];
ok('18 節點全部在位', STRIP18.every(id => !!byId[id]));
/* 逐點核對剝後文意 */
ok('N2 首句旁白剝成年份，餘句照讀',
  byId.N2.beats[0].lines[0].indexOf('下午。阿偉剛做完第三次基礎通告') === 0);
ok('N3 首句旁白＝星河片場廠景。燈光大亮',
  byId.N3.beats[0].lines[0].indexOf('星河片場廠景。燈光大亮') === 0);
ok('N5 首句旁白＝片場休息角。秋日午後',
  byId.N5.beats[0].lines[0].indexOf('片場休息角。秋日午後') === 0);
ok('N14 setting 刪年月留地點＋描述',
  byId.N14.setting === '天星音樂大堂；樂壇頒獎禮前哨戰，緋聞滿天飛');
ok('N14 第 5 beat 剝成年份',
  byId.N14.beats[4].lines[0].indexOf('天星音樂大堂。橫額、花牌、人頭湧湧') === 0);
ok('N16 setting＝紅棉影業片場；賀歲片趕在年初一上映，飛紙仔滿天飛',
  byId.N16.setting === '紅棉影業片場；賀歲片趕在年初一上映，飛紙仔滿天飛');
ok('N13 setting 刪年月留「收視戰打到第三年」',
  byId.N13.setting === '電視台附近高爾夫球會所；收視戰打到第三年，挖角潮去到尾水');
ok('N12 setting＝維港電影動作片片場；武打片熱潮，高危鏡頭一個接一個',
  byId.N12.setting === '維港電影動作片片場；武打片熱潮，高危鏡頭一個接一個');
ok('N17 setting＝星河電視台會議室；冬台慶剛剛完，彩紙還在走廊，來不及清掃',
  byId.N17.setting === '星河電視台會議室；冬台慶剛剛完，彩紙還在走廊，來不及清掃');
ok('N17 synopsis 剝成年份，由「頒獎禮之後那晚」起',
  byId.N17.synopsis.indexOf('頒獎禮之後那晚，星河電視台會議室') === 0);
ok('N17_epi setting＝屋企飯枱；埋單之後', byId.N17_epi.setting === '屋企飯枱；埋單之後');
ok('N18 首句旁白保留「年尾。」',
  byId.N18.beats[0].lines[0].indexOf('年尾。中環何生事務所') === 0);
ok('N19 第 2 beat 剝成年份',
  byId.N19.beats[1].lines[0].indexOf('獅子山製片廠棚。一套賭王片爆紅之後') === 0);
ok('N10 第 7 beat 保留「年尾清貨期。」',
  byId.N10.beats[6].lines[0].indexOf('年尾清貨期。海港台附近那間老式酒廊') === 0);
/* closeup39＋N6F */
ok('closeup39 synopsis＝入秋之後，正是阿偉接到第一張配角通告',
  byId.closeup39.synopsis.indexOf('入秋之後，正是阿偉接到第一張配角通告的那陣子') === 0);
ok('closeup39 playerHint＝入秋之後，片場那邊有一場近鏡等著阿偉。',
  byId.closeup39.playerHint === '入秋之後，片場那邊有一場近鏡等著阿偉。');
ok('closeup39 首句旁白同 synopsis 一致改曆法',
  byId.closeup39.beats[0].lines[0].indexOf('入秋之後，正是阿偉接到第一張配角通告的那陣子') === 0);
ok('closeup39 無「第 39 週」／無「十月」寫死',
  byId.closeup39.synopsis.indexOf('39') < 0 && byId.closeup39.playerHint.indexOf('十月') < 0 &&
  byId.closeup39.beats[0].lines[0].indexOf('十月') < 0);
ok('N6F lockedHint＝四月上旬起、無第15週',
  byId.N6F.lockedHint.indexOf('四月上旬起') >= 0 && byId.N6F.lockedHint.indexOf('第15週') < 0);
ok('N17 lockedHint 句首年月剝走，餘句「台慶之後才到這一晚」照讀',
  byId.N17.lockedHint.indexOf('台慶之後才到這一晚') === 0);
/* 全庫掃：玩家欄零句首絕對年月、零約第39週 */
let leak = [];
[mainPack, rom1, rom2, rom3, rival].forEach(p => {
  const c = stripCopy(p);
  (c.nodes || []).forEach(n => {
    const fields = [];
    if (n.setting) fields.push(['setting', n.setting]);
    if (n.synopsis) fields.push(['synopsis', n.synopsis]);
    if (n.playerHint) fields.push(['playerHint', n.playerHint]);
    if (n.lockedHint) fields.push(['lockedHint', n.lockedHint]);
    (n.beats || []).forEach((b, bi) => {
      if (typeof b.text === 'string') fields.push(['beats[' + bi + '].text', b.text]);
      if (typeof b.line === 'string') fields.push(['beats[' + bi + '].line', b.line]);
      (b.lines || []).forEach((ln, li) => fields.push(['beats[' + bi + '].lines[' + li + ']', ln]));
    });
    fields.forEach(([f, v]) => {
      if (/^\d{4}\s*年[春夏秋冬]/.test(v)) leak.push(n.id + '.' + f);
      if (/約第\s*39\s*週/.test(v)) leak.push(n.id + '.' + f + ':week39');
      if (/第15週起/.test(v)) leak.push(n.id + '.' + f + ':week15');
    });
  });
});
ok('全庫五包剝後零句首絕對年月／零約第39週／零第15週起（leak: ' + leak.join(',') + ')', leak.length === 0);
/* 冪等＋非目標唔郁 */
{
  const once = stripCopy(mainPack);
  const twice = JSON.parse(JSON.stringify(once));
  storyHeaderTimeStrip525([twice]);
  ok('stripper 冪等：覆跑零變化', JSON.stringify(once) === JSON.stringify(twice));
  const n7 = byId.N7;
  ok('非目標唔郁：N7 synopsis 原封（盛夏的外景拍到一半）',
    n7.synopsis.indexOf('盛夏的外景拍到一半，暴雨突襲') === 0);
  ok('dev 欄唔郁：closeup39 openConditionsNote 保留週數（開發註解）',
    byId.closeup39.openConditionsNote.indexOf('約第 39 週') >= 0);
}

console.log('test_story_header525_logic: PASS ' + pass + ' / FAIL ' + fail);
process.exit(fail ? 1 : 0);
