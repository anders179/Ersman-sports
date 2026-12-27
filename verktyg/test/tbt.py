import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8154','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1);Q="App.sport.R."
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in(360,390,768,1180):
        g=b.new_page(viewport={'width':w,'height':900},color_scheme='dark' if w<1000 else 'light');g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-27T11:30:00+01:00')
        for h in('united','rangers','frolunda','ifk','sharks','ravens','trekronor','juniorkronorna','blagult'):
            g.goto('http://localhost:8154/index.html#'+h);g.wait_for_timeout(900 if h=='united' else 250)
            n=g.evaluate(Q+"querySelectorAll('#team [data-ut],#team [data-nt]').length")
            for k in range(max(n,1)):
                if n:g.evaluate(f"{Q}querySelectorAll('#team [data-ut],#team [data-nt]')[{k}]?.click()")
                r=g.evaluate("(()=>{const e=[..."+Q+"querySelectorAll('#team table')].find(t=>t.querySelector('[data-f]'));if(!e)return 'slutspel';const c=e.parentElement.getBoundingClientRect(),q=e.getBoundingClientRect();return [e.querySelectorAll('tbody tr').length,[...e.querySelectorAll('th')].map(x=>x.textContent).join(' '),Math.round(q.right-c.right),e.querySelectorAll('tr.fav').length]})()")
                if w==390 or r!='slutspel' and r[2]>1:print('T',w,h,k,r)
                if g.evaluate("document.documentElement.scrollWidth>innerWidth"):print('T OVERFLOW',w,h,k)
            if w in(390,1180) and h in('united','rangers','ravens'):
                g.goto('http://localhost:8154/index.html#tabeller');g.goto('http://localhost:8154/index.html#'+h);g.wait_for_timeout(250)
                g.evaluate("(()=>{const e=[..."+Q+"querySelectorAll('#team table')].find(t=>t.querySelector('[data-f]'));scrollTo(0,e.getBoundingClientRect().top+scrollY-260)})()");g.wait_for_timeout(200);g.screenshot(path=f'tb{h}{w}.png')
s.kill()
