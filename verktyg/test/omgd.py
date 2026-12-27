import json,re,sys
f=sys.argv[1];d=json.load(open(f));G=d['games']
lag={c:{r['v'][0] for t in d['tables'] if t['c']==c for r in t['rows']} for c in('Champions League','Allsvenskan','Nations League','NHL','Premier League','Euro Hockey Tour')}
A={'LASK':'LASK','Praha':'','Türkiye':'Turkiet','Belgium':'Belgien','Armenia':'Armenien','Cyprus':'Cypern','Italy':'Italien','France':'Frankrike','Czechia':'Tjeckien','Spain':'Spanien','Croatia':'Kroatien','Albania':'Albanien','Latvia':'Lettland','Moldova':'Moldavien','Kazakhstan':'Kazakstan','Netherlands':'Nederländerna','Greece':'Grekland','Serbia':'Serbien','Germany':'Tyskland','Scotland':'Skottland','North Macedonia':'Nordmakedonien','Slovenia':'Slovenien','Switzerland':'Schweiz','Slovakia':'Slovakien','Faroe Islands':'Färöarna','Bulgaria':'Bulgarien','Iceland':'Island','Luxembourg':'Luxemburg','Estonia':'Estland','Azerbaijan':'Azerbajdzjan','Norway':'Norge','Georgia':'Georgien','Hungary':'Ungern','Denmark':'Danmark','Northern Ireland':'Nordirland','Ukraine':'Ukraina','Austria':'Österrike','Republic of Ireland':'Irland','Romania':'Rumänien','Poland':'Polen','Sweden':'Sverige','Bosnia and Herzegovina':'Bosnien och Hercegovina','Lithuania':'Litauen'}
def add(c,t,s,nt=1,r=None,pre=''):
    n=0
    for l in s.strip().split('\n'):
        m=re.match(r'(.+?) (\d+)-(\d+) (.+)$',l.strip());a,b=[A.get(x,x) for x in(m[1],m[4])];assert a in lag[c] and b in lag[c],(c,a,b,sorted(lag[c]))
        z=[int(m[2]),int(m[3])];h=[g for g in G if g['c']==c and g['a']==a and g.get('b')==b and abs(int(g['t'][8:10])-int(t[8:10]))<=1 and g['t'][:7]==t[:7]]
        if h:
            if not h[0].get('s'):h[0]['s']=z
            assert h[0]['s']==z,(l,h[0]);continue
        g={'id':f"o-{c[:2].lower()}-{t[2:10].replace('-','')}-{re.sub(r'[^A-Za-zÅÄÖåäö]','',a)[:12]}",'t':t,'c':c,'a':a,'b':b,'s':z}
        if nt:g['nt']=1
        G.append(g);n+=1
    print(c,t[:10],n)
