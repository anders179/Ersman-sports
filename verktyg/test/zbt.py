import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8140','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in(360,1200):
        g=b.new_page(viewport={'width':w,'height':900},color_scheme='dark');g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-25T07:20:00+01:00');U='http://localhost:8140/index.html#'
        g.goto(U+'tabeller');g.wait_for_timeout(1000);N=g.evaluate("[...App.sport.R.querySelectorAll('[data-t]')].map(x=>x.dataset.t)")
        for t in N:
            g.evaluate("t=>App.sport.R.querySelector(`[data-t='${t}']`).click()",t)
            x=g.evaluate("(()=>{const R=App.sport.R,T=R.querySelector('#tab table');return[R.querySelector('[data-t][aria-pressed=true]').innerText,T.querySelectorAll('tr[class*=z]').length,T.rows.length-1,T.scrollWidth>T.parentNode.clientWidth+1,document.documentElement.scrollWidth>innerWidth]})()")
            if w==360 or x[3] or x[4]:print('T',w,x)
        for h in('frolunda','rangers','united','ravens','ifk','juniorkronorna'):
            g.goto(U+h);g.wait_for_timeout(300);print('T',w,h,g.evaluate("[App.sport.R.querySelectorAll('#team tr[class*=z]').length,document.documentElement.scrollWidth>innerWidth]"))
        g.goto(U+'rangers');g.wait_for_timeout(300);g.evaluate("(()=>{const t=App.sport.R.querySelector('#team tr[class*=z]').closest('table');scrollTo(0,t.getBoundingClientRect().top+scrollY-200)})()");g.wait_for_timeout(200);g.screenshot(path=f'zb{w}.png')
s.kill()
