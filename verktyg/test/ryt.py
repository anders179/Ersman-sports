import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8135','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':390,'height':1000});g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-25T07:00:00+01:00')
    g.goto('http://localhost:8135/index.html');g.wait_for_timeout(1200);print('T',g.locator('#nyi>div').first.inner_text().replace('\n',' / '))
    for h in('frolunda','united'):
        g.goto('http://localhost:8135/index.html#'+h);g.wait_for_timeout(500);print('T',h,g.locator('.ry').count(),g.evaluate("document.documentElement.scrollWidth>innerWidth"))
    g.evaluate("(()=>{const h=[...App.sport.R.querySelectorAll('#team h3')].find(x=>x.textContent.startsWith('Rykten'));scrollTo(0,h.getBoundingClientRect().top+scrollY-110)})()");g.wait_for_timeout(200);g.screenshot(path='ry.png')
s.kill()
