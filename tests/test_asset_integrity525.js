// v525 D・資產完整性檢查（ASSET_INVENTORY §7：應有清單由數據表生成，缺就 FAIL，
// fallback 唔算過；豁免表雙向受檢；寫死回空／重複鍵掃描；探測鏈白名單；snapshot 紀律）
// 用法：node tests/test_asset_integrity525.js
// 豁免表＝現有已知資產債（波 3／4 補圖嗰陣要同步更新，唔准靜默擴大）：
//   服裝 64 張（8 件×8 表情）、四紅星立繪 4 人（20–32 張）、作品圖 203 部、
//   結局圖 17 格、頒獎報紙相 2 張（橫額燒死年份＋「入圍」名牌，波 4 無字重做）。
const fs = require('fs');
const path = require('path');
const ROOT = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

let fails = [];
function ok(name, cond, extra) {
  if (!cond) fails.push(name);
  console.log((cond ? 'PASS' : 'FAIL') + ' ' + name + (extra ? ' :: ' + extra : ''));
}

/* ---- 字串／註解感知嘅括號配對抽取（同 test_awei195_logic.js 口徑，防字串入面 {} 誤計） ---- */
function extractBlock(src, startIdx) {
  let i = src.indexOf('{', startIdx);
  if (i < 0) throw new Error('block not found at ' + startIdx);
  let depth = 0, str = null, esc = false, lineComment = false, blockComment = false;
  for (let k = i; k < src.length; k++) {
    const c = src[k], n = src[k + 1];
    if (lineComment) { if (c === '\n') lineComment = false; continue; }
    if (blockComment) { if (c === '*' && n === '/') { blockComment = false; k++; } continue; }
    if (str) {
      if (esc) esc = false;
      else if (c === '\\') esc = true;
      else if (c === str) str = null;
      continue;
    }
    if (c === '/' && n === '/') { lineComment = true; continue; }
    if (c === '/' && n === '*') { blockComment = true; continue; }
    if (c === '"' || c === "'" || c === '`') { str = c; continue; }
    if (c === '{' || c === '[') depth++;
    else if (c === '}' || c === ']') { depth--; if (depth === 0) return src.slice(startIdx, k + 1); }
  }
  throw new Error('unbalanced block at ' + startIdx);
}
function extractFn(name) {
  const i = html.indexOf('function ' + name + '(');
  if (i < 0) throw new Error('fn not found: ' + name);
  return extractBlock(html, i);
}
function extractConst(name) {
  const i = html.indexOf('const ' + name + ' =');
  if (i < 0) throw new Error('const not found: ' + name);
  const j = html.indexOf('=', i);
  const b = html.indexOf('{', j);
  const arr = html.indexOf('[', j);
  const start = (arr >= 0 && arr < b) ? arr : b;
  // 抽到成個 const 陳述（連分號）
  let depth = 0, str = null, esc = false, lineComment = false, blockComment = false;
  for (let k = start; k < html.length; k++) {
    const c = html[k], n = html[k + 1];
    if (lineComment) { if (c === '\n') lineComment = false; continue; }
    if (blockComment) { if (c === '*' && n === '/') { blockComment = false; k++; } continue; }
    if (str) {
      if (esc) esc = false;
      else if (c === '\\') esc = true;
      else if (c === str) str = null;
      continue;
    }
    if (c === '/' && n === '/') { lineComment = true; continue; }
    if (c === '/' && n === '*') { blockComment = true; continue; }
    if (c === '"' || c === "'" || c === '`') { str = c; continue; }
    if (c === '{' || c === '[') depth++;
    else if (c === '}' || c === ']') {
      depth--;
      if (depth === 0) {
        let e = k + 1;
        while (e < html.length && /\s/.test(html[e])) e++;
        if (html[e] === ';') e++;
        return html.slice(i, e);
      }
    }
  }
  throw new Error('unbalanced const: ' + name);
}
/* 頂層鍵掃描（只計 depth 1 嘅鍵，唔計巢狀 gaze／flipSafe 等；支援 "引號"／裸 identifier 兩種寫法） */
function topKeysOf(src) {
  const start = src.indexOf('{');
  let depth = 0, keys = [], str = null, esc = false, buf = '', lastStr = null;
  for (let k = start; k < src.length; k++) {
    const c = src[k];
    if (str) {
      if (esc) esc = false;
      else if (c === '\\') esc = true;
      else if (c === str) { str = null; lastStr = buf; }
      else buf += c;
      continue;
    }
    if (c === '"' || c === "'") { str = c; buf = ''; continue; }
    if (c === '{' || c === '[') { depth++; lastStr = null; continue; }
    if (c === '}' || c === ']') { depth--; if (depth === 0) return keys; lastStr = null; continue; }
    if (depth === 1 && lastStr !== null) {
      let m = k;
      while (m < src.length && /\s/.test(src[m])) m++;
      if (src[m] === ':') { keys.push(lastStr); lastStr = null; }
      else if (!/\s/.test(c)) lastStr = null;
    }
    if (depth === 1 && /[A-Za-z_$]/.test(c)) {
      let m = k;
      while (m < src.length && /[A-Za-z0-9_$]/.test(src[m])) m++;
      const id = src.slice(k, m);
      let n = m;
      while (n < src.length && /\s/.test(src[n])) n++;
      if (src[n] === ':') { keys.push(id); k = m - 1; }
    }
  }
  return keys;
}
function dupKeys(keys) {
  const seen = {}, dups = [];
  keys.forEach(k => { seen[k] = (seen[k] || 0) + 1; if (seen[k] === 2) dups.push(k); });
  return dups;
}
const fileExists = p => fs.existsSync(path.join(ROOT, p));
const fb = (stem, expr) => 'assets/story/fullbody/' + stem + '_' + expr + '.webp';

