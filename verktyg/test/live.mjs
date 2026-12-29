// Testar live/worker.js med påhittade svar från datatjänsten
import{Live,kvar}from'../../live/worker.js';import assert from'node:assert';
let nu=+new Date('2026-12-28T20:30:00+01:00');Date.now=()=>nu;let L=[],svar={},rest=99;
const data={games:[{id:'f',t:'2026-12-28T20:15:00+01:00',c:'Spengler Cup',a:'Frölunda',b:'HC Davos'},{id:'m',t:'2026-12-28T20:30:00+01:00',c:'Premier League',a:'Sunderland',b:'Manchester United'},{id:'u',t:'2026-12-28T20:15:00+01:00',c:'Scandinavium Cup',a:'Malmö',b:'Frölunda U16'},{id:'r',t:'2026-12-28T19:00:00+01:00',c:'NFL',a:'Baltimore Ravens',b:'Cleveland Browns'}]};
globalThis.fetch=async(u,o)=>{if(u.includes('data.json'))return new Response(JSON.stringify(data));L.push(u);assert(o.headers['x-apisports-key']=='hemlig');rest--;const s=u.includes('football.api')&&!u.includes('american')?svar.f:u.includes('american')?svar.n:svar.h;return new Response(JSON.stringify(s),{headers:{'x-ratelimit-requests-remaining':String(rest)}})};
const m=new Map(),ny=k=>new Live({storage:{get:async k=>structuredClone(m.get(k)),put:async(k,v)=>void m.set(k,structuredClone(v))}},{API_SPORTS_KEY:k,TEST:1}),g=async(o,p='/')=>(await o.fetch(new Request('https://x'+p))).json();
const ts=s=>+new Date(s)/1e3;
svar.h={errors:[],response:[{id:7,timestamp:ts(data.games[0].t),timer:'12',status:{short:'P1'},teams:{home:{name:'HC Davos'},away:{name:'Frolunda HC'}},scores:{home:0,away:1}},{id:8,timestamp:ts(data.games[0].t),status:{short:'P1'},teams:{home:{name:'Frolunda W'},away:{name:'X'}},scores:{home:5,away:5}}]};
svar.f={errors:[],response:[{fixture:{id:9,timestamp:ts(data.games[1].t),status:{short:'1H',elapsed:3}},teams:{home:{name:'Sunderland'},away:{name:'Manchester United'}},goals:{home:0,away:0}}]};
svar.n={errors:[],response:[{game:{id:5,date:{timestamp:ts(data.games[3].t)},status:{short:'Q3',timer:'10:21'}},teams:{home:{name:'Baltimore Ravens'},away:{name:'Cleveland Browns'}},scores:{home:{total:14},away:{total:10}}}]};
assert.equal((await g(ny(''))).fel,'Nyckeln saknas');assert.equal(L.length,0);
const o=ny('hemlig');let[r]=await Promise.all([g(o),g(o),g(o)]);console.log(r.items);assert.equal(L.length,3);
assert.deepEqual(r.items.f.s,[1,0]);assert.equal(r.items.u,undefined);assert.equal(r.items.r.clock,'Period 3, 10:21');
await g(o);assert.equal(L.length,3);
nu+=16*6e4;L=[];svar.f={errors:[],response:[{...svar.f.response[0],fixture:{...svar.f.response[0].fixture,status:{short:'FT',elapsed:90}},goals:{home:0,away:2}}]};svar.h={errors:{plan:'Free plans do not have access'},response:[]};
r=await g(o);console.log(L);assert(L.some(x=>x.endsWith('/fixtures?id=9'))&&L.some(x=>x.endsWith('/games?id=7')));assert.equal(r.items.m.st,'final');assert.deepEqual(r.items.m.s,[0,2]);assert.deepEqual(r.items.f.s,[1,0]);
nu+=16*6e4;L=[];await g(o);assert(!L.some(x=>x.includes('v3.football')));assert(L.some(x=>x.includes('/games?date=2026-12-28')));
// Ett helt hockeydygn ska rymmas i 100 anrop
rest=100;svar.h={errors:[],response:[]};m.clear();data.games=[['a','2026-12-30T01:00:00+01:00','New York Rangers'],['b','2026-12-30T02:30:00+01:00','Juniorkronorna'],['c','2026-12-30T19:00:00+01:00','Frölunda']].map(([id,t,a])=>({id,t,a,b:'X',c:'NHL'}));
const p=ny('hemlig');L=[];for(nu=+new Date('2026-12-30T01:00:30+01:00');nu<+new Date('2026-12-31T00:30:00+01:00');nu+=6e4)await g(p);console.log('anrop på ett dygn',L.length);assert(L.length>70&&L.length<98);
// Minutgränsen: tredje försöket lyckas
{m.clear();rest=60;nu=+new Date('2026-12-30T19:10:00+01:00');let i=0;const bra={errors:[],response:[{id:3,timestamp:ts('2026-12-30T19:00:00+01:00'),status:{short:'P1'},teams:{home:{name:'Frolunda HC'},away:{name:'X'}},scores:{home:1,away:0}}]};Object.defineProperty(svar,'h',{configurable:true,get:()=>++i<3?{errors:{rateLimit:'Too many requests. You have exceeded the limit'},response:[]}:bra});const r=await g(ny('hemlig'));assert.deepEqual(r.items.c.s,[1,0]);assert.equal(i,3);console.log(JSON.stringify(r.status));Object.defineProperty(svar,'h',{value:bra,writable:true})}
nu=+new Date('2026-12-28T20:30:00+01:00');m.clear();rest=50;const k=await g(ny('hemlig'),'/koll');console.log(JSON.stringify(k));console.log('OK');
