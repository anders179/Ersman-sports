// Liveställningar för de egna lagen till sport.ersman.se.
// Nyckeln ligger som hemligheten API_SPORTS_KEY hos Cloudflare och får aldrig skrivas här.
// Datatjänsten anropas bara när någon har sidan öppen och ett eget lag spelar. Dagens anrop portioneras ut över återstående matchtid.
const SIDA='https://sport.ersman.se',MIN=6e4;
const API={fotboll:{u:'https://v3.football.api-sports.io',dur:150,slut:110},hockey:{u:'https://v1.hockey.api-sports.io',dur:195,slut:145},nfl:{u:'https://v1.american-football.api-sports.io',dur:235,slut:190}};
// Namnen exakt som i data.json till vänster, datatjänstens namn till höger
const LAG={'Manchester United':['fotboll',/^manchester united$/],'IFK Göteborg':['fotboll',/^(ifk )?goteborg$/],'Sverige':['fotboll',/^sweden$/],
 'New York Rangers':['hockey',/^new york rangers$/],'San Jose Sharks':['hockey',/^san jose sharks$/],'Frölunda':['hockey',/^frolunda(?!.*\b(w|women|dam|u-?\d+|j\d+|ii|2)\b)/],'Tre Kronor':['hockey',/^sweden$/],'Juniorkronorna':['hockey',/^sweden( u-?20)?$/],'Småkronorna':['hockey',/^sweden( u-?18)?$/],
 'Baltimore Ravens':['nfl',/^baltimore ravens$/]};
const norm=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
const dag=t=>new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Stockholm'}).format(new Date(t));
const tal=v=>Number.isInteger(v)&&v>=0&&v<250;

// Mål som [lag 0 hemma/1 borta, målskytt, [assist], tid, tillägg]. Namn som "Sherwood K." vänds till "K. Sherwood"
const namn=n=>String(n||'').trim().replace(/^(.+?) ((?:\p{Lu}\p{L}?\.[ -]?)+)$/u,'$2 $1').slice(0,40);
const fmal=(E,h)=>(E||[]).filter(e=>e?.type=='Goal'&&!/missed/i.test(e.detail)&&!/shootout/i.test(e.comments||'')).map(e=>[e.team?.id==h?0:1,namn(e.player?.name),/own/i.test(e.detail)?[]:[namn(e.assist?.name)].filter(Boolean),e.time?.elapsed?e.time.elapsed+(e.time.extra?'+'+e.time.extra:''):'',/own/i.test(e.detail)?'självmål':/penalty/i.test(e.detail)?'straff':'']);
// Hockeyns tid blir minuten i perioden. Tjänsten kan räkna från matchstart eller från periodstart: minuter över 20 i någon händelse avslöjar vilket
const hmin=E=>{const m=e=>parseInt(e?.minute,10),hel=(E||[]).some(e=>/^P[23]$|^OT$/.test(e?.period)&&m(e)>20);
 return e=>{const p=e.period=='OT'?4:+/^P([123])$/.exec(e.period)?.[1],v=m(e)-(hel&&p?20*(p-1):0);return p&&v>=0&&v<=20?v:null}};