/* ================= (1) 映射表衛生：重複鍵掃描 ================= */
const SPEAKER_TABLES = ['SP_SPEAKER_LEGACY', 'SP_SPEAKER_REG', 'SP_FACE_TO_ID',
  'DLG106_GAZE', 'POSTER59_STAR_IDS', 'DLG119_SHADOW_STEM', 'ENC423_NO_ART',
  'ENDING410_CAREER_NAMES'];
SPEAKER_TABLES.forEach(t => {
  let ks;
  try { ks = topKeysOf(extractConst(t)); } catch (e) { ok('重複鍵掃描：' + t + ' 可抽取', false, e.message); return; }
  const d = dupKeys(ks);
  ok('重複鍵掃描：' + t + '（' + ks.length + ' 鍵）無重複鍵', d.length === 0, d.join(','));
});
// 高俊傑案：SP_SPEAKER_LEGACY 內只剩一鍵，指向 ko_chunkit（唔係 shadow_male）
(function () {
  const src = extractConst('SP_SPEAKER_LEGACY');
  const hits = [...src.matchAll(/"高俊傑"\s*:\s*"([^"]+)"/g)].map(m => m[1]);
  ok('高俊傑：SP_SPEAKER_LEGACY 只剩一鍵', hits.length === 1, '命中 ' + hits.length + ' 次：' + hits.join(','));
  ok('高俊傑：該鍵指向 ko_chunkit', hits.length === 1 && hits[0] === 'ko_chunkit', hits.join(','));
  // 映射目標存在性：非影 stem 要有 base 全身圖
  const pairs = [...src.matchAll(/"([^"]+)"\s*:\s*"([^"]+)"/g)];
  const missing = pairs.filter(([, , v]) => !v.startsWith('shadow_') && !fileExists(fb(v, 'base')))
    .map(([, k, v]) => k + '->' + v);
  ok('映射目標存在性：SP_SPEAKER_LEGACY 非影 stem 全部有 base 圖', missing.length === 0, missing.join(' | '));
})();

/* ================= (2) 服裝：COSTUME265×EXPRS，由數據表生成 ================= */
const EXPRS = [...extractConst('COSTUME265_EXPRS').matchAll(/"([a-z]+)"/g)].map(m => m[1]);
const COSTUME_STEMS = [...extractConst('COSTUME265').matchAll(/stem\s*:\s*"([^"]+)"/g)].map(m => m[1]);
ok('服裝：COSTUME265 12 件', COSTUME_STEMS.length === 12, COSTUME_STEMS.join(','));
ok('服裝：表情 8 種', EXPRS.length === 8, EXPRS.join(','));
// 已知資產債豁免：8 件全缺 × 8 表情 ＝ 64 張（波 3／4 補圖；有圖嗰 4 件 c1／c4／c8／c10 唔在內）
const EXEMPT_COSTUME_MISSING = ['awi_c2', 'awi_c3', 'awi_c5', 'awi_c6', 'awi_c7', 'awi_c9', 'awi_c11', 'awi_c12']
  .flatMap(s => EXPRS.map(e => s + '_' + e));
