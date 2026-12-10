// v525 A2 頒獎真相・邏輯測試：
// 1. awardsTruth525 三態（觀禮／入圍／推辭）＋玩家格清單＋全晚格清單，全部唯讀推導。
// 2. awardsAwardCopy525 三態大標／副題（結果報紙＋晨報共用；pack.press 隨機模板唔再做大標）。
// 3. 舞台逐格：非 focus 玩家格都要真處理（提名人包玩家、揭曉跟判定、贏就係玩家贏）；
//    推辭嗰晚玩家唔上台、唔行 walkup／comfort、揭曉唔當玩家贏。
// 4. 結果報紙：觀禮一晚總述＋全晚得主名單（唔逐格重複）；同屆提名行標獎名。
// 5. 請柬：入圍加全晚格數句；觀禮請柬唔出「同屆提名」扮自己有份。
// 用法：node tests/test_awards525_A2_logic.js [path-to-index.html]
const fs = require('fs');
const path = require('path');
const htmlPath = process.argv[2] || path.join(__dirname, '..', 'index.html');
const html = fs.readFileSync(htmlPath, 'utf8');
let fails = [];
function ok(name, cond){ if(!cond) fails.push(name); console.log((cond ? 'PASS' : 'FAIL') + ' ' + name); }
function count(hay, needle){ return hay.split(needle).length - 1; }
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
function extractConst(name){
  const i = html.indexOf('const ' + name + ' =');
  if(i < 0) throw new Error('const not found: ' + name);
  let depth = 0, started = false;
  for(let k = i; k < html.length; k++){
    const ch = html[k];
    if(ch === '{' || ch === '['){ depth++; started = true; }
    else if(ch === '}' || ch === ']'){ depth--; if(started && depth === 0) return html.slice(i, k + 1) + ';'; }
    else if(ch === ';' && !started) return html.slice(i, k + 1);
  }
  throw new Error('const end not found: ' + name);
}

/* ---- 沙盒 stubs ---- */
var START = { y: 1990, m: 1, d: 1 };
var NEWS82_IMGS = {};
function poster59Path(){ return ''; }
function venue99ForCeremony(){ return '金禧大酒店大禮堂'; }
function awardsCeremonyById(id){
  return { id: id, medium: 'film', displayName: '維港影藝獎', matchTypes: ['電影'], season: '秋' };
}
const FEL_SUP = [
  { starId: 'yip_manji', star: '葉敏芝', title: '渡輪燈火', gigId: 'gig_x1', poster: '' },
  { starId: 'chung_choning', star: '鍾楚凝', title: '星光夜', gigId: 'gig_x2', poster: '' }
];
const FEL_LEAD = [
  { starId: 'ko_chunkit', star: '高俊傑', title: '潮汐家庭', gigId: 'gig_x3', poster: '' },
  { starId: 'yip_manji', star: '葉敏芝', title: '渡輪燈火', gigId: 'gig_x1', poster: '' }
];
function awards63Fellows(ceremony, year, gender, catId){
  if(catId === 'cat_film_support_m') return FEL_SUP;
  if(catId === 'cat_film_lead_m') return FEL_LEAD;
  return FEL_SUP.slice(0, 1);
}
function awards63FocusFellows(pack){
  const f = awards63FocusCat(pack);
  return (f && Array.isArray(f.fellows63)) ? f.fellows63 : [];
}
function awardsMvpCategories(id){
  return (typeof AWARDS188_CATEGORIES !== 'undefined' && AWARDS188_CATEGORIES) ? (AWARDS188_CATEGORIES[id] || []).slice() : [];
}

eval(extractConst('EMOJI_ICON112').replace('const EMOJI_ICON112 =', 'var EMOJI_ICON112 ='));
eval(extractConst('AWARDS188_CATEGORIES').replace('const AWARDS188_CATEGORIES =', 'var AWARDS188_CATEGORIES ='));
eval(extractConst('AWARDS62_MEDIUM_LABEL').replace('const AWARDS62_MEDIUM_LABEL =', 'var AWARDS62_MEDIUM_LABEL ='));
eval(extractFn('iconHtml112'));
for(const f of ['awardsCatsSorted184', 'awards63FocusCat', 'awards63FellowsHtml', 'awardWinner149',
  'awardWinLine149', 'awardsAwardLabel525', 'awardsTruth525', 'awardsAwardCopy525',
  'awards208CatRank', 'awards208NomineeSlotIdx', 'awards208NightCats', 'awards62CeremonyBeats',
  'renderAwardResultHtml', 'renderAwardInviteHtml', 'awards62GateLineHtml', 'awards63InviteBitHtml'])
  eval(extractFn(f));

/* ---- fixtures：影藝獎，男配角贏（focus）、男主角入圍（非 focus 第二格） ---- */
const CAT_SUP_WON = { id: 'cat_film_support_m', label: '最佳男配角', outcome: 'won',
  line: '台上唱出阿偉的名字。綠葉也有人記得。', repWorkTitle: '新春大吉', weakHint62: '',
  fellows63: FEL_SUP, winner63: null };
