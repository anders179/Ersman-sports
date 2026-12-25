import subprocess,time,json
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8143','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in(390,1200):
        g=b.new_page(viewport={'width':w,'height':1100},color_scheme='dark');g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-25T07:45:00+01:00');U='http://localhost:8143/index.html#'
        g.goto(U+'tabeller');g.wait_for_timeout(1000)
        k=lambda n,x:g.evaluate("([n,x])=>[...App.sport.R.querySelectorAll(`#ts [aria-label=\"${n}\"] button`)].find(b=>b.textContent==x).click()",[n,x]);L='Liga eller mästerskap'
        for i,(sp,c) in enumerate([('Fotboll','Nations League'),('Ishockey','JVM'),('Ishockey','Champions Hockey League'),('Ishockey','Spengler Cup')]):
            k('Sport',sp);k(L,c);lab=g.locator('#ts [aria-label="Tabell"]').inner_text().replace('\n',' ');k('Tabell','Slutspel')
            if w==390:print('T',c,'|',lab,'|',g.inner_text('#tab').replace('\n',' '))
            print('T overflow',g.evaluate("document.documentElement.scrollWidth>innerWidth"))
            g.evaluate("document.activeElement.blur();scrollTo(0,App.sport.R.getElementById('ts').getBoundingClientRect().top+scrollY-100)");g.wait_for_timeout(200);g.screenshot(path=f'q{w}{i}.png')
        g.evaluate("App.sport.R.querySelector('#tab .sm').click()");g.wait_for_timeout(200);print('T dialog',g.evaluate("App.sport.R.getElementById('dlg').innerText.slice(0,120)").replace('\n',' '))
        if w==390:
            for h in('blagult','juniorkronorna','frolunda','united','ravens'):
                g.goto(U+h);g.wait_for_timeout(300);print('T',h,g.evaluate("[...App.sport.R.querySelectorAll('[data-ut]')].map(x=>x.textContent)"))
                e=g.evaluate("(()=>{const b=[...App.sport.R.querySelectorAll('[data-ut]')].find(x=>x.textContent=='Slutspel');b&&b.click();return App.sport.R.querySelectorAll('.slu .sm').length})()");print('T  kort',e)
s.kill()
