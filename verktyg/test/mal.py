import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8133','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,t in((390,'2026-12-25T06:30:00+01:00'),(1200,'2026-12-25T06:30:00+01:00'),(390,'2026-12-21T09:30:00+01:00')):
        c=b.new_context(viewport={'width':w,'height':780});g=c.new_page();g.on('pageerror',lambda e:print('FEL',e));g.clock.set_fixed_time(t)
        g.goto('http://localhost:8133/index.html');g.wait_for_timeout(1200);n=g.locator('[data-mal]').count()
        for i in range(n):
            a=g.locator('[data-mal]').nth(i);x=a.locator('b').inner_text();a.click();g.wait_for_timeout(400)
            print(w,x,g.evaluate("""()=>{const k=['sport','vinter','tennis'].find(k=>!document.getElementById(k).hidden),R=App[k].R,d=R.getElementById('dlg'),h=R.getElementById('sen');return[location.hash,d.open?'ruta: '+d.innerText.slice(0,90).replace(/\\n+/g,' / '):'sida, rubrik y='+Math.round(h?.getBoundingClientRect().top)+' nav slut '+Math.round(R.querySelector('nav').getBoundingClientRect().bottom)]}"""))
            if i==0:g.screenshot(path=f'm-{w}.png')
            g.goto('http://localhost:8133/index.html#hem');g.wait_for_timeout(200)
        c.close()
s.kill()
