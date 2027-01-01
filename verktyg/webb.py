# Gör webbversionen (sport.ersman.se) av app2/ i ersman-sports/
import re,shutil,json
from PIL import Image
S='app2/';T='ersman-sports/';URL='https://sport.ersman.se/'
s=open(S+'index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
r('<link rel="artifact-thumbnail" href="thumb.jpg">\n','')
D='Mina lag, vintersport och tennis: TV-tider, resultat, tabeller och nyheter på svenska.'
s,n=re.subn(r'<meta name="claude:search"[^>]*>',f'''<meta name="description" content="{D}">
<meta property="og:type" content="website"><meta property="og:title" content="Ersman Sports"><meta property="og:description" content="{D}"><meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}thumb.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="sv_SE"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="ikon-192.png"><link rel="apple-touch-icon" href="ikon-180.png"><link rel="manifest" href="manifest.webmanifest"><meta name="apple-mobile-web-app-title" content="Ersman Sports"><meta name="theme-color" content="#071a3a">''',s);assert n==1
r("const APPURL='https://claude.ai/artifact/ARfhqmTBRdN1z8TwyMLnQ4'",f"const APPURL='{URL}'")
# Kalenderfilen laddas ner av webbläsaren i stället för av Claude
i=s.index("let dl=null;window.claude");j=s.index('\n',i)
s=s[:i]+"""const dl={save:async({filename,data})=>{const a=document.createElement('a'),u=URL.createObjectURL(new Blob([data],{type:'text/calendar;charset=utf-8'}));a.href=u;a.download=filename;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),6e4)}};for(const k of['sport','vinter','tennis'])el(k).classList.add('dl');"""+s[j:]
# Livehämtning kräver Claude och finns inte här
r('.lk{display:flex;flex-wrap:wrap;gap:0 18px;flex-basis:100%}','.lk{display:flex;flex-wrap:wrap;gap:0 18px;flex-basis:100%}#lgo,#lst,[data-live],[data-bib]{display:none!important}')
for f in('data','skidor','tennis','lottning'):r(f"fetch('{f}.json')",f"fetch('{f}.json',{{cache:'no-cache'}})")
# Liveställningar från mellanservern (live/worker.js), bara medan ett eget lag spelar och sidan syns
import os
LIVE=os.environ.get('LIVE') if 'LIVE' in os.environ else (open('live-adress.txt').read().strip() if os.path.exists('live-adress.txt') else '')
if LIVE:
    assert re.fullmatch(r'https?://[\w.:/-]+',LIVE)
    r("const startLive=async()=>",f"""const LIVE='{LIVE}';let forra='',hamtar=0,sen=0;
const liveNu=()=>mineG().some(g=>(!g.s||g._l)&&Date.now()>=D(g)-6e4&&Date.now()-D(g)<(Date.now()-sen>9e5?16:4)*36e5);
const liveHamta=async()=>{{if(hamtar||document.hidden||!data.updated||!liveNu())return;hamtar=1;sen=Date.now();try{{const v=await(await fetch(LIVE,{{signal:AbortSignal.timeout(15000)}})).json(),items={{}};
 for(const[k,x]of Object.entries(v.items||{{}}))if(['live','final'].includes(x?.st)&&Array.isArray(x.s)&&x.s.length==2&&x.s.every(n=>Number.isInteger(n)&&n>=0&&n<250)&&!isNaN(new Date(x.at)))items[k]={{at:x.at,st:x.st,s:x.s,clock:String(x.clock||'').slice(0,24),x:String(x.x||'').slice(0,24),mal:(Array.isArray(x.mal)?x.mal:[]).slice(0,30).filter(m=>Array.isArray(m)&&(m[0]===0||m[0]===1)&&Array.isArray(m[2])).map(m=>[m[0],String(m[1]||'').slice(0,40),m[2].slice(0,2).map(a=>String(a).slice(0,40)),String(m[3]||'').slice(0,24),String(m[4]||'').slice(0,14)])}};
 live={{items}};const nu=JSON.stringify(Object.entries(items).map(([k,x])=>[k,x.st,x.s,x.clock,x.mal]));if(nu!=forra){{forra=nu;lay();draw();if($('dlg').open)match(open)}}else lay()}}catch(e){{}}hamtar=0}};
setInterval(liveHamta,3e4);document.addEventListener('visibilitychange',()=>setTimeout(liveHamta,300));
const startLive=async()=>""")
    r("updated:d.updated}};lay();draw()}}}};".replace('{{','{').replace('}}','}'),"updated:d.updated};lay();draw();if(typeof liveHamta=='function')liveHamta()}};")
# Ny data när sidan öppnas igen efter en stund
r("hot?.ready?hot.ready(boot):boot(hot?.data);\n","hot?.ready?hot.ready(boot):boot(hot?.data);\nlet bort=0;document.addEventListener('visibilitychange',()=>{if(document.hidden)bort=Date.now();else if(bort&&Date.now()-bort>18e5)location.reload()});\n")
open(T+'index.html','w').write(s)
for f in('banner-mobil.jpg','banner.jpg','kollage-bred.svg','kollage-mobil.svg','tennis-mobil.jpg','tennis.jpg','thumb.jpg','vinter-mobil.jpg','vinter.jpg','data.json','skidor.json','tennis.json','lottning.json'):shutil.copy(S+f,T+f)
k=Image.open('Ersman Sports ikon.png')
for n in(180,192,512):k.resize((n,n),Image.LANCZOS).save(T+f'ikon-{n}.png')
json.dump({'name':'Ersman Sports','short_name':'Ersman Sports','lang':'sv','start_url':'./','scope':'./','display':'standalone','background_color':'#0a2148','theme_color':'#071a3a','icons':[{'src':f'ikon-{n}.png','sizes':f'{n}x{n}','type':'image/png'} for n in(192,512)]},open(T+'manifest.webmanifest','w'),ensure_ascii=False,indent=1)
open(T+'.nojekyll','w').close()
