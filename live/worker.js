// Liveställningar för de egna lagen till sport.ersman.se.
// Nyckeln ligger som hemligheten API_SPORTS_KEY hos Cloudflare och får aldrig skrivas här.
// Datatjänsten anropas bara när någon har sidan öppen och ett eget lag spelar. Dagens anrop portioneras ut över återstående matchtid.
const SIDA='https://sport.ersman.se',MIN=6e4;
const API={fotboll:{u:'https://v3.football.api-sports.io',dur:150},hockey:{u:'https://v1.hockey.api-sports.io',dur:180},nfl:{u:'https://v1.american-football.api-sports.io',dur:220}};
// Namnen exakt som i data.json till vänster, datatjänstens namn till höger
const LAG={'Manchester United':['fotboll',/^manchester united$/],'IFK Göteborg':['fotboll',/^(ifk )?goteborg$/],'Sverige':['fotboll',/^sweden$/],
 'New York Rangers':['hockey',/^new york rangers$/],'San Jose Sharks':['hockey',/^san jose sharks$/],'Frölunda':['hockey',/^frolunda(?!.*\b(w|women|dam|u-?\d+|j\d+|ii|2)\b)/],'Tre Kronor':['hockey',/^sweden$/],'Juniorkronorna':['hockey',/^sweden( u-?20)?$/],'Småkronorna':['hockey',/^sweden( u-?18)?$/],
 'Baltimore Ravens':['nfl',/^baltimore ravens$/]};
const norm=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
const dag=t=>new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Stockholm'}).format(new Date(t));
const tal=v=>Number.isInteger(v)&&v>=0&&v<250;

// Gör om tjänstens tre olika svar till samma form
export function tolka(sport,m){
 if(sport=='fotboll'){const f=m.fixture||{},k=f.status?.short,e=f.status?.elapsed;
  return{k,l:m.league?.name,id:f.id,t:f.timestamp*1000,h:m.teams?.home?.name,b:m.teams?.away?.name,s:[m.goals?.home,m.goals?.away],
   st:['FT','AET','PEN'].includes(k)?'final':['1H','HT','2H','ET','BT','P','LIVE','INT','SUSP'].includes(k)?'live':'',
   x:k=='AET'?'efter förlängning':k=='PEN'?'efter straffar':'',
   clock:k=='HT'?'Halvtid':k=='P'?'Straffar':k=='BT'?'Paus':k=='INT'||k=='SUSP'?'Avbruten':e?e+' min':''}}
 if(sport=='hockey'){const k=m.status?.short,n=m.timer?` ${m.timer} min`:'';
  return{k,l:m.league?.name,id:m.id,t:m.timestamp*1000,h:m.teams?.home?.name,b:m.teams?.away?.name,s:[m.scores?.home,m.scores?.away],
   st:['FT','AOT','AP'].includes(k)?'final':['P1','P2','P3','OT','PT','BT','LIVE'].includes(k)?'live':'',
   x:k=='AOT'?'efter förlängning':k=='AP'?'efter straffar':'',
   clock:/^P[123]$/.test(k)?'Period '+k[1]+(n?','+n:''):k=='OT'?'Förlängning':k=='PT'?'Straffar':k=='BT'?'Paus':''}}
 const g=m.game||{},k=g.status?.short;
 return{k,l:m.league?.name,id:g.id,t:(g.date?.timestamp||0)*1000,h:m.teams?.home?.name,b:m.teams?.away?.name,s:[m.scores?.home?.total,m.scores?.away?.total],
  st:['FT','AOT'].includes(k)?'final':['Q1','Q2','Q3','Q4','OT','HT'].includes(k)?'live':'',
  x:k=='AOT'?'efter förlängning':'',clock:/^Q\d$/.test(k)?'Period '+k[1]+(g.status.timer?', '+g.status.timer:''):k=='HT'?'Halvtid':k=='OT'?'Förlängning':''}
}
// Egna matcher i data.json med sport och lagnamn hos tjänsten
export const egna=d=>(d.games||[]).filter(g=>g.b&&!g.nt&&!g.s&&!/^(U16|Scandinavium)/.test(g.c)).map(g=>{const e=LAG[g.a]?g.a:LAG[g.b]?g.b:0;return e&&{id:g.id,t:+new Date(g.t),hemma:e==g.a,sport:LAG[e][0],re:LAG[e][1]}}).filter(Boolean);
export const hitta=(g,M)=>{const m=M.find(m=>Math.abs(m.t-g.t)<100*MIN&&(g.re.test(norm(m.h))||g.re.test(norm(m.b))));if(!m)return;const h=g.re.test(norm(m.h));return{...m,s:h==g.hemma?m.s:[m.s[1],m.s[0]]}};
// Minuter med pågående match som återstår av tjänstens dygn (UTC), utan att räkna samtidiga matcher dubbelt
export const kvar=(G,dur,nu)=>{const slut=Math.floor(nu/864e5+1)*864e5;let sum=0,till=nu;for(const g of[...G].sort((a,b)=>a.t-b.t)){const a=Math.max(till,g.t),b=Math.min(slut,g.t+dur*MIN);if(b>a){sum+=b-a;till=b}}return sum/MIN};

