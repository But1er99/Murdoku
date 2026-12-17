import random,json, pathlib, collections, math
from PIL import Image,ImageDraw,ImageFont
R=random.Random(7142026)
out=pathlib.Path('web/originals')
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
themes={
3:('Around the World','International investigations',[
'The Lisbon Tile House','A Night at the Reykjavík Observatory','The Marrakech Courtyard','The Last Gondola','Storm over the Cape','The Kyoto Paper House','The Alpine Lodge','The Buenos Aires Tango Hall','The Cairo Antiquities Room','The Singapore Orchid House','The Sydney Harbour Club','The Montréal Winter Masquerade','The Prague Clockmaker','The Nairobi Conservatory','The Istanbul Lantern Market','The Lima Gallery','The Copenhagen Design Studio','The Seoul Rooftop Garden','The Edinburgh Guesthouse','The Reykjavík Midnight Reception'],
['Reception','Gallery','Courtyard','Office','Lounge','Workshop'],['Amira','Inés','Mateo','Freya','Luca','Amina','Nadia','Elias','Maya','Sofia','Oscar','Mina','Hugo','Noor','Samir','Aya','Eva','Rafael','Lina','Omar'],['#d7be8f','#9ebbba','#cbb1a1','#d6d4a8','#b8c5af','#d4b7a0']),
4:('Crimes Through History','Historical investigations',[
'The Bronze Age Seal','The Alexandria Scroll Room','The Roman Mosaic Villa','The Byzantine Ivory Casket','The Viking Winter Feast','The Abbey Manuscript','The Falconer’s Castle','The Silk Merchant’s Ledger','The Florentine Painter','The Last Astrolabe','The Royal Apothecary','The Printer’s Apprentice','The Amsterdam Map Room','The Versailles Cabinet','The Highland Estate','The Georgian Assembly','The Clockwork Exhibition','The Lantern at the Harbour','The Silent Telegraph','The Edwardian Observatory'],
['Great hall','Archive','Storehouse','Chamber','Garden','Study'],['Ada','Marcus','Livia','Thora','Leif','Cecilia','Alaric','Agnes','Isabel','Giulio','Marta','Edmund','Beatrice','Tomas','Anne','Henrik','Iris','Felix','Arthur','Clara'],['#d8c292','#b9b6a3','#c3a7a3','#b7b5ce','#c7d0a5','#dfc1a1']),
5:('Secrets of East Asia','East Asian investigations',[
'The Chengdu Tea Pavilion','The Lanterns of Pingyao','The Suzhou Garden Party','The Porcelain Kiln','The Moon Gate','The Last Inkstone','The Taipei Night Market','The Jade Collector','The Bamboo Library','The Mountain Monastery','The Kyoto Screen Painter','The Gion Music Room','The Nara Deer Garden','The Kanazawa Gold Workshop','The Hakone Guesthouse','The Jeju Stone Courtyard','The Busan Bookshop','The Seoul Calligrapher','The Gyeongju Exhibition','The Rainy Hong Kong Arcade'],
['Tea room','Garden','Hall','Archive','Reception','Studio'],['Yun','Mei','Wei','Lin','Tao','Jie','Lan','Bo','An','Yue','Hana','Ren','Aki','Sora','Yuki','Min','Jin','Ara','Jun','Hye'],['#d6c0aa','#c1d1b5','#e4c8a2','#b5c8cc','#d9b2b0','#bfc3ad']),
6:('Mysteries of New York','City investigations',[
'The Chelsea Opening','The Locked Brownstone','The Midnight Book Sale','The Met Rooftop Reception','The Greenwich Village Jazz Set','The Upper West Side Dinner','The Brooklyn Heights Archive','The Coney Island Ticket Booth','The Harlem Rehearsal','The Roosevelt Island Studio','The SoHo Fitting Room','The Queens Night Bazaar','The East Village Record Shop','The Tribeca Screening','The Battery Park Conservatory','The Astoria Film Workshop','The Red Hook Warehouse','The Chinatown Banquet','The Midtown Penthouse','The Grand Central Clock'],
['Lobby','Office','Cafe','Studio','Salon','Storage'],['Avery','Jules','Morgan','Jordan','Riley','Drew','Maya','Nico','Sam','Ellis','Parker','Camila','Theo','Zoe','Noah','Leah','Alex','Jack','Sasha','Quinn'],['#b9c9ce','#d8bfa2','#c8b3be','#c4d0b2','#dccda1','#c6b7a6']),
7:('Murder on the Night Train','Railway investigations',[
'The Midnight Departure','The Missing Ticket','The Dining Car Toast','The Blue Compartment','The Brass Luggage Tag','The Winter Border','The Sleeping Car Alibi','The Diplomat’s Valise','The Last Station Bell','The Alpine Tunnel','The Silent Piano Car','The Conductor’s Notebook','The Nocturnal Library','The Icebound Platform','The Parcel from Vienna','The Empty Observation Car','The Night Porter','The Broken Pocket Watch','The Letter in Compartment Six','The Dawn Terminus'],
['Dining car','Cabin A','Luggage car','Cabin B','Salon car','Staff car'],['Emil','Nora','Milan','Vera','Ivo','Lena','Hugo','Alma','Otto','Leonie','Pavel','Elisa','Marek','Cleo','Anton','Dora','Rene','Inez','Milo','Sonia'],['#d7b98c','#c4b2a3','#aebfc6','#c4c99e','#d5b0b1','#b9b6ce'])}
ROOMSETS={3: ['Tile hall|Kiln room|Courtyard|Shop|Office|Workshop', 'Dome|Control room|Lobby|Archive|Terrace|Library', 'Courtyard|Tea alcove|Spice room|Hall|Gallery|Store', 'Canal entrance|Mask salon|Boat room|Terrace|Kitchen|Study', 'Lookout|Chart room|Lounge|Galley|Cabin|Office', 'Paper studio|Drying hall|Tea room|Garden|Store|Reception', 'Lobby|Ski room|Fireplace hall|Kitchen|Guest room|Terrace', 'Dance floor|Wardrobe|Bar|Rehearsal|Hall|Office', 'Exhibit hall|Storage|Lab|Lobby|Archive|Study', 'Orchid hall|Nursery|Potting room|Cafe|Atrium|Office', 'Deck|Club room|Chart room|Lounge|Kitchen|Office', 'Ballroom|Cloakroom|Conservatory|Hall|Dining room|Study', 'Clock gallery|Workshop|Showroom|Office|Store|Hall', 'Greenhouse|Seed room|Atrium|Cafe|Lab|Office', 'Lantern stall|Tea stall|Spice stall|Hall|Store|Courtyard', 'Gallery|Studio|Archive|Lobby|Store|Terrace', 'Showroom|Workshop|Office|Library|Cafe|Hall', 'Roof garden|Lounge|Kitchen|Office|Atrium|Studio', 'Foyer|Parlor|Breakfast room|Study|Guest room|Garden', 'Reception|Terrace|Gallery|Library|Cafe|Coat room'], 4: ['Kiln|Tablet room|Courtyard|Storehouse|Hall|Chamber', 'Scroll hall|Scriptorium|Courtyard|Archive|Study|Store', 'Atrium|Bath|Dining room|Garden|Tablinum|Kitchen', 'Carving hall|Treasury|Chapel|Court|Archive|Chamber', 'Feast hall|Store|Forge|Porch|Sleeping hall|Kitchen', 'Cloister|Scriptorium|Chapel|Library|Cell|Refectory', 'Great hall|Aviary|Kitchen|Armory|Chamber|Court', 'Bale room|Counting hall|Warehouse|Courtyard|Guest room|Office', 'Painting studio|Patron hall|Pigment room|Garden|Gallery|Study', 'Instrument hall|Workshop|Chart room|Study|Store|Gallery', 'Dispensary|Herb room|Court|Chamber|Lab|Store', 'Print shop|Type room|Paper store|Office|Hall|Bindery', 'Map gallery|Chart room|Archive|Study|Guest hall|Office', 'Salon|Cabinet|Gallery|Antechamber|Court|Library', 'Great room|Pantry|Trophy room|Study|Larder|Porch', 'Assembly hall|Cloakroom|Card room|Music room|Parlor|Library', 'Exhibition hall|Workshop|Ticket room|Gallery|Office|Cafe', 'Quay office|Warehouse|Lantern room|Chart room|Store|Hall', 'Telegraph room|Relay office|Waiting hall|Archive|Store|Dispatch', 'Dome|Chart room|Library|Office|Gallery|Hall'], 5: ['Tea hall|Courtyard|Kitchen|Tea store|Garden|Reception', 'Lantern hall|Courtyard|Workshop|Store|Tea room|Gate hall', 'Moon gate|Lotus garden|Tea house|Hall|Studio|Bridge hall', 'Kiln hall|Clay room|Glaze room|Showroom|Courtyard|Store', 'Moon gate|Pavilion|Library|Garden|Tea room|Hall', 'Ink workshop|Paper store|Studio|Archive|Tea room|Gallery', 'Food stalls|Game stalls|Tea stall|Lantern row|Market hall|Store', 'Jade gallery|Workshop|Vault|Tea room|Hall|Office', 'Bamboo garden|Scroll room|Reading hall|Archive|Desk room|Tea room', 'Bell hall|Scripture room|Meditation hall|Courtyard|Guest room|Kitchen', 'Screen studio|Tea room|Gallery|Garden|Hall|Store', 'Music hall|Dressing room|Tea room|Parlor|Hall|Garden', 'Deer garden|Gate hall|Tea kiosk|Pavilion|Store|Reception', 'Gold studio|Leaf room|Gallery|Workshop|Tea room|Hall', 'Guest hall|Bath hall|Tea room|Garden|Kitchen|Porch', 'Stone court|Kitchen|Gallery|Guest room|Garden|Hall', 'Bookshop|Reading room|Cafe|Office|Store|Entrance', 'Brush studio|Ink room|Gallery|Tea room|Archive|Hall', 'Exhibition hall|Gallery|Archive|Cafe|Workshop|Lobby', 'Arcade hall|Tea shop|Book stall|Gallery|Store|Entrance'], 6: ['Gallery A|Gallery B|Office|Coat room|Lobby|Studio', 'Parlor|Kitchen|Stair hall|Study|Bedroom|Garden', 'Sales floor|Rare books|Cafe|Office|Stockroom|Reading room', 'Roof terrace|Gallery|Cafe|Lobby|Office|Coat room', 'Jazz stage|Bar|Backstage|Kitchen|Lobby|Office', 'Dining room|Kitchen|Parlor|Study|Hall|Terrace', 'Archive A|Archive B|Reading room|Office|Lobby|Store', 'Ticket booth|Arcade|Snack stand|Prize room|Office|Boardwalk', 'Rehearsal hall|Green room|Stage|Costume room|Office|Lobby', 'Studio A|Studio B|Gallery|Office|Kitchen|Terrace', 'Fitting room|Showroom|Office|Workshop|Store|Lobby', 'Food court|Market hall|Tea stall|Office|Craft stall|Store', 'Record shop|Listening room|Counter|Office|Stockroom|Cafe', 'Screening room|Lobby|Edit room|Wardrobe|Office|Cafe', 'Palm hall|Orchid hall|Gallery|Cafe|Storage|Office', 'Soundstage|Prop room|Edit suite|Office|Cafe|Wardrobe', 'Loading bay|Warehouse A|Warehouse B|Office|Store|Dispatch', 'Banquet hall|Kitchen|Tea room|Reception|Store|Office', 'Living room|Terrace|Dining room|Study|Kitchen|Gallery', 'Concourse|Waiting room|Ticket hall|Clock room|Office|Cafe'], 7: ['Dining car|Cabin A|Luggage car|Cabin B|Salon car|Staff car', 'Ticket office|Waiting room|Parcel room|Cafe|Concourse|Staff hall', 'Dining room|Pantry|Kitchen|Salon|Service room|Bar', 'Blue cabin|Red cabin|Green cabin|Lounge|Passage|Porter room', 'Luggage car|Parcel room|Porter room|Cabin A|Cabin B|Salon', 'Border hall|Waiting room|Customs room|Cafe|Office|Platform', 'Sleep cabin A|Sleep cabin B|Porter room|Salon|Service hall|Luggage', 'Private cabin|Salon|Luggage room|Dining car|Staff room|Cabin B', 'Station hall|Bell room|Cafe|Waiting room|Office|Store', 'Cabin A|Cabin B|Dining car|Salon|Luggage car|Staff car', 'Piano lounge|Dining room|Private salon|Bar|Staff room|Cabin', 'Conductor room|Ticket room|Lounge|Luggage car|Cabin A|Cabin B', 'Library car|Reading room|Salon|Cabin A|Cabin B|Staff room', 'Platform hall|Waiting room|Ticket room|Cafe|Store|Office', 'Parcel car|Luggage room|Salon|Dining car|Cabin A|Cabin B', 'Observation car|Salon|Cabin A|Dining room|Luggage car|Staff room', 'Porter room|Luggage car|Cabin A|Cabin B|Salon|Dining car', 'Watch room|Salon|Dining car|Cabin A|Cabin B|Staff room', 'Cabin 6|Cabin 5|Cabin 4|Lounge|Luggage car|Dining car', 'Terminus hall|Ticket room|Cafe|Parcel room|Office|Waiting room']}
fixtures=['lamp','desk','plant','chest','rug','chair','clock','shelf']
ink='#443b34'
def relation(op,a,b,n):
 ar,ac=divmod(a,n);br,bc=divmod(b,n)
 return {'north':ar<br,'south':ar>br,'west':ac<bc,'east':ac>bc,'nextnorth':ar==br-1,'nextsouth':ar==br+1,'nextwest':ac==bc-1,'nexteast':ac==bc+1,'samezone':False,'differentzone':False}[op]
