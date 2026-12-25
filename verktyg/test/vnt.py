import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8144','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');U='http://localhost:8144/index.html#tv'
    for i,t in enumerate(['2026-12-25T08:00:00+01:00','2027-01-02T09:00:00+01:00','2027-01-15T09:00:00+01:00']):
        g=b.new_page(viewport={'width':390,'height':1000},color_scheme='dark');g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time(t);g.goto(U);g.wait_for_timeout(1200)
        if i==0:print('T',g.locator('#sports').inner_text().replace('\n',' '))
        k=lambda x:g.evaluate("x=>[...App.sport.R.querySelectorAll('#sports button')].find(b=>b.textContent==x).click()",x)
        for x in('Längdskidor','Skidskytte','Skicross'):
            k(x);print('T',t[:10],x,'|',g.inner_text('#list').replace('\n',' ')[:330]);k(x)
        k('Längdskidor');k('Skidskytte');k('Skicross');g.evaluate("document.activeElement.blur();scrollTo(0,App.sport.R.getElementById('days').getBoundingClientRect().top+scrollY-110)");g.wait_for_timeout(200);g.screenshot(path=f'v{i}.png')
        if i==1:
            g.evaluate("App.sport.R.querySelector('#list .g').click()");g.wait_for_timeout(200);print('T dialog',g.evaluate("App.sport.R.getElementById('dlg').innerText.slice(0,260)").replace('\n',' '));g.screenshot(path='v3.png')
            g.evaluate("App.sport.R.querySelector('#dlg [data-go]').click()");g.wait_for_timeout(500);print('T hash',g.evaluate("location.hash+' '+(document.documentElement.scrollWidth>innerWidth)"))
            print('T synlig',g.evaluate("App.vinter.R.host?.hidden+' '+App.sport.R.host?.hidden"))
s.kill()
