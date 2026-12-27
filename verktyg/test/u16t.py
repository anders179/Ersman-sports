import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8155','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1);Q="App.sport.R.";U='http://localhost:8155/index.html#'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in(360,390,1180):
        g=b.new_page(viewport={'width':w,'height':1500},color_scheme='dark' if w<1000 else 'light');g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-27T11:40:00+01:00')
        g.goto(U);g.wait_for_timeout(1300);print('T start U16?',g.evaluate("document.body.innerText.includes('U16')"))
        g.goto(U+'united');g.wait_for_timeout(400)
        g.evaluate("[..."+Q+"querySelectorAll('#tt a')].find(a=>a.textContent.startsWith('Frölunda')).click()");g.wait_for_timeout(300)
        print('T',g.evaluate("location.hash+' '+"+Q+"querySelector('#team h2').textContent+' '+"+Q+"querySelector('#tt [aria-current]').textContent"),g.evaluate("[..."+Q+"querySelectorAll('[data-go]')].map(b=>b.textContent+b.ariaPressed)"))
        g.screenshot(path=f'u1{w}.png');g.evaluate(Q+"querySelector('[data-go=frolunda16]').click()");g.wait_for_timeout(300)
        print('T',g.evaluate("location.hash+' '+"+Q+"querySelector('#team h2').textContent"),g.evaluate("[..."+Q+"querySelectorAll('#team [data-ut]')].map(b=>b.textContent)"))
        for i in range(g.evaluate(Q+"querySelectorAll('#team [data-ut]').length")):
            g.evaluate(f"{Q}querySelectorAll('#team [data-ut]')[{i}]?.click()")
            if g.evaluate("document.documentElement.scrollWidth>innerWidth"):print('T OVERFLOW',w)
        g.goto(U+'united');g.goto(U+'frolunda16');g.wait_for_timeout(300);g.screenshot(path=f'u2{w}.png',full_page=True)
        for h in('tv','resultat','tabeller'):
            g.goto(U+h);g.wait_for_timeout(300)
            print('T',h,g.evaluate("(h=>{const e="+Q+"getElementById({tv:'v-tv',resultat:'v-resultat',tabeller:'v-tabeller'}[h]);return e?[(e.innerText.match(/U16/g)||[]).length,[...e.querySelectorAll('.chips button')].map(b=>b.textContent).join('|').slice(0,330)]:'?'})",h) if w==390 else '',g.evaluate("document.documentElement.scrollWidth>innerWidth"))
s.kill()
