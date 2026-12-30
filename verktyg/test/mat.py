import subprocess,time,json,threading
from http.server import BaseHTTPRequestHandler,HTTPServer
from playwright.sync_api import sync_playwright
S={'v':{'items':{}}}
class H(BaseHTTPRequestHandler):
    def do_GET(s):s.send_response(200);s.send_header('Access-Control-Allow-Origin','*');s.end_headers();s.wfile.write(json.dumps(S['v']).encode())
    def log_message(s,*a):pass
h=HTTPServer(('localhost',8171),H);threading.Thread(target=h.serve_forever,daemon=True).start()
sv=subprocess.Popen(['python3','-m','http.server','8172','-d','wtest'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
d=json.load(open('wtest/data.json'));I=[x['id'] for x in d['games'] if (x['a'],x.get('b'))==('Manchester United','Sunderland')][0];U='http://localhost:8172/index.html'
M=[[0,'B. Fernandes',['B. Mbeumo'],'12',''],[0,'B. Šeško',[],'31','straff'],[1,'<b>W. Isidor</b>',['E. Le Fée'],'45+2',''],[0,'M. Cunha',['A. Diallo'],'50','']]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in(360,390,1180):
        S['v']={'items':{I:{'at':'2026-12-30T21:35:00+01:00','st':'live','s':[3,1],'clock':'52 min','mal':M}}};pg=b.new_page(viewport={'width':w,'height':900});pg.on('pageerror',lambda e:print('T FEL',e));pg.clock.install(time='2026-12-30T21:35:20+01:00');pg.goto(U);pg.wait_for_timeout(1500)
        print('T nytt:',pg.evaluate("document.getElementById('nyi').firstElementChild.innerText.slice(0,260)"),pg.evaluate("document.documentElement.scrollWidth>innerWidth"));pg.screenshot(path=f'ma{w}.png')
        pg.goto(U+'#united');pg.wait_for_timeout(400);print('T lag:',pg.evaluate("[...App.sport.R.querySelectorAll('#team ul')][0].innerText"));pg.evaluate("App.sport.R.querySelector('#team .nx').scrollIntoView()");pg.screenshot(path=f'mb{w}.png')
        S['v']['items'][I].update(st='final',at='2026-12-30T22:25:00+01:00');pg.clock.set_system_time('2026-12-30T22:25:30+01:00');pg.clock.run_for(65000);pg.wait_for_timeout(400);print('T slut:',pg.evaluate("App.sport.R.querySelector('#sen').parentElement.innerText.match(/Efter senaste matchen[\\s\\S]{0,330}/)[0]"))
sv.kill()
