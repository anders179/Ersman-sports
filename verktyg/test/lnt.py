import subprocess,time,json,threading
from http.server import BaseHTTPRequestHandler,HTTPServer
from playwright.sync_api import sync_playwright
S={'v':{'items':{}}}
class H(BaseHTTPRequestHandler):
    def do_GET(s):
        s.send_response(200);s.send_header('Access-Control-Allow-Origin','*');s.end_headers();s.wfile.write(json.dumps(S['v']).encode())
    def log_message(s,*a):pass
h=HTTPServer(('localhost',8171),H);threading.Thread(target=h.serve_forever,daemon=True).start()
sv=subprocess.Popen(['python3','-m','http.server','8172','-d','wtest'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
d=json.load(open('wtest/data.json'));I=[x['id'] for x in d['games'] if (x['a'],x.get('b')) in(('Manchester United','Sunderland'),)][0];U='http://localhost:8172/index.html'
T="document.getElementById('nyi').firstElementChild.innerText.replace(/\\s+/g,' ').slice(0,330)"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in(360,390,1180):
        S['v']={'items':{}};pg=b.new_page(viewport={'width':w,'height':900});pg.on('pageerror',lambda e:print('T FEL',e));pg.clock.install(time='2026-12-30T20:29:00+01:00');pg.goto(U);pg.wait_for_timeout(1300);print('T före:',pg.evaluate(T))
        pg.clock.run_for(130000);pg.wait_for_timeout(300);print('T utan ställning:',pg.evaluate(T)[:110])
        S['v']={'items':{I:{'at':'2026-12-30T20:50:00+01:00','st':'live','s':[1,0],'clock':'20 min'}}};pg.clock.set_system_time('2026-12-30T20:50:20+01:00');pg.clock.run_for(65000);pg.wait_for_timeout(400);print('T live:',pg.evaluate(T)[:110],pg.evaluate("document.documentElement.scrollWidth>innerWidth"));pg.evaluate('scrollTo(0,0)');pg.screenshot(path=f'ln{w}.png')
        pg.evaluate("document.querySelector('#nyi a').click()");pg.wait_for_timeout(400);print('T klick:',pg.evaluate("location.hash+' '+(App.sport.R.getElementById('dlg').open?App.sport.R.getElementById('dt').textContent:'')"))
        S['v']['items'][I].update(st='final',s=[2,0],at='2026-12-30T22:25:00+01:00');pg.goto(U);pg.clock.set_system_time('2026-12-30T22:25:30+01:00');pg.clock.run_for(65000);pg.wait_for_timeout(400);print('T slut:',pg.evaluate(T)[:110])
sv.kill()
