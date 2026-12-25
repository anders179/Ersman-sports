import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8131','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
U='http://localhost:8131/index.html'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');E=[]
    for w,h,t in((360,780,'2026-12-25T06:30:00+01:00'),(1200,900,'2026-12-25T06:30:00+01:00'),(360,780,'2026-12-23T09:30:00+01:00')):
        c=b.new_context(viewport={'width':w,'height':h});g=c.new_page();g.on('pageerror',lambda e:E.append(str(e)));g.clock.set_fixed_time(t)
        O=lambda:g.evaluate("[!nytt.hidden,!nyp.hidden,!nyb.hidden,document.documentElement.scrollWidth>innerWidth,nytt.offsetHeight]")
        g.goto(U);g.wait_for_timeout(1200);print(w,t[8:10],'forsta',O());print(g.locator('#nyi').inner_text().replace('\n',' / '))
        g.screenshot(path=f'n-{w}-{t[8:10]}.png',full_page=True)
        g.click('#nys');print('stangd',O());g.reload();g.wait_for_timeout(900);print('omladdad',O());g.screenshot(path=f'nc-{w}.png')
        g.click('#nyb');print('oppnad',O())
        for x in g.locator('.ny:not(.u)').all()[:3]:
            hr=x.get_attribute('href');g.goto(U+hr);g.wait_for_timeout(300);print(hr,g.evaluate("location.hash+' '+hub.hidden"));
            g.goto(U+'#hem');g.wait_for_timeout(200);break
        g.evaluate("localStorage.setItem('ersman-nytt',JSON.stringify({dag:JSON.parse(localStorage.getItem('ersman-nytt')).dag,sig:'x'}))");g.reload();g.wait_for_timeout(900);print('prick',O());c.close()
    print('fel',E)
s.kill()
