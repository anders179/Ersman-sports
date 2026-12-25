import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8137','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
J="[...App.sport.R.querySelectorAll('#list .g')].map(x=>x.innerText.replace(/\\n+/g,' | ')).slice(0,12)"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,t in((390,'2026-12-25T07:10:00+01:00'),(1150,'2027-01-08T12:00:00+01:00')):
        g=b.new_page(viewport={'width':w,'height':1000});g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time(t)
        g.goto('http://localhost:8137/index.html#tv');g.wait_for_timeout(1000)
        print('T',w,g.evaluate("[...App.sport.R.querySelectorAll('#sports button')].map(x=>x.innerText)"),g.evaluate("[...App.sport.R.querySelectorAll('#days button')].map(x=>x.innerText.replace('\\n',' '))"))
        for x in('Formel 1','Handboll','Bordtennis','Alpint'):
            g.evaluate("x=>[...App.sport.R.querySelectorAll('#sports button')].find(b=>b.innerText==x).click()",x);g.wait_for_timeout(100);print('T',x,g.evaluate(J)[:4])
        g.evaluate("App.sport.R.querySelector('#sports button').click()")
        g.evaluate("[...App.sport.R.querySelectorAll('#days button')].find(x=>/28 dec|9 jan/.test(x.innerText)).click()");g.wait_for_timeout(200);print('T dag',g.evaluate(J));g.evaluate("scrollTo(0,560)");g.wait_for_timeout(100);g.screenshot(path=f'sp{w}.png')
        print('T bred',g.evaluate("document.documentElement.scrollWidth>innerWidth"))
        for h in('resultat','tabeller','blagult','mina'):g.goto('http://localhost:8137/index.html#'+h);g.wait_for_timeout(300)
        g.goto('http://localhost:8137/index.html#hem');g.wait_for_timeout(300);print('T hem',g.inner_text('#n-sport').replace('\n',' | '))
s.kill()
