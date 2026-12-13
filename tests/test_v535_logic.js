// v535 五項 P1 修復票 — 邏輯＋靜態測試（抽 index.html 真函數喺沙盒行）。
// P1-1 拍攝日地圖主掣／P1-2 確認彈窗快照／P1-3 人脈 met 統一＋剪影＋書面語／
// P1-4 WF4 事件卡 keepScene＋場景圖重映射／P1-5 到訪成本＋同日重入免費＋排程回復。
// 用法：node tests/test_v535_logic.js
const fs = require('fs');
const path = require('path');
const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
let pass = 0, fail = 0;
function ok(name, cond){
  if(cond){ pass++; console.log('  ok - ' + name); }
  else { fail++; console.log('  FAIL - ' + name); }
}
function extractFn(decl){
  const i = html.indexOf(decl);
  if(i < 0) throw new Error('fn not found: ' + decl);
  let j = html.indexOf('{', i), depth = 0, k = j;
  for(; k < html.length; k++){
    if(html[k] === '{') depth++;
    else if(html[k] === '}'){ depth--; if(depth === 0){ k++; break; } }
  }
  return html.slice(i, k);
}
function seg(a, b){
  const i = html.indexOf(a), j = html.indexOf(b, i);
  if(i < 0 || j < 0) throw new Error('seg not found: ' + a);
  return html.slice(i, j);
}

/* ---------- P1-5 到訪：同日重入免費（真函數） ---------- */
(function(){
  var S = { dayIndex: 5 };
  const src = 'const TRAVEL114_DAILY_CAP = 2;\n' +
    ['function travel114State','function travel114Remain','function travel114IsFree','function travel114TrySpend']
      .map(extractFn).join('\n') +
    '\nreturn { travel114Remain, travel114IsFree, travel114TrySpend };';
  const api = new Function('S', src)(S);
  ok('P1-5 首次入場扣 1＋寫 lastLoc', api.travel114TrySpend({}, 'cafe_cha') === true && S.travel114.used === 1 && S.travel114.lastLoc === 'cafe_cha');
  ok('P1-5 同日重入同一地點免費', api.travel114TrySpend({}, 'cafe_cha') === true && S.travel114.used === 1);
  const loaded = JSON.parse(JSON.stringify(S));
  const api2 = new Function('S', src)(loaded);
  ok('P1-5 重載後重入同一地點仍免費', api2.travel114TrySpend({}, 'cafe_cha') === true && loaded.travel114.used === 1);
  ok('P1-5 去第二個地點照扣', api.travel114TrySpend({}, 'agency_ho') === true && S.travel114.used === 2);
  ok('P1-5 額度用完入最後地點免費、其他地點被擋',
    api.travel114TrySpend({}, 'agency_ho') === true && api.travel114TrySpend({}, 'tvb_longmen') === false && S.travel114.used === 2);
  S.dayIndex = 6;
  ok('P1-5 換日重入照扣（lastLoc 唔跨日）', api.travel114TrySpend({}, 'agency_ho') === true && S.travel114.used === 1);
})();