export class Live{
 constructor(state,env){this.lager=state.storage;this.env=env;this.pagar=null;this.data=null;this.dataT=0}
 async json(){if(!this.data||Date.now()-this.dataT>5*MIN){const r=await fetch(SIDA+'/data.json?live='+Math.floor(Date.now()/(5*MIN)));if(r.ok){this.data=await r.json();this.dataT=Date.now()}}return this.data||{games:[]}}
 // Minutgränsen kan slå till fast vi gjort få anrop, eftersom Cloudflares adresser delas med andra. Då provas några gånger till
 async api(sport,q,S){
  for(let i=0;;i++){const m=await this.ett(sport,q,S);if(m||i==2||!/too many requests/i.test(S.fel[sport]?.fel||''))return m;await new Promise(f=>setTimeout(f,this.env.TEST?0:2500))}
 }
 async ett(sport,q,S){
  const r=await fetch(API[sport].u+q,{headers:{'x-apisports-key':this.env.API_SPORTS_KEY}}),k=r.headers.get('x-ratelimit-requests-remaining');
  if(k!==null||r.ok&&!S.rest[sport])S.rest[sport]={n:k===null?Math.max(0,(S.rest[sport]?.d==S.d?S.rest[sport].n:100)-1):+k,d:S.d};
  const j=await r.json().catch(()=>({})),fel=Object.values(j.errors||{}).filter(Boolean).map(String).join(' ').slice(0,200)||(r.ok?'':'HTTP '+r.status);
  if(fel)S.fel[sport]={fel,at:new Date().toISOString()};else delete S.fel[sport];
  return fel?null:(j.response||[]).map(m=>tolka(sport,m));
 }
 async hamta(){
  const nu=Date.now(),S=await this.lager.get('S')||{items:{},ids:{},nasta:{},rest:{},fel:{}};S.d=new Date(nu).toISOString().slice(0,10);
  for(const k in S.items)if(nu-new Date(S.items[k].at)>2*864e5){delete S.items[k];delete S.ids[k]}
  if(!this.env.API_SPORTS_KEY)return{items:{},fel:'Nyckeln saknas'};
  const E=egna(await this.json()).filter(g=>S.items[g.id]?.st!='final');let andrat=false;
  for(const sport in API){
   const G=E.filter(g=>g.sport==sport),P=G.filter(g=>nu>=g.t-MIN&&nu<g.t+API[sport].dur*MIN);
   if(!P.length||nu<(S.nasta[sport]||0))continue;
   const rest=S.rest[sport]?.d==S.d?S.rest[sport].n:100;andrat=true;
   if(rest<3){S.nasta[sport]=nu+15*MIN;continue}
   // Känt matchnummer ger ett litet svar som även har slutresultatet
   const enda=P.length==1&&S.ids[P[0].id],q=sport=='fotboll'?P.every(g=>S.ids[g.id])?P.map(g=>'/fixtures?id='+S.ids[g.id]):['/fixtures?live=all']
    :enda?['/games?id='+enda]:[...new Set(P.map(g=>dag(g.t)))].map(d=>`/games?date=${d}&timezone=Europe/Stockholm`);
   let M=[];
   for(const x of q){let m=null;try{m=await this.api(sport,x,S)}catch(e){S.fel[sport]={fel:'Tjänsten svarade inte',at:new Date().toISOString()}}
    if(m)M.push(...m);else if(/\?id=/.test(x))for(const g of P)delete S.ids[g.id]}
   const at=new Date().toISOString();(S.sist??={})[sport]={at,fraga:q.map(x=>x.replace(/&.*/,'')),svar:M.length,egna:P.map(g=>{const m=hitta(g,M);return m?{id:g.id,status:m.k??null,s:m.s}:{id:g.id,saknas:1}})};
   for(const g of P){const m=hitta(g,M);if(!m)continue;if(m.id)S.ids[g.id]=m.id;
    if(!m.st||!tal(m.s[0])||!tal(m.s[1])||(m.st=='final'&&sport=='hockey'&&m.s[0]==m.s[1]))continue;
    S.items[g.id]={at,st:m.st,s:m.s,clock:m.clock,...(m.x?{x:m.x}:{})}}
   const n=S.rest[sport]?.n??50,min=kvar(G.filter(g=>S.items[g.id]?.st!='final'),API[sport].dur,nu);
   S.nasta[sport]=/too many requests/i.test(S.fel[sport]?.fel||'')?(Math.floor(Date.now()/MIN)+1)*MIN+2e3+Math.random()*8e3:nu+Math.min(15*MIN,Math.max(MIN,min*MIN*q.length/Math.max(1,n-6)))-2000;
  }
  if(andrat)await this.lager.put('S',S);
  // Vid minutgränsen försöker servern själv igen i början av nästa minut, utan att vänta på att någon frågar
  const om=Object.keys(S.fel).filter(k=>/too many requests/i.test(S.fel[k].fel)&&S.nasta[k]>Date.now()&&S.nasta[k]<Date.now()+2*MIN).map(k=>S.nasta[k]);
  if(andrat&&om.length)await this.lager.setAlarm?.(Math.min(...om)+50);
  return{items:S.items,status:{sist:S.sist,fel:S.fel,kvar:S.rest,nasta:Object.fromEntries(Object.entries(S.nasta).map(([k,t])=>[k,new Date(t).toISOString()]))}};
 }
 // Kontroll av nyckel, abonnemang och om dagens matcher hittas. Högst en gång i kvarten, färre när allt fungerar
 async koll(){
  const nu=Date.now(),K=await this.lager.get('K2')||{};if(K.till>nu)return K.svar;
  const S=await this.lager.get('S')||{items:{},ids:{},nasta:{},rest:{},fel:{}};S.d=new Date(nu).toISOString().slice(0,10);
  if(!this.env.API_SPORTS_KEY)return{ok:false,fel:'Nyckeln saknas. Lägg in hemligheten API_SPORTS_KEY hos Cloudflare.'};
  const E=egna(await this.json()),svar={tid:new Date(nu).toISOString(),sporter:{}};let ok=true;
  for(const sport in API){
   let m=null;try{m=await this.api(sport,`/${sport=='fotboll'?'fixtures':'games'}?date=${dag(nu)}&timezone=Europe/Stockholm`,S)}catch(e){S.fel[sport]={fel:'Tjänsten svarade inte'}}
   if(!m)ok=false;
   await new Promise(f=>setTimeout(f,this.env.TEST?0:1500));
   svar.sporter[sport]={matcher:m?m.length:null,ligor:sport=='hockey'&&m?[...new Set(m.map(y=>y.l))].slice(0,80):undefined,fel:S.fel[sport]?.fel||null,anropKvar:S.rest[sport]?.n??null,egna:E.filter(g=>g.sport==sport&&dag(g.t)==dag(nu)).map(g=>{const x=m&&hitta(g,m);return{id:g.id,hittad:x?`${x.l}: ${x.h} - ${x.b}`:null,...(x||!m?{}:{samtidigt:m.filter(y=>Math.abs(y.t-g.t)<=60*MIN).slice(0,25).map(y=>`${y.l}: ${y.h} - ${y.b}`)})}})};
  }
  svar.ok=ok;await this.lager.put('S',S);await this.lager.put('K2',{till:nu+(ok?180:15)*MIN,svar});return svar;
 }
 async alarm(){this.pagar??=this.hamta().finally(()=>{this.pagar=null});await this.pagar}
 async fetch(req){
  if(new URL(req.url).pathname=='/koll')return Response.json(await(this.kollar??=this.koll().finally(()=>{this.kollar=null})));
  this.pagar??=this.hamta().finally(()=>{this.pagar=null});return Response.json(await this.pagar);
 }
}
export default{async fetch(req,env){
 const H={'Access-Control-Allow-Origin':SIDA,'Cache-Control':'no-store','Content-Type':'application/json; charset=utf-8'},p=new URL(req.url).pathname;
 if(req.method!='GET')return new Response(null,{status:405,headers:H});
 if(p!='/'&&p!='/koll')return new Response('{}',{status:404,headers:H});
 try{const r=await env.LIVE.get(env.LIVE.idFromName('ersman')).fetch(req);return new Response(r.body,{headers:H})}catch(e){return new Response('{"items":{},"fel":"Tillfälligt fel"}',{status:503,headers:H})}
}};