export const hmal=(E,h,min=hmin(E))=>(E||[]).filter(e=>e?.type=='goal'&&e.period!='PT').map(e=>{const c=e.comment||'';return[e.team?.id==h?0:1,namn(e.players?.[0]),(e.assists||[]).map(namn).filter(Boolean).slice(0,2),[/^P\d$/.test(e.period)?'period '+e.period[1]:e.period=='OT'?'förlängning':'',min(e)===null?'':min(e)+' min'].filter(Boolean).join(', '),/power/i.test(c)?'powerplay':/short/i.test(c)?'boxplay':/empty/i.test(c)?'tom kasse':/penalty/i.test(c)?'straff':'']});
// Gör om tjänstens tre olika svar till samma form
export function tolka(sport,m){
 if(sport=='fotboll'){const f=m.fixture||{},k=f.status?.short,e=f.status?.elapsed;
  return{k,hid:m.teams?.home?.id,mal:m.events?fmal(m.events,m.teams?.home?.id):null,l:m.league?.name,id:f.id,t:f.timestamp*1000,h:m.teams?.home?.name,b:m.teams?.away?.name,s:[m.goals?.home,m.goals?.away],
   st:['FT','AET','PEN'].includes(k)?'final':['1H','HT','2H','ET','BT','P','LIVE','INT','SUSP'].includes(k)?'live':'',
   x:k=='AET'?'efter förlängning':k=='PEN'?'efter straffar':'',
   clock:k=='HT'?'Halvtid':k=='P'?'Straffar':k=='BT'?'Paus':k=='INT'||k=='SUSP'?'Avbruten':e?e+' min':''}}
 if(sport=='hockey'){const k=m.status?.short,n=m.timer?` ${m.timer} min`:'';
  return{k,hid:m.teams?.home?.id,l:m.league?.name,id:m.id,t:m.timestamp*1000,h:m.teams?.home?.name,b:m.teams?.away?.name,s:[m.scores?.home,m.scores?.away],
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
export const hitta=(g,M)=>{const m=M.find(m=>Math.abs(m.t-g.t)<100*MIN&&(g.re.test(norm(m.h))||g.re.test(norm(m.b))));if(!m)return;const h=g.re.test(norm(m.h));return{...m,vand:h!=g.hemma,s:h==g.hemma?m.s:[m.s[1],m.s[0]]}};
// Minuter med pågående match som återstår av tjänstens dygn (UTC), utan att räkna samtidiga matcher dubbelt
export const kvar=(G,dur,nu)=>{const slut=Math.floor(nu/864e5+1)*864e5;let sum=0,till=nu;for(const g of[...G].sort((a,b)=>a.t-b.t)){const a=Math.max(till,g.t),b=Math.min(slut,g.t+dur*MIN);if(b>a){sum+=b-a;till=b}}return sum/MIN};

// Hur många mål listan ska ha. Avgörande straffmål i hockey räknas inte
const antal=(sport,x)=>x.s[0]+x.s[1]-(sport=='hockey'&&x.x=='efter straffar'?1:0);
// Klar: slutresultatet finns och målskyttarna är hämtade (eller gick inte att få)
const klar=(S,g)=>{const x=S.items[g.id],m=S.mal?.[g.id];return x?.st=='final'&&(g.sport=='nfl'||m?.slut||(m?.fors||0)>=4)};
export class Live{
 constructor(state,env){this.lager=state.storage;this.env=env;this.pagar=null;this.data=null;this.dataT=0}
 async json(){if(!this.data||Date.now()-this.dataT>5*MIN){const r=await fetch(SIDA+'/data.json?live='+Math.floor(Date.now()/(5*MIN)));if(r.ok){this.data=await r.json();this.dataT=Date.now()}}return this.data||{games:[]}}
 // Minutgränsen kan slå till fast vi gjort få anrop, eftersom Cloudflares adresser delas med andra. Då provas några gånger till
 async api(sport,q,S){
  for(let i=0;;i++){const m=await this.ett(sport,q,S);if(m||i==2||!/too many requests/i.test(S.fel[sport]?.fel||''))return m;await new Promise(f=>setTimeout(f,this.env.TEST?0:2500))}
 }
 async ett(sport,q,S,ra){
  const r=await fetch(API[sport].u+q,{headers:{'x-apisports-key':this.env.API_SPORTS_KEY}}),k=r.headers.get('x-ratelimit-requests-remaining');
  if(k!==null||r.ok&&!S.rest[sport])S.rest[sport]={n:k===null?Math.max(0,(S.rest[sport]?.d==S.d?S.rest[sport].n:100)-1):+k,d:S.d};
  const j=await r.json().catch(()=>({})),fel=Object.values(j.errors||{}).filter(Boolean).map(String).join(' ').slice(0,200)||(r.ok?'':'HTTP '+r.status);
  if(fel)S.fel[sport]={fel,at:new Date().toISOString()};else delete S.fel[sport];
  return fel?null:ra?j.response||[]:(j.response||[]).map(m=>tolka(sport,m));
 }
 async hamta(){
  const nu=Date.now(),S=await this.lager.get('S')||{items:{},ids:{},nasta:{},rest:{},fel:{}};S.d=new Date(nu).toISOString().slice(0,10);
  for(const k in S.items)if(nu-new Date(S.items[k].at)>2*864e5){delete S.items[k];delete S.ids[k];if(S.mal)delete S.mal[k]}
  if(!this.env.API_SPORTS_KEY)return{items:{},fel:'Nyckeln saknas'};
  const E=egna(await this.json()).filter(g=>!klar(S,g));S.mal??={};S.efter??={};let andrat=false;
  for(const sport in API){
   const G=E.filter(g=>g.sport==sport),P=G.filter(g=>nu>=g.t-MIN&&(nu<g.t+API[sport].dur*MIN||nu<g.t+840*MIN&&(S.efter[g.id]?.n||0)<3&&nu>=(S.efter[g.id]?.t||0)));
   if(!P.length||nu<(S.nasta[sport]||0))continue;
   const rest=S.rest[sport]?.d==S.d?S.rest[sport].n:100;andrat=true;
   for(const g of P)if(nu>=g.t+API[sport].dur*MIN)S.efter[g.id]={n:(S.efter[g.id]?.n||0)+1,t:nu+60*MIN};
   if(rest<3){S.nasta[sport]=nu+15*MIN;continue}
   // Känt matchnummer ger ett litet svar som även har slutresultatet
   const enda=P.length==1&&S.ids[P[0].id],q=sport=='fotboll'?P.every(g=>S.ids[g.id])?P.map(g=>'/fixtures?id='+S.ids[g.id]):P.some(g=>nu>g.t+100*MIN)?[...new Set(P.map(g=>dag(g.t)))].map(d=>`/fixtures?date=${d}&timezone=Europe/Stockholm`):['/fixtures?live=all']
    :enda?['/games?id='+enda]:[...new Set(P.map(g=>dag(g.t)))].map(d=>`/games?date=${d}&timezone=Europe/Stockholm`);
   let M=[];
   for(const x of q){let m=null;try{m=await this.api(sport,x,S)}catch(e){S.fel[sport]={fel:'Tjänsten svarade inte',at:new Date().toISOString()}}
    if(m)M.push(...m);else if(/\?id=/.test(x))for(const g of P)delete S.ids[g.id]}
   const at=new Date().toISOString();(S.sist??={})[sport]={at,fraga:q.map(x=>x.replace(/&.*/,'')),svar:M.length,egna:P.map(g=>{const m=hitta(g,M);return m?{id:g.id,status:m.k??null,s:m.s}:{id:g.id,saknas:1}})};
   for(const g of P){const m=hitta(g,M);if(!m)continue;if(m.id)S.ids[g.id]=m.id;
    if(!m.st||!tal(m.s[0])||!tal(m.s[1])||(m.st=='final'&&sport=='hockey'&&m.s[0]==m.s[1]))continue;
    S.items[g.id]={at,st:m.st,s:m.s,clock:m.clock,...(m.x?{x:m.x}:{})};
    // Målskyttar: fotbollen har dem i samma svar, hockeyn i ett eget som bara hämtas när ställningen ändrats och en gång efter slutet
    const x=S.items[g.id],M0=S.mal[g.id]??={g:[],fors:0},n=antal(sport,x),slut=x.st=='final';if(M0.sum!=n){M0.sum=n;M0.fors=0}
    if(sport!='nfl'&&(M0.g.length!=n||slut&&!M0.slut)&&M0.fors<4){
     let L=n?m.mal??null:[];
     if(n&&sport=='hockey'&&(S.rest[sport]?.n??99)>8&&!/too many/i.test(S.fel[sport]?.fel||'')){const E=await this.ett(sport,'/games/events?game='+m.id,S,1).catch(()=>null);if(E)L=hmal(E,m.hid)}
     if(L){M0.fors++;if(m.vand)L=L.map(([h,...z])=>[1-h,...z]);
      // Självmål kan stå på fel lag hos tjänsten
      const ratt=L=>[0,1].every(i=>L.filter(z=>z[0]==i).length<=x.s[i]);if(!ratt(L)){const V=L.map(z=>z[4]=='självmål'?[1-z[0],...z.slice(1)]:z);if(ratt(V))L=V}
      if(ratt(L)&&L.length>=M0.g.length||L.length==n){M0.g=L}if(slut&&L.length==n)M0.slut=1}
    }
    if(M0.g.length&&M0.g.length<=n)x.mal=M0.g}
   const n=S.rest[sport]?.n??50,min=kvar(G.filter(g=>!klar(S,g)),API[sport].dur,nu);
   S.nasta[sport]=/too many requests/i.test(S.fel[sport]?.fel||'')?(Math.floor(Date.now()/MIN)+1)*MIN+2e3+Math.random()*8e3:nu+Math.min(15*MIN,Math.max(MIN,min*MIN*q.length/Math.max(1,n-6)))-2000;
  }
  if(andrat)await this.lager.put('S',S);
  // Servern väcker sig själv: i nästa minut efter ett nej, och när egna matcher bör vara slut, så att resultatet finns även om ingen haft sidan öppen
  const nu2=Date.now(),V=[nu2+360*MIN];for(const k in S.fel)if(/too many requests/i.test(S.fel[k].fel)&&S.nasta[k]>nu2&&S.nasta[k]<nu2+2*MIN)V.push(S.nasta[k]);
  for(const g of E){if(klar(S,g))continue;const A=API[g.sport],a=g.t+A.slut*MIN;if(nu2<a)V.push(a);else if(nu2<g.t+A.dur*MIN)V.push(Math.max(S.nasta[g.sport]||0,nu2+4*MIN))}
  const vack=Math.round(Math.min(...V))+50;if(this.lager.setAlarm&&!(Math.abs((this.vack||0)-vack)<MIN&&this.vack>nu2)){this.vack=vack;await this.lager.setAlarm(vack)}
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
 async alarm(){this.vack=0;this.pagar??=this.hamta().finally(()=>{this.pagar=null});await this.pagar}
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