(function () {
  const missing = [];
  COSTUME_STEMS.forEach(s => EXPRS.forEach(e => { if (!fileExists(fb(s, e))) missing.push(s + '_' + e); }));
  const newMissing = missing.filter(m => !EXEMPT_COSTUME_MISSING.includes(m));
  const staleExempt = EXEMPT_COSTUME_MISSING.filter(m => {
    const [stem, expr] = [m.slice(0, m.lastIndexOf('_')), m.slice(m.lastIndexOf('_') + 1)];
    return fileExists(fb(stem, expr));
  });
  ok('服裝：缺圖總數 64 張（8 件×8 表情）', missing.length === 64, '缺 ' + missing.length + ' 張');
  ok('服裝：缺圖全部喺豁免表（無新增缺失）', newMissing.length === 0, newMissing.join(','));
  ok('服裝：豁免表無過期項（豁免咗但已有圖要 FAIL）', staleExempt.length === 0, staleExempt.join(','));
})();

/* ================= (3) 紅星立繪：ENC79_STARS ================= */
const STAR_IDS = [...extractConst('ENC79_STARS').matchAll(/id\s*:\s*"([a-z_]+)"/g)].map(m => m[1]);
ok('紅星：ENC79_STARS 17 位', STAR_IDS.length === 17, STAR_IDS.join(','));
// v543：四星原本設計摳圖入庫，零立繪豁免清空
const EXEMPT_NO_ART_STARS = [];
(function () {
  const noArt = STAR_IDS.filter(id => !fileExists(fb(id, 'base')));
  const unexpected = noArt.filter(id => !EXEMPT_NO_ART_STARS.includes(id));
  const stale = EXEMPT_NO_ART_STARS.filter(id => fileExists(fb(id, 'base')));
  ok('紅星：零立繪 0 位（同豁免表一致）', noArt.length === 0 && noArt.every(id => EXEMPT_NO_ART_STARS.includes(id)),
    '零立繪：' + noArt.join(','));
  ok('紅星：無新增零立繪', unexpected.length === 0, unexpected.join(','));
  ok('紅星：豁免表無過期項（已有圖但仍豁免要 FAIL，filter 要解凍）', stale.length === 0, stale.join(','));
  // 豁免表雙向受檢：ENC423_NO_ART 名單必須同豁免四星一致
  const noArtKeys = topKeysOf(extractConst('ENC423_NO_ART'));
  const same = noArtKeys.length === EXEMPT_NO_ART_STARS.length &&
    EXEMPT_NO_ART_STARS.every(id => noArtKeys.includes(id));
  ok('紅星：ENC423_NO_ART 名單同豁免四星一致', same, 'ENC423_NO_ART：' + noArtKeys.join(','));
})();

/* ================= (4) 作品圖：gigs_new 203 部＋poster59Path 寫死回空偵測 ================= */
(function () {
  const gigs = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/gigs_new.json'), 'utf8')).gigs;
  const works = gigs.filter(g => g.category === '作品');
  const withBrief = works.filter(g => g.posterBrief);
  ok('作品：入牆作品 203 部', works.length === 203, '實數 ' + works.length);
  ok('作品：203 部全部有 posterBrief', withBrief.length === works.length, withBrief.length + '/' + works.length);
  const fnSrc = extractFn('poster59Path');
  // v528 J3：寫死回空已修好——接檔案路徑 assets/posters/poster-<gigId>.webp（接線驗收；
  // 磁碟實存 0／203 係 P-A 出圖批嘅事，唔喺呢度扮覆蓋率）。偵測：所有 return 都係 "" 先叫寫死回空。
  const returns528 = [...fnSrc.matchAll(/return\s+([^;]+);/g)].map(m => m[1].trim());
  const hardEmpty = returns528.length > 0 && returns528.every(r => r === '""');
  ok('作品：poster59Path 唔再寫死回空（v528 J3 已接線）', !hardEmpty, fnSrc.slice(0, 120));
  const poster59PathLive = new Function('gigId', fnSrc.slice(fnSrc.indexOf('{') + 1, fnSrc.lastIndexOf('}')));
  const empty = works.filter(g => !poster59PathLive(g.id));
  ok('作品：poster59Path 已接圖（203 部全部非空）', empty.length === 0, empty.slice(0, 5).map(g => g.id).join(','));
  ok('作品：poster59Path 無效 id 回空（唔 crash）', poster59PathLive('') === '' && poster59PathLive(null) === '' && poster59PathLive(123) === '');
})();

