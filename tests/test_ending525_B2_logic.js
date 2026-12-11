// v525 B2 人情呈現快照＋gaps／傳聞閘＋L18262 debug 句＋B1 遺留硬編碼典禮場面・邏輯測試：
// 1. endingFavorDisplay525：呈現帳（c13 兌現後時點）——未還 3 筆點名、埋單嗰晚兌現 1 筆點名、
//    絕響 1 筆、茶餐廳幫手獨立計；判定值 endingFavor410 creditsHeld 唔郁（4 筆）；
//    絕響債權唔入 redeemed（免雙重計數）。
// 2. endingSummaryHtml410：總結頁只讀 favorDisplay——「別人欠你而未還 3 筆」＋來歷加得埋
//    （3 未還＋1 兌現＋1 絕響）；舊檔無 favorDisplay 先 live 衍生一次；零筆舊寫法不變。
// 3. end95BuildGaps：E1 改敘事收口（無「你不差」／無判定清單）；脊骨缺口用玩家標題
//    （N14→樂壇前哨、N6/N6F→角落那張枱）；舊存檔 gaps95 字串由 endingGapsText525 對齊。
// 4. endingRumor525：傳聞事實閘——E1／AK 係「已有提名」先講得通，SS／TK／SK／GH／CK／
//    ID／CR／E2 係「未入圍」先講得通，E5／E6／E0／E7 睇男配提名，E4 rescued 另閘；
//    中唔到前提用中性後備句（唔提獎項）。E1「提名可能冇你份」無反轉，唔修反轉。
//    E2 基句已改（甘草本身係演員，「冇轉做幕後，繼續做演員」身份講錯）。
// 5. B1 遺留場面：FK／TK／SK／AK／E4 rescued／E5 一律加 awardsLog 憑據閘或改唔可證偽寫法。
// 6. 靜態：L18262 開發說明已刪；頂欄改「現在可換人情」＋鎖檔後隱藏；favorDisplay 兩個結局路徑都有寫。
// 用法：node tests/test_ending525_B2_logic.js [path-to-index.html]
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

eval(extractConst('AWARDS188_CATEGORIES').replace('const AWARDS188_CATEGORIES =', 'var AWARDS188_CATEGORIES ='));
eval(extractConst('ENDING410_ADJ_RUMOR').replace('const ENDING410_ADJ_RUMOR =', 'var ENDING410_ADJ_RUMOR ='));
eval(extractConst('ENDING410_CAREER_NAMES').replace('const ENDING410_CAREER_NAMES =', 'var ENDING410_CAREER_NAMES ='));
eval(extractConst('ENDING95_T').replace('const ENDING95_T =', 'var ENDING95_T ='));
eval(extractConst('STORY_TITLE_SOFT').replace('const STORY_TITLE_SOFT =', 'var STORY_TITLE_SOFT ='));
eval(extractConst('ENDING525_SPINE_TITLES_FALLBACK').replace('const ENDING525_SPINE_TITLES_FALLBACK =', 'var ENDING525_SPINE_TITLES_FALLBACK ='));
eval(extractConst('ENDING525_E1_GAPS_NEW').replace('const ENDING525_E1_GAPS_NEW =', 'var ENDING525_E1_GAPS_NEW ='));
for(const f of ['awardsAwardLabel525', 'endingAwardFact', 'endingAwardFactAny525', 'endingFlag410',
  'favorCreditCountsAsHeld', 'endingFavor410', 'endingFavorDisplay525', 'endingFavorDisplayOf525',
  'endingSpineTitle525', 'endingSpineIdsToTitles525', 'endingGapsText525',
  'end95BuildGaps', 'endingRumor525', 'endingEsc410',
  'endingCareerScene410', 'endingThreeYear528', 'endingSummaryHtml410']) eval(extractFn(f));