/* ---------- P1-1 拍攝日主掣＋P1-5 成本行（真 paintBar） ---------- */
(function(){
  function fakeEl(){
    const el = { _html:'', textContent:'', style:{}, onclick:null,
      classList:{ _s:new Set(), add(...c){ c.forEach(x=>this._s.add(x)); },
        remove(...c){ c.forEach(x=>this._s.delete(x)); },
        contains(c){ return this._s.has(c); }, toggle(){} },
      setAttribute(){}, getAttribute(){ return null; } };
    Object.defineProperty(el, 'innerHTML', { get(){ return this._html; }, set(v){ this._html = v; } });
    return el;
  }
  var els = {};
  var document = { getElementById(id){ if(!els[id]) els[id] = fakeEl(); return els[id]; } };
  var S = { dayIndex:0, stamina:50, stress:10, fame:0, popularity:0, money:1000,
    weekPlan:['shoot:sh1','rest','scout_all','scout_all','scout_all','scout_all','rest'],
    flags:{}, homeEditable:false,
    shoots:[{ id:'sh1', gigId:'g1', workTitle:'龍虎風雲', title:'《龍虎風雲》男主角', roleLabel:'男主角', locId:'film_lion' }],
    booked:[] };
  var GIGS = [{ id:'g1', workTitle:'龍虎風雲', roleLabel:'男主角', loc:'film_lion' }];
  var LOCS = [{ id:'film_lion', name:'獅子山片場' }];
  var planLabel = (id)=> String(id||'').indexOf('shoot:')===0 ? '拍攝' : String(id||'').indexOf('job:')===0 ? '試鏡' : '到處逛逛';
  var fmtDate = ()=> '1990年1月1日（一）';
  var fmtDateShort = ()=> '1990/1/1';
  var dateObj = ()=> new Date(1990, 0, 1);
  var calendarSeason = ()=> '春';
  var travel114Remain = ()=> 2;
  var sick = false;
  var conseq61IsSickToday = ()=> sick;
  var conseq61State = ()=> ({ sick:{ to:2, hosp96Treated:false } });
  var toast = ()=>{};
  const FNS535 = ['function weekdayIdx','function todayPlanId','function isMapDay','function todayIsForcedDay',
   'function todayHasSoftSchedule','function todayFact525','function paintBar'];
  for(let i=0;i<FNS535.length;i++) eval(extractFn(FNS535[i]));
  paintBar();
  let hint = els['map-hint'].innerHTML;
  ok('P1-1 拍攝日出 map-start-today 大掣＋開始拍攝＋戲名崗位地點',
    hint.indexOf('id="map-start-today"') >= 0 && hint.indexOf('開始拍攝') >= 0 &&
    hint.indexOf('《龍虎風雲》 · 男主角 · 獅子山片場') >= 0 && hint.indexOf('min-height:56px') >= 0);
  ok('P1-1 強制日頂欄顯示今日已排定行程（唔報到訪次數）',
    els['hud-travel431'].textContent === '今日已排定行程');
  S.weekPlan[0] = 'job:g1';
  S.booked = [{ gigId:'g1', title:'《龍虎風雲》男主角', workTitle:'龍虎風雲', roleLabel:'男主角' }];
  paintBar();
  hint = els['map-hint'].innerHTML;
  ok('P1-1 試鏡日掣名前往試鏡＋戲名崗位',
    hint.indexOf('前往試鏡') >= 0 && hint.indexOf('《龍虎風雲》 · 男主角') >= 0);
  sick = true;
  paintBar();
  hint = els['map-hint'].innerHTML;
  ok('P1-1 病假強制日掣名處理病假安排', hint.indexOf('處理病假安排') >= 0);
  sick = false;
  S.weekPlan[0] = 'scout_all';
  paintBar();
  hint = els['map-hint'].innerHTML;
  ok('P1-5 地圖日底部成本行（扣 1 次＋還可到訪 N 次）＋過一日掣保留',
    hint.indexOf('點選地點入場，每次扣 1 次到訪（今日還可到訪 2 次）') >= 0 &&
    hint.indexOf('id="map-end-day"') >= 0 && hint.indexOf('id="map-start-today"') < 0);
})();

