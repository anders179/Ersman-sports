import subprocess,time,json,urllib.parse as U,shutil
from playwright.sync_api import sync_playwright
shutil.rmtree('/home/claude/hlt',True);shutil.copytree('app2','hlt')
t=json.load(open('hlt/tennis.json'))
t['matches']+=[{'id':'x1','tid':'a49','t':'2026-12-22T20:00:00+01:00','ev':'Laver Cup','r':'dag 1','k':'HS','a':'Alexander Zverev','b':'Learner Tien','s':'7–6, 6–3','w':1},{'id':'x2','tid':'i-antalya-261221','t':'2026-12-23T09:00:00+01:00','ev':'M15 Antalya','k':'HS','a':'Matteo Mura','b':'Dragos Nicolae Madaras','s':'6–4, 6–3','w':1,'sv':1,'hl':'https://www.youtube.com/watch?v=abc'}]
t['updated']='2027-12-01T00:00:00+01:00';json.dump(t,open('hlt/tennis.json','w'))
s=subprocess.Popen(['python3','-m','http.server','8124','-d','hlt'],stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');E=[]
    for w in(360,1200):
        g=b.new_page(viewport={'width':w,'height':844});g.on('pageerror',lambda e:E.append(str(e)))
        def dlg(h,sel,n):
            g.goto('about:blank');g.goto('http://localhost:8124/index.html#'+h);g.wait_for_timeout(700)
            ids=g.locator(sel).evaluate_all('a=>[...new Set(a.map(x=>x.dataset.g||x.dataset.m))]')
            k=0
            for i in ids:
                a='data-m' if 'data-m' in sel else 'data-g'
                l=g.locator(f'[{a}="{i}"]:visible')
                if not l.count():continue
                l.first.click();q=[(x.inner_text(),U.unquote(x.get_attribute('href').split('=',1)[-1])) for x in g.locator('dialog[open] .hl a').all()]
                if q:
                    k+=1
                    if w==360 and k<=n:print(h,i,q)
                    if k==1:g.screenshot(path=f'hl-{h}-{w}.png')
                print('BRED') if g.evaluate("document.documentElement.scrollWidth>innerWidth") else 0
                g.locator('dialog[open] [data-x]').click()
            print(w,h,len(ids),'med knapp',k)
        dlg('resultat','[data-g]:visible',40);dlg('vinter-skidskytte','[data-g]:visible',4);dlg('vinter-langd','[data-g]:visible',4);dlg('vinter-langlopp','[data-g]:visible',4);dlg('tennis-start','[data-m]:visible',9)
        g.goto('about:blank');g.goto('http://localhost:8124/index.html#rangers');g.wait_for_timeout(700);l=g.locator('.hl:visible');print('lagsida',l.count());l.first.scroll_into_view_if_needed();g.screenshot(path=f'hl-lag-{w}.png');g.close()
    print('fel',E)
s.kill()