let S = null;
/* v532 F4：eff 口徑樁——演技著衫 +3，其餘同底數；總結七圍要讀 eff 唔係底數。 */
function costume265EffStat(k){ return (Number(S && S[k])||0) + (k === 'acting' ? 3 : 0); }
/* v522 真局人情：芬姐絕響、c7／c9／c15 未收、c13 已喺結局兌現（標示後狀態）。 */
function creditsV522(){
  return [
    { id: 'credit_fen_rescue', debtor: '芬姐', status: '絕響' },
    { id: 'credit_c7_rain', debtor: '外景組副導演' },
    { id: 'credit_c9_crew', debtor: '劇組場務' },
    { id: 'credit_c15_stunt', debtor: '動作組武指' },
    { id: 'credit_c13_newyear', debtor: '賀歲片場務組', redeemedBy: 'ending_c13_newyear' }
  ];
}
function baseS(log, credits){
  return { dayIndex: 1090, flags: {}, story: { flags: {}, done: {}, rel: {} },
    stars: {}, npcs: {}, awardsLog: log || [], mockCredits: credits || [],
    mockDebts: [], favorLedger: { settled: 0, credits: 6, exodus: ['credit_fen_rescue'], counted: {} } };
}
function logWith(catId, outcome){
  return [{ ceremonyId: 'award_harbour_film', displayName: '維港影藝獎', year: 1991, dayIndex: 700,
    venue99: '', skipped: false, categories: [{ id: catId, outcome: outcome, repTitle: '舊戲' }] }];
}
function logTvWin(){
  return [{ ceremonyId: 'award_singho_tv', displayName: '星河台慶・年度頒獎夜', year: 1992, dayIndex: 1065,
    venue99: '星河電視台', skipped: false, categories: [{ id: 'cat_tv_host', outcome: 'won', repTitle: '硬橋硬馬' }] }];
}
function logMusicNom(){
  return [{ ceremonyId: 'award_golddisc_music', displayName: '星河金碟夜', year: 1991, dayIndex: 700,
    venue99: '', skipped: false, categories: [{ id: 'cat_music_singer_m', outcome: 'nominated', repTitle: '新碟' }] }];
}

/* ---- (1) favorDisplay：呈現帳時點＋點名＋加得埋；判定值唔郁 ---- */
{
  S = baseS([], creditsV522());
  const fd = endingFavorDisplay525(S);
  ok('1：未還 3 筆點名（外景組副導演／劇組場務／動作組武指）',
    fd.heldStory.length === 3 && fd.heldStory.map(x=>x.debtor).join('、') === '外景組副導演、劇組場務、動作組武指');
  ok('1：埋單嗰晚兌現 1 筆點名（賀歲片場務組／ending）',
    fd.redeemed === 1 && fd.redeemedEnding === 1 && fd.redeemedList[0].debtor === '賀歲片場務組' && fd.redeemedList[0].ending === true);
  ok('1：絕響 1 筆（芬姐）＋已還清 0 筆', fd.exodusNames.length === 1 && fd.exodusNames[0] === '芬姐' && fd.settled === 0);
  ok('1：茶餐廳幫手 0 筆（無 cafe 債權）', fd.heldCafe === 0);
  ok('1：判定值唔郁（兌現前 endingFavor410 creditsHeld 係快照時點 4 筆）',
    endingFavor410(baseS([], creditsV522().map(c=> c.id==='credit_c13_newyear' ? { id: c.id, debtor: c.debtor } : c))).creditsHeld === 4);
  const cafe = creditsV522().concat([{ id: 'credit_enc79_cafe_help_1', debtor: '茶餐廳老闆娘' }]);
  const fd2 = endingFavorDisplay525(baseS([], cafe));
  ok('1：cafe 債權獨立計（heldCafe 1、未還故事債權仍 3）', fd2.heldCafe === 1 && fd2.heldStory.length === 3);
  const other = creditsV522().concat([{ id: 'credit_x', debtor: '某監製', redeemedBy: 'gig_1992_film_101' }]);
  const fd3 = endingFavorDisplay525(baseS([], other));
  ok('1：早前兌現同埋單兌現分開（redeemed 2、redeemedEnding 1）', fd3.redeemed === 2 && fd3.redeemedEnding === 1);
  const fenRed = [{ id: 'credit_fen_rescue', debtor: '芬姐', status: '絕響', redeemedBy: 'ending_x' }];
  const fd4 = endingFavorDisplay525(baseS([], fenRed));
  ok('1：絕響債權唔入 redeemed（免同 exodus 雙重計數）', fd4.redeemed === 0 && fd4.exodusNames[0] === '芬姐');
  ok('1：舊檔無 favorDisplay 先 live 衍生（Of 回同一份）',
    endingFavorDisplayOf525({}, S).heldStory.length === 3);
  const stored = { settled: 0, heldStory: [{ id: 'a', debtor: '甲' }], heldCafe: 0, redeemed: 0, redeemedList: [], exodusNames: [] };
  ok('1：有 favorDisplay 就讀佢（唔再 live 衍生）',
    endingFavorDisplayOf525({ favorDisplay: stored }, S).heldStory[0].debtor === '甲');
}

