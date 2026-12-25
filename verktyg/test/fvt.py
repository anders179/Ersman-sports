import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8136','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in(360,1150):
        g=b.new_page(viewport={'width':w,'height':900});g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-25T07:00:00+01:00')
        g.goto('http://localhost:8136/index.html#tv');g.wait_for_timeout(1000);g.evaluate("[...App.sport.R.querySelectorAll('#v-tv button, #tv button, button')].find(x=>/^l[öo]r\\s*26 dec$/.test(x.innerText.trim())).click()");g.wait_for_timeout(300)
        print('T',w,g.evaluate("[document.documentElement.scrollWidth>innerWidth,[...App.sport.R.querySelectorAll('.g .res')].filter(x=>/Favorit|J.mnt/.test(x.innerText)&&x.offsetHeight).map(x=>x.closest('.g').querySelector('.nm').innerText.split('\\n')[0]+' => '+x.innerText.replace(/\\n/g,' ')).slice(0,14)]"))
        g.evaluate("(()=>{const h=[...App.sport.R.querySelectorAll('.g .res b')].find(x=>x.offsetHeight).closest('.g');scrollTo(0,h.getBoundingClientRect().top+scrollY-130)})()");g.wait_for_timeout(200);g.screenshot(path=f'fv{w}.png')
        for h in('united','ravens','resultat'):g.goto('http://localhost:8136/index.html#'+h);g.wait_for_timeout(300);print('T',h,g.evaluate("document.documentElement.scrollWidth>innerWidth"))
s.kill()
