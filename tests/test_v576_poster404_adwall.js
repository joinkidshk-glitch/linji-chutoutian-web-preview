// v576: 無 posterBrief 散工唔探測海報 404；廣告擔正入作品牆
const fs=require('fs'),path=require('path');
const html=fs.readFileSync(path.join(__dirname,'..','index.html'),'utf8');
const gigs=JSON.parse(fs.readFileSync(path.join(__dirname,'..','content/gigs_new.json'),'utf8')).gigs;
let fails=[];function ok(n,c){if(!c)fails.push(n);console.log((c?'PASS':'FAIL')+' '+n);}
function extractFn(name){const i=html.indexOf('function '+name+'(');let d=0,j=html.indexOf('{',i);for(;j<html.length;j++){if(html[j]==='{')d++;else if(html[j]==='}'){d--;if(!d)break;}}return html.slice(i,j+1);}
var STORY_WIRE={gigsByYear:{}};gigs.forEach(g=>{(STORY_WIRE.gigsByYear[g.year]=STORY_WIRE.gigsByYear[g.year]||{gigs:[]}).gigs.push(g);});
var GIGS=gigs;
eval(extractFn('work59GigLookup'));eval(extractFn('poster59Path'));eval(extractFn('work59IsNamed'));
const pb=gigs.filter(g=>g.posterBrief),np=gigs.filter(g=>!g.posterBrief);
ok('有 posterBrief 全部回路徑',pb.every(g=>poster59Path(g.id)==='assets/posters/poster-'+g.id+'.webp'));
ok('無 posterBrief 全部回空唔探測',np.every(g=>poster59Path(g.id)===''));
ok('查唔到 id 回空',poster59Path('gig_1990_film_999')==='');
ok('廣告擔正 gig_1992_ad_203 入牆',work59IsNamed({gigId:'gig_1992_ad_203'})===true);
ok('普通臨記唔入牆',work59IsNamed({gigId:np.find(g=>g.roleScale==='ad_av').id})===false);
ok('作品照入牆',work59IsNamed({gigId:pb[0].id})===true);
console.log(fails.length?'FAILURES '+fails.length:'ALL PASS');process.exit(fails.length?1:0);
