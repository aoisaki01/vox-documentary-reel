"""Selisih sepuluh hari. All coordinates are in the 9:16 camera volume."""
import json
cuts=json.loads(Path('src/cuts.json').read_text())
sections=[(1440,'episode')]
fast_windows=[(j-17,j+23) for j in cuts]+[(42,74),(285,345),(637,713),(762,786),(1168,1208),(1297,1356)]
ivory='fff4d9'; red='ff3029'; dark='0d1517'; gold='ffb650'
def still(f,n=2):return int((f+.5)//n)*n
def plate(i):
 def geo(u,v):
  z=-1.45+4.3*np.clip((v-.47)/.55,0,1)**1.25
  if i==1:z+=1.25*np.exp(-((u-.86)**2/.017+(v-.65)**2/.1))
  if i==0:z+=.68*np.exp(-((u-.55)**2/.043+(v-.69)**2/.064))
  return (u-.5)*5.4*(9-z)/9,(.5-v)*9.6*(9-z)/9,z
 u,v=np.meshgrid(np.linspace(0,1,131),np.linspace(0,1,201))
 x,y,z=geo(u,v)
 b=np.stack((x,y,z,(.006+.988*u+i%2)/2,(.006+.988*v+i//2)/2),axis=2)
 k=np.arange(131*201).reshape(201,131)[:-1,:-1,None]
 return mesh(b,k+np.array([0,1,131,1,132,131]))
plates=list(map(plate,range(4)))
def loc(i,t,dy=0,rack=0,lum=1,offset=0):
 eye=(.66*sin(t*3.7+i),.25*cos(t*4),9)
 cam(eye,(.086*cos(t*4)+offset,dy,0),2.3*sin(4*t+i),1.875*(1.182+.095*cos(t*5)))
 A['rack'].value=rack
 draw(plates[i],I,(lum,)*3,10,'locations.png')
 A['rack'].value=0.;cam()
def label(m,s,w,h,col=red):
 soft(m,w*1.86,h*2.9,'080609',.75)
 card(m,w,h,'',col)
 text(m@T(0,.0,.021),s,.87*w,.68*h,white,'black')
def line(m,s,w,h,clock,at,col=white,face='black'):
 v=dec(still(clock),at,at+10)
 if not v:return
 b=m@T(-.51*(1-v),-.39*(1-v),-.31*(1-v))@R(-23*(1-v),-8*(1-v),3*(1-v))
 A['strength'].value=.25;A['focus'].value=(clock-at-4)/18
 text(b,s,w,h,col,face,v,.84,24,-4 if face=='black' else 0)
 A['strength'].value=0.
def disk(m,w,c,a=1):draw(disc,m@S(w,w,1),c,0,'',a)
def clockwork(m,f,timeangle):
 for i in range(60):
  q=m@R(0,0,6*i)
  card(q@T(0,1.92,0),.031 if i%5==0 else .012,.216 if i%5==0 else .092,'',gold if i%5==0 else white,a=.79)
 for i in range(12):
  a=radians(i*30)
  text(m@T(1.57*sin(a),1.57*cos(a),0),str(i if i else 12),.19 if i in (0,10,11) else .128,.18,ivory,'mono')
 for ang,l,w,c in [(timeangle,1.38,.038,white),(timeangle/12-210,.876,.089,ivory),(-6*int(f/5),1.76,.018,red)]:
  card(m@R(0,0,ang)@T(0,l*.4,.03),w,l,'',c)
 disk(m@T(0,0,.04),.143,red)
@lru_cache(None)
def datecard(n):
 im=Image.new('RGB',(728,838),'#fff4d9');d=ImageDraw.Draw(im)
 d.rectangle((0,0,728,154),fill='#bc1721')
 def put(y,st,size,face,col='#162124'):d.text((364,y),st,anchor='mm',font=_resolve_font(face,size),fill=col)
 put(81,'NOVEMBER' if n==25 else 'DESEMBER',90,'heavy','#fffae8')
 put(407,str(n),434,'black')
 d.line((43,632,685,632),fill='#302621',width=6)
 put(693,{12:'UNGGAHAN',22:'SIDANG PERTAMA',25:'MALANG'}.get(n,'DESEMBER'),55,'heavy')
 put(779,'2  0  2  6',41,'mono','#a32922')
 return make(im)
def paper(m,n,curl):
 soft(m@T(.17,-.2,-.25),5.9,6.9,'04070a',.87)
 draw(flex,m@S(3.05,3.51,1),white,14,datecard(n),1,(curl,.21,.51*curl,4))
def wipe(f,at,color,sgn=1):
 if abs(f-at)>15:return
 q=sm(f,at-15,at+15)
 for j,(z,w) in enumerate([(1.1,.22),(2.42,2.91),(4.31,.09)]):
  x=sgn*(.5-q)*(11.9-1.51*j)+sgn*(j-1)*1.94
  m=T(x,0,z)@R(0,14*sgn,6*sgn)
  soft(m,2*w+1.41,27,'010506',.92)
  card(m,w,16,'tex_paper_dark.png',color)
  card(m@T(-w*.46,0,.036),.022,13,'',ivory,a=.42)
  if j==1:
   for k in [-1,1]:card(m@T(k*.98,0,.08),.042,13,'','303938')
def phone(m,phase):
 for j in range(10):
  card(m@T(0,0,j*.026),3.32,6.26,'','9c9995' if j in (1,7) else '191c23')
 p=m@T(0,0,.28)
 card(p,3.17,6.08,'','f4eddc')
 card(p@T(0,2.67,.01),3.17,.74,'','152a44')
 text(p@T(0,2.61,.023),'12 DES 2026',1.93,.248,white,'mono')
 card(p@T(0,2.915,.035),.69,.068,'','141719')
 text(p@T(-.02,1.83,.02),'REKONSTRUKSI UNGGAHAN',2.41,.153,'414347','mono')
 text(p@T(.0,1.22,.03),'KASUS SILVA',2.48,.384,dark,'black')
 text(p@T(.0,.676,.03),'“Sudah divonis mati”',2.71,.308,'191c28','serif')
 label(p@T(.0,-.143,.14)@R(0,0,7.9-3*phase)@S(1.05+.12*(1-phase)),'HOAKS',2.52,.77,'c51321')
 for j,w in enumerate([2.57,2.69,2.42,1.97]):
  card(p@T((w-2.72)*.5,-1.08-j*.164,.01),w,.079,'','ada99d')
 text(p@T(0,-2.34,.02),'CEK FAKTA   /   MAFINDO',2.24,.159,'2a3638','mono')
 card(p@T(0,-2.862,.04),.84,.048,'','202124')
def episode(f,fade_out=1):
 global blur,flash,smear,fall
 f=max(0,f);flat();cam();fall=1.15
 if f<298:
  p=dec(f,0,38);q=sm(f,76,122)
  loc(0,f/257,.12+.18*q,1.97*(1-p)+.35,1.09)
  soft(T(0,1.3,0),9,11,'040609',.73)
  if f<123:
   k=T(-.08,-.83-.28*p-5.6*q,.17)@R(3,8-13*p,12-12*p)@S(2.77-1.9*p)
   disk(k,4.13,dark,.59);clockwork(k,f,-820+708*p+42*q)
   m=T(-.04,1.58+4.27*q,.34)@R(-4,10-17*p,9-7*p)@S(1.16-.185*p)
   line(m@T(0,.465,0),'KASUS SILVA',3.67,.62,f,-5,ivory,'oblique')
   line(m@T(0,-.23,.08),'10 HARI',3.68,.814,f,26,red,'oblique')
   line(m@T(0,-.99,.11),'sebelum sidang',2.83,.408,f,46,white,'italic')
   flare(-.94,1.19,.77,peak(f,39,6),'fff1c1')
  if f>90:
   p=dec(f,95,145);q=sm(f,207,253);t=(f-100)/145
   m=T(5.26*(1-p)-5.98*q,.12-.41*(1-p)+1.56*q,.49+1.27*q)@R(12-16*t,57*(1-p)-9+44*q,-61*(1-p)+8-11*t+22*q)
   paper(m,25,.23+1.3*(1-p)+1.22*q)
   if f>143 and f<234:line(m@T(0,2.22,.12),'Rabu malam',2.67,.47,f,143,ivory,'italic')
  if f>217:
   a=dec(f,218,245);e=sm(f,275,305)
   m=T(.07,1.69-4.66*(1-a)+4.1*e,0)@R(0,0,-3+6*a)
   line(m,'Silva',2.95,.966,f,225,white,'italic')
   line(m@T(0,-1.01,.04),'17 TAHUN',2.44,.43,f,248,gold,'black')
 elif f<511:
  t=(f-298)/213;u=sm(f,377,418)
  loc(1,t,.25-.58*t,1.37*peak(f,401,10),1.21)
  glow(T(.33,3.18,0),4.62,3.65,'feac50',.23)
  m=T(-.31,1.16+5.63*u,.12)@R(0,7-14*t,4-5*t)
  soft(m,7.8,3.27,dark,.93)
  line(m,'19.30 WIB',3.89,.837,f,301,ivory,'heavy')
  line(m@T(.0,.81,0),'sekitar pukul',2.36,.37,f,311,ivory,'italic')
  if f>387:
   m=T(0,1.51-3.77*(1-u),0)@R(0,0,-2.28)
   soft(m,8,4,'040709',.85)
   line(m,'Kedungkandang',4.21,.61,f,402,ivory,'serif')
   line(m@T(0,-.64,0),'KOTA MALANG',2.47,.249,f,419,gold,'mono')
   line(m@T(.0,-2.02,.14),'Dugaan pengeroyokan',3.79,.41,f,451,white,'italic')
 elif f<677:
  t=(f-511)/166
  loc(2,t,.44-.68*t,3.2*sm(f,572,657),1.087-.46*t)
  soft(T(0,.62,0),8.75,5.48,dark,.76)
  e=sm(f,581,617)
  line(T(0,1.07+5*e,.05),'Menjelang',2.66,.49,f,512,ivory,'italic')
  line(T(0,.317+5*e,.12),'TENGAH MALAM',4.28,.567,f,521)
  if f>592:
   line(T(.0,.649,.05),'Silva',2.87,.83,f,606,ivory,'italic')
   line(T(.0,-.28,.03),'meninggal dunia.',3.58,.474,f,618,ivory,'serif')
  card(T(0,0,0),6,10,'',dark,a=.84*sm(f,644,677))

 elif f<931:
  black(f)
  glow(T(-.96,1.37,0),10.5,9,'273e4a',.38)
  a=dec(f,675,709);q=sm(f,707,757);e=sm(f,836,877)
  if f<887:
   m=T(4.31*(1-q)-.17+5.31*e,.07-.52*(1-q)-.18*e,.48+.42*q+.52*e)@R(7-9*q,58*(1-q)-13+16*e,14-18*q-31*e)
   soft(m,7.1,12,'030205',1);phone(m,dec(f,750,803))
  if f<762:
   m=T(-4.94*q,6.17*(1-a)+.12-.31*q,.36+1.25*q)@R(-13+15*a,8-47*q,-18+14*a+37*q)
   paper(m,12,.22+1.16*(1-a)+q)
  if f>838:
   g=T(0,.22+5.7*sm(f,907,939),0)@R(0,0,3)
   line(g@T(0,.67,0),'Coba lihat',2.57,.531,f,848,ivory,'italic')
   line(g@T(.0,-.14,.04),'TANGGALNYA.',4.39,.741,f,864,gold,'black')
   for i in range(11):
    z=dec(still(f),864+i*2,871+i*2)
    if z:card(g@T((i-5)*.367,-.924,.03),.298,.049+.144*z,'',red if i in (0,10) else ivory,a=z)
 elif f<1244:
  t=(f-931)/313;p=dec(f,916,968);q=sm(f,978,1038)
  loc(3,t,.28-.42*t,2.59*(1-q)+1.16*sm(f,1128,1195),1.11-.49*sm(f,1117,1193))
  if f<1042:
   for j in range(1):
    z=sm(f,919+7*j,944+8*j)
    if j==0 or z<1:
     m=T(-4.22*(1-p)+5.27*q+(6.14*z if j else 0),.17+.07*j-1.34*q,.27+.19*j+q)@R(3,34*(1-p)-8+47*q,-28*(1-p)+5-18*q+23*z*j)
     paper(m,[22,21,20][j],.137+.86*(1-p)+.22*q+.52*j*z)
  if f>992:
   v=sm(f,1068,1103)
   m=T(0,1.78+4.31*v,0)@R(0,0,-1.56)
   soft(m,7.94,3,dark,.68)
   line(m,'PN SURABAYA',3.98,.56,f,990,ivory)
   line(m@T(0,-.67,.03),'Pembacaan dakwaan',3.11,.36,f,1029,gold,'italic')
  if f>1071:
   z=sm(f,1150,1170)
   m=T(.0,1.03+5.37*z,0)
   soft(m,8.67,5.72,dark,.87)
   line(m@T(0,.69,0),'EMPAT ANAK',3.89,.61,f,1087)
   line(m,'didakwa',2.33,.513,f,1106,gold,'italic')
   line(m@T(0,-.75,.03),'PEMBUNUHAN',4.17,.611,f,1116)
   line(m@T(0,-1.4,.071),'BERENCANA',3.71,.621,f,1124)
   if f>1158:
    a=dec(f,1158,1175)
    m=T(.0,5.62*(a-1)+.097,.139)@R(0,0,3)
    soft(m,8,6,'090508',.81)
    line(m@T(.0,.83,0),'Klaim vonis 12 Desember',4.05,.451,f,1161,ivory,'italic')
    if f>1164:label(m@S(1.48-.48*dec(f,1164,1176)),'HOAKS',3.98,1.12,'cd1824')
 else:
  t=sm(f,1244,1440)
  loc(0,.5+t*.5,.18,1.43+.88*t,.78)
  soft(T(.0,.6,0),10,11,dark,.88)
  m=T(0,.19+.64*t,.02)@R(-3,2-4*t,3-3*t)
  if f<1378:
   v=sm(f,1344,1378)
   for j,n in enumerate([12,22]):
    z=dec(f,1231+9*j,1261+9*j)
    paper(m@T((j-.5)*1.57,-1.47-4*(1-z)-5.12*v,.21)@R(0,0,10-16*j)@S(.46),n,.15)
   line(m@T(.0,1.61+4*v,0),'Sebelum membagikan,',3.83,.421,f,1248,ivory,'italic')
   line(m@T(.0,.791+4*v,0),'CEK TANGGAL',3.94,.632,f,1283,white)
   line(m@T(.0,.12+4*v,0),'DAN SUMBER',3.84,.602,f,1295,gold)
  if f>1347:
   p=dec(f,1347,1381)
   m=T(0,-4.13*(1-p),.19)@R(0,0,6-6*p)
   line(m@T(0,.82,.1),'Ikuti',1.44,.55,f,1354,ivory,'italic')
   line(m,'ixtaworks',3.93,.83,f,1366,white,'black')
   line(m@T(0,-.74,.04),'untuk cerita berikutnya',3.32,.314,f,1383,gold,'italic')
   flare(-1.16,.21,.58,peak(f,1386,6),ivory)
 dust(f,.78,.32,.25*sin(f*.015),.238*cos(f*.015))
 if f<676 or 931<=f<1244:
  text(T(0,-3.61,0),'ILUSTRASI',1.04,.135,ivory,'mono',.84,.81)
 for at,col,d in [(298,'766654',1),(511,'435a61',-1),(931,'612434',1),(1244,'673e22',-1)]:
  if abs(f-at)<15:
   passage(f,at,col,d)
   blur+=.013*peak(f,at,5.6)
 blur+=.006*peak(f,741,5)+.015*peak(f,931,5)
 flash=.14*peak(f,5,2)+.11*peak(f,677,2.12)+.22*peak(f,1193,1.54)
 smear=.105*peak(f,5,6)+.047*peak(f,108,5)+.049*peak(f,1193,3.5)

def passage(f,at,col,d):
 if at==298:return wipe(f,at,col,d)
 if at==511:
  v=sm(abs(f-at),0,15)
  for j in [-1,1]:
   m=T(j*(1.313+2.7*v),0,2.1)@R(0,j*7*v,0)
   card(m,2.754,10,'','15292f',a=1-v*.5)
   card(m@T(0,.17,.03),2.78,.35,'','842322')
   for i in range(3):
    h=m@T(j*(-1.3+.063*i),0,.065)
    card(h,.067,11,'',['0f1719','829196','364345'][i])
   glow(m@T(0,2.11,.27)@R(0,0,-13),4,.267,'beeeee',.26)
 elif at==931:
  for j in range(3):
   v=sm(f,at-14+j*3,at+9+j*3)
   m=T((.5-v)*13.,.1,3.25+.45*j)@R(18-33*v,48-93*v,-14+31*v)
   paper(m,[12,22,22][j],.17+.9*sin(pi*v))
 else:
  for j in range(3):
   v=sm(f,at-15+j*3,at+9+j*3)
   m=T(0,14*v-7,2.87+j*.51)@R(-42+74*v,0,-6+5*j)
   card(m,8,4.3,'tex_paper_dark.png',['634032','b32529','211d19'][j],14,bend=(.23,.38,-.32))
   for k in [1,-1]:card(m@T(0,k*2.01,.15),8,.021,'',ivory)
