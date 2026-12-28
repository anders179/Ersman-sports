import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8175','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1);Q="App.vinter.R.";U='http://localhost:8175/index.html'
V="document.getElementById('nyi').children[1].innerText.replace(/\\s+/g,' ')"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in(360,390,1180):
        g=b.new_page(viewport={'width':w,'height':1000},color_scheme='dark' if w<1000 else 'light');g.on('pageerror',lambda e:print('T FEL',e))
        for t in('2026-12-28T16:20:00+01:00','2027-01-02T09:00:00+01:00','2027-01-02T11:40:00+01:00'):
            g.clock.set_fixed_time(t);g.goto(U);g.reload();g.wait_for_timeout(1200);print('T',w,t[5:16],g.evaluate(V)[:420]);g.screenshot(path=f'v{w}{t[8:10]}{t[11:13]}.png')
            for h in('vinter','vinter-tv','vinter-skidskytte'):
                g.goto(U+'#'+h);g.wait_for_timeout(300);print('T  ',h,g.evaluate("[..."+Q+"querySelectorAll('.lvk')].filter(x=>x.offsetParent).map(x=>x.innerText.replace(/\\s+/g,' ')+' '+x.href)"),g.evaluate("document.documentElement.scrollWidth>innerWidth"))
                if h=='vinter':g.evaluate("(()=>{const e="+Q+"querySelector('.lvk');if(e)scrollTo(0,e.getBoundingClientRect().top+scrollY-300)})()");g.wait_for_timeout(150);g.screenshot(path=f'w{w}{t[8:10]}{t[11:13]}.png')
        g.goto(U);g.wait_for_timeout(300);g.evaluate("document.querySelector('#nyi a time.nu').parentElement.click()");g.wait_for_timeout(400);print('T klick',g.evaluate("location.hash+' '+"+Q+"getElementById('dlg').innerText.replace(/\\s+/g,' ').slice(0,190)"));g.screenshot(path=f'x{w}.png')
s.kill()
