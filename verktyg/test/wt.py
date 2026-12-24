import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8125'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');E=[]
    for w in(390,1200):
        g=b.new_page(viewport={'width':w,'height':844},accept_downloads=True);g.on('pageerror',lambda e:E.append(str(e)));g.on('response',lambda r:E.append(r.url) if r.status>=400 else 0)
        U='http://localhost:8125/ersman-sports/'
        g.goto(U);g.wait_for_timeout(1200);g.screenshot(path=f'w-hub-{w}.png')
        for h in('mina','tv','resultat','tabeller','vinter-start','vinter-langd','tennis-start','tennis-kalender','tennis-svenskar'):
            g.goto(U+'#'+h);g.wait_for_timeout(350)
            if g.evaluate("document.documentElement.scrollWidth>innerWidth"):print('BRED',h)
            t=g.locator('body').inner_text()
            if 'Claude' in t or 'claude' in t:print('Claude i text',h)
            if h in('vinter-start',):g.screenshot(path=f'w-{h}-{w}.png')
        g.goto(U+'#tennis-kalender');g.wait_for_timeout(300);g.locator('[data-t="a49"]:visible').first.click()
        with g.expect_download(timeout=5000) as d:g.locator('dialog[open] [data-kal]').click()
        print(w,d.value.suggested_filename);print(open(d.value.path()).read()[-260:] if w==390 else '')
    print('fel',E)
s.kill()