C='Champions League'
add(C,'2026-11-24T21:00:00+01:00','''Bodø/Glimt 1-0 LASK
Galatasaray 1-0 Aston Villa
Arsenal 1-1 Borussia Dortmund
Como 1-0 AEK Aten
Feyenoord 0-1 Porto
Manchester City 2-2 Napoli
RB Leipzig 3-1 Lens
Real Madrid 5-1 PSV Eindhoven
Slovan Bratislava 0-2 Real Betis''')
add(C,'2026-11-25T21:00:00+01:00','''Sabah 1-4 Barcelona
Slavia Prag 0-1 Villarreal
Atlético Madrid 2-0 Viking
Club Brugge 0-3 Liverpool
Inter 2-0 Stuttgart
Sjachtar Donetsk 0-1 Fenerbahçe
Lille 2-1 Bayern München
Paris Saint-Germain 2-2 Roma
Sporting 2-2 Manchester United''')
add(C,'2026-12-08T18:45:00+01:00','Viking 3-2 Feyenoord\nVillarreal 4-2 Sabah',0)
add(C,'2026-12-08T21:00:00+01:00','''AEK Aten 3-3 Galatasaray
Roma 0-0 Sporting
Aston Villa 1-1 Paris Saint-Germain
Barcelona 2-1 Manchester City
Bayern München 3-5 Slavia Prag
Manchester United 1-1 RB Leipzig
Napoli 2-1 Club Brugge''',0)
add(C,'2026-12-09T18:45:00+01:00','Real Betis 0-0 Como\nSlovan Bratislava 0-3 Sjachtar Donetsk',0)
add(C,'2026-12-09T21:00:00+01:00','''Arsenal 2-4 Real Madrid
Borussia Dortmund 2-1 Inter
LASK 2-2 Fenerbahçe
Liverpool 1-2 Porto
PSV Eindhoven 1-1 Atlético Madrid
Lens 4-0 Bodø/Glimt
Stuttgart 0-1 Lille''',0)
S='Allsvenskan'
add(S,'2026-11-21T12:00:00+01:00','AIK 0-0 Degerfors\nGAIS 3-1 Västerås SK\nMjällby 1-1 Malmö FF')
add(S,'2026-11-22T12:00:00+01:00','Häcken 2-1 Elfsborg\nBrommapojkarna 0-3 Halmstad\nSirius 1-0 Djurgården')
add(S,'2026-11-23T19:00:00+01:00','Hammarby 3-1 IFK Göteborg\nÖrgryte 3-2 Kalmar FF',0)
add(S,'2026-11-29T15:00:00+01:00','''Degerfors 0-2 Örgryte
Djurgården 1-0 Häcken
Halmstad 2-1 Mjällby
Elfsborg 1-1 GAIS
IFK Göteborg 0-1 Sirius
Kalmar FF 5-0 AIK
Malmö FF 1-1 Brommapojkarna
Västerås SK 1-0 Hammarby''',0)
N='Nations League'
for dag,s in {'12':'''Türkiye 1-2 Belgium
Armenia 1-1 Cyprus
Italy 3-1 France
Czechia 0-2 Spain
England 2-1 Croatia
Albania 2-0 Finland
San Marino 0-2 Belarus
Montenegro 2-1 Latvia''','13':'''Moldova 2-1 Kazakhstan
Netherlands 7-0 Greece
Serbia 1-3 Germany
Scotland 2-1 North Macedonia
Slovenia 0-0 Switzerland
Slovakia 2-2 Faroe Islands
Bulgaria 0-5 Iceland
Luxembourg 0-1 Estonia
Andorra 2-0 Gibraltar
Liechtenstein 0-1 Azerbaijan''','14':'''Kosovo 0-0 Israel
Norway 3-1 Wales
Georgia 0-2 Hungary
Portugal 1-4 Denmark
Northern Ireland 1-0 Ukraine
Austria 1-0 Republic of Ireland
Romania 2-1 Poland
Sweden 3-2 Bosnia and Herzegovina''','15':'''Cyprus 1-4 Montenegro
Latvia 0-0 Armenia
Belarus 0-2 Albania
Finland 7-2 San Marino
Belgium 4-1 Italy
France 2-1 Türkiye
Croatia 2-1 Czechia
Spain 2-3 England''','16':'''Faroe Islands 1-0 Moldova
Kazakhstan 2-2 Slovakia
Estonia 2-1 Bulgaria
Iceland 3-0 Luxembourg
Lithuania 2-1 Liechtenstein
Germany 5-0 Netherlands
Greece 1-0 Serbia
North Macedonia 0-3 Slovenia
Switzerland 4-0 Scotland
Gibraltar 1-1 Malta''','17':'''Denmark 2-3 Norway
Wales 2-3 Portugal
Hungary 1-1 Northern Ireland
Ukraine 1-0 Georgia
Israel 1-1 Austria
Republic of Ireland 3-0 Kosovo
Bosnia and Herzegovina 2-1 Romania
Poland 1-1 Sweden'''}.items():add(N,f'2026-11-{dag}T20:45:00+01:00',s)
E='Euro Hockey Tour'
print(lag[E])
add(E,'2026-12-10T12:00:00+01:00','Tjeckien 4-5 Finland')
add(E,'2026-12-12T12:00:00+01:00','Schweiz 1-3 Tjeckien')
add(E,'2026-12-13T15:45:00+01:00','Schweiz 4-3 Finland',0)
for g in G:
    if g['c']==E and g['a']=='Tjeckien' and g['b']=='Finland':g['x']='efter straffar'
    if g['c']==E and g['a']=='Schweiz' and g['b']=='Finland':g['x']='efter förlängning'
add('NHL','2026-12-23T01:00:00+01:00','''Columbus Blue Jackets 4-3 Montreal Canadiens
New York Islanders 5-2 Boston Bruins
Detroit Red Wings 6-3 Toronto Maple Leafs
New York Rangers 3-2 New Jersey Devils
Nashville Predators 2-3 Winnipeg Jets
Dallas Stars 5-2 Calgary Flames
Minnesota Wild 3-9 Los Angeles Kings
Anaheim Ducks 3-1 Vegas Golden Knights
Seattle Kraken 2-5 San Jose Sharks
Pittsburgh Penguins 3-4 Buffalo Sabres
Tampa Bay Lightning 1-2 St. Louis Blues''',0)
add('NHL','2026-12-27T01:00:00+01:00','''Florida Panthers 4-1 Tampa Bay Lightning
Buffalo Sabres 5-1 New Jersey Devils
Montreal Canadiens 3-2 Toronto Maple Leafs
Carolina Hurricanes 8-2 Pittsburgh Penguins
Minnesota Wild 2-3 Winnipeg Jets
Boston Bruins 5-2 New York Islanders
Nashville Predators 3-1 Detroit Red Wings
Washington Capitals 6-4 Columbus Blue Jackets
Calgary Flames 2-1 Vancouver Canucks
San Jose Sharks 4-3 Vegas Golden Knights
Los Angeles Kings 4-0 Utah Mammoth''',0)
G.sort(key=lambda g:g['t'][:16]);assert len({g['id'] for g in G})==len(G)
d['updated']=re.sub(r':(\d\d)\+',lambda m:f":{int(m[1])+1:02}+",d['updated'],count=1)
b=json.dumps(d,ensure_ascii=False,separators=(',',':'));open(f,'w').write(b);print(d['updated'],len(b.encode()),len(G))
