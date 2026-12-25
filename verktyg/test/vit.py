import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8150','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
Q="App.vinter.R."
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in((390,844),(1180,820)):
        g=b.new_page(viewport={'width':w,'height':h},color_scheme='dark');g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-25T08:25:00+01:00');g.goto('http://localhost:8150/index.html');g.wait_for_timeout(1200)
        F=lambda:g.evaluate(Q+"getElementById('tf').classList.contains('on')")
        for x in('langd','skidskytte','langlopp'):
            g.evaluate("x=>location.hash='vinter-'+x",x);g.wait_for_timeout(350);a=F();g.evaluate("scrollTo(0,1500)");g.wait_for_timeout(250)
            n=g.evaluate("[..."+Q+"querySelectorAll('#tf button')].map(x=>x.textContent)");r=[]
            for i in range(len(n)):
                g.evaluate("i=>"+Q+"querySelectorAll('#tf button')[i].click()",i);g.wait_for_timeout(150)
                r.append(g.evaluate("(()=>{const c="+Q+"querySelector('#tf [aria-current]');return (c?c.textContent:'-')})()")+(''if F() else '(dold)'))
                if x=='skidskytte' and n[i]=='Resultat':g.screenshot(path=f'vj{w}.png')
            print('T',w,x,'överst:',a,n,'->',r)
        g.evaluate("location.hash='vinter-tv'");g.wait_for_timeout(300);g.evaluate("scrollTo(0,1500)");g.wait_for_timeout(200);print('T tv-sidan:',F(),'overflow',g.evaluate("document.documentElement.scrollWidth>innerWidth"))
        g.evaluate("location.hash='mina'");g.wait_for_timeout(300);g.evaluate("scrollTo(0,2000)");g.wait_for_timeout(200);print('T mina lag:',g.evaluate("App.sport.R.getElementById('tf').classList.contains('on')"),'vinter:',F())
s.kill()
