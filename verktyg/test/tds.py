import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8151','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
Q="App.vinter.R."
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in((390,844),(1180,820)):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:print('FEL',e));g.clock.set_fixed_time('2027-01-02T14:05:00+01:00')
        g.goto('http://localhost:8151/index.html#vinter-start');g.wait_for_timeout(1200);g.evaluate(Q+"querySelector('#v-start [data-tds]').click()");g.wait_for_timeout(500)
        g.screenshot(path=f'td{w}.png')
        for k in'DH':
            g.evaluate("k=>"+Q+"querySelector(`[data-td=${k}]`).click()",k);print(w,k,g.evaluate(Q+"querySelectorAll('.tds').length"),g.evaluate(Q+"querySelectorAll('.tds.sw').length"))
        print('overflow',g.evaluate("document.documentElement.scrollWidth>innerWidth"))
        g.evaluate("scrollBy(0,900)");g.wait_for_timeout(200);g.screenshot(path=f'td{w}b.png')
s.kill()
