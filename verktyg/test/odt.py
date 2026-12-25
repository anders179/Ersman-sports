import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8134','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    g=b.new_page(viewport={'width':390,'height':900});g.on('pageerror',lambda e:print('FEL',e));g.clock.set_fixed_time('2026-12-25T06:45:00+01:00')
    for h in('rangers','united','frolunda','sharks','ravens','juniorkronorna','ifk'):
        g.goto('http://localhost:8134/index.html#'+h);g.wait_for_timeout(700)
        print('T',h,g.evaluate("""()=>{const R=App.sport.R,h=[...R.querySelectorAll('#team h4')].filter(x=>x.textContent=='Favorit');return h.map(x=>{let t='',e=x.nextElementSibling;while(e&&e.tagName!='H4'){t+=e.innerText.replace(/\\n+/g,' / ')+' | ';e=e.nextElementSibling}return t.slice(0,200)})}"""),g.evaluate("document.documentElement.scrollWidth>innerWidth"))
        if h=='frolunda':
            g.evaluate("[...App.sport.R.querySelectorAll('#team h4')].find(x=>x.textContent=='Favorit').scrollIntoView({block:'center'})");g.screenshot(path='od.png')
s.kill()