/* ---------- P1-3 人脈 met 統一＋剪影＋感情段（真函數） ---------- */
(function(){
  var S = { npcs:{ colleague:8, reporter:3, agent:12, director:4, rival:6 }, story:{ flags:{}, done:{} } };
  var NPCS = {
    colleague:{ id:'colleague', name:'林曉晴', role:'同期演員', face:'f1', homes:['tvb_longmen'] },
    director:{ id:'director', name:'張子駿', role:'獨立導演', face:'f2', homes:['film_cotton'] },
    rival:{ id:'rival', name:'高俊傑', role:'對手演員', face:'f3', homes:['tvb_longmen'] },
    reporter:{ id:'reporter', name:'周采兒', role:'娛樂記者', face:'f4', homes:['rec_star'] },
    lan:{ id:'lan', name:'藍若曦', role:'電視台場記', face:'f5', homes:['tvb_longmen'] },
    xu:{ id:'xu', name:'徐寶珊', role:'廣告界女強人', face:'f6', homes:['ad_central'] },
    yip:{ id:'yip', name:'葉敏芝', role:'電視台藝員', face:'f7', homes:['tvb_longmen'] },
    so:{ id:'so', name:'蘇芷茵', role:'唱片公司歌手', face:'f8', homes:['rec_wanchai'] },
    agent:{ id:'agent', name:'何生', role:'經理人', face:'f9', homes:['agency_ho'] },
  };
  var LOCS = [{ id:'tvb_longmen', name:'星河電視台' }, { id:'film_cotton', name:'紅棉影業' },
    { id:'rec_star', name:'天星音樂' }, { id:'ad_central', name:'中環廣告' },
    { id:'rec_wanchai', name:'灣仔唱片' }, { id:'agency_ho', name:'何生事務所' }];
  var PORTRAITS = new Proxy({}, { get:()=>'face.png' });
  var affNextUnlock = ()=> ({ label:'閒談' });
  var favDots112 = ()=> '♥';
  var metSet = {};
  var rom176WomanMet = (k)=> !!metSet[k];
  var ROM159_WOMEN = {};
  ['hiu','choi','lan','xu','yip','so'].forEach(k=>{
    ROM159_WOMEN[k] = { name:{hiu:'林曉晴',choi:'周采兒',lan:'藍若曦',xu:'徐寶珊',yip:'葉敏芝',so:'蘇芷茵'}[k],
      meet:'R_'+k+'_meet', spots:[], phase:1 };
  });
  var rom159LockedWho = ()=> null;
  var rom159State = ()=> ({ enc:{}, dates:{} });
  var rom159RelOf = ()=> 0;
  var romance533PendingRows = ()=> [];
  var BR89_ARC_LINES = [];
  var endingFlag410 = ()=> false;
  eval(extractFn('function rom159PeopleHtml'));
  eval(extractFn('function people72Html'));
  let h = people72Html();
  ok('P1-3 未識任何女角：標題已見面 0 位（好感種子唔當見面）', h.indexOf('已見面 0 位') >= 0);
  ok('P1-3 未見面女角剪影行（？？？＋尚未見面＋opacity.55，唔出名／職銜）',
    (h.match(/？？？/g) || []).length === 6 && h.indexOf('opacity:.55') >= 0 &&
    h.indexOf('林曉晴') < 0 && h.indexOf('同期演員') < 0 && h.indexOf('葉敏芝') < 0);
  ok('P1-3 未識任何人感情線段連標題唔出', h.indexOf('感情線</h3>') < 0 && rom159PeopleHtml() === '');
  ok('P1-3 何生／職員／對手照常出名（種子已相識）',
    h.indexOf('何生') >= 0 && h.indexOf('張子駿') >= 0 && h.indexOf('高俊傑') >= 0);
  metSet = { hiu:true };
  h = people72Html();
  ok('P1-3 見過一位：標題已見面 1 位＋該行出名、其餘仍剪影',
    h.indexOf('已見面 1 位') >= 0 && h.indexOf('林曉晴') >= 0 &&
    (h.match(/？？？/g) || []).length === 5 && h.indexOf('周采兒') < 0);
  ok('P1-3 感情線段只出已見面者＋鎖定說明書面語去數字',
    h.indexOf('感情線</h3>') >= 0 &&
    h.indexOf('感情進度到達『心意已定』後便會鎖定一位，之後不能更改') >= 0 &&
    h.indexOf('關係 5') < 0 && h.indexOf('排他鎖') < 0);
  metSet = { yip:true, so:true };
  h = people72Html();
  ok('P1-3 對照表補齊 yip／so（已見面 2 位）', h.indexOf('已見面 2 位') >= 0 && h.indexOf('葉敏芝') >= 0 && h.indexOf('蘇芷茵') >= 0);
  ok('P1-3 組標題已結算（唔再已埋單）＋fallback 書面語',
    h.indexOf('已結算') >= 0 && h.indexOf('已埋單') < 0 && h.indexOf('尚未見過紅星') >= 0);
})();

