s=open('app/index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r('data-to="vinter">Vintersport</a>','data-to="vinter">Vinter</a><a href="#tennis-start" data-to="tennis">Tennis</a>')
r('#bar a{display:flex;align-items:center;gap:8px;padding:0 14px;','#bar a{display:flex;align-items:center;gap:8px;padding:0 clamp(9px,3vw,14px);')
r('</a>\n</div></main>','''</a>
<a class="door t" href="#tennis-start"><div class="pic"><img src="tennis.jpg" alt="Tennisspelare och de fyra Grand Slam-turneringarna"></div><div class="tx"><h2>Tennis <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m8 4 8 8-8 8"/></svg></h2><div id="n-tennis">Hämtar turneringar …</div></div></a>
</div></main>''')
r('.v{background:#dcebfb','.t{background:#0f4f34}.v{background:#dcebfb')
r('.doors{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}','.doors{grid-template-columns:repeat(3,minmax(0,1fr))}')
r('.tx{padding:24px 32px 36px}.row{grid-template-columns:130px minmax(0,1fr)}','.tx{padding:24px clamp(16px,2vw,32px) 36px}.door h2{font-size:clamp(32px,3.6vw,52px)}')
r('<div id="vinter" hidden></div>','<div id="vinter" hidden></div><div id="tennis" hidden></div>')
r('</template>\n<script>\nconst App={};','</template>\n<template id="t-tennis">\n'+open('src/tennis-t.html').read()+'</template>\n<script>\nconst App={};')
r("/^vinter-/.test(h)?'vinter':'sport'","/^vinter-/.test(h)?'vinter':/^tennis-/.test(h)?'tennis':'sport'")
r("for(const k of['sport','vinter'])","for(const k of['sport','vinter','tennis'])",3)
r("for(const k of['hub','sport','vinter'])","for(const k of['hub','sport','vinter','tennis'])")
r("return e.all?[dagk(a),dagk(a,1)]","return e.all?[dagk(a),dagk(a,e.days||1)]")
i=s.rindex('<script>\n{\nconst hot=window.claude?.hot')
s=s[:i]+"<script>\n// Avdelning: Tennis (tennis.json, feed/tennis)\n{\nconst api=App.tennis,R=api.R;\n"+open('src/tennis-s.js').read()+"}\n</script>\n"+s[i:]
r("App.vinter.boot(d?.vinter)}","App.vinter.boot(d?.vinter);App.tennis.boot(d?.tennis)}")
r("vinter:App.vinter.snap()}","vinter:App.vinter.snap(),tennis:App.tennis.snap()}")
r("väljer avdelning: Mina lag eller Vintersport.","väljer avdelning: Mina lag, Vintersport eller Tennis.")
r("samt en VM-sida för skidskytte i Otepää och längd i Falun 2027.","samt en VM-sida för skidskytte i Otepää och längd i Falun 2027. Tennis har Grand Slam, ATP- och WTA-kalendern, ranking och alla svenskar i topp 1000.")
open('app2/index.html','w').write(s);print(len(s))