/* ---- (2) 總結頁：只讀 favorDisplay，帳面加得埋 ---- */
{
  const fd = endingFavorDisplay525(baseS([], creditsV522()));
  S = baseS([], creditsV522());
  S.ending410 = { career: 'E1', careerVariant: '', title: '天王接班人', fame: 364, credit: 513,
    settled: 0, creditsHeld: 4, exodusNames: ['芬姐'], romanceKind: 'solo', romanceLine: '', exodus: 'stay',
    gaps95: ['天王這個稱號，你不差——獎、擔正、主線，樣樣齊全，數字也站得穩。',
             '主線還有一段未走完：N14、N16——只靠接工作，堆不出天王這個稱號。'],
    favorDisplay: fd };
  Object.assign(S, { acting: 805, stage: 378, vocal: 76, looks: 81, charm: 141, iq: 127, stamina: 225 });
  const sum = endingSummaryHtml410();
  ok('2：總結頁未還 3 筆（唔再係快照 4 筆）', sum.indexOf('別人欠你而未還的人情 3 筆') >= 0 && sum.indexOf('別人欠你而未還的人情 4 筆') < 0);
  ok('2：v532 F4 七圍 eff 值＋次序（演技 808=805+3 著衫加成／台風 378／歌藝 76／外貌 81）',
    sum.indexOf('七圍：演技 808 · 台風 378 · 歌藝 76 · 外貌 81') >= 0);
  ok('2：v532 F4 七圍次行（魅力 141／智商 127／體能 225，4+3 分行）',
    sum.indexOf('魅力 141 · 智商 127 · 體能 225') >= 0
    && sum.indexOf('外貌 81') < sum.indexOf('魅力 141'));
  ok('2：v532 F4 七圍來源係 costume265EffStat（source 斷言）',
    html.indexOf('costume265EffStat(p532[0])') >= 0
    && html.indexOf('[["acting","演技"],["stage","台風"],["vocal","歌藝"],["looks","外貌"],["charm","魅力"],["iq","智商"],["stamina","體能"]]') >= 0);
  ok('2：來歷逐筆點名未還三人', sum.indexOf('外景組副導演') >= 0 && sum.indexOf('劇組場務') >= 0 && sum.indexOf('動作組武指') >= 0);
  ok('2：來歷點名埋單兌現（賀歲片場務組 1 筆在埋單那晚兌現）', sum.indexOf('賀歲片場務組') >= 0 && sum.indexOf('1 筆在埋單那晚兌現') >= 0);
  ok('2：來歷計絕響（芬姐 1 筆因離港成為絕響）', sum.indexOf('芬姐') >= 0 && sum.indexOf('1 筆因離港成為絕響') >= 0);
  ok('2：舊 E1 gaps 句對齊敘事收口（無「你不差」）', sum.indexOf('你不差') < 0 && sum.indexOf('三年前你站在佈景後面等一句對白') >= 0);
  ok('2：舊脊骨 id 轉玩家標題（樂壇前哨／飛紙仔，無 N14／N16）',
    sum.indexOf('樂壇前哨') >= 0 && sum.indexOf('飛紙仔') >= 0 && sum.indexOf('N14') < 0 && sum.indexOf('N16') < 0);
  /* 舊檔無 favorDisplay：live 衍生一次，同樣 3 筆。 */
  const S2 = baseS([], creditsV522());
  S2.ending410 = { career: 'E1', careerVariant: '', title: '天王接班人', fame: 364, credit: 513,
    settled: 0, creditsHeld: 4, exodusNames: ['芬姐'], romanceKind: 'solo', romanceLine: '', exodus: 'stay', gaps95: [] };
  S = S2;
  const sum2 = endingSummaryHtml410();
  ok('2：舊檔無 favorDisplay 照出 3 筆（live 衍生）', sum2.indexOf('別人欠你而未還的人情 3 筆') >= 0);
  /* cafe 獨立一句。 */
  const S3 = baseS([], creditsV522().concat([{ id: 'credit_enc79_cafe_help_1', debtor: '茶餐廳老闆娘' }]));
  S3.ending410 = { career: 'E1', careerVariant: '', title: '天王接班人', fame: 100, credit: 100,
    settled: 0, creditsHeld: 4, exodusNames: ['芬姐'], romanceKind: 'solo', romanceLine: '', exodus: 'stay', gaps95: [] };
  S = S3;
  const sum3 = endingSummaryHtml410();
  ok('2：cafe 獨立一句（茶餐廳幫手 1 筆，不計入上面的故事債權）',
    sum3.indexOf('茶餐廳幫手的人情 1 筆，不計入上面的故事債權') >= 0);
  /* 零筆舊寫法不變。 */
  S = baseS([], []);
  S.ending410 = { career: 'E0', careerVariant: '', title: '浮沉', fame: 10, credit: 10,
    settled: 0, creditsHeld: 0, exodusNames: [], romanceKind: 'solo', romanceLine: '', exodus: 'stay', gaps95: [] };
  const sum0 = endingSummaryHtml410();
  ok('2：零筆舊寫法不變（沒有未了人情）', sum0.indexOf('沒有未了人情') >= 0 && sum0.indexOf('來歷：') < 0);
}

