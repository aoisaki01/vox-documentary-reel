# Generic 3D Diorama Helpers (v5.0 — Pure Reusable Utilities, ZERO Topic/Brand Hardcoding!)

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

def geographic(lon, lat):
 a = radians(lon); b = radians(lat)
 return np.array([sin(a) * cos(b), sin(b), cos(a) * cos(b)])

def geodesic_path(origin_xyz, dest_xyz, t):
 d = np.arccos(np.clip(origin_xyz @ dest_xyz, -1.0, 1.0))
 if d < 1e-5: return origin_xyz
 return (np.sin((1. - t) * d) * origin_xyz + np.sin(t * d) * dest_xyz) / np.sin(d)
