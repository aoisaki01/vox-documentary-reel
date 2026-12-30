import textwrap

@lru_cache(1)
def gazette():
 paper = Image.new('RGB', (1000, 1340), '#fff9ea')
 d = ImageDraw.Draw(paper)
 def write(x, y, st, size=24, f='timesbd.ttf', col='#141114', align='mm', width=916):
  ft = ImageFont.truetype('C:/Windows/Fonts/' + f, size)
  if ft.getlength(st) > width:
   ft = ImageFont.truetype('C:/Windows/Fonts/' + f, int(width * size / ft.getlength(st)))
  d.text((x, y), st, font=ft, fill=col, anchor=align)
 def rule(y, b=3): d.rectangle((45, y, 955, y + b), fill='#1d1513')
 write(500, 58, 'The Financial Post', 99, 'OLDENGL.TTF')
 rule(112, 4)
 write(53, 134, 'DHAKA   /   BANGLADESH', 19, 'timesbd.ttf', align='lm')
 write(500, 134, 'SPECIAL REPORT     *     BANKING', 19)
 write(946, 134, 'FINANCE    /    BUSINESS', 19, align='rm')
 rule(150)
 write(500, 190, 'Bank Heist Shakes SWIFT', 84)
 write(500, 260, 'Security review follows $81 million theft', 52, 'timesi.ttf')
 rule(292); rule(816)
 write(500, 842, 'The headquarters of Bangladesh Bank in Motijheel, Dhaka.                        ILLUSTRATION', 20, 'timesi.ttf')
 rule(862, 4)
 write(500, 905, 'A Typo That Stopped a Transfer', 64)
 rule(946)
 stories = [
  'A spelling error in a transfer request drew attention to the name of a recipient in Sri Lanka. The message was held while a bank sought clarification. The transfer, worth twenty million dollars, was reversed.',
  'At the time the instructions reached New York, it was a weekend in Bangladesh. By the time the alarm was raised, four transfers had gone through to accounts in the Philippines. The requests had seemed routine.',
  'The theft exposed the importance of protecting the terminals banks use to send messages. In the wake of the incident, financial institutions faced closer scrutiny of their security practices and controls.'
 ]
 for i, line in enumerate(stories):
  x = 50 + 307 * i
  for j, r in enumerate(textwrap.wrap(line, 26)):
   write(x, 974 + j * 29, r, 25, 'times.ttf', align='lm', width=286)
  if i: d.line((x - 11, 966, x - 11, 1280), fill='#655059', width=2)
 rule(1290)
 write(500, 1310, 'SPECIAL EDITION      /      INTERNATIONAL DESK       *       RECONSTRUCTION', 17)
 return make(paper)

@lru_cache(8)
def order(i):
 paper = Image.new('RGB', (900, 1230), '#fff9ea')
 d = ImageDraw.Draw(paper)
 def write(x, y, s, size, col='#211c16', font='consolab.ttf'):
  d.text((x, y), s, fill=col, font=ImageFont.truetype('C:/Windows/Fonts/' + font, size), anchor='lm')
 for yy in range(20, 1230, 45):
  for xx in [21, 879]: d.ellipse([xx - 7, yy - 7, xx + 7, yy + 7], fill='#211c1c')
 d.rectangle([49, 39, 851, 1194], outline='#1b1510', width=3)
 d.rectangle([50, 40, 850, 146], fill='#1b1510')
 write(78, 92, 'SWIFT   /   TRANSFER ORDER', 49, '#fffdf1')
 write(75, 202, '05 FEB 2016                  REF. %02d/35' % i, 35)
 for j, (a, b) in enumerate([('SENDER', 'Bangladesh Bank'), ('RECEIVER', 'Federal Reserve Bank'), ('LOCATION', 'New York, USA'), ('PRIORITY', 'Urgent'), ('CURRENCY', 'USD')]):
  y = 242 + j * 135; d.line((60, y, 840, y), fill='#807f7b', width=2)
  write(76, y + 35, a, 25, '#685f51'); write(76, y + 88, b, 48)
 d.rectangle([79, 947, 821, 1108], outline='#9b1320', width=7)
 write(117, 1022, 'WIRE TRANSFER', 82, '#9b1320', 'FRAHV.TTF')
 write(76, 1152, 'ILLUSTRATION    /    FINANCIAL MESSAGING', 23)
 return make(paper)

def sky(f, p=0):
 black(f, .60)
 dust(f, .68 + p * .55, .60, -.42 * p, .18 * p)
 glow(T(.8, 1.16, 0) @ R(0, 0, -44), 13., 1.7, 'b2c4ff', .062)

def track(m, p=(0, 0, 0)):
 xx, yy, zz, _ = m @ np.array([*p, 1.])
 return xx * 9. / max(0.2, 9. - zz), yy * 9. / max(0.2, 9. - zz)

def lenshit(f, m, p, t, color='fff6d7', size=1.):
 x, y = track(m, p)
 flare(x, y, size, peak(f, t, 4.) * .90, color, 12 + f * .17)

def streak(f, x, y, ang, r, a=1., col='ffeed6'):
 m = T(x, y, 0) @ R(0, 0, ang)
 card(m @ T(-r * .42, 0, 0), r, r * .078, '', col, 19, a)
 glow(m @ T(-.064, 0, 0), .48, .13, col, .60 * a)
 glow(m, .14, .082, 'ffffff', a)

def sheet(m, t, w, h, bend, news=False):
 card(m, w, h, t, 'fffdfa', 15 if news else 14, bend=bend)

def shade(m, w, h, a=.78):
 soft(m @ T(.04, -.14, -.18), w * 1.95, h * 1.82, '0a070a', a)
 soft(m @ T(-.11, -.08, -.12), w * 1.62, h * 1.56, '110707', a * .65)

def desk_bg(f, zoom, pan, tilt, spin, rack=0., alpha=1.0):
 cam((pan, tilt, 9.), (.0, .05, 0.), spin, 1.875 * zoom)
 layer3d('desk.png', z_plane=-0.4, alpha=alpha, dof=rack, kind_id=10, tint='f0ece8')

def geographic(lon, lat):
 a = radians(lon); b = radians(lat)
 return np.array([sin(a) * cos(b), sin(b), cos(a) * cos(b)])

origin = geographic(-74, 40.7)
dest = geographic(121, 14.6)

def path(t):
 d = np.arccos(origin @ dest)
 return (np.sin((1. - t) * d) * origin + np.sin(t * d) * dest) / np.sin(d)