/* ---- (3) gaps：E1 敘事收口＋脊骨標題 ---- */
{
  const e1 = end95BuildGaps({ career: 'E1', negTags: 0, hasWin: true, leadByMedium: {}, spine: { done: true, missing: [] }, dual: 877, fame: 364, credit: 513 });
  ok('3：E1 一句敘事收口（無「你不差」／無獎、擔正、主線清單）',
    e1.length === 1 && e1[0].indexOf('你不差') < 0 && e1[0].indexOf('三年前你站在佈景後面等一句對白') === 0);
  const g = end95BuildGaps({ career: 'SS', negTags: 0, hasWin: true, leadByMedium: { film: 1, tv: 1, music: 1, variety: 3, ad: 1 }, spine: { done: false, missing: ['N14', 'N16', 'N6/N6F'] }, dual: 300, fame: 60, credit: 55 });
  ok('3：脊骨缺口用玩家標題（樂壇前哨／飛紙仔／角落那張枱，無節點 id）',
    g.join('').indexOf('樂壇前哨') >= 0 && g.join('').indexOf('飛紙仔') >= 0 && g.join('').indexOf('角落那張枱') >= 0
    && g.join('').indexOf('N14') < 0 && g.join('').indexOf('N6/N6F') < 0);
  ok('3：endingSpineTitle525 後備表（N1 通告板）', endingSpineTitle525('N1') === '通告板' && endingSpineTitle525('N6/N6F') === '角落那張枱');
  ok('3：舊 gaps 字串 id 轉標題（endingGapsText525）',
    endingGapsText525('主線還有一段未走完：N14、N16——只靠接工作').indexOf('樂壇前哨、飛紙仔') >= 0);
}

