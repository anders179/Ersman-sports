import json,re,sys
f=sys.argv[1];d=json.load(open(f))
T={'EDM':'Edmonton Oilers','MIN':'Minnesota Wild','SJS':'San Jose Sharks','NJD':'New Jersey Devils','CAR':'Carolina Hurricanes','WPG':'Winnipeg Jets','ANA':'Anaheim Ducks','DAL':'Dallas Stars','VGK':'Vegas Golden Knights','FLA':'Florida Panthers','OTT':'Ottawa Senators','LAK':'Los Angeles Kings','NSH':'Nashville Predators','STL':'St. Louis Blues','BUF':'Buffalo Sabres','COL':'Colorado Avalanche','DET':'Detroit Red Wings','PIT':'Pittsburgh Penguins','NYR':'New York Rangers','TOR':'Toronto Maple Leafs','VAN':'Vancouver Canucks','NYI':'New York Islanders','BOS':'Boston Bruins','CHI':'Chicago Blackhawks'}
def P(s,n,tm=None):
    R=[]
    for x in s.strip().split('\n'):
        a,b,*v=[y.strip() for y in x.split('|')];assert len(v)==n,x
        R.append([a,(tm or {}).get(b,b)]+[int(z) if re.fullmatch(r'-?\d+',z) else z for z in v])
    return R
