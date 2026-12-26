import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8152','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':390,'height':844},color_scheme='dark');g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-26T13:35:00+01:00');g.goto('http://localhost:8152/index.html#tv');g.wait_for_timeout(1300)
    g.evaluate("App.sport.R.querySelector('#list [data-g=\"m26-2130-118\"]').click()");g.wait_for_timeout(300);print('T',g.evaluate("App.sport.R.getElementById('dlg').innerText.slice(0,560)").replace('\n',' | '));g.screenshot(path='ko.png')
    print('T bredd',g.evaluate("document.documentElement.scrollWidth>innerWidth"))
s.kill()
