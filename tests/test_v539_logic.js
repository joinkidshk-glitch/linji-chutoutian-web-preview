// v539 即派擔正婉拒權矩陣：12 行擔正確認 modal、婉拒零懲罰唔重派、接受同舊流程、
// 非擔正唔出確認、dismiss 押後、tv_114 雙通道口徑、舊檔兼容、稱號頁口徑註。
const fs=require('fs'),path=require('path'),vm=require('vm');
const html=fs.readFileSync(path.join(__dirname,'..','index.html'),'utf8');
const gigs=JSON.parse(fs.readFileSync(path.join(__dirname,'..','content','gigs_new.json'),'utf8')).gigs;
let pass=0,fail=0; function ok(n,c){ if(c){pass++;console.log('  ok - '+n);}else{fail++;console.log('  FAIL - '+n);} }
function extractConst(name){ const i=html.indexOf('const '+name+' ='); if(i<0)throw new Error(name);
  let d=0,st=false,j=i; for(;j<html.length;j++){const c=html[j];
    if(c==='{'||c==='['){d++;st=true;} else if(c==='}'||c===']'){d--;if(st&&d===0){j++;break;}}}
  return html.slice(html.indexOf('=',i)+1,j); }
function extractFn(name){ const i=html.indexOf('function '+name+'('); if(i<0)throw new Error(name);
  let d=0,j=html.indexOf('{',i); for(;j<html.length;j++){ if(html[j]==='{')d++; else if(html[j]==='}'){d--;if(d===0)break;} }
  return html.slice(i,j+1); }
const sb={console,GIGS:gigs,STORY_WIRE:null};
sb.modalCalls=[]; sb.moneyLog=[]; sb.toastLog=[];
sb.modal=(h,btns,opts)=>{ sb.modalCalls.push({html:h,buttons:btns||[],opts:opts||{}}); };
sb.apply=d=>{ if(d&&d.money) sb.moneyLog.push(d.money); };
sb.toast=t=>sb.toastLog.push(t);
sb.saveQ=()=>{}; sb.paintBar=()=>{}; sb.drawMap=()=>{};
sb.chk101Html=()=>''; sb.fmtDateWeek471=()=>'';
sb.weekdayIdx=()=>0;
sb.shootSpanFor=g=>Number(g&&g.days)||10;
sb.gigPayExact=g=>Array.isArray(g.pay)?Math.round((g.pay[0]+g.pay[1])/2):1000;
sb.scheduleShoot=(gig,pay,fame,pop)=>{ const sh={id:'sh_'+gig.id,gigId:gig.id,pay,fame,pop}; sb.S.shoots.push(sh); return sh; };
sb.confirmPlaceShoot=(sh,wd,cb)=>{ if(cb)cb(); };
vm.createContext(sb);
vm.runInContext(
  'const GRANT229_CHOICE='+extractConst('GRANT229_CHOICE')
  +';const GRANT229_ENC79='+extractConst('GRANT229_ENC79')
  +';const GRANT229_DRAFT='+extractConst('GRANT229_DRAFT')
  +';const CONTRACT229_GIGS='+extractConst('CONTRACT229_GIGS')+';\n'
  +['end229IsLead','isForcedGig392','grant229Ensure','grant229GigById','grant229Mid',
     'grant229Record','grant229DueList','grant229IsConsumed','grant229Drop','contract229Terms',
     'grant229HireTerms','grant229Decline539','grant229ConfirmLead539','grant229DeliverOne',
     'grant229PresentDue','contract229Start'].map(extractFn).join('\n'),sb);
const run=c=>vm.runInContext(c,sb);
function reset(day){ sb.S={dayIndex:day||100,flags:{},grant229Queue:[],contracts229:[],shoots:[],pendingAud:[],booked:[],money:5000};
  sb.modalCalls.length=0; sb.moneyLog.length=0; sb.toastLog.length=0; }
// 三張表逐行分類：窄定義擔正恰 12 行（電視4/唱片4/廣告4）
const rows=run(`(function(){const out=[];
  Object.entries(GRANT229_CHOICE).forEach(([k,v])=>out.push({k,gigId:v.gigId}));
  GRANT229_ENC79.forEach(r=>out.push({k:r.seg+'/'+r.key,gigId:r.gigId}));
  Object.entries(GRANT229_DRAFT).forEach(([k,v])=>out.push({k,gigId:v.gigId}));
  return out;})()`);
