import subprocess,time,json,threading
from http.server import BaseHTTPRequestHandler,HTTPServer
from playwright.sync_api import sync_playwright
S={'v':{'items':{}}};n=[0]
class H(BaseHTTPRequestHandler):
    def do_GET(s):
        n[0]+=1;s.send_response(200);s.send_header('Access-Control-Allow-Origin','*');s.end_headers();s.wfile.write(json.dumps(S['v']).encode())
    def log_message(s,*a):pass
h=HTTPServer(('localhost',8171),H);threading.Thread(target=h.serve_forever,daemon=True).start()
sv=subprocess.Popen(['python3','-m','http.server','8172','-d','wtest'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1);Q="App.sport.R."
d=json.load(open('wtest/data.json'));g=[x for x in d['games'] if x['a']=='Frölunda' and x.get('b')=='HC Davos'][0]['id'];U='http://localhost:8172/index.html#'
def it(st,s,c,at,x=''):return{'items':{g:{'at':at,'st':st,'s':s,'clock':c,'x':x}}}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in(390,1180):
        n[0]=0;pg=b.new_page(viewport={'width':w,'height':900},color_scheme='dark' if w<1000 else 'light');pg.on('pageerror',lambda e:print('T FEL',e))
        pg.clock.install(time='2026-12-28T15:00:00+01:00');pg.goto(U+'frolunda');pg.wait_for_timeout(1200);print('T före match, anrop:',n[0])
        S['v']=it('live',[1,0],'Period 1, 12 min','2026-12-28T20:39:30+01:00')
        pg.clock.set_system_time('2026-12-28T20:40:00+01:00');pg.reload();pg.wait_for_timeout(1500)
        t=pg.evaluate(Q+"querySelector('#team').innerText.replace(/\\s+/g,' ').slice(0,420)");print('T',n[0],t);print('T topp',pg.evaluate(Q+"querySelector('#hero,header')?.innerText.replace(/\\s+/g,' ').slice(0,260)"))
        pg.evaluate('scrollTo(0,0)');pg.screenshot(path=f'lv{w}.png');pg.goto(U+'tv');pg.wait_for_timeout(400);pg.screenshot(path=f'lt{w}.png')
        S['v']=it('live',[2,0],'Paus','2026-12-28T20:41:00+01:00');pg.clock.run_for(65000);pg.wait_for_timeout(500);print('T',n[0],'2–0 i tv:',pg.evaluate(Q+"querySelector('#list').innerText.includes('2–0')"))
        S['v']=it('final',[4,3],'','2026-12-28T20:42:00+01:00','efter straffar');pg.clock.run_for(65000);pg.wait_for_timeout(500);pg.goto(U+'frolunda');pg.wait_for_timeout(300)
        print('T slut:',pg.evaluate("[...App.sport.R.querySelectorAll('#team *')].find(e=>/Efter senaste matchen/.test(e.textContent)&&e.tagName!='STYLE'&&e.children.length<9)?.innerText.replace(/\\s+/g,' ').slice(0,200)"),pg.evaluate("document.documentElement.scrollWidth>innerWidth"))
        pg.goto(U);pg.wait_for_timeout(300);print('T nyheter:',pg.evaluate("document.body.innerText.includes('4–3')"))
sv.kill()
