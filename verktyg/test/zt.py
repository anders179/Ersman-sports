import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8126','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');E=[]
    for w in(360,1200):
        g=b.new_page(viewport={'width':w,'height':1000},color_scheme='dark' if w==1200 else 'light');g.on('pageerror',lambda e:E.append(str(e)))
        g.goto('http://localhost:8126/index.html#tabeller');g.wait_for_timeout(1200)
        for i in range(40):
            l=g.locator(f'#ts [data-t="{i}"]')
            if not l.count():continue
            l.click()
            if w==360:
                n=l.inner_text();print(n,g.locator('#tab tbody tr').evaluate_all("a=>a.map((r,i)=>(r.classList.contains('cut')?'|':'')+(r.className.match(/z([abcd])/)||'  -')[1].trim()||'-').join('')"))
                if n in('SHL','Premier League','NHL Östra','JVM grupp A'):g.locator('#tab').screenshot(path=f'z-{n[:3]}.png')
            if g.evaluate("document.documentElement.scrollWidth>innerWidth"):print('BRED',w,i)
        for t in('rangers','united','frolunda','ravens','sharks','goteborg','ifk'):
            g.goto('http://localhost:8126/index.html#'+t);g.wait_for_timeout(250)
            print(w,t,g.locator('.zl:visible').count(),g.locator('tr.cut:visible').count())
            if t=='rangers':
                g.locator('.zl:visible').first.scroll_into_view_if_needed();g.screenshot(path=f'z-r-{w}.png')
    print('fel',E)
s.kill()