/* ---------- P1-5 排程回復（真函數＋stub 呈現層） ---------- */
(function(){
  var S = { dayIndex:2, weekPlan:['scout_all','rest','train_acting','scout_all','scout_all','scout_all','rest'],
    shoots:[{ id:'sh9', doneDays:0 }], pendingPlaceShoot:null };
  var modalCalls = [], saveCount = 0, placed = [];
  var modal = (body, btns)=>{ modalCalls.push({ body, btns }); };
  var saveQ = ()=>{ saveCount++; };
  var weekdayIdx = (d)=> ((d % 7) + 7) % 7;
  var weekdayName = (i)=> ['一','二','三','四','五','六','日'][i];
  var previewShootPlacement = ()=> ({ displaced:[{ wd:2, name:'演技訓練' }], freeCount:1 });
  var placeShootOnPlan = (sh)=>{ placed.push(sh.id); S.weekPlan[2] = 'shoot:' + sh.id; };
  var runScheduleFromToday = ()=>{};
  var _placeShootRecovery535 = false;
  var _placeShootDone535 = {};
  eval(extractFn('function confirmPlaceShoot'));
  eval(extractFn('function placeShootRecover535'));
  confirmPlaceShoot(S.shoots[0], 2, ()=>{});
  ok('P1-5 排程彈窗前寫回復旗＋saveQ',
    S.pendingPlaceShoot && S.pendingPlaceShoot.shootId === 'sh9' && S.pendingPlaceShoot.fromWeekday === 2 && saveCount >= 1);
  ok('P1-5 正常彈窗無回復句、文案書面語',
    modalCalls[0].body.indexOf('上次在拍攝排程時離開') < 0 && modalCalls[0].body.indexOf('空日不足') >= 0);
  modalCalls = [];
  ok('P1-5 晨鏈見旗重開排程彈窗＋回復句',
    placeShootRecover535() === true && modalCalls.length === 1 &&
    modalCalls[0].body.indexOf('上次在拍攝排程時離開——簽約金已入帳，不會重扣，請完成排程。') >= 0);
  modalCalls[0].btns[0].on();
  ok('P1-5 完成排程清旗＋saveQ＋已排位',
    S.pendingPlaceShoot === null && placed.indexOf('sh9') >= 0);
  ok('P1-5 已完成後晨鏈唔再彈（防重入循環）', placeShootRecover535() === false);
  S.shoots = [{ id:'shX', doneDays:0 }];
  S.weekPlan = ['scout_all','rest','train_acting','scout_all','scout_all','scout_all','rest'];
  S.pendingPlaceShoot = { shootId:'gone', fromWeekday:2, day:2 };
  modalCalls = [];
  ok('P1-5 旗指向不存在 shoot：清旗唔彈',
    placeShootRecover535() === false && S.pendingPlaceShoot === null && modalCalls.length === 0);
  ok('P1-5 舊檔 heal：無旗未排位＋要佔位補彈',
    placeShootRecover535() === true && modalCalls.length === 1 &&
    modalCalls[0].body.indexOf('簽約金已入帳，不會重扣') >= 0);
  S.shoots[0]._v392defer = true;
  S.pendingPlaceShoot = null;
  modalCalls = [];
  ok('P1-5 heal 唔彈已留待下週（_v392defer）', placeShootRecover535() === false && modalCalls.length === 0);
})();

