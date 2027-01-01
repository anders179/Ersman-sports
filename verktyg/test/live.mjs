// Testar live/worker.js med påhittade svar från datatjänsten
import{Live,kvar,hmal}from'../../live/worker.js';import assert from'node:assert';
let nu=+new Date('2026-12-28T20:30:00+01:00');Date.now=()=>nu;let L=[],svar={},rest=99;
const data={games:[{id:'f',t:'2026-12-28T20:15:00+01:00',c:'Spengler Cup',a:'Frölunda',b:'HC Davos'},{id:'m',t:'2026-12-28T20:30:00+01:00',c:'Premier League',a:'Sunderland',b:'Manchester United'},{id:'u',t:'2026-12-28T20:15:00+01:00',c:'Scandinavium Cup',a:'Malmö',b:'Frölunda U16'},{id:'r',t:'2026-12-28T19:00:00+01:00',c:'NFL',a:'Baltimore Ravens',b:'Cleveland Browns'}]};
globalThis.fetch=async(u,o)=>{if(u.includes('data.json'))return new Response(JSON.stringify(data));L.push(u);if(u.includes('/games/events'))return new Response(JSON.stringify(svar.e||{errors:[],response:[]}),{headers:{'x-ratelimit-requests-remaining':String(--rest)}});assert(o.headers['x-apisports-key']=='hemlig');rest--;const s=u.includes('football.api')&&!u.includes('american')?svar.f:u.includes('american')?svar.n:svar.h;return new Response(JSON.stringify(s),{headers:{'x-ratelimit-requests-remaining':String(rest)}})};
const m=new Map(),ny=k=>new Live({storage:{get:async k=>structuredClone(m.get(k)),put:async(k,v)=>void m.set(k,structuredClone(v))}},{API_SPORTS_KEY:k,TEST:1}),g=async(o,p='/')=>(await o.fetch(new Request('https://x'+p))).json();
const ts=s=>+new Date(s)/1e3;
svar.h={errors:[],response:[{id:7,timestamp:ts(data.games[0].t),timer:'12',status:{short:'P1'},teams:{home:{name:'HC Davos'},away:{name:'Frolunda HC'}},scores:{home:0,away:1}},{id:8,timestamp:ts(data.games[0].t),status:{short:'P1'},teams:{home:{name:'Frolunda W'},away:{name:'X'}},scores:{home:5,away:5}}]};
svar.f={errors:[],response:[{fixture:{id:9,timestamp:ts(data.games[1].t),status:{short:'1H',elapsed:3}},teams:{home:{name:'Sunderland'},away:{name:'Manchester United'}},goals:{home:0,away:0}}]};
svar.n={errors:[],response:[{game:{id:5,date:{timestamp:ts(data.games[3].t)},status:{short:'Q3',timer:'10:21'}},teams:{home:{name:'Baltimore Ravens'},away:{name:'Cleveland Browns'}},scores:{home:{total:14},away:{total:10}}}]};
assert.equal((await g(ny(''))).fel,'Nyckeln saknas');assert.equal(L.length,0);
const o=ny('hemlig');let[r]=await Promise.all([g(o),g(o),g(o)]);console.log(r.items);assert.equal(L.length,4);
assert.deepEqual(r.items.f.s,[1,0]);assert.equal(r.items.u,undefined);assert.equal(r.items.r.clock,'Period 3, 10:21');
await g(o);assert.equal(L.length,4);
nu+=16*6e4;L=[];svar.f={errors:[],response:[{...svar.f.response[0],fixture:{...svar.f.response[0].fixture,status:{short:'FT',elapsed:90}},goals:{home:0,away:2},events:[1,2].map(i=>({time:{elapsed:i},team:{id:33},player:{name:'A'},type:'Goal',detail:'Normal Goal'}))}]};svar.h={errors:{plan:'Free plans do not have access'},response:[]};
r=await g(o);console.log(L);assert(L.some(x=>x.endsWith('/fixtures?id=9'))&&L.some(x=>x.endsWith('/games?id=7')));assert.equal(r.items.m.st,'final');assert.deepEqual(r.items.m.s,[0,2]);assert.deepEqual(r.items.f.s,[1,0]);
nu+=16*6e4;L=[];await g(o);assert(!L.some(x=>x.includes('v3.football')));assert(L.some(x=>x.includes('/games?date=2026-12-28')));
// Ett helt hockeydygn ska rymmas i 100 anrop
rest=100;svar.h={errors:[],response:[]};m.clear();data.games=[['a','2026-12-30T01:00:00+01:00','New York Rangers'],['b','2026-12-30T02:30:00+01:00','Juniorkronorna'],['c','2026-12-30T19:00:00+01:00','Frölunda']].map(([id,t,a])=>({id,t,a,b:'X',c:'NHL'}));
const p=ny('hemlig');L=[];for(nu=+new Date('2026-12-30T01:00:30+01:00');nu<+new Date('2026-12-31T00:30:00+01:00');nu+=6e4)await g(p);console.log('anrop på ett dygn',L.length);assert(L.length>60&&L.length<98);
// Minutgränsen: tredje försöket lyckas
{m.clear();rest=60;nu=+new Date('2026-12-30T19:10:00+01:00');let i=0;const bra={errors:[],response:[{id:3,timestamp:ts('2026-12-30T19:00:00+01:00'),status:{short:'P1'},teams:{home:{name:'Frolunda HC'},away:{name:'X'}},scores:{home:1,away:0}}]};Object.defineProperty(svar,'h',{configurable:true,get:()=>++i<3?{errors:{rateLimit:'Too many requests. You have exceeded the limit'},response:[]}:bra});const r=await g(ny('hemlig'));assert.deepEqual(r.items.c.s,[1,0]);assert.equal(i,3);console.log(JSON.stringify(r.status));Object.defineProperty(svar,'h',{value:bra,writable:true})}
nu=+new Date('2026-12-28T20:30:00+01:00');m.clear();rest=50;const k=await g(ny('hemlig'),'/koll');console.log(JSON.stringify(k));
// Målskyttar, självmål, omkastat hemmalag, straffar och självväckning
{let larm=0;m.clear();rest=90;nu=+new Date('2026-12-30T20:00:00+01:00');data.games=[{id:'h',t:'2026-12-30T19:00:00+01:00',c:'SHL',a:'Frölunda',b:'X'},{id:'u',t:'2026-12-30T19:00:00+01:00',c:'PL',a:'Manchester United',b:'Y'}];
const st=(k,h,b)=>({errors:[],response:[{id:3,timestamp:ts('2026-12-30T19:00:00+01:00'),status:{short:k},teams:{home:{id:1,name:'X'},away:{id:2,name:'Frolunda HC'}},scores:{home:h,away:b}}]});
svar.h=st('P2',0,1);svar.e={errors:[],response:[{period:'P1',minute:'03',team:{id:2},players:['Lasu N.'],assists:['Friberg M.','Tommernes H.'],comment:'Power-play',type:'goal'},{period:'P1',type:'penalty',team:{id:1},players:['Z Z.']}]};
svar.f={errors:[],response:[{fixture:{id:9,timestamp:ts('2026-12-30T19:00:00+01:00'),status:{short:'2H',elapsed:50}},teams:{home:{id:33,name:'Manchester United'},away:{id:4,name:'Y'}},goals:{home:2,away:0},events:[{time:{elapsed:12},team:{id:33},player:{name:'B. Fernandes'},assist:{name:'B. Mbeumo'},type:'Goal',detail:'Normal Goal'},{time:{elapsed:45,extra:2},team:{id:4},player:{name:'Q. Y'},assist:{name:null},type:'Goal',detail:'Own Goal'},{time:{elapsed:48},team:{id:4},player:{name:'R'},type:'Goal',detail:'Missed Penalty'}]}]};
const o=new Live({storage:{get:async k=>structuredClone(m.get(k)),put:async(k,v)=>void m.set(k,structuredClone(v)),setAlarm:async t=>void(larm=t)}},{API_SPORTS_KEY:'hemlig',TEST:1});L=[];let r=await g(o);
assert.deepEqual(r.items.h.mal,[[0,'N. Lasu',['M. Friberg','H. Tommernes'],'period 1, 3 min','powerplay']]);assert.deepEqual(r.items.u.mal,[[0,'B. Fernandes',['B. Mbeumo'],'12',''],[0,'Q. Y',[],'45+2','självmål']]);assert.equal(larm,+new Date('2026-12-30T20:50:00+01:00')+50);
nu+=16*6e4;L=[];await g(o);assert(!L.some(x=>x.includes('events')));
svar.h=st('AP',1,2);svar.e.response.push({period:'P3',team:{id:1},players:['Q W.'],assists:[],type:'goal'},{period:'PT',team:{id:2},players:['Lasu N.'],type:'goal'});svar.f.response[0].fixture.status.short='FT';
nu=+new Date('2026-12-30T21:40:00+01:00');L=[];await o.alarm();r=await g(o);assert.equal(r.items.h.x,'efter straffar');assert.equal(r.items.h.mal.length,2);assert.equal(r.items.u.st,'final');const n=L.length;nu+=20*6e4;await g(o);assert.equal(L.length,n);assert(larm>nu+300*6e4)}
// Minut i perioden, både när tjänsten räknar från matchstart och från periodstart
{const e=(period,minute)=>({period,minute,team:{id:1},players:['A'],type:'goal'}),t=E=>hmal(E,1).map(x=>x[3]);
assert.deepEqual(t([e('P1','03'),e('P2','22'),e('P3','59'),e('OT','62')]),['period 1, 3 min','period 2, 2 min','period 3, 19 min','förlängning, 2 min']);
assert.deepEqual(t([e('P1','03'),e('P2','02'),e('P3','19'),e('OT','2')]),['period 1, 3 min','period 2, 2 min','period 3, 19 min','förlängning, 2 min']);
assert.deepEqual(t([e('P1',null),e('P2','')]),['period 1','period 2'])}
console.log('OK');
