import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8145','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');U='http://localhost:8145/index.html#'
    for t in('2026-12-27T09:00:00+01:00','2027-02-15T00:10:00+01:00'):
        g=b.new_page(viewport={'width':390,'height':900},color_scheme='dark');g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time(t);g.goto(U+'tv');g.wait_for_timeout(1200)
        L=lambda:g.inner_text('#list').replace('\n',' ')
        x=L();print('T',t,g.locator('#sports').inner_text().replace('\n',' '),'| NFL i Alla:','NFL' in x,'Super Bowl:','Super Bowl' in x)
        g.evaluate("[...App.sport.R.querySelectorAll('#sports button')].find(b=>b.textContent=='Mina lag').click()");x=L();print('T Mina lag, Ravens:','Ravens' in x)
        print('T huvud',g.inner_text('#see').replace('\n',' ')[:400])
        g.goto(U+'ravens');g.wait_for_timeout(300);print('T ravens',g.evaluate("(()=>{const x=App.sport.R.querySelector('main')?.innerText||'';const i=x.search(/Cleveland|Super/);return x.slice(Math.max(0,i-60),i+160)})()").replace('\n',' '))
        g.goto(U+'tabeller');g.wait_for_timeout(300);print('T tab',g.locator('#ts .spv').inner_text().replace('\n',' '))
        g.evaluate("[...App.sport.R.querySelectorAll('#ts .spv button')].at(-1).click()");print('T',g.locator('#ts').inner_text().replace('\n',' '))
s.kill()
