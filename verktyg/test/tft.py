import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8148','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
Q="App.sport.R."
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h,cs in((390,844,'dark'),(1180,820,'light')):
        g=b.new_page(viewport={'width':w,'height':h},color_scheme=cs);g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-25T08:20:00+01:00');g.goto('http://localhost:8148/index.html');g.wait_for_timeout(1200);g.evaluate("location.hash='mina'");g.wait_for_timeout(400)
        on=lambda:g.evaluate(Q+"getElementById('tf').classList.contains('on')")
        print('T',w,'överst syns:',on());y=lambda n:(g.evaluate("y=>scrollTo(0,y)",n),g.wait_for_timeout(250));y(2200);print('T nere syns:',on());g.screenshot(path=f't{w}a.png')
        g.evaluate(Q+"querySelector('#tf a[href=\"#sharks\"]').click()");g.wait_for_timeout(400);print('T bytt till',g.evaluate(Q+"querySelector('#team h2').textContent"),on(),g.evaluate("location.hash+' '+scrollY"),'h2 under raden:',g.evaluate(Q+"querySelector('#team h2').getBoundingClientRect().top>"+Q+"getElementById('tf').firstElementChild.getBoundingClientRect().bottom"));g.screenshot(path=f't{w}b.png')
        y(1800);g.evaluate(Q+"querySelector('#tf a[href=\"#sharks\"]').click()");g.wait_for_timeout(200);print('T samma lag igen',g.evaluate('scrollY'));y(0);print('T överst igen:',on(),'overflow',g.evaluate("document.documentElement.scrollWidth>innerWidth"))
        y(2000);g.evaluate("location.hash='tv'");g.wait_for_timeout(300);print('T tv ok',g.evaluate(Q+"getElementById('v-mina').hidden"))
    # resultatlänk från Senaste nytt
    g=b.new_page(viewport={'width':390,'height':844});g.clock.set_fixed_time('2026-12-25T08:20:00+01:00');g.goto('http://localhost:8148/index.html');g.wait_for_timeout(1200);g.evaluate("(()=>{const w=r=>{for(const e of r.querySelectorAll('*')){if(e.matches('a')&&/Kraken/.test(e.textContent)){e.click();return 1}if(e.shadowRoot&&w(e.shadowRoot))return 1}};return w(document)})()");g.wait_for_timeout(900)
    print('T Efter senaste:',g.evaluate(Q+"getElementById('sen').getBoundingClientRect().top"),g.evaluate(Q+"getElementById('tf').firstElementChild.getBoundingClientRect().bottom"))
s.kill()
