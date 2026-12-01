// v451 ROM451 感情尾段呈現修復邏輯測試：mapTip rank、N17 讓路、story／awards 互斥閘。
// 用法：node tests/test_rom451_logic.js [path-to-index.html]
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
function seg(a, b){
  const i = html.indexOf(a);
  if(i < 0) return '';
  const j = b ? html.indexOf(b, i + a.length) : -1;
  return j > i ? html.slice(i, j) : html.slice(i);
}

/* ---- sandbox ---- */
let S = { dayIndex: 1080, homeEditable: false };
let _lockedWho = 'lan';
let _pendingEndings = new Set(['R_lan_ending']);
let _doneEndings = new Set();
let _nextMain = { id: 'N17' };
let _ceremonyOn = false;
let _storyActive = false;
let _storyPlayLocked = false;
function rom159LockedWho(){ return _lockedWho; }
const StoryOC = {
  isDone(id){ return _doneEndings.has(id); },
  findNodeRaw(id){ return { id }; },
  evalNode(node){ return { ok: _pendingEndings.has(node.id) }; }
};
function ending78Locked(){ return false; }
function ending78Gate(){ return false; }
function isStoryPlayActive(){ return _storyActive; }
function awards62CeremonyActive(){ return _ceremonyOn; }
function story165NextOpen(){ return _nextMain; }

eval([
  extractFn('romance451LockedWho'),
  extractFn('romance451IsMainlineId'),
  extractFn('romance451HasPendingRomanceEnding'),
  extractFn('romance451N17ShouldYield'),
  extractFn('romance451StoryRank'),
  extractFn('romance451PickByRank'),
  extractFn('story165CanPlay')
].join('\n'));

/* ---- rank ---- */
ok('rank：主線 N 節點維持 0', romance451StoryRank('N8') === 0 && romance451StoryRank('N6F') === 0);
ok('rank：鎖定女角 commit／ending／crisis 依次 1／2／3',
  romance451StoryRank('CMT_lan_commit') === 1 &&
  romance451StoryRank('R_lan_ending') === 2 &&
  romance451StoryRank('R_lan_crisis') === 3);
ok('rank：其他 R ending 為 4、非鎖定 crisis 為 6',
  romance451StoryRank('R_hiu_ending') === 4 && romance451StoryRank('R_hiu_crisis') === 6);
ok('pick：鎖定 crisis 壓過非鎖定 crisis',
  romance451PickByRank([{ id: 'R_hiu_crisis' }, { id: 'R_lan_crisis' }]).id === 'R_lan_crisis');
ok('pick：主線壓過鎖定 crisis',
  romance451PickByRank([{ id: 'R_lan_crisis' }, { id: 'N8' }]).id === 'N8');
ok('pick：同級保持 listOpen 原次序',
  romance451PickByRank([{ id: 'R_choi_meet' }, { id: 'R_xu_meet' }]).id === 'R_choi_meet');
_lockedWho = null;
ok('rank：未鎖定時不提升感情尾段',
  romance451StoryRank('R_lan_crisis') === 6 && romance451StoryRank('R_lan_ending') === 4);
_lockedWho = 'lan';

/* ---- N17 讓路 ---- */
S.dayIndex = 1080; _pendingEndings = new Set(['R_lan_ending']); _doneEndings = new Set();
ok('N17：有可播 R ending 時 rank 降至 5', romance451StoryRank('N17') === 5);
ok('N17：有可播 R ending 時應讓路', romance451N17ShouldYield() === true);
_nextMain = { id: 'N17' }; _ceremonyOn = false; _storyActive = false; _storyPlayLocked = false;
ok('CanPlay：N17 讓路時返 null（不強制播）', story165CanPlay() === null);
S.dayIndex = 1096;
ok('N17：backstopDay 1096 後不再讓路', romance451N17ShouldYield() === false && romance451StoryRank('N17') === 0);
ok('CanPlay：backstop 後照返 N17', story165CanPlay() && story165CanPlay().id === 'N17');
S.dayIndex = 1080; _pendingEndings = new Set();
ok('N17：無可播 R ending 時維持 rank 0', romance451StoryRank('N17') === 0 && story165CanPlay().id === 'N17');
_nextMain = { id: 'N16' }; _pendingEndings = new Set(['R_lan_ending']);
ok('CanPlay：非 N17 主線不受讓路影響', story165CanPlay() && story165CanPlay().id === 'N16');
_ceremonyOn = true;
ok('CanPlay：典禮進行中仍返 null', story165CanPlay() === null);
_ceremonyOn = false; _storyActive = true;
ok('CanPlay：story 進行中仍返 null', story165CanPlay() === null);
_storyActive = false;

/* ---- 靜態接線 ---- */
const startSeg = seg('function start(idOrNode, opts){', 'render();');
ok('互斥：StoryPlay.start 有典禮閘且在建立會話之前',
  startSeg.includes('awards62CeremonyActive()') && startSeg.indexOf('awards62CeremonyActive()') < startSeg.indexOf('_sess = {'));
const openLocSeg = seg('function openLoc(id, opts){', 'const spent118');
ok('互斥：openLoc 典禮閘在出行額度扣除之前',
  openLocSeg.includes('awards62CeremonyActive()') && openLocSeg.indexOf('awards62CeremonyActive()') < openLocSeg.indexOf('travel114TrySpend(opts, id)'));
const awardsSeg = seg('function awards213PlayBookedEvening(thenFn){', 'function awards213EveningThen(fn){');
ok('互斥：awards213PlayBookedEvening 有 story active／locked 閘且在播典禮之前',
  awardsSeg.includes('isStoryPlayActive()') && awardsSeg.includes('_storyPlayLocked') &&
  awardsSeg.indexOf('isStoryPlayActive()') < awardsSeg.indexOf('awards213PlayDecision'));
const refreshSeg = seg('function refreshStoryMapTips(){', 'function pruneMapTips(){');
ok('mapTip：refreshStoryMapTips 按 rank 取代同地點候選',
  refreshSeg.includes('romance451StoryRank(r.id)') && refreshSeg.includes('existingRank451 <= rank451') &&
  !refreshSeg.includes('if(!loc || byLoc[loc]) return;'));
const commitSeg = seg('function romance422AddCommitMapTips(byLoc){', 'function romance422LocName(locId){');
ok('mapTip：commit tip 只被較優先候選擋住',
  commitSeg.includes('existingRank451 <= commitRank451') &&
  !commitSeg.includes('if(!def || !def.loc || byLoc[def.loc]) return;'));
const storyCardSeg = seg('/* tip path */', '/* v20a384');
ok('地點卡：第一卡入場後按 rank 改用更優先節點、第二卡同 rank 選取',
  storyCardSeg.includes('rankOf451(pick451.id) < rankOf451(nid)') &&
  storyCardSeg.includes('romance451PickByRank(others423)'));

console.log(fails.length ? ('FAILURES: ' + fails.join(' | ')) : 'ALL PASS');
process.exit(fails.length ? 1 : 0);