/* ---- (4) 傳聞閘 ---- */
{
  S = baseS(logWith('cat_film_lead_m', 'nominated'), []);
  ok('4：E1 有男主提名用原句（「提名可能冇你份」無反轉，保留）',
    endingRumor525({ career: 'E1' }, S).indexOf('提名可能冇你份') >= 0);
  S = baseS([], []);
  ok('4：E1 無男主提名用中性後備（唔提獎項）',
    endingRumor525({ career: 'E1' }, S).indexOf('影藝獎') < 0 && endingRumor525({ career: 'E1' }, S).indexOf('天王接班') >= 0);
  S = baseS(logWith('cat_film_lead_m', 'won'), []);
  ok('4：SS 已入圍男主用後備（唔再寫「如果你嗰陣入圍」）',
    endingRumor525({ career: 'SS' }, S).indexOf('影藝獎') < 0 && endingRumor525({ career: 'SS' }, S).indexOf('天王個位') >= 0);
  S = baseS([], []);
  ok('4：SS 未入圍用原句', endingRumor525({ career: 'SS' }, S).indexOf('如果你嗰陣入圍影藝獎最佳男主角') === 0);
  S = baseS(logWith('cat_film_lead_m', 'nominated'), []);
  ok('4：AK 有提名用原句（「提名話唔定就冇你份」）', endingRumor525({ career: 'AK' }, S).indexOf('提名，話唔定就冇你份') >= 0);
  S = baseS([], []);
  ok('4：AK 無提名用後備（唔提獎項）', endingRumor525({ career: 'AK' }, S).indexOf('影藝獎') < 0);
  S = baseS([], []);
  const e2 = endingRumor525({ career: 'E2' }, S);
  ok('4：E2 基句身份已改（無「冇轉做幕後，繼續做演員」）', e2.indexOf('冇轉做幕後') < 0 && e2.indexOf('擔正') >= 0);
  S = baseS(logWith('cat_film_lead_m', 'won'), []);
  ok('4：E2 已有男主提名用後備', endingRumor525({ career: 'E2' }, S).indexOf('影藝獎') < 0);
  S = baseS([], []);
  ok('4：E4 rescued 用拉一把後備（唔再寫「如果有留返人情」）',
    endingRumor525({ career: 'E4', careerVariant: 'rescued' }, S).indexOf('有留返') < 0
    && endingRumor525({ career: 'E4', careerVariant: 'rescued' }, S).indexOf('有人拉你一把，先至捱得過') >= 0);
  S = baseS(logWith('cat_film_lead_m', 'nominated'), []);
  ok('4：E4 sunk＋已有男主提名用去獎項版（留人情句，唔提提名）',
    endingRumor525({ career: 'E4', careerVariant: 'sunk' }, S).indexOf('影藝獎') < 0
    && endingRumor525({ career: 'E4', careerVariant: 'sunk' }, S).indexOf('有留返嗰一兩份人情') >= 0);
  S = baseS([], []);
  ok('4：E4 sunk＋無提名用原句', endingRumor525({ career: 'E4', careerVariant: 'sunk' }, S).indexOf('有留返嗰一兩份人情') >= 0 && endingRumor525({ career: 'E4', careerVariant: 'sunk' }, S).indexOf('影藝獎最佳男主角提名') >= 0);
  S = baseS(logWith('cat_film_support_m', 'nominated'), []);
  for(const c of ['E5', 'E6', 'E0', 'E7']){
    ok('4：' + c + ' 已有男配提名用後備（唔提獎項）', endingRumor525({ career: c }, S).indexOf('影藝獎') < 0);
  }
  S = baseS([], []);
  ok('4：E5 未入圍用原句', endingRumor525({ career: 'E5' }, S).indexOf('影藝獎最佳男配角提名') >= 0);
  ok('4：FK／E3 無獎項斷言，原句不變',
    endingRumor525({ career: 'FK' }, S) === ENDING410_ADJ_RUMOR.FK && endingRumor525({ career: 'E3' }, S) === ENDING410_ADJ_RUMOR.E3);
  for(const c of ['TK', 'SK', 'GH', 'CK', 'ID', 'CR']){
    S = baseS(logWith('cat_film_lead_m', 'won'), []);
    ok('4：' + c + ' 已入圍男主用後備（唔提獎項）', endingRumor525({ career: c }, S).indexOf('影藝獎') < 0);
    S = baseS([], []);
    ok('4：' + c + ' 未入圍用原句', endingRumor525({ career: c }, S) === ENDING410_ADJ_RUMOR[c]);
  }
}