const byId={}; gigs.forEach(g=>byId[g.id]=g);
const leadRows=rows.filter(r=>byId[r.gigId]&&run('end229IsLead')&&sb.end229IsLead(byId[r.gigId]));
ok('三表共120行（CHOICE44+ENC79 74+DRAFT2）',rows.length===120);
ok('窄定義擔正恰12行',leadRows.length===12);
const byType={}; leadRows.forEach(r=>{const t=byId[r.gigId].type;byType[t]=(byType[t]||0)+1;});
ok('擔正分佈 電視4/唱片4/廣告4',byType['電視劇']===4&&(byType['唱片通告']||byType['唱片'])===4&&byType['廣告']===4);
// 12 行逐張：派發先出確認、未獲聘未入帳；婉拒零懲罰、唔重派
leadRows.forEach(r=>{
  reset(100);
  sb.S.grant229Queue.push({gigId:r.gigId,source:'t',reason:'派畀你',dueDay:100,recordedDay:99});
  sb.S.flags['grant229_recorded_'+r.gigId]=1;
  let stepped=0;
  const presented=sb.grant229DeliverOne(sb.S.grant229Queue[0],()=>stepped++);
  const m=sb.modalCalls[sb.modalCalls.length-1];
  const labels=m?m.buttons.map(b=>b.label):[];
  ok(r.gigId+' 擔正先確認未獲聘',presented===true&&labels.includes('接受指派')&&labels.includes('婉拒')
    &&sb.S.shoots.length===0&&sb.moneyLog.length===0&&sb.S.grant229Queue.length===1);
  ok(r.gigId+' 確認文案講明指派口徑',m.html.includes('劇組指派的擔正')&&m.html.includes('不計算在靠曝光入格的資格內')
    &&m.html.includes(byId[r.gigId].roleLabel));
  m.buttons.find(b=>b.label==='婉拒').on();
  ok(r.gigId+' 婉拒零懲罰唔重派',sb.S.shoots.length===0&&sb.moneyLog.length===0&&sb.S.grant229Queue.length===0
    &&sb.S.flags['grant229_declined_'+r.gigId]===1&&sb.S.flags['grant229_delivered_'+r.gigId]===1&&stepped===1
    &&sb.grant229Record(r.gigId,'t','再派')===false&&sb.S.grant229Queue.length===0);
  ok(r.gigId+' 婉拒唔算強制',sb.isForcedGig392(sb.S,r.gigId)===false);
});
// 接受：獲聘＋簽約金＋hired 旗＋強制口徑
reset(100);
sb.S.grant229Queue.push({gigId:'gig_1991_tv_111',source:'齊鎮海支線',reason:'爭個男主角',dueDay:100,recordedDay:99});
sb.S.flags['grant229_recorded_gig_1991_tv_111']=1;
let steppedA=0;
sb.grant229DeliverOne(sb.S.grant229Queue[0],()=>steppedA++);
sb.modalCalls[0].buttons.find(b=>b.label==='接受指派').on();
ok('接受：shoot入行程',sb.S.shoots.length===1&&sb.S.shoots[0].gigId==='gig_1991_tv_111');
ok('接受：簽約金入帳三成',sb.moneyLog.length===1&&sb.moneyLog[0]===Math.round(sb.gigPayExact(byId['gig_1991_tv_111'])*0.3));
ok('接受：hired旗＋強制口徑',sb.S.flags['grant229_hired_gig_1991_tv_111']===1&&sb.isForcedGig392(sb.S,'gig_1991_tv_111')===true);
ok('接受：queue清＋好掣續行',sb.S.grant229Queue.length===0&&sb.modalCalls.some(m=>m.buttons.some(b=>b.label==='好')));
// 非擔正：直接獲聘，唔出接受/婉拒確認
const nonLead=rows.find(r=>byId[r.gigId]&&!sb.end229IsLead(byId[r.gigId])&&r.gigId==='gig_1990_tv_201');
reset(100);
sb.S.grant229Queue.push({gigId:nonLead.gigId,source:'N1',reason:'跟組雜務',dueDay:100,recordedDay:99});
sb.grant229DeliverOne(sb.S.grant229Queue[0],()=>{});
ok('非擔正直接獲聘無確認',sb.S.shoots.length===1&&!sb.modalCalls.some(m=>m.buttons.some(b=>b.label==='婉拒')));
ok('非擔正hired旗照標',sb.S.flags['grant229_hired_'+nonLead.gigId]===1&&sb.isForcedGig392(sb.S,nonLead.gigId)===true);
// dismiss：押後聽朝，唔當婉拒唔卡死
reset(100);
sb.S.grant229Queue.push({gigId:'gig_1991_tv_114',source:'齊鎮海支線',reason:'爭個男主角',dueDay:100,recordedDay:99});
let steppedD=0;
sb.grant229DeliverOne(sb.S.grant229Queue[0],()=>steppedD++);
sb.modalCalls[0].opts.onDismiss();
ok('dismiss押後一日唔婉拒',sb.S.grant229Queue.length===1&&sb.S.grant229Queue[0].dueDay===101
  &&!sb.S.flags['grant229_declined_gig_1991_tv_114']&&sb.S.shoots.length===0&&steppedD===1);
