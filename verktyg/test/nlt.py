import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8142','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
B="[...App.sport.R.querySelectorAll('%s button')].map(x=>(x.getAttribute('aria-pressed')=='true'?'>':'')+x.innerText.replace(/\\s+/g,' '))"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':390,'height':1000},color_scheme='dark');g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-25T07:35:00+01:00');U='http://localhost:8142/index.html#'
    g.goto(U+'tabeller');g.wait_for_timeout(1000);print('T',g.evaluate(B%'#ts'))
    k=lambda x:g.evaluate("x=>[...App.sport.R.querySelectorAll('#ts button')].find(b=>b.innerText.replace(/\\s+/g,' ').trim()==x).click()",x)
    k('Nations League');print('T',g.evaluate(B%'#ts'));print('T',g.inner_text('#tab').replace('\n',' ')[:260])
    k('Grupp A3');print('T',g.inner_text('#tab').replace('\n',' ')[:420])
    g.evaluate("document.activeElement.blur();scrollTo(0,App.sport.R.getElementById('ts').getBoundingClientRect().top+scrollY-110)");g.wait_for_timeout(200);g.screenshot(path='gr1.png')
    k('EM-kval');print('T',g.evaluate(B%'#ts'))
    n=g.locator('#ts .gr button').count()
    for i in range(n):g.evaluate(f"App.sport.R.querySelectorAll('#ts .gr button')[{i}].click()")
    for h in('blagult','juniorkronorna','frolunda','rangers'):
        g.goto(U+h);g.wait_for_timeout(300);n=g.locator('[data-ut]').count()
        for i in range(n):g.evaluate(f"App.sport.R.querySelectorAll('[data-ut]')[{i}]?.click()")
        print('T',h,g.locator('[data-ut]').all_inner_texts(),g.evaluate("document.documentElement.scrollWidth>innerWidth"))
        if h=='blagult':g.evaluate("scrollTo(0,App.sport.R.querySelector('[data-ut]').getBoundingClientRect().top+scrollY-160)");g.wait_for_timeout(200);g.screenshot(path='gr2.png')
s.kill()
