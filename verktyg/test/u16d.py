import json,re,sys
f='app2/data.json';d=json.load(open(f));G=d['games'];assert not any(t['id']=='frolunda16' for t in d['teams'])
F='Frölunda U16';C='U16 Regional';S='Scandinavium Cup'
def g(i,t,c,a,b,s=None,x=None,r=None,nt=0,n=None):
    o={'id':i,'t':t+'+01:00' if '10-25'<t[5:10] or t[:4]=='2027' else t+'+02:00','c':c,'a':a}
    if b:o['b']=b
    if s:o['s']=s
    for k,v in(('x',x),('r',r),('n',n)):
        if v:o[k]=v
    if nt:o['nt']=1
    G.append(o)
R='''09-19 h Linköping 10-3
09-25 b Rögle 2-6
10-03 h Mörrum 7-1
10-04 b Vita Hästen 1-12
10-17 h Växjö 4-7
10-18 b Malmö 2-4
11-07 h Bäcken 14-0
11-08 b Troja-Ljungby 2-6
11-14 h HV71 4-5 E
11-15 b Linköping 1-4
11-21 h Rögle 6-2
11-22 b Mörrum 1-7
11-28 h Vita Hästen 11-0
11-29 b Växjö 3-2
12-05 h Malmö 8-3
12-06 b Bäcken 0-8
12-17 h Troja-Ljungby 13-2
12-20 b HV71 7-6 E'''
gf=ga=0
for l in R.split('\n'):
    m=re.match(r'(\S+) (.) (.+?) (\d+)-(\d+)( E)?$',l);s=[int(m[4]),int(m[5])];h=m[2]=='h'
    gf+=s[0] if h else s[1];ga+=s[1] if h else s[0]
    g('u16-'+m[1].replace('-',''),f'2026-{m[1]}T12:00:00',C,*( (F,m[3]) if h else (m[3],F)),s,'efter förlängning' if m[6] else None,None,1)
assert (gf,ga)==(132,42)
for i,(t,a,b,s,x) in enumerate([('12-17','Växjö','HV71',[6,3],0),('12-19','Mörrum','Linköping',[3,4],1),('12-19','Malmö','Rögle',[4,3],0),('12-19','Vita Hästen','Bäcken',[5,2],0),('12-20','Troja-Ljungby','Vita Hästen',[3,2],0),('12-20','Rögle','Mörrum',[15,3],0),('12-20','Linköping','Malmö',[2,3],0),('12-20','Bäcken','Växjö',[1,12],0)]):
    g(f'u16-o{i+1}',f'2026-{t}T12:00:00',C,a,b,s,'efter förlängning' if x else None,None,1)
cup=[('27T13:00',F,'Färjestad','A'),('27T14:40','HV71','Rögle','B'),('27T16:20','Djurgården','Malmö','A'),('27T18:00','Örebro','Linköping','B'),('28T08:20','Malmö',F,'A'),('28T10:00','Färjestad','Djurgården','A'),('28T11:40','Rögle','Örebro','B'),('28T13:20','Linköping','HV71','B'),('28T15:00','Färjestad','Malmö','A'),('28T16:40',F,'Djurgården','A'),('28T18:20','Rögle','Linköping','B'),('28T20:00','HV71','Örebro','B')]
for i,(t,a,b,q) in enumerate(cup):g(f'sc-{i+1}',f'2026-12-{t}:00',S,a,b,r='Grupp '+q)
o='De officiella programmen anger olika ordning på finalen och bronsmatchen, så tiderna kan byta plats.'
for i,(t,a,r,n) in enumerate([('08:00','Trean i grupp B mot fyran i grupp A','Åttondelsfinal 1',0),('09:40','Trean i grupp A mot fyran i grupp B','Åttondelsfinal 2',0),('11:20','Tvåan i grupp A mot vinnaren av åttondelsfinal 1','Kvartsfinal 1',0),('13:00','Tvåan i grupp B mot vinnaren av åttondelsfinal 2','Kvartsfinal 2',0),('14:40','Ettan i grupp B mot vinnaren av kvartsfinal 1','Semifinal 1',0),('16:20','Ettan i grupp A mot vinnaren av kvartsfinal 2','Semifinal 2',0),('18:00','Final i Scandinavium Cup','Final',o),('19:40','Bronsmatch i Scandinavium Cup','Bronsmatch',o)]):
    g(f'sc-{i+13}',f'2026-12-29T{t}:00',S,a,None,r=r,n=n)