const CAT_LEAD_NOM = { id: 'cat_film_lead_m', label: '最佳男主角', outcome: 'nominated',
  line: '入圍了，未抱盃。票房數字會過去，他還有下一場戲。', repWorkTitle: '新春大吉',
  weakHint62: '差啲咩：缺一部擔正嘅代表作。', fellows63: FEL_LEAD, winner63: FEL_LEAD[0] };
function basePack(cats, outcome, extra){
  return Object.assign({ displayName: '維港影藝獎', ceremonyId: 'award_harbour_film',
    tier: 'nominee', tierLabel: '入圍／提名', year: 1990, season: '秋', venue99: '金禧大酒店大禮堂',
    bestOutcome: outcome || 'won', categories: cats, repWork62: '新春大吉', repGigId63: '',
    press: { paperName: '娛樂快報', headline: '影藝獎揭曉，新人榜上有名', dek: '影藝獎散場。' },
    news: { outlet: '晚間娛樂快訊', line: '影藝獎散場：掌聲未完。' },
    metricEcho: 'boxOffice', metricEchoLabel: '票房話題',
    rewardsApplied: { stageVolume: 3, industryCredit: 1 } }, extra || {});
}
const dualPack = basePack([CAT_LEAD_NOM, CAT_SUP_WON], 'won'); /* pack 次序：男主角先，focus 係男配角（第一個 won） */
const galPack = basePack(
  [{ id: 'cat_film_lead_m', label: '最佳男主角', outcome: 'gallery', line: '你坐後排，睇人上台領獎。',
     repWorkTitle: '', weakHint62: '', fellows63: FEL_LEAD, winner63: null },
   { id: 'cat_film_support_m', label: '最佳男配角', outcome: 'gallery', line: '你坐後排，睇人上台領獎。',
     repWorkTitle: '', weakHint62: '', fellows63: FEL_SUP, winner63: null }],
  'gallery', { tier: 'gallery', repWork62: '' });
const declinedPack = basePack([CAT_LEAD_NOM, CAT_SUP_WON], 'gallery', { declined165: true });

/* ---- 1. truth 三態 ---- */
const tDual = awardsTruth525(dualPack);
ok('1：入圍＋得獎 pack 席位係 nominee、玩家格 2 項', tDual.seat === 'nominee' && tDual.playerCount === 2);
ok('1：全晚格數＝電影 4 格（唔係 pack 抽格數 2）', tDual.nightCount === 4);
ok('1：won／nom 各一格', tDual.wonCats.length === 1 && tDual.nomCats.length === 1);
const tGal = awardsTruth525(galPack);
ok('1：觀禮 pack 席位係 gallery、玩家格 0 項、全晚 4 格', tGal.seat === 'gallery' && tGal.playerCount === 0 && tGal.nightCount === 4);
const tDec = awardsTruth525(declinedPack);
ok('1：推辭 pack 席位係 declined', tDec.seat === 'declined');
ok('1：label 查表（cat_film_lead_m→最佳男主角），查唔到跌返原字唔估', awardsAwardLabel525('cat_film_lead_m', '') === '最佳男主角' && awardsAwardLabel525('cat_nope', '') === '');

/* ---- 2. 三態 copy ---- */
const cWon = awardsAwardCopy525(dualPack);
ok('2：得獎大標講邊個獎（唔用 press 隨機模板「新人榜上有名」）',
  cWon.headline === '陳偉翔奪得最佳男配角' && cWon.headline.indexOf('新人榜上有名') < 0);
const cNom = awardsAwardCopy525(basePack([CAT_LEAD_NOM], 'nominated'));
ok('2：入圍大標講獎名＋得主', cNom.headline === '陳偉翔入圍最佳男主角，獎座歸高俊傑');
ok('2：入圍副題講代表作＋得主', cNom.dek.indexOf('陳偉翔憑《新春大吉》入圍') >= 0 && cNom.dek.indexOf('獎座由高俊傑奪得') >= 0);
const cGal = awardsAwardCopy525(galPack);
ok('2：觀禮大標講得主＋觀禮席見證', cGal.headline.indexOf('陳偉翔在觀禮席見證') >= 0 && cGal.headline.indexOf('奪得') >= 0);
const cDec = awardsAwardCopy525(declinedPack, { declined: true });
ok('2：推辭大標講推辭席位＋電視轉播', cDec.headline.indexOf('推辭席位') >= 0 && cDec.headline.indexOf('電視轉播') >= 0);
const cSynth = awardsAwardCopy525({ displayName: '維港影藝獎', bestOutcome: 'won', categories: [],
  press: { headline: '影藝獎揭曉', dek: '散場。' } });
ok('2：合成 pack 冇逐格資料就跌返 press（唔估獎名）', cSynth.headline === '影藝獎揭曉');

/* ---- 3. 舞台逐格 ---- */
const beats = awards62CeremonyBeats(dualPack);
const nomBeats = beats.filter(b=> b.id === 'nominee');
const meNom = nomBeats.filter(b=> b.me === true);
ok('3：兩格玩家格都有提名人 beat 講阿偉（唔止 focus 格）', meNom.length === 2);
const revBeats = beats.filter(b=> b.id === 'reveal');
ok('3：非 focus 入圍格揭曉跟判定（得主高俊傑＋差少少，唔係 fellows[0] 亂講）',
  revBeats.some(b=> b.catId === 'cat_film_lead_m' && b.caption.indexOf('高俊傑') >= 0 && b.caption.indexOf('差少少') >= 0));