/* ================= (5) 結局圖：ENDING410 17 格 ================= */
(function () {
  const keys = topKeysOf(extractConst('ENDING410_CAREER_NAMES'));
  ok('結局：事業格 17 格', keys.length === 17, keys.join(','));
  // v530 E1＋v551 第一波（E0/E2/E3/E4/E6 經 cg551 helper）：共 6 格有結局 CG，其餘 11 格仍純文字。
  const sceneSrc = extractFn('endingCareerScene410');
  ok('結局：E1 有結局 CG（cg_e1_solo.webp）', sceneSrc.indexOf('assets/story/ending/cg_') >= 0 && sceneSrc.indexOf('cg556') >= 0); /* v556 全屏CG動態路徑 */
  ok('結局：cg_e1_solo.webp 磁碟實存', fileExists('assets/story/ending/cg_e1_solo.webp'));
  ok('結局：v551 cg551 helper 覆蓋 E0/E2/E3/E4/E6', ['"E0"','"E2"','"E3"','"E4"','"E6"'].every(k => sceneSrc.indexOf(k) >= 0) && sceneSrc.indexOf('cg_') >= 0 && sceneSrc.indexOf('_solo.webp') >= 0);
  ok('結局：v551 五張 CG 磁碟實存', ['e0','e2','e3','e4','e6'].every(k => fileExists('assets/story/ending/cg_' + k + '_solo.webp')));
  ok('結局：endingCareerScene410 兩處 <img>（E1 直寫＋cg551 helper，其餘 11 格仍無圖）', (sceneSrc.match(/<img/g) || []).length === 2);
})();

