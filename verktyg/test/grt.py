import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8141','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    g=b.new_page(viewport={'width':390,'height':1000},color_scheme='dark');g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-26T07:20:00+01:00');U='http://localhost:8141/index.html#'
    g.goto(U+'tabeller');g.wait_for_timeout(1000);print('T',g.evaluate("[...App.sport.R.querySelectorAll('#ts button')].map(x=>x.innerText.replace('\\n',' '))"))
    g.evaluate("[...App.sport.R.querySelectorAll('#ts button')].find(x=>/JVM grupp B/.test(x.innerText)).click()");g.evaluate("scrollTo(0,App.sport.R.getElementById('ts').getBoundingClientRect().top+scrollY-110)");g.wait_for_timeout(200);g.screenshot(path='gr1.png')
    for h in('juniorkronorna','frolunda','united','rangers','ravens','blagult','trekronor','smakronorna'):
        g.goto(U+h);g.wait_for_timeout(300);n=g.locator('[data-ut]').count()
        for i in range(n):g.evaluate(f"App.sport.R.querySelector('[data-ut=\"{i}\"]').click()")
        print('T',h,g.locator('[data-ut]').all_inner_texts(),g.evaluate("document.documentElement.scrollWidth>innerWidth"))
        if h=='juniorkronorna':g.evaluate("scrollTo(0,App.sport.R.querySelector('[data-ut]').getBoundingClientRect().top+scrollY-160)");g.wait_for_timeout(200);g.screenshot(path='gr2.png')
s.kill()