/* ---- (5) B1 遺留場面閘 ---- */
{
  S = baseS(logTvWin(), []);
  const fk = endingCareerScene410({ career: 'FK' });
  ok('5：FK 有獎講真典禮（無「電影那邊的頒獎禮」）', fk.indexOf('1992 年星河台慶・年度頒獎夜') >= 0 && fk.indexOf('電影那邊的頒獎禮') < 0);
  S = baseS([], []);
  const fkn = endingCareerScene410({ career: 'FK' });
  ok('5：FK 無獎唔寫頒獎禮（影壇位置照講）', fkn.indexOf('頒獎禮') < 0 && fkn.indexOf('影壇') >= 0);
  S = baseS(logTvWin(), []);
  const tk = endingCareerScene410({ career: 'TK' });
  ok('5：TK 有電視獎講真典禮台慶', tk.indexOf('1992 年星河台慶・年度頒獎夜') >= 0 && tk.indexOf('全廠的燈都為你亮著') >= 0);
  S = baseS([], []);
  const tkn = endingCareerScene410({ career: 'TK' });
  ok('5：TK 無獎唔寫台慶站台', tkn.indexOf('台慶') < 0 && tkn.indexOf('站在台中央') < 0 && tkn.indexOf('長劇') >= 0);
  S = baseS(logMusicNom(), []);
  const sk = endingCareerScene410({ career: 'SK' });
  ok('5：SK 有音樂紀錄先寫紅館', sk.indexOf('紅館') >= 0);
  S = baseS([], []);
  const skn = endingCareerScene410({ career: 'SK' });
  ok('5：SK 無音樂紀錄唔寫紅館', skn.indexOf('紅館') < 0 && skn.indexOf('歌王') >= 0);
  S = baseS(logTvWin(), []);
  const ak = endingCareerScene410({ career: 'AK' });
  ok('5：AK 有獎講真典禮精華片段', ak.indexOf('1992 年星河台慶・年度頒獎夜') >= 0 && ak.indexOf('精華片段') >= 0);
  S = baseS([], []);
  const akn = endingCareerScene410({ career: 'AK' });
  ok('5：AK 無獎唔寫頒獎禮播片', akn.indexOf('頒獎禮') < 0 && akn.indexOf('精華片段') >= 0);
  S = baseS(logTvWin(), []);
  const e4r = endingCareerScene410({ career: 'E4', careerVariant: 'rescued' });
  ok('5：E4 rescued 有獎項紀錄先寫頒獎禮後排', e4r.indexOf('頒獎禮那晚你坐在後排') >= 0);
  S = baseS([], []);
  const e4rn = endingCareerScene410({ career: 'E4', careerVariant: 'rescued' });
  ok('5：E4 rescued 無紀錄唔寫頒獎禮', e4rn.indexOf('頒獎禮') < 0 && e4rn.indexOf('你沒有沉下去') >= 0);
  S = baseS(logTvWin(), []);
  const e5 = endingCareerScene410({ career: 'E5' });
  ok('5：E5 有獎講真典禮席位', e5.indexOf('1992 年星河台慶・年度頒獎夜') >= 0 && e5.indexOf('經理人那一排') >= 0);
  S = baseS([], []);
  const e5n = endingCareerScene410({ career: 'E5' });
  ok('5：E5 無獎唔寫頒獎禮席位', e5n.indexOf('頒獎禮') < 0 && e5n.indexOf('經理人那一排') >= 0);
}

/* ---- (6) 靜態：debug 句／badge／favorDisplay 寫入點 ---- */
{
  ok('6：玩家面再無「遊戲期外」（L18262 開發說明已刪）', html.indexOf('遊戲期外') < 0);
  ok('6：頂欄改「現在可換人情」', html.indexOf('現在可換人情 ') >= 0);
  ok('6：頂欄再無「可用人情」', html.indexOf('可用人情') < 0);
  const badgeFn = extractFn('paintFavorBadge369');
  ok('6：鎖檔後隱藏 badge（paintFavorBadge369 讀 ending78Locked）',
    badgeFn.indexOf('ending78Locked') >= 0 && badgeFn.indexOf('hidden = true') >= 0);
  ok('6：favorDisplay 兩個結局路徑都有寫（正常＋強制 E7）',
    (html.split('S.ending410.favorDisplay = endingFavorDisplay525(S)').length - 1) === 2);
  const debtFn = html.slice(html.indexOf('function renderDebtPane()'));
  ok('6：鎖檔後手帳總帳讀 favorDisplay（埋單那晚）',
    debtFn.indexOf('lockedFd474') >= 0 && debtFn.indexOf('人情總帳${lockedFd474') >= 0);
  ok('6：E3「那套戲拿獎時」無重改（B1 已改，仍係殺青句）',
    html.indexOf('那套戲拿獎時') < 0 && html.indexOf('那套戲殺青那天') >= 0);
}

console.log(fails.length ? ('\nFAILED: ' + fails.length + ' -> ' + fails.join(' | ')) : '\nALL PASS');
process.exit(fails.length ? 1 : 0);
