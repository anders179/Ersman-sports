import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8138','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':390,'height':1000});g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-25T07:10:00+01:00')
    def k(box,x):g.evaluate("([b,x])=>[...App.sport.R.querySelectorAll('#'+b+' button')].find(e=>e.innerText.trim()==x).click()",[box,x])
    def visa(box,l):print('T',g.evaluate("b=>[...App.sport.R.querySelectorAll('#'+b+' [aria-pressed=true]')].map(x=>x.innerText)",box),g.evaluate("l=>[...App.sport.R.querySelectorAll(l+' .nm')].filter(x=>x.offsetHeight).map(x=>x.innerText.replace('\\n',' | '))",l)[:9])
    g.goto('http://localhost:8138/index.html#tv');g.wait_for_timeout(1000)
    g.evaluate("[...App.sport.R.querySelectorAll('#days button')].find(x=>/27 dec/.test(x.innerText)).click()");visa('sports','#list')
    for x in('Mina lag','Ishockey','Am. fotboll','Mina lag','Ishockey','Alla','Mina lag','Handboll','Bordtennis'):k('sports',x);visa('sports','#list')
    g.goto('http://localhost:8138/index.html#resultat');g.wait_for_timeout(300)
    for x in('Mina lag','NHL','SHL','Alla'):k('rs',x);visa('rs','#v-resultat')
s.kill()