hk=lambda R:[(_ for _ in()).throw(Exception(r)) for r in R if r[3]+r[4]!=r[5]] and 0 or R
nhl=hk(P('''Connor McDavid|EDM|39|26|56|82
Leon Draisaitl|EDM|39|32|36|68
Evan Bouchard|EDM|39|14|42|56
Kirill Kaprizov|MIN|36|23|32|55
Macklin Celebrini|SJS|38|16|38|54
Jack Hughes|NJD|38|18|33|51
Sebastian Aho|CAR|36|19|29|48
Kyle Connor|WPG|39|27|20|47
Cutter Gauthier|ANA|38|31|14|45
Jason Robertson|DAL|36|19|26|45
Jack Eichel|VGK|38|13|31|44
Matthew Tkachuk|FLA|35|10|34|44
Mitch Marner|VGK|36|9|35|44
Tim Stützle|OTT|38|20|23|43
Matt Boldy|MIN|39|17|26|43
Mark Scheifele|WPG|39|13|30|43
Mikko Rantanen|DAL|34|17|25|42
Artemi Panarin|LAK|31|14|28|42
Quinn Hughes|MIN|33|9|33|42
Filip Forsberg|NSH|37|13|28|41
Robert Thomas|STL|37|8|33|41
Tage Thompson|BUF|37|21|19|40
Steven Stamkos|NSH|37|19|21|40
Beckett Sennecke|ANA|35|18|22|40
Wyatt Johnston|DAL|34|17|23|40''',4,T))
sv=hk(P('''Filip Forsberg|NSH|37|13|28|41
Leo Carlsson|ANA|34|11|27|38
Lucas Raymond|DET|37|14|23|37
Mika Zibanejad|NYR|37|13|20|33
Rasmus Dahlin|BUF|34|9|24|33
Erik Karlsson|PIT|37|6|27|33
Ivar Stenberg|SJS|39|15|17|32
Joel Eriksson Ek|MIN|39|14|18|32
Adrian Kempe|LAK|34|13|19|32
William Nylander|TOR|39|12|17|29
Philip Broberg|STL|39|8|19|27
Simon Holmström|NYI|37|12|13|25
Viktor Arvidsson|DET|37|10|15|25
Elias Pettersson|VAN|27|7|18|25
Jesper Bratt|NJD|33|4|21|25
Jonathan Lekkerimäki|VAN|39|11|13|24
Elias Lindholm|BOS|26|11|11|22
Gabriel Landeskog|COL|36|10|12|22
William Karlsson|VGK|38|12|7|19
Victor Olofsson|VGK|21|11|8|19
Rickard Rakell|PIT|34|11|8|19
Liam Öhgren|VAN|38|9|10|19
Victor Eklund|NYI|37|9|9|18
Mattias Ekholm|EDM|37|4|14|18
Anton Frondell|CHI|35|7|10|17''',4,T))
shl=hk(P('''Viktor Lodin|Färjestad|24|13|16|29|+13
Oscar Lindberg|Skellefteå|24|9|20|29|−1
Dylan McLaughlin|Timrå|24|9|13|22|+3
Rickard Hugg|Skellefteå|24|9|13|22|−1
Lucas Elvenes|Växjö|20|4|18|22|−3
Jacob Peterson|Frölunda|27|9|12|21|+10
Pär Lindholm|Skellefteå|23|7|14|21|+11
Fredrik Olofsson|Rögle|25|5|16|21|+4
Filip Roos|Färjestad|24|3|18|21|+13
Mikkel Aagaard|Skellefteå|24|11|9|20|0
Radim Zohorna|Färjestad|24|8|12|20|+17
Dennis Everberg|Rögle|25|7|13|20|+4
Patrik Karlkvist|Örebro|25|6|14|20|0
Janne Kuokkanen|Malmö|22|4|16|20|+4
Jonathan Pudas|Skellefteå|24|3|17|20|−1
Olivier Nadeau|Växjö|24|14|5|19|+1
Kieffer Bellows|Brynäs|24|12|7|19|+6
Jack Berglund|Färjestad|22|7|12|19|+10
Kalle Kossila|Örebro|25|2|17|19|+8
Wojciech Stachowiak|Örebro|25|8|10|18|+5
Lubos Horky|Rögle|24|13|4|17|+4
Samuel Fagemo|Frölunda|23|11|6|17|+6
Oliwer Kaski|Malmö|23|9|8|17|0
Eddie Genborg|Timrå|22|8|9|17|+2
Filip Cederqvist|Frölunda|27|8|9|17|+11''',5))
plm=P('''Erling Haaland|Manchester City|16|15|0
Dominic Calvert-Lewin|Leeds|16|10|2
Nicolas Jackson|Aston Villa|15|9|1
Harvey Barnes|Newcastle|16|8|3
Alysson|Aston Villa|15|8|0
Bruno Fernandes|Manchester United|15|7|4
Oli McBurnie|Hull|14|7|3
Thierno Barry|Everton|16|7|2
Alexander Isak|Liverpool|15|7|0
Evanilson|Bournemouth|16|6|5
Pascal Gross|Brighton|16|6|4
Morgan Rogers|Chelsea|16|6|2
Kai Havertz|Arsenal|16|6|1
Marcus Tavernier|Bournemouth|16|6|1
João Pedro|Chelsea|7|5|3''',3)
pla=P('''Johan Manzambi|Aston Villa|13|7|3
Florian Wirtz|Liverpool|16|6|3
Josko Gvardiol|Manchester City|16|6|1
Declan Rice|Arsenal|15|6|0
Evanilson|Bournemouth|16|5|6
Pedro Neto|Chelsea|16|5|3
Maxim De Cuyper|Brighton|16|5|2
John McGinn|Aston Villa|16|5|2
Bradley Barcola|Liverpool|13|5|1
Ben White|Arsenal|10|5|0
Bruno Fernandes|Manchester United|15|4|7
Pascal Gross|Brighton|16|4|6
Diego Gómez|Brighton|16|4|4
Morgan Gibbs-White|Nottingham Forest|15|4|3
Jaidon Anthony|Brentford|15|4|2''',3)
am=P('''Paulos Abraham|Hammarby|18|0
Kristian Lien|Djurgården|16|0
Robbie Ure|Sirius|15|0
Isak Bjerkebo|Sirius|15|6
Gustav Lindgren|Häcken|14|0
Bo Hegland|Djurgården|11|0
A. Taonsa|Västerås SK|11|0
L. Östman|Elfsborg|11|0
Victor Lind|Hammarby|11|2
Johan Hove|AIK|11|3
Erik Botheim|Malmö FF|10|0
Jacob Bergström|Mjällby|10|1
Julius Lindberg|Häcken|9|0
M. Madjed|Hammarby|9|0
Mads Hansen|Brommapojkarna|9|1
Mikkel Ladefoged|Västerås SK|9|1
Adrian Svanbäck|Häcken|8|0
C. Rosenquist|Djurgården|8|0
N. Christoffersson|Örgryte|8|0
S. Larsson|IFK Göteborg|8|4''',2)
aa=P('''Bo Hegland|Djurgården|16
Victor Lind|Hammarby|13
Charles Sagoe Jr|Kalmar FF|9
Julius Lindberg|Häcken|8
Adrian Svanbäck|Häcken|8
Tobias Sana|Örgryte|8
Kristian Lien|Djurgården|7
Isak Bjerkebo|Sirius|7
Mads Hansen|Brommapojkarna|7
O. Rosengren|Malmö FF|7
Marcus Lindberg|Sirius|7
Paulos Abraham|Hammarby|6
Mikkel Rygaard|Häcken|6
Sead Haksabanovic|Malmö FF|6
Nahir Besara|Hammarby|6
W. Milovanovic|GAIS|6
Tobias Heintz|IFK Göteborg|5
W. Hofvander|Örgryte|5
O. Berg|Brommapojkarna|5
K. Filling|AIK|5''',1)
cm=P('''Kylian Mbappé|Real Madrid|8
Erling Haaland|Manchester City|6
Tasos Douvikas|Como|6
Luis Suárez|Sporting|6
Nicolò Tresoldi|Club Brugge|6
Raphinha|Barcelona|5
Serhou Guirassy|Borussia Dortmund|5
Donyell Malen|Roma|5
Bruno Fernandes|Manchester United|4
Harry Kane|Bayern München|4
Ousmane Dembélé|Paris Saint-Germain|4
Fabián Ruiz|Paris Saint-Germain|4
Aleksej Batrakov|Galatasaray|4
Ermedin Demirović|Stuttgart|4''',1)
ca=P('''Nico Paz|Como|5
Arda Güler|Real Madrid|5
Brahim Díaz|Real Madrid|4
Lamine Yamal|Barcelona|4
Carlos Forbs|Club Brugge|4
Zlatko Tripić|Viking|4''',1)
H=['S','M','A','P'];L=lambda c,n,cols,p,rows,dt,**k:{'c':c,'n':n,'cols':cols,'p':p,'d':dt,'rows':rows,**k}
d['liga']=[L('NHL','Hela ligan',H,3,nhl,'25 dec'),L('NHL','Svenskar',H,3,sv,'25 dec'),L('SHL','Poäng',H+['+/−'],3,shl,'26 dec'),
 L('Premier League','Mål',['S','Mål','Assist'],1,plm,'26 dec'),L('Premier League','Assist',['S','Assist','Mål'],1,pla,'26 dec'),
 L('Allsvenskan','Mål',['Mål','Straffmål'],0,am,'26 dec',t='Säsongen 2026'),L('Allsvenskan','Assist',['Assist'],0,aa,'26 dec',t='Säsongen 2026'),
 L('Champions League','Mål',['Mål'],0,cm,'9 dec',t='Efter omgång 6'),L('Champions League','Assist',['Assist'],0,ca,'9 dec',t='Efter omgång 6')]
lag={r['v'][0] for t in d['tables'] for r in t['rows']}
for x in d['liga']:
    assert all(r[1] in lag for r in x['rows']),(x['c'],[r[1] for r in x['rows'] if r[1] not in lag])
    k=[r[2+x['p']] for r in x['rows']];assert k==sorted(k,reverse=True),(x['c'],x['n'])
d['updated']=re.sub(r':(\d\d)\+',lambda m:f":{int(m[1])+1:02}+",d['updated'],count=1)
json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'));print(d['updated'],len(json.dumps(d,ensure_ascii=False).encode()))
