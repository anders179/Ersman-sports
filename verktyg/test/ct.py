import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8128','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');E=[]
    for w in(360,1200):
        g=b.new_page(viewport={'width':w,'height':1000});g.on('pageerror',lambda e:E.append(str(e)));U='http://localhost:8128/index.html#'
        g.goto(U+'frolunda');g.wait_for_timeout(1200)
        for x in g.locator('.cup').all():x.evaluate('e=>e.open=true')
        print(w,g.locator('.cup .g').count(),g.locator('[data-ut]').all_inner_texts(),g.evaluate("document.documentElement.scrollWidth>innerWidth"))
        g.locator('.cup').first.screenshot(path=f'c1-{w}.png');g.locator('.cup').nth(1).screenshot(path=f'c2-{w}.png')
        for i in(1,2):g.locator(f'[data-ut="{i}"]').click();g.wait_for_timeout(100);print(g.locator('.zl:visible li').all_inner_texts(),g.locator('tr.cut:visible').count())
        g.locator('[data-ut="1"]').click()
        for x in g.locator('.cup').all():x.evaluate('e=>e.open=true')
        for i in range(20):
            l=g.locator(f'.cup .g').nth(i);l.click();g.locator('dialog[open] [data-x]').click()
        for h in('tv','resultat','tabeller','rangers'):
            g.goto(U+h);g.wait_for_timeout(300);print(h,g.evaluate("document.documentElement.scrollWidth>innerWidth"),g.locator('.cup').count())
    print('fel',E)
s.kill()
