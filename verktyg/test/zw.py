import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8127','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    g=p.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':360,'height':900})
    g.goto('http://localhost:8127/index.html#tabeller');g.wait_for_timeout(1000)
    for i in range(18):
        l=g.locator(f'#ts [data-t="{i}"]')
        if l.count():
            l.click();x=g.evaluate("(()=>{const h=document.querySelector('#sport').shadowRoot.querySelector('#tab');const t=h.querySelector('table');return t.getBoundingClientRect().right-h.getBoundingClientRect().right})()")
            if x>0:print(i,'för bred',x)
print('klart');s.kill()