cols=['S','V','VÖ','FÖ','F','+/−','P']
T=[('Frölunda U16',14,0,2,2,90,44),('Växjö',14,1,0,3,64,44),('HV71',13,2,1,2,56,44),('Rögle',13,1,0,4,108,41),('Malmö',7,2,2,7,-9,27),('Linköping',6,1,1,10,-20,21),('Mörrum',4,2,2,10,-49,18),('Troja-Ljungby',5,0,1,12,-54,16),('Vita Hästen',4,0,1,13,-67,13),('Bäcken',0,1,0,17,-119,2)]
rows=[]
for n,v,vo,fo,l,gd,p in T:
    assert v+vo+fo+l==18 and v*3+vo*2+fo==p,n
    rows.append({'v':[n,18,v,vo,fo,l,(f'+{gd}' if gd>0 else f'−{-gd}'),p]})
assert sum(x[5] for x in T)==0 and sum(x[2] for x in T)==sum(x[3] for x in T),(sum(x[2] for x in T),sum(x[3] for x in T))
tb=[{'c':C,'name':'U16 Regional Syd','cols':cols,'rows':rows}]+[{'c':S,'name':f'Scandinavium Cup grupp {q}','cols':cols,'rows':[{'v':[n,0,0,0,0,0,'0',0]} for n in L]} for q,L in(('A',[F,'Färjestad','Djurgården','Malmö']),('B',['Örebro','HV71','Rögle','Linköping']))]
k=max(i for i,t in enumerate(d['tables']) if t['c'] in('JVM','U18-VM'))+1;d['tables'][k:k]=tb
i=[t['id'] for t in d['teams']].index('frolunda')+1
d['teams'].insert(i,{'id':'frolunda16','up':'frolunda','n':F,'s':'Pojkar 16','l':C,'sub':'Pojkar 16 år, U16 Regional Syd','col':'#0c5a43','pl':None,
 'lage':['Vann U16 Regional Syd med 14 segrar på 18 matcher och 132–42 i målskillnad. Växjö och HV71 slutade också på 44 poäng, men Frölunda hade bäst målskillnad av de tre.','Nu väntar Scandinavium Cup på hemmaplan den 27–29 december. Frölunda spelar i grupp A med Färjestad, Djurgården och Malmö.'],
 'ny':['Spelschemat för seriens fortsättning efter jul är inte klart. Förra säsongen gick de fem bästa vidare till en ny serie, Topp fem.'],
 'cup':[{'c':S,'n':'Scandinavium Cup','d':'27–29 december, Scandinavium','txt':'Åtta U16-lag i två grupper. Gruppvinnarna går direkt till semifinal, tvåorna till kvartsfinal och de övriga till åttondelsfinal. Fri entré.'}],
 'fk':[['Serie','U16 Regional Pojk Syd'],['Hemmais','Frölundaborg'],['U16-SM','26–28 mars 2027, åtta lag varav två från varje region']],
 'soc':[['Lagets sida','https://www.svenskalag.se/frolundahc-regionsyd26-27'],['Serien','https://stats.swehockey.se/ScheduleAndResults/Overview/21144'],['Cupen','https://stats.swehockey.se/ScheduleAndResults/Schedule/22287']]})
G.sort(key=lambda g:g['t'][:16]);assert len({x['id'] for x in G})==len(G)
d['updated']=re.sub(r':(\d\d)\+',lambda m:f":{int(m[1])+1:02}+",d['updated'],count=1)
b=json.dumps(d,ensure_ascii=False,separators=(',',':'));open(f,'w').write(b);print(d['updated'],len(b.encode()),len(G))
