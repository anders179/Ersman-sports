import subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8142','-d','app2'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
B="s=>[...App.sport.R.querySelectorAll(s+' .chips')].map(c=>c.getAttribute('aria-label')+': '+[...c.children].map(x=>(x.getAttribute('aria-pressed')=='true'?'>':'')+x.textContent).join(' | ')).join('\\n  ')"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':390,'height':760},color_scheme='dark');g.on('pageerror',lambda e:print('T FEL',e));g.clock.set_fixed_time('2026-12-25T07:35:00+01:00');U='http://localhost:8142/index.html#'
    v=lambda n:print('T',n,g.evaluate(B,'#ts').replace('\n','\nT'),'\nT   overflow',g.evaluate("document.documentElement.scrollWidth>innerWidth"),g.inner_text('#tab').split('\n')[:0])
    k=lambda n,x:g.evaluate("([n,x])=>{const b=[...App.sport.R.querySelectorAll(`#ts [aria-label=\"${n}\"] button`)].find(b=>b.textContent==x);b.focus();b.click()}",[n,x])
    g.goto(U+'tabeller');g.wait_for_timeout(1000);v('start');g.screenshot(path='s1.png')
    k('Sport','Fotboll');v('fotboll');L='Liga eller mästerskap'
    k(L,'EM-kval');v('em');g.screenshot(path='s2.png');k('Tabell','Grupp C');k('Sport','Am. fotboll');v('nfl');g.screenshot(path='s3.png');k('Sport','Fotboll');v('tillbaka')
    k('Sport','Ishockey');k(L,'NHL');v('nhl')
    for c in g.evaluate("App.sport.R.querySelectorAll('#ts button').length and 0" .replace('and','&&')) and [] or range(3):
        n=g.locator('#ts .spv button').count();g.evaluate(f"App.sport.R.querySelectorAll('#ts .spv button')[{c}].click()")
        for i in range(g.locator(f'#ts [aria-label="{L}"] button').count()):
            g.evaluate(f"App.sport.R.querySelectorAll('#ts [aria-label=\"{L}\"] button')[{i}].click()")
            for m in range(g.locator('#ts [aria-label="Tabell"] button').count()):g.evaluate(f"App.sport.R.querySelectorAll('#ts [aria-label=\"Tabell\"] button')[{m}].click()")
    for h in('blagult','juniorkronorna','frolunda','trekronor','united','ifk'):
        g.goto(U+h);g.wait_for_timeout(300);print('T',h,g.evaluate(B,'.stg:not(#ts)').replace('\n','\nT'))
        if h=='frolunda':
            g.evaluate("[...App.sport.R.querySelectorAll('[data-ut]')].find(b=>b.textContent=='Spengler Cup').click()");print('T',g.evaluate(B,'.stg:not(#ts)').replace('\n','\nT'))
    # "Hela tabellen" från lagsidan ska öppna rätt tabell
    g.goto(U+'blagult');g.wait_for_timeout(300);g.evaluate("App.sport.R.querySelector('[data-tab]').click()");g.wait_for_timeout(300);v('från lagsida')
s.kill()