/* ---------- 靜態斷言：P1-2／P1-4／文案 ---------- */
(function(){
  const snap = seg('function storyStageSceneHtml527(){', 'function pickChoice(');
  ok('P1-2 快照 remove sp-mode-choices＋inline bottom 58px',
    snap.indexOf('clone.classList.remove("sp-mode-choices")') >= 0 && snap.indexOf('clone.style.bottom = "58px"') >= 0);
  ok('P1-2 收尾 快照連抉擇紙＋原選項掣（原 rect 定位、disabled/aria-hidden、整紙壓暗、紙面貼底）',
    snap.indexOf('querySelector(".sp-choices")') >= 0 && snap.indexOf('pc527.querySelectorAll("button")') >= 0 &&
    snap.indexOf('e.disabled=true') >= 0 && snap.indexOf('brightness(.68)') >= 0 && snap.indexOf('bottom:0;height:calc(262px') >= 0);
  ok('P1-2 modal wrapper 唔再加 sp-choices-layout（fix2：scenePlain535 連 story-play 都唔帶）',
    html.indexOf('bd527.className = "modal-scene527" + (opts.scenePlain535 ? "" : " story-play");') >= 0 &&
    html.indexOf('modal-scene527 story-play sp-choices-layout') < 0);
  const wf4 = seg('function wf4PlayEvent(', 'function wf4Fire(');
  ok('P1-4 fix2＋收尾 WF4 三態共用 sceneOpt535 全屏底，有底卡內無橫幅、無圖 fallback 先保留橫幅',
    (wf4.match(/\.\.\.sceneOpt535/g) || []).length === 3 && wf4.indexOf('scenePlain535:true') >= 0 &&
    (wf4.match(/keepScene397:true/g) || []).length === 1 && wf4.indexOf('sceneOpt535.sceneHtml?"":sceneHtml105') >= 0);
  ok('P1-4 fix2 排程彈窗地圖底＋紅星書面語＋收尾 planMeta 未知 id fallback「已安排活動」唔出 raw id',
    html.indexOf('placeScene535') >= 0 && html.indexOf('area:"片場一帶"') >= 0 && html.indexOf('name:"已安排活動"') >= 0 && html.indexOf('name:id, hint:""') < 0);
  const table = seg('const WF4_SCENE_OVERRIDE134 = {', '};');
  ok('P1-4 場景圖重映射 day08／day16 天台、day17 樓梯、st16 屋邨',
    table.indexOf('wf4_ev_day08:"assets/story/locs/bg_154_rooftop.jpg"') >= 0 &&
    table.indexOf('wf4_ev_day16:"assets/story/locs/bg_154_rooftop.jpg"') >= 0 &&
    table.indexOf('wf4_ev_day17:"assets/story/locs/bg_wf4_stairs535.jpg"') >= 0 &&
    table.indexOf('wf4_ev_st16:"assets/story/locs/bg_wf4_estate535.jpg"') >= 0);
  ok('P1-5 pin aria 入場扣 1 次到訪＋同日重入免費句',
    html.indexOf('入場扣 1 次到訪') >= 0 && html.indexOf('同日重入同一地點不扣到訪') >= 0);
  ok('P1-3 階段名越來越接近（兩表）＋舊名退役',
    (html.match(/"越來越接近","心意已定"/g) || []).length === 2 && html.indexOf('越嚟越近') < 0);
  const br = seg('const BR89_ARC_LINES = [', 'function br89ArcStatusHtml');
  ok('P1-3 BR89 結算書面語（無埋單：）', br.indexOf('埋單：') < 0 && br.indexOf('結算：') >= 0);
  ok('P1-3 鎖定警告書面語三句',
    html.indexOf('再進一步便會鎖定') >= 0 && html.indexOf('一旦正式成為情侶便不能更改') >= 0 &&
    html.indexOf('選擇這一步之後，便不能再追求她') >= 0);
  ok('P1-5 晨鏈回復環接線＋normalize 預設',
    html.indexOf('placeShootRecover535()') >= 0 && html.indexOf('o.pendingPlaceShoot=null') >= 0);
})();

console.log('---');
console.log('V535 LOGIC: ' + pass + ' pass / ' + fail + ' fail');
process.exit(fail ? 1 : 0);