def validrel(op,a,b,n,z):
 if op=='samezone':return z[a]==z[b]
 if op=='differentzone':return z[a]!=z[b]
 return relation(op,a,b,n)
def solve(ds,rels,n,z,limit=2):
 a=[-1]*n; ans=[]
 neighbors=[[] for _ in range(n)]
 for i,op,j in rels:neighbors[i].append((op,j,False));neighbors[j].append((op,i,True))
 def rec(rows,cols):
  if len(ans)>=limit:return
  best=-1;opts=None
  for i,d in enumerate(ds):
   if a[i]!=-1:continue
   cand=[s for s in d if not rows>> (s//n)&1 and not cols>>(s%n)&1 and all(a[j]<0 or (validrel(op,a[j],s,n,z) if rev else validrel(op,s,a[j],n,z)) for op,j,rev in neighbors[i])]
   if not cand:return
   if opts is None or len(cand)<len(opts):best=i;opts=cand
  if best<0:ans.append(a[:]);return
  for s in opts:
   a[best]=s;rec(rows|1<<(s//n),cols|1<<(s%n));a[best]=-1
   if len(ans)>=limit:return
 rec(0,0);return ans
def icon(d,k,x,y,size,col='#735b42'):
 # Ink illustrations; station symbols all distinct.
 q=size; X=lambda a:x+a*q;Y=lambda a:y+a*q
 def rect(a,b,c,e,fill): d.rounded_rectangle((X(a),Y(b),X(c),Y(e)),radius=q*.05,fill=fill,outline=ink,width=max(1,int(q*.035)))
 def line(points,fill=ink,w=.04):d.line([(X(a),Y(b)) for a,b in points],fill=fill,width=max(1,int(q*w)),joint='curve')
 if k=='lamp':
  d.polygon([(X(.34),Y(.12)),(X(.66),Y(.12)),(X(.83),Y(.49)),(X(.17),Y(.49))],fill='#edca7b',outline=ink);line([(.5,.5),(.5,.87)]);line([(.28,.89),(.72,.89)],w=.06)
 elif k=='desk':
  rect(.09,.25,.91,.59,'#ac7e54');line([(.19,.59),(.19,.89)]);line([(.81,.59),(.81,.89)]);rect(.35,.08,.65,.33,'#f4e8c8')
 elif k=='plant':
  rect(.32,.63,.68,.89,'#bd7f64');line([(.5,.68),(.5,.18)])
  for a,b,c,e in [(.12,.3,.48,.52),(.49,.24,.88,.47),(.30,.05,.60,.33)]:
   d.ellipse((X(a),Y(b),X(c),Y(e)),fill='#6b9a74',outline=ink,width=2)
 elif k=='chest':
  rect(.12,.28,.88,.83,'#b28b55');line([(.12,.49),(.88,.49)]);rect(.43,.44,.57,.63,'#e8cc76')
 elif k=='rug':
  rect(.14,.10,.86,.9,'#bb786a');rect(.23,.19,.77,.81,'#d9ad80');d.polygon([(X(.5),Y(.23)),(X(.72),Y(.50)),(X(.5),Y(.77)),(X(.28),Y(.5))],fill='#8e6266',outline=ink)
 elif k=='chair':
  rect(.27,.10,.73,.54,'#b98573');rect(.19,.50,.81,.70,'#be927a');line([(.25,.70),(.25,.90)]);line([(.75,.70),(.75,.90)])
 elif k=='clock':
  d.ellipse((X(.12),Y(.12),X(.88),Y(.88)),fill='#eee2bb',outline=ink,width=max(2,int(q*.05)));line([(.50,.28),(.50,.51),(.71,.59)])
 elif k=='shelf':
  rect(.12,.14,.88,.86,'#dfc4a0')
  for j,color in enumerate(['#9c685e','#708d86','#b39b66','#82799d']):
   rect(.17+j*.16,.23,.29+j*.16,.74,color)
def draw_map(v,num,n,z,fs,palette):
 cell=112; im=Image.new('RGB',(n*cell,n*cell),'#f1e4c4');d=ImageDraw.Draw(im)
 rr=random.Random(v*1000+num)
 for s in range(n*n):
  r,c=divmod(s,n);x=c*cell;y=r*cell;zc=z[s]; color=palette[zc]
  d.rectangle((x,y,x+cell,y+cell),fill=color)
  # floorboard texture and faint hatching give an illustrated paper plan.
  for t in range(12):
   xx=x+rr.randrange(5,cell-5);yy=y+rr.randrange(4,cell-4)
   d.line((xx,yy,xx+rr.randrange(3,12),yy+rr.choice([-1,0,1])),fill='#ad9f8c',width=1)
  d.rectangle((x,y,x+cell,y+cell),outline='#8d8375',width=1)
  # zone letter in upper-left; centered fixture.
  d.rounded_rectangle((x+7,y+7,x+31,y+31),radius=5,fill='#f6ecd3',outline='#8a7968')
  d.text((x+19,y+19),chr(65+zc),font=ImageFont.truetype(FONT,18),fill=ink,anchor='mm')
  icon(d,fs[s],x+30,y+31,61)
  d.text((x+cell//2,y+104),fs[s],font=ImageFont.truetype(FONT,12),fill=ink,anchor='ms')
 for s in range(n*n):
  r,c=divmod(s,n);x=c*cell;y=r*cell
  if c==0 or z[s]!=z[s-1]:d.line((x,y,x,y+cell),fill=ink,width=5)
  if r==0 or z[s]!=z[s-n]:d.line((x,y,x+cell,y),fill=ink,width=5)
 d.rectangle((1,1,n*cell-2,n*cell-2),outline=ink,width=7)
 im.save(out/f'{v}-{num}.webp',quality=87)
def portrait(v,num,i,victim):
 rr=random.Random(v*10000+num*100+i); im=Image.new('RGB',(144,144),'#f1e7d2');d=ImageDraw.Draw(im)
 colors=['#d5a982','#ac7658','#edc7a2','#9d6a50','#c4936d','#e1b396'];skin=rr.choice(colors);hair=rr.choice(['#27272b','#5c4037','#9a653f','#b99c67','#656165']);coat=rr.choice(['#47666b','#793e46','#696c48','#5f587d','#a26d45','#4b5363'])
 d.ellipse((8,8,136,136),fill='#e3d3b0',outline='#8d7965',width=2)
 d.rounded_rectangle((23,95,121,158),radius=34,fill=coat,outline=ink,width=3)
 d.polygon([(58,94),(72,121),(86,94)],fill='#eee0c4',outline=ink)
 d.rounded_rectangle((59,78,85,105),radius=8,fill=skin,outline=ink,width=2)
 d.ellipse((36,29,108,99),fill=skin,outline=ink,width=3)
 d.ellipse((30,54,43,72),fill=skin,outline=ink,width=2);d.ellipse((101,54,114,72),fill=skin,outline=ink,width=2)
 style=rr.randrange(4)
 if style==0:d.pieslice((30,18,114,88),180,360,fill=hair,outline=ink,width=2)
 elif style==1:d.polygon([(35,57),(29,37),(49,18),(84,17),(111,34),(108,56),(91,39),(52,42)],fill=hair,outline=ink)
 elif style==2:
  d.ellipse((32,13,111,70),fill=hair,outline=ink,width=2);d.arc((45,27,97,80),210,330,fill=skin,width=15)
 else:d.rounded_rectangle((31,16,113,45),radius=15,fill=coat,outline=ink,width=3);d.rectangle((25,42,119,48),fill=coat,outline=ink)
 d.ellipse((52,58,58,65),fill=ink);d.ellipse((86,58,92,65),fill=ink)
 d.line((72,61,68,73,74,74),fill=ink,width=2);d.arc((62,78,82,88),10,170,fill=ink,width=2)
 if rr.random()<.30:
  d.ellipse((44,51,65,71),outline=ink,width=2);d.ellipse((79,51,100,71),outline=ink,width=2);d.line((65,59,79,59),fill=ink,width=2)
 if victim:
  d.ellipse((104,104,140,140),fill='#842f3b',outline='#f4e4ce',width=3);d.text((122,122),'V',font=ImageFont.truetype(FONT,21),fill='white',anchor='mm')
 im.save(out/'portraits'/f'{v}-{num}-{i}.webp',quality=83)
def generate(v,num,theme):
 name,subtitle,titles,rooms,names,palette=theme
 rooms=ROOMSETS[v][num-1].split('|')
 # Five cases per difficulty; board size scales; all rooms rectangular.
 diff=['Easy','Medium','Hard','Expert'][(num-1)//5];n=[5,6,7,8][(num-1)//5]
 rc=R.choice([n//2,(n+1)//2]); cc1=R.choice([n//3,max(1,n//3+1)]);cc2=R.choice([2*n//3,min(n-1,2*n//3+1)])
 if cc2<=cc1:cc2=cc1+1
 z=[(r>=rc)*3+(0 if c<cc1 else 1 if c<cc2 else 2) for r in range(n) for c in range(n)]
 fs=[R.choice(fixtures) for _ in z]
 while True:
  rows=list(range(n));cols=list(range(n));R.shuffle(rows);R.shuffle(cols);sol=[r*n+c for r,c in zip(rows,cols)]
  cnt=collections.Counter(z[s] for s in sol)
  if cnt[z[sol[-1]]]==2:break
 cast=R.sample(names,n)
 killer=next(i for i,s in enumerate(sol[:-1]) if z[s]==z[sol[-1]])
 # Create actual clue constraints and human text from the same predicates.
 options=[]
 for i,s in enumerate(sol):
  r,c=divmod(s,n); o=[]
  def unary(text,domain):
   a=sorted(set(domain))
   if len(a)<n*n and s in a:o.append((i,'u',a,text))
  unary('Was in '+rooms[z[s]]+' ('+chr(65+z[s])+').',[t for t in range(n*n) if z[t]==z[s]])
  unary('Was at a '+fs[s]+'.',[t for t in range(n*n) if fs[t]==fs[s]])
  unary('Was at a '+fs[s]+' in '+rooms[z[s]]+' ('+chr(65+z[s])+').',[t for t in range(n*n) if fs[t]==fs[s] and z[t]==z[s]])
  for f in fixtures:
   near=lambda t:any(fs[u]==f and abs(u//n-t//n)+abs(u%n-t%n)==1 for u in range(n*n))
   if near(s):unary('Was orthogonally next to a '+f+'.',[t for t in range(n*n) if near(t)])
  if r in [0,n-1] or c in [0,n-1]:unary('Was on the outer edge of the map.',[t for t in range(n*n) if t//n in [0,n-1] or t%n in [0,n-1]])
  unary('Was in the '+('northern' if r<rc else 'southern')+' section (above/below the horizontal wall).',[t for t in range(n*n) if (t//n<rc)==(r<rc)])
  # Relational clues: strict direction; exactly one row/column does NOT require same column/row.
  for j,t in enumerate(sol):
   if i==j:continue
   for op,phrase in [('north','north of'),('south','south of'),('west','west of'),('east','east of'),('nextnorth','exactly one row north of'),('nextsouth','exactly one row south of'),('nextwest','exactly one column west of'),('nexteast','exactly one column east of'),('samezone','in the same room as'),('differentzone','in a different room from')]:
    if validrel(op,s,t,n,z):o.append((i,'r',(op,j),'Was '+phrase+' '+cast[j]+'.'))
  options.extend(o)
 def compile(chosen):
  ds=[set(range(n*n)) for _ in range(n)];rels=[]
  for i,typ,k,txt in chosen:
   if typ=='u':ds[i].intersection_update(k)
   else:rels.append((i,k[0],k[1]))
  return [sorted(d) for d in ds],rels
 # Start with one nontrivial unary per person. Then add discriminating clues as needed.
 picked=[]
 for i in range(n):
  opts=[o for o in options if o[0]==i and o[1]=='u' and (len(o[2])>=2 or diff=='Easy') and (' in ' not in o[3] or 'Was in ' in o[3] or diff=='Easy')]
  picked.append(R.choice(opts or [o for o in options if o[0]==i and o[1]=='u']))
 for _ in range(80):
  ds,rels=compile(picked);a=solve(ds,rels,n,z)
  if a==[sol]:break
  wrong=next(x for x in a if x!=sol)
  choices=[o for o in options if o not in picked and (wrong[o[0]] not in o[2] if o[1]=='u' else not validrel(o[2][0],wrong[o[0]],wrong[o[2][1]],n,z))]
  # Favor relational clues over explicit location for larger boards.
  relations=[o for o in choices if o[1]=='r'];unaries=[o for o in choices if o[1]=='u']
  picked.append(R.choice(relations if relations and (not unaries or R.random() < (0.35 if diff=='Easy' else .76)) else unaries or choices))
 else:raise Exception('failed')
 # Remove redundant clues, but retain at least one statement per person.
 shuffled=picked[:];R.shuffle(shuffled)
 for o in shuffled:
  if sum(x[0]==o[0] for x in picked)<2:continue
  test=[x for x in picked if x!=o];ds,rels=compile(test)
  if solve(ds,rels,n,z)==[sol]:picked=test
 ds,rels=compile(picked);assert solve(ds,rels,n,z)==[sol]
 draw_map(v,num,n,z,fs,palette)
 people=[]
 for i,person in enumerate(cast):
  portrait(v,num,i,i==n-1)
  people.append(dict(name=person,clues=[x[3] for x in picked if x[0]==i],portrait=f'originals/portraits/{v}-{num}-{i}.webp',victim=i==n-1))
 title=titles[num-1]
 story=f'{title}: the gathering ended abruptly when {cast[-1]} was found dead. Reconstruct the positions of the people present in these six areas. Only one other person was in the victim’s room; that person is the culprit.'
 return dict(v=v,num=num,title=title,volume=name,difficulty=diff,n=n,rooms=rooms,zones=z,fixtures=fs,people=people,domains=ds,relations=rels,solution=sol,killer=killer,board=f'originals/{v}-{num}.webp',story=story)
allcases=[generate(v,num,t) for v,t in themes.items() for num in range(1,21)]
(out/'cases.js').write_text('globalThis.ORIGINAL_CASES='+json.dumps(allcases,separators=(',',':'),ensure_ascii=False)+';\n')
print('Verified',len(allcases),'unique solutions; avg clues',sum(sum(len(x['clues']) for x in c['people']) for c in allcases)/len(allcases))
