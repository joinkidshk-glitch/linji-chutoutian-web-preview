// v538 懲罰層矩陣：floor 60/150/170、warnLine=floor+40、drift 豁免不變、違約信用 -3/上限-12。
const fs=require('fs'),path=require('path'),vm=require('vm');
const html=fs.readFileSync(path.join(__dirname,'..','index.html'),'utf8');
let pass=0,fail=0; function ok(n,c){ if(c){pass++;console.log('  ok - '+n);}else{fail++;console.log('  FAIL - '+n);} }
function extractConst(name){ const i=html.indexOf('const '+name+' ='); if(i<0)throw new Error(name);
  let d=0,st=false,j=i; for(;j<html.length;j++){const c=html[j];
    if(c==='{'||c==='['){d++;st=true;} else if(c==='}'||c===']'){d--;if(st&&d===0){j++;break;}}}
  return html.slice(html.indexOf('=',i)+1,j); }
function extractFn(name){ const i=html.indexOf('function '+name+'('); if(i<0)throw new Error(name);
  let d=0,j=html.indexOf('{',i); for(;j<html.length;j++){ if(html[j]==='{')d++; else if(html[j]==='}'){d--;if(d===0)break;} }
  return html.slice(i,j+1); }
const sb={console}; vm.createContext(sb);
vm.runInContext('const START='+extractConst('START')+';\nconst CONSEQ61_REVIEWS='+extractConst('CONSEQ61_REVIEWS')
  +';\nconst CONSEQ61_CFG='+extractConst('CONSEQ61_CFG')+';\nconst BREACH538='+extractConst('BREACH538')+';\n'
  +['calib60YearOfWeek','conseq61State','conseq61DualOf','conseq61LegacyMark','conseq61Drift421Eligible','conseq61SettleEval','breach538Apply'].map(extractFn).join('\n'),sb);
const run=c=>vm.runInContext(c,sb);
const R=run('CONSEQ61_REVIEWS');
ok('常數 1990 60/100/52',R[1990].floor===60&&R[1990].warnLine===100&&R[1990].boundaryWeek===52);
ok('常數 1991 150/190/104',R[1991].floor===150&&R[1991].warnLine===190&&R[1991].boundaryWeek===104);
ok('常數 1992 170/210/156',R[1992].floor===170&&R[1992].warnLine===210&&R[1992].boundaryWeek===156);
ok('warnLine=floor+40 三年', [1990,1991,1992].every(y=>R[y].warnLine===R[y].floor+40));
// fame+credit=dual（conseq61DualOf fallback：stageVolume=fame, industryCredit）
function settle(fame,credit,week){ const st={fame,industryCredit:credit,money:5000,dayIndex:0,conseq61:{},shoots:[]};
  return run('(function(){const st='+JSON.stringify(st)+';const L=conseq61SettleEval(st,'+week+');return{lines:L,rev:st.conseq61.reviews,pend:st.conseq61.pendingEnding};})()'); }
[[1990,52,59,60],[1991,104,149,150],[1992,156,169,170]].forEach(([y,w,lo,hi])=>{
  const a=settle(lo,0,w),b=settle(hi,0,w);
  ok(y+' dual '+lo+' 收場',a.rev[y]&&a.rev[y].passed===false&&a.pend&&a.pend.year===y&&a.pend.floor===hi);
  ok(y+' dual '+hi+' 過關',b.rev[y]&&b.rev[y].passed===true&&!b.pend);
});
// warn 帶：邊界前1週，warnLine-1 出聲、warnLine 唔出（1991 用 fame 高避 drift 文案）
[[1990,51,99,100],[1991,103,189,190],[1992,155,209,210]].forEach(([y,w,lo,hi])=>{
  ok(y+' warn dual '+lo+' 出聲',settle(lo,0,w).lines.some(l=>String(l).includes(y+' 年尾')));
  ok(y+' warn dual '+hi+' 唔出聲',!settle(hi,0,w).lines.some(l=>String(l).includes(y+' 年尾')));
});
// drift：dual 45-119、fame<=40 照過；120-149 非 drift 收場；fame>40 非 drift
let d=settle(30,60,104); ok('drift dual90 fame30 過1991',d.rev[1991].passed===true&&d.rev[1991].drift421===true&&!d.pend);
d=settle(30,89,104); ok('drift dual119 fame30 過1991',d.rev[1991].passed===true&&!d.pend);
[120,135,149].forEach(dual=>{ const x=settle(30,dual-30,104);
  ok('非drift dual'+dual+' 收場',x.rev[1991].passed===false&&x.pend&&x.pend.year===1991); });
d=settle(50,40,104); ok('dual90 fame50 非drift收場',d.rev[1991].passed===false&&!!d.pend);
d=settle(30,14,104); ok('dual44 低過drift下限收場',d.rev[1991].passed===false&&!!d.pend);
// 違約 delta：每宗-3、第5宗起0、累計上限12
ok('BREACH538 per3 cap12',run('BREACH538.per')===3&&run('BREACH538.cap')===12);
let b=run('(function(){const st={industryCreditDelta:0};const pens=[];for(let i=0;i<7;i++)pens.push(breach538Apply(st));return{pens,delta:st.industryCreditDelta,lost:st.breachCreditLost538};})()');
ok('違約 pens 3,3,3,3,0,0,0',JSON.stringify(b.pens)==='[3,3,3,3,0,0,0]');
ok('違約 delta -12 lost 12',b.delta===-12&&b.lost===12);
// 舊檔無計數欄：唔追溯、由0起、只扣之後
b=run('(function(){const st={industryCreditDelta:-20};const before=st.industryCreditDelta;const p=breach538Apply(st);return{before,p,delta:st.industryCreditDelta,lost:st.breachCreditLost538};})()');
ok('舊檔無欄：首宗-3唔追溯',b.before===-20&&b.p===3&&b.delta===-23&&b.lost===3);
b=run('(function(){const st={industryCreditDelta:5,breachCreditLost538:10};const p=breach538Apply(st);return{p,delta:st.industryCreditDelta,lost:st.breachCreditLost538};})()');
ok('累計10時只扣2封頂',b.p===2&&b.delta===3&&b.lost===12);
// 靜態：結算文案寫明上限、舊檔預設、新局預設、SAVE key 不變（只查新欄接線）
ok('文案：累計上限12',html.includes('違約累計已扣')&&html.includes('三年上限 12'));
ok('舊檔預設 breachCreditLost538=0',html.includes('if(typeof o.breachCreditLost538!=="number") o.breachCreditLost538=0;'));
ok('新局預設 breachCreditLost538:0',html.includes('breachCreditLost538:0'));
ok('failShootOverdue 行 breach538Apply',html.includes('const pen538 = breach538Apply(S);'));
console.log('v538 matrix: PASS '+pass+' FAIL '+fail);
process.exit(fail?1:0);