/* ================= (6) snapshot 紀律：本地 <script src> 全部在 git／磁碟 ================= */
(function () {
  const srcs = [...new Set([...html.matchAll(/<script\s+src="([^"]+)"/g)].map(m => m[1]))]
    .filter(s => !/^https?:\/\//.test(s));
  const missing = srcs.filter(s => !fileExists(s.split('?')[0].split('#')[0]));
  ok('snapshot：本地 <script src> 全部存在（minigame395.js 在內）', missing.length === 0,
    srcs.join(',') + (missing.length ? '；缺：' + missing.join(',') : ''));
  ok('snapshot：minigame395.js 存在（30,479 字節級）', fileExists('minigame395.js') &&
    fs.statSync(path.join(ROOT, 'minigame395.js')).size > 10000);
})();

/* ================= (7) 頒獎報紙相：燒死文字相要顯式列管 ================= */
// 已知資產債豁免：得 2 張，兩張橫額都燒死「星河金碟夜・1990」（阿偉張仲有「入圍」名牌），波 4 無字重做。
// 張數變咗（加相／換相）要更新豁免，唔准靜默過關。
(function () {
  const dir = path.join(ROOT, 'assets/story/newspaper');
  const photos = fs.readdirSync(dir).filter(f => /^photo_.*\.(webp|png|jpg)$/.test(f)).sort();
  ok('報紙相：頒獎相維持已知 2 張（燒死文字相列管中）', photos.length === 2, photos.join(','));
  ok('報紙相：兩張已知相（awi／lok ceremony）在列', photos.includes('photo_awi_ceremony.webp') && photos.includes('photo_lok_ceremony.webp'), photos.join(','));
})();

/* ================= (8) 探測鏈白名單：已知候補鏈函數全部存在 ================= */
// bust／bg／全身／站位候補鏈嘅預期 404 同應有資產分開計——以下函數以外唔准新增探測鏈而不入白名單。
['dlg106Candidates', 'dlg119Candidates', 'spBustCandidates', 'spResolveBgKey',
 'enc79StandCandidates', 'enc373CardSrc', 'bust109HeroSrc'].forEach(fn => {
  ok('探測鏈白名單：' + fn + ' 存在', html.indexOf('function ' + fn + '(') >= 0);
});

/* ================= (9) 服裝 fallback 跟 tier 探針 ================= */
// 模擬：著缺圖衫（c11／c12）＋ s2／s3 玩家，候補鏈先回對應 tier stem（保留 expr），
// 臨記期 awi 只准做最後降級，唔准跳過 tier 直寫 awi。
(function () {
  const need = ['dlg106AweiTierStem', 'dlg106AweiStem', 'dlg106Candidates', 'dlg106ExprFor',
    'dlg106NormCategory', 'dlg106StemFor', 'dlg119ShadowAsset', 'dlg106HasFullbody'];
  const missingFn = need.filter(n => html.indexOf('function ' + n + '(') < 0);
  ok('fallback 探針：所需函數齊全', missingFn.length === 0, missingFn.join(','));
  if (missingFn.length) return;
  const consts = ['DLG106_CAT_TO_EXPR', 'DLG106_CATEGORIES', 'DLG106_GAZE', 'DLG119_SHADOW_STEM']
    .map(extractConst).join('\n');
  const fns = need.map(extractFn).join('\n');
  function runProbe(tier, costumeStem, category) {
    const stubs =
      'var S = { flags: { playerTierMax: ' + tier + ' } };\n' +
      'function enc79PlayerTier(){ return ' + tier + '; }\n' +
      'function enc195EnsureTierMax(){}\n' +
      'function costume265EquippedDef(){ return ' + (costumeStem ? '{ stem: "' + costumeStem + '" }' : 'null') + '; }\n';
    const src = stubs + consts + '\n' + fns +
      '\n;dlg106Candidates("awi", ' + JSON.stringify(category) + ')';
    return eval(src); // eslint-disable-line no-eval
  }
  const hasPlainAwi = (list, expr) => list.some(u => new RegExp('/awi_' + expr + '\\.(webp|png)').test(u));
  const hasStem = (list, stem, expr) => list.some(u => u.indexOf('/' + stem + '_' + expr + '.') >= 0);
  // tier stem 必須排喺臨記期 awi 之前（降級只准最後，唔准跳過 tier 直寫 awi）
  const tierBeforeAwi = (list, tierStem, expr) => {
    const ti = list.findIndex(u => u.indexOf('/' + tierStem + '_' + expr + '.') >= 0);
    const ai = list.findIndex(u => new RegExp('/awi_' + expr + '\\.(webp|png)').test(u));
    return ti >= 0 && (ai < 0 || ti < ai);
  };

  // s2 玩家著缺圖 c11：鏈尾先 awi_s2_smile（保留表情），臨記期 awi_smile 只准做最後降級
  let c = runProbe(2, 'awi_c11', 'happy');
  ok('fallback s2＋c11：候補鏈含 awi_s2_smile（保留表情）', hasStem(c, 'awi_s2', 'smile'), c.join(' | '));
  ok('fallback s2＋c11：awi_s2_smile 排喺臨記期 awi_smile 之前', tierBeforeAwi(c, 'awi_s2', 'smile'), c.join(' | '));
  ok('fallback s2＋c11：候補鏈含 awi_s2_base', hasStem(c, 'awi_s2', 'base'));
  ok('fallback s2＋c11：awi_s2_base 排喺臨記期 awi_base 之前', tierBeforeAwi(c, 'awi_s2', 'base'));
  // s3 玩家著缺圖 c12：鏈尾先 awi_s3_think
  c = runProbe(3, 'awi_c12', 'think');
  ok('fallback s3＋c12：候補鏈含 awi_s3_think', hasStem(c, 'awi_s3', 'think'), c.join(' | '));
  ok('fallback s3＋c12：awi_s3_think 排喺臨記期 awi_think 之前', tierBeforeAwi(c, 'awi_s3', 'think'));
  // tier 0 玩家著缺圖 c11：tier stem 本身就係 awi，awi_smile 正確（唔係寫死，係跟 tier）
  c = runProbe(0, 'awi_c11', 'happy');
  ok('fallback tier0＋c11：tier stem 即 awi，候補鏈含 awi_smile', hasStem(c, 'awi', 'smile'));
  // 無著衫 s2 玩家：直出 awi_s2，臨記期 awi 只准做最後降級
  c = runProbe(2, null, 'happy');
  ok('fallback 無衫 s2：首選 awi_s2_smile', c.length > 0 && c[0].indexOf('/awi_s2_smile.') >= 0, c.join(' | '));
  ok('fallback 無衫 s2：awi_s2_smile 排喺臨記期 awi_smile 之前', tierBeforeAwi(c, 'awi_s2', 'smile'));
  // 404 上限唔放寬：每句候補鏈最多 12 條（衫／tier／降級 awi 各 expr＋base webp／png）；
  // 實際 404 只嚟自缺圖嗰族——tier＋awi 圖齊全，缺圖衫每句仍係最多 4 次 404
  c = runProbe(2, 'awi_c11', 'happy');
  ok('fallback：每句候補鏈 ≤12 條（404 上限唔放寬）', c.length <= 12, '實數 ' + c.length);
})();

console.log('ASSET_INTEGRITY525: ' + (fails.length ? fails.length + ' FAIL' : 'ALL PASS'));
if (fails.length) process.exit(1);
