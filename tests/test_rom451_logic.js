// v451 ROM451 感情尾段呈現修復邏輯測試：mapTip rank、N17 讓路、story／awards 互斥閘。
// v533 規格變更：地點面板同地點待處理劇情出齊＋標女角名／階段（刪 tip 第一卡＋
// fallback＋第二卡三段揀選），pin 加 count／names＋數字徽，手帳下一步指明地點，
// commit 後 ending offer 唔再被 commit 旗擋。以下斷言跟新規格，唔係放寬。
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
let _openRows533 = [];
let _locById533 = {};
const StoryOC = {
  isDone(id){ return _doneEndings.has(id); },
  findNodeRaw(id){ return { id }; },
  evalNode(node){ return { ok: _pendingEndings.has(node.id) }; },
  listOpen(opts){
    if(!opts || opts.checkNodePhase!==true || opts.player!==true || opts.ignoreSheetLoc!==true)
      throw new Error('listOpen 口徑唔啱: ' + JSON.stringify(opts));
    return { open: _openRows533.slice(), done: [], locked: [] };
  }
};
const ROM159_WOMEN = {
  hiu:{ name:'林曉晴' }, choi:{ name:'周采兒' }, lan:{ name:'藍若曦' },
  xu:{ name:'徐寶珊' }, yip:{ name:'葉敏芝' }, so:{ name:'蘇芷茵' }
};
function storyNodeLocId(node){ return (node && _locById533[node.id]) || null; }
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
  extractFn('romance533PendingRows'),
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

/* ---- v533 helper：who／stage／lane／loc／排序 ---- */
_lockedWho = 'lan'; S.dayIndex = 1080; _pendingEndings = new Set(); _doneEndings = new Set(['R_choi_meet']);
_openRows533 = [
  { id:'R_xu_meet', title:'春茗' }, { id:'R_hiu_meet', title:'休息角' },
  { id:'R_lan_crisis', title:'抉擇' }, { id:'N8', title:'選美' },
  { id:'R_choi_meet', title:'走廊' }, { id:'A_ko_push1', title:'心事' },
  { id:'R_so_ending', title:'收尾' }, { id:'CMT_yip_commit', title:'赴約' }
];
_locById533 = { R_xu_meet:'tvb_longmen', R_hiu_meet:'tvb_longmen', R_lan_crisis:'tvb_longmen',
  N8:'tvb_longmen', A_ko_push1:'tvb_longmen', R_so_ending:'rec_wanchai', CMT_yip_commit:'tvb_kowloon' };
const rows533 = romance533PendingRows();
ok('v533 helper：已完成節點唔入 pending', !rows533.some(r=>r.id==='R_choi_meet'));
ok('v533 helper：rank 排序主線→鎖定 crisis→其他 ending→其餘同級原序',
  rows533.map(r=>r.id).join(',') === 'N8,R_lan_crisis,R_so_ending,R_xu_meet,R_hiu_meet,A_ko_push1,CMT_yip_commit');
const xu533 = rows533.find(r=>r.id==='R_xu_meet');
ok('v533 helper：who／girlName／stage／lane／locId 齊',
  xu533.who==='xu' && xu533.girlName==='徐寶珊' && xu533.stage==='初遇' &&
  xu533.lane==='感情線 · 徐寶珊' && xu533.locId==='tvb_longmen' && xu533.locIds[0]==='tvb_longmen');
ok('v533 helper：主線／人物線分類同階段字眼',
  rows533.find(r=>r.id==='N8').lane==='主線' &&
  rows533.find(r=>r.id==='A_ko_push1').lane==='人物線' &&
  rows533.find(r=>r.id==='A_ko_push1').stage==='心事' &&
  rows533.find(r=>r.id==='R_lan_crisis').stage==='抉擇' &&
  rows533.find(r=>r.id==='R_so_ending').stage==='收尾' &&
  rows533.find(r=>r.id==='CMT_yip_commit').stage==='赴約' &&
  rows533.find(r=>r.id==='CMT_yip_commit').girlName==='葉敏芝');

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
ok('v533 mapTip：refreshStoryMapTips 用 helper 分組，一地一 tip 加 count／names',
  refreshSeg.includes('romance533PendingRows().forEach') && refreshSeg.includes('count:0, names:[]') &&
  refreshSeg.includes('tip533.count += 1') && refreshSeg.includes('r.rank < tip533._rank533') &&
  refreshSeg.includes('delete byLoc[loc]._rank533'));
const commitSeg = seg('function romance422AddCommitMapTips(byLoc){', 'function romance422LocName(locId){');
ok('mapTip：commit tip 只被較優先候選擋住',
  commitSeg.includes('existingRank451 <= commitRank451') &&
  !commitSeg.includes('if(!def || !def.loc || byLoc[def.loc]) return;'));
const storyCardSeg = seg('let storyActAdded = false;', '/* v20a384');
ok('v533 地點卡：同地點出齊逐張 add，副行標 lane＋stage，舊三段揀選已刪',
  storyCardSeg.includes('rows533.forEach(r533=>') &&
  storyCardSeg.includes('[r533.lane, r533.stage].filter(Boolean).join(" · ")') &&
  storyCardSeg.includes('StoryPlay.start(r533.id)') &&
  !storyCardSeg.includes('others423') && !storyCardSeg.includes('romance451PickByRank'));
ok('v533 地點卡：commit 卡 id 去重、已完成灰卡保留',
  storyCardSeg.includes('commitIds533.has(r.id)') && storyCardSeg.includes('addDoneStoryLabel(doneTitle533)'));
const drawSeg533 = seg('function drawMap(){', 'function drawMap._pinPos');
ok('v533 pin：aria 補宗數同名字、count>1 出數字徽、舊檔防禦讀取',
  html.includes('storyNames533.join("、") + "等"') && html.includes('mark-story-n533') &&
  html.includes('Number(tip533 && tip533.count) || 1') && html.includes('Array.isArray(tip533.names)'));
const peopleSeg533 = seg('function rom159PeopleHtml(){', 'function rom159SoMeetGate(){');
ok('v533 手帳：已相識下一步指地點＋標題＋階段，TailClue 優先',
  peopleSeg533.includes('pending533.find(r=> r && r.who===k)') &&
  peopleSeg533.includes('下一步：${locName533?') && peopleSeg533.includes('（${next533.stage}）') &&
  peopleSeg533.indexOf('clue422.kind==="commit"') < peopleSeg533.indexOf('pending533.find'));
const syncSeg533 = seg('function romance422SyncTailOffers(){', 'function romance422AddCommitMapTips(byLoc){');
ok('v533 尾段：commit 旗唔再擋 ending offer，crisis 維持 commit 前先寫',
  syncSeg533.includes('const committed533 = romance422StoryFlag("flag_"+who+"_commit");') &&
  syncSeg533.includes('if(!committed533) openTail(crisisId') &&
  !syncSeg533.includes('flag_"+who+"_commit")) return [];'));

console.log(fails.length ? ('FAILURES: ' + fails.join(' | ')) : 'ALL PASS');
process.exit(fails.length ? 1 : 0);
