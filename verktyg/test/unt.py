import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8147','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':390,'height':900},color_scheme='dark');g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-25T08:15:00+01:00')
    U='http://localhost:8147/index.html';g.goto(U);g.wait_for_timeout(1300)
    lag=lambda n:(g.wait_for_timeout(250),print('T',n,'->',g.evaluate("App.sport.R.querySelector('#team h2').textContent"),'|',g.evaluate("[...App.sport.R.querySelectorAll('#tt b')].map(x=>x.textContent).join(', ')")))
    h=lambda x:(g.evaluate("x=>location.hash=x",x),g.wait_for_timeout(200))
    h('mina');lag('från start');h('frolunda');lag('vald Frölunda');h('tv');h('mina');lag('via TV-tider');h('hem');h('mina');lag('åter från start');h('sharks');h('vinter-start');h('mina');lag('från Vinter');h('hem');h('ravens');lag('direktlänk')
    g.goto('about:blank');g.goto(U+'#mina');g.wait_for_timeout(1000);lag('direkt in');g.screenshot(path='un.png')
s.kill()
