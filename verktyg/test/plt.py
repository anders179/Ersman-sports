import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8151','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1);Q="App.sport.R."
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in((390,844),(360,740),(1180,820)):
        g=b.new_page(viewport={'width':w,'height':h},color_scheme='dark' if w<1000 else 'light');g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-26T00:30:00+01:00');g.goto('http://localhost:8151/index.html#poangliga');g.wait_for_timeout(1200)
        print('T',w,'meny ryms:',g.evaluate("(()=>{const n="+Q+"querySelector('nav .w');return n.scrollWidth<=n.clientWidth+1})()"),'overflow',g.evaluate("document.documentElement.scrollWidth>innerWidth"))
        k=lambda n,x:g.evaluate("([n,x])=>[..."+Q+"querySelectorAll(`#ps [aria-label=\"${n}\"] button`)].find(b=>b.textContent==x).click()",[n,x])
        for i,(l,v) in enumerate((('NHL','Hela ligan'),('NHL','Svenskar'),('SHL',0),('Premier League','Mål'),('Premier League','Assist'),('Allsvenskan','Mål'),('Champions League','Mål'))):
            k('Liga',l);v and k('Lista',v);g.wait_for_timeout(80)
            if w==390:print('T',l,v,g.locator('#ps').inner_text().replace('\n',' '),'|',g.inner_text('#pt').replace('\n',' ')[:150],'...',g.inner_text('#pt').split('\n')[-1])
            if g.evaluate("document.documentElement.scrollWidth>innerWidth"):print('T OVERFLOW',w,l)
            if i in(0,2,3):g.evaluate("scrollTo(0,"+Q+"getElementById('ps').getBoundingClientRect().top+scrollY-110)");g.wait_for_timeout(100);g.screenshot(path=f'p{w}{i}.png')
        for x in('mina','tv','resultat','tabeller','poangliga'):g.evaluate("x=>location.hash=x",x);g.wait_for_timeout(100)
        print('T aktiv',g.evaluate(Q+"querySelector('nav [aria-current]').textContent"))
s.kill()
