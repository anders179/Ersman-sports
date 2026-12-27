import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8153','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1);Q="App.sport.R."
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in(390,1180):
        g=b.new_page(viewport={'width':w,'height':900},color_scheme='dark' if w<1000 else 'light');g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-27T11:30:00+01:00');g.goto('http://localhost:8153/index.html#tabeller');g.wait_for_timeout(1300)
        for i in range(g.evaluate(f"App.sport.R.querySelectorAll('#ts .spv button').length")):
            g.evaluate(f"{Q}querySelectorAll('#ts .spv button')[{i}].click()");n=g.evaluate(Q+"querySelectorAll('#ts [aria-label=\"Liga eller mästerskap\"] button').length")
            for j in range(max(n,1)):
                if n:g.evaluate(f"{Q}querySelectorAll('#ts [aria-label=\"Liga eller mästerskap\"] button')[{j}].click()")
                r=g.evaluate("(()=>{const t="+Q+"getElementById('tab');return ["+Q+"querySelector('#ts [aria-label=\"Liga eller mästerskap\"] [aria-pressed=true]')?.textContent,"+Q+"querySelector('#ts [aria-label=\"Tabell\"] [aria-pressed=true]')?.textContent,[...t.querySelectorAll('.omr section')].map(s=>s.querySelector('h4').textContent+': '+s.querySelectorAll('button').length)]})()")
                if w==390:print('T',r)
                if g.evaluate("document.documentElement.scrollWidth>innerWidth"):print('T OVERFLOW',r)
        g.evaluate("[..."+Q+"querySelectorAll('#ts .spv button')].find(b=>b.textContent=='Fotboll').click()");g.evaluate("[..."+Q+"querySelectorAll('#ts button')].find(b=>b.textContent=='Premier League').click()");g.evaluate("document.activeElement.blur();scrollTo(0,"+Q+"querySelector('#tab .omh').getBoundingClientRect().top+scrollY-130)");g.wait_for_timeout(200);g.screenshot(path=f'om{w}.png')
        for h in('united','rangers','frolunda','goteborg','ifk','sharks','ravens','trekronor','juniorkronorna','blagult'):
            g.goto('http://localhost:8153/index.html#'+h);g.wait_for_timeout(250)
            if w==390:print('T',h,g.evaluate("[..."+Q+"querySelectorAll('#team .omr h4,#team .omr summary')].map(x=>x.textContent)"))
            if h=='united':g.evaluate("scrollTo(0,"+Q+"querySelector('#team .omh').getBoundingClientRect().top+scrollY-420)");g.wait_for_timeout(200);g.screenshot(path=f'ol{w}.png')
s.kill()
