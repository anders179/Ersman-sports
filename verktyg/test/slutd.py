import json,sys,re
f=sys.argv[1];d=json.load(open(f));G=d['games'];ids={g['id'] for g in G}
def add(i,t,c,a,b,r,s=None,**k):
    if i in ids:return
    g={'id':i,'t':t,'c':c,'a':a,'r':r,'ch':[]}
    if b:g['b']=b
    if s:g['s']=s
    g.update(k);G.append(g)
N='Nations League'
for i,(t,a,b,r) in enumerate([('2027-03-25T20:45:00+01:00','Belgien','Tyskland',1),('2027-03-25T20:45:00+01:00','Spanien','Frankrike',1),('2027-03-27T18:00:00+01:00','Norge','England',1),('2027-03-27T20:45:00+01:00','Nederländerna','Portugal',1),('2027-03-28T20:45:00+02:00','Frankrike','Spanien',2),('2027-03-28T20:45:00+02:00','Tyskland','Belgien',2),('2027-03-30T20:45:00+02:00','England','Norge',2),('2027-03-30T20:45:00+02:00','Portugal','Nederländerna',2)]):
    k={'n':'Avgör vilket av lagen som hamnar i Sveriges grupp i EM-kvalet: vinnaren.'} if {a,b}=={'Norge','England'} else {}
    add(f'nl27-kf{i+1}',t,N,a,b,'Kvartsfinal, '+('första mötet' if r==1 else 'returmöte'),**k)
add('nl27-sf1','2027-06-09T12:00:00+02:00',N,'Vinnaren Nederländerna–Portugal','Vinnaren Spanien–Frankrike','Semifinal',nt=1,dt='9 eller 10 juni',n='Spelas den 9 eller 10 juni.')
add('nl27-sf2','2027-06-10T12:00:00+02:00',N,'Vinnaren Belgien–Tyskland','Vinnaren Norge–England','Semifinal',nt=1,dt='9 eller 10 juni',n='Spelas den 9 eller 10 juni.')
add('nl27-br','2027-06-13T12:00:00+02:00',N,'Bronsmatch i Nations League',None,'Bronsmatch',nt=1)
add('nl27-fi','2027-06-13T12:00:00+02:00',N,'Final i Nations League',None,'Final',nt=1)
C='CHL';o='2026-12-01T12:00:00+01:00';w='2026-12-15T12:00:00+01:00';A='Kvartsfinal, första mötet';B='Kvartsfinal, returmöte'
for i,(t,a,b,r,s) in enumerate([(o,'Fribourg-Gottéron','Skellefteå',A,[0,3]),(w,'Skellefteå','Fribourg-Gottéron',B,[4,0]),(o,'Eisbären Berlin','Pardubice',A,[7,3]),(w,'Pardubice','Eisbären Berlin',B,[7,4]),(o,'Adler Mannheim','HC Davos',A,[4,1]),(w,'HC Davos','Adler Mannheim',B,[2,3])]):add(f'chl-kf-{i+1}',t,C,a,b,r,s,nt=1)
G.sort(key=lambda g:g['t'][:16]);assert len({g['id'] for g in G})==len(G)
print([r['v'][0] for t in d['tables'] if t['c']=='CHL' for r in t['rows']])
json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'));print(len(G))