ok('3：玩家贏格揭曉係玩家得獎', revBeats.some(b=> b.catId === 'cat_film_support_m' && b.caption.indexOf('得獎') >= 0));
ok('3：walkup 只喺贏格、comfort 只喺入圍格（各一次）',
  beats.filter(b=> b.id === 'walkup').length === 1 && beats.filter(b=> b.id === 'comfort').length === 1);
ok('3：進度分母用全晚格數（catIdx 去到第 4 格）',
  Math.max.apply(null, beats.map(b=> (b.catIdx || 0) + 1)) === 4);
const beatsDec = awards62CeremonyBeats(declinedPack);
ok('3：推辭嗰晚冇阿偉提名人 beat、冇 walkup／comfort',
  beatsDec.filter(b=> b.id === 'nominee' && b.me === true).length === 0
  && beatsDec.filter(b=> b.id === 'walkup').length === 0
  && beatsDec.filter(b=> b.id === 'comfort').length === 0);
ok('3：推辭嗰晚揭曉講對手得主，唔話玩家得獎',
  beatsDec.filter(b=> b.id === 'reveal').every(b=> b.caption.indexOf('得獎！') < 0));

/* ---- 4. 結果報紙 ---- */
const outDual = renderAwardResultHtml(dualPack);
ok('4：結果報紙大標係三態 copy（唔係 press 模板）', outDual.includes('陳偉翔奪得最佳男配角'));
ok('4：兩格玩家格卡齊晒', count(outDual, '得獎 · 最佳男配角') === 1 && count(outDual, '入圍 · 最佳男主角') === 1);
ok('4：同屆提名行標明屬邊格', outDual.includes('同屆提名（最佳男配角）') || outDual.includes('同屆提名（最佳男主角）'));
const outGal = renderAwardResultHtml(galPack);
ok('4：觀禮結果報紙寫一晚總述，唔逐格重複「觀禮 ·」', outGal.includes('陳偉翔在觀禮席見證維港影藝獎全晚') && count(outGal, '觀禮 ·') === 0);
ok('4：觀禮結果報紙有全晚得主名單', outGal.includes('高俊傑') && outGal.includes('奪獎'));
ok('4：觀禮結果報紙唔出同屆提名行扮自己有份', outGal.indexOf('同屆提名') < 0);
ok('4：結果報紙大標唔再係 press 隨機模板', outDual.indexOf('新人榜上有名') < 0 && outGal.indexOf('新人榜上有名') < 0);

/* ---- 5. 請柬 ---- */
function invPack(cats, tier, ceremonyId, repWork){
  return { ceremonyId: ceremonyId || 'award_harbour_film', tier: tier,
    tierLabel: tier === 'gallery' ? '旁聽席' : '入圍／提名',
    displayName: '維港影藝獎', season: '秋', year: 1990, venue99: '金禧大酒店',
    inviteTitle: '維港影藝獎請柬', inviteDek: '你收到一封頒獎禮嘅請柬。', categories: cats,
    repWork62: repWork || '', repGigId63: '',
    standing62: { tier: tier, wraps: 3, wrapMin: 2, dualOk: true, gapWorks: 0, gapWin: 0, repTitle: '' } };
}
const nomInvite = renderAwardInviteHtml(invPack(
  [{ id: 'cat_film_support_m', label: '最佳男配角', fellows63: FEL_SUP }, { id: 'cat_film_lead_m', label: '最佳男主角', fellows63: FEL_LEAD }],
  'nominee', 'award_harbour_film', '新春大吉'));
ok('5：入圍請柬加全晚格數句（電影 4 格、競逐 2 項）',
  nomInvite.indexOf('全晚共頒發四個獎項，你競逐其中兩項。') >= 0);
ok('5：入圍請柬同屆提名標明屬邊格',
  nomInvite.indexOf('同屆提名（最佳男配角）') >= 0 || nomInvite.indexOf('同屆提名（最佳男主角）') >= 0);
const galInvite = renderAwardInviteHtml(invPack(
  [{ id: 'cat_film_support_m', label: '最佳男配角' }, { id: 'cat_film_lead_m', label: '最佳男主角' }],
  'gallery', 'award_harbour_film', '過江龍'));
ok('5：觀禮請柬唔出「同屆提名」扮自己有份', galInvite.indexOf('同屆提名') < 0);
ok('5：觀禮請柬仲有「入場觀禮」＋全 slate', galInvite.indexOf('入場觀禮') >= 0 && galInvite.indexOf('今晚獎項：最佳男主角、最佳女主角、最佳男配角、最佳女配角（觀禮）') >= 0);

console.log(fails.length ? ('\nFAILED: ' + fails.length + ' -> ' + fails.join(' | ')) : '\nALL PASS');
process.exit(fails.length ? 1 : 0);