sb.S.dayIndex=101;
ok('押後翌日再呈現',sb.grant229PresentDue(()=>{})===true&&sb.modalCalls.length===2);
// tv_114 雙通道：自選先殺青，grant 記錄唔追溯標強制
reset(200);
sb.S.flags['done_gig_1991_tv_114']=1;
sb.grant229Record('gig_1991_tv_114','齊鎮海支線','爭個男主角');
ok('tv114自選先：self旗＋唔算強制',sb.S.flags['grant229_self_gig_1991_tv_114']===1
  &&sb.isForcedGig392(sb.S,'gig_1991_tv_114')===false);
// tv_114 自選進行中，grant 派發跳過唔標強制
reset(200);
sb.S.shoots.push({id:'sh_self',gigId:'gig_1991_tv_114'});
sb.S.grant229Queue.push({gigId:'gig_1991_tv_114',source:'齊鎮海支線',reason:'x',dueDay:200,recordedDay:199});
sb.S.flags['grant229_recorded_gig_1991_tv_114']=1;
ok('tv114自選進行中派發跳過',sb.grant229DeliverOne(sb.S.grant229Queue[0],()=>{})===false
  &&sb.S.grant229Queue.length===0&&sb.isForcedGig392(sb.S,'gig_1991_tv_114')===false);
// tv_114 grant 先到接受：算強制
reset(200);
sb.S.grant229Queue.push({gigId:'gig_1991_tv_114',source:'齊鎮海支線',reason:'x',dueDay:200,recordedDay:199});
sb.grant229DeliverOne(sb.S.grant229Queue[0],()=>{});
sb.modalCalls[0].buttons.find(b=>b.label==='接受指派').on();
ok('tv114 grant先到接受算強制',sb.isForcedGig392(sb.S,'gig_1991_tv_114')===true&&sb.S.shoots.length===1);
// 舊檔兼容：無新旗跌返 delivered/recorded
ok('舊檔 delivered 算強制',sb.isForcedGig392({flags:{grant229_delivered_x:1}},'x')===true);
ok('舊檔 recorded 算強制',sb.isForcedGig392({flags:{grant229_recorded_x:1}},'x')===true);
ok('舊檔無旗唔算強制',sb.isForcedGig392({flags:{}},'x')===false);
ok('declined+delivered 唔算強制',sb.isForcedGig392({flags:{grant229_declined_x:1,grant229_delivered_x:1}},'x')===false);
ok('hired 優先過 self',sb.isForcedGig392({flags:{grant229_hired_x:1,grant229_self_x:1}},'x')===true);
// 舊檔 queue 內擔正即派照新流程（確認 modal）
reset(300);
sb.S.grant229Queue.push({gigId:'gig_1992_tv_111',source:'齊鎮海支線',reason:'x',dueDay:299,recordedDay:298});
ok('舊檔queue擔正照出確認',sb.grant229PresentDue(()=>{})===true
  &&sb.modalCalls[0].buttons.some(b=>b.label==='婉拒')&&sb.S.shoots.length===0);
// 靜態：稱號頁口徑註、確認文案、SAVE key 不變（只查新接線）
ok('稱號頁擔正組合口徑註',html.includes('包括劇組指派的擔正；靠曝光入格的資格則不計算指派擔正'));
ok('確認文案婉拒零懲罰',html.includes('婉拒不會扣錢、好感或信用，也不會再派同一張通告'));
ok('SAVE key 不變',html.includes('starVolunteer_map_v19w'));
console.log('v539 matrix: PASS '+pass+' FAIL '+fail);
process.exit(fail?1:0);
