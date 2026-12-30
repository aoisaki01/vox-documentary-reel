import numpy as np, moderngl as gl, math, sys, os, subprocess, time
from pathlib import Path
from math import cos, sin, radians, pi, exp
from functools import lru_cache
from PIL import Image, ImageFont, ImageDraw

# Locate shaders in ./src/ or next to studio.py without altering working directory
_ENGINE_DIR = Path(__file__).resolve().parent

quick = 'qa' in sys.argv
W, H = (360, 640) if quick else (1080, 1920)
G = gl.create_standalone_context()
print(G.info['GL_RENDERER'], flush=True)

def shader(file):
    for cand in [Path('src') / file, _ENGINE_DIR / file]:
        if cand.exists():
            return cand.read_text(encoding='utf-8-sig')
    raise FileNotFoundError(f"Shader/module not found: {file}")

A = G.program(vertex_shader=shader('scene.vert'), fragment_shader=shader('scene.frag'))
B = G.program(vertex_shader="""#version 330
in vec2 a;out vec2 v;void main(){v=a*.5+.5;gl_Position=vec4(a,0.,1.);}""", fragment_shader=shader('post.frag'))

def buf(a): return G.buffer(np.array(a, 'f4').tobytes())
post = G.simple_vertex_array(B, buf([[-1, -1], [3, -1], [-1, 3]]), 'a')
ms = G.simple_framebuffer((W, H), samples=4)
tx = G.texture((W, H), 4); tx.repeat_x = False; tx.repeat_y = False
res = G.framebuffer(tx, G.depth_renderbuffer((W, H)))
out = G.simple_framebuffer((W, H))
G.blend_func = gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA
G.depth_func = '<='

def vec(*a): return np.array(a, dtype=float)
def unit(v):
    n = np.linalg.norm(v)
    return v / n if n > 1e-8 else v

I = np.eye(4)
def T(x=0, y=0, z=0):
    m = I.copy(); m[:3, 3] = (x, y, z); return m
def S(x, y=None, z=None):
    return np.diag([x, x if y is None else y, x if z is None else z, 1.])
def R(a=0, b=0, c=0):
    m = I.copy()
    for theta, i, j in ((c, 0, 1), (b, 2, 0), (a, 1, 2)):
        if theta:
            q = I.copy(); v = radians(theta)
            q[i, i] = q[j, j] = cos(v); q[i, j] = -sin(v); q[j, i] = sin(v)
            m = m @ q
    return m

def matrix(p, m): p.write(np.array(m.T, 'f4').tobytes())

CAM_EYE = np.array([0., 0., 9.])
CAM_LENS = 1.875
def cam(eye=(0, 0, 9), target=(0, 0, 0), roll=0, lens=1.875):
    global CP, CAM_EYE, CAM_LENS
    CAM_EYE = np.array(eye, dtype=float); CAM_LENS = float(lens)
    e = CAM_EYE
    z = unit(e - np.array(target, dtype=float))
    up = np.array([0., 1., 0.])
    if abs(np.dot(z, up)) > 0.995: up = np.array([0., 0., -1.])
    x = unit(np.cross(up, z)); y = np.cross(z, x)
    v = I.copy(); v[:3, :3] = [x, y, z]
    CP = R(0, 0, roll) @ v @ T(*(-e))
    P = np.array([[lens * H / W, 0, 0, 0], [0, lens, 0, 0], [0, 0, -1.001, -.10005], [0, 0, -1, 0]])
    matrix(A['P'], P @ CP)
    A['eye'].value = tuple(e)

def mesh(arr, idx):
    return G.vertex_array(A, [(buf(arr), '3f 2f', 'a', 'st')], G.buffer(np.array(idx, 'i4').tobytes()))

def grid(xx, yy, fn):
    u, v = np.meshgrid(np.linspace(0, 1, xx + 1), np.linspace(0, 1, yy + 1))
    x, y, z = fn(u, v)
    a = np.stack((x, y, z, u, v), axis=-1)
    k = np.arange((xx + 1) * (yy + 1)).reshape(yy + 1, xx + 1)[:-1, :-1, None]
    return mesh(a, k + np.array([0, 1, xx + 1, 1, xx + 2, xx + 1]))

quad = grid(1, 1, lambda u, v: (u - .5, .5 - v, u * 0))
flex = grid(55, 80, lambda u, v: (u - .5, .5 - v, u * 0))
def spherefn(u, v):
    lat = (.5 - v) * pi; lon = (u - .5) * 2 * pi
    return np.cos(lat) * np.sin(lon), np.sin(lat), np.cos(lon) * np.cos(lat)
ball = grid(224, 130, spherefn)
ring = grid(84, 1, lambda u, v: (.5 * np.sin(2 * pi * u), .5 * np.cos(2 * pi * u), v - .5))
def circle(n=84):
    p = np.arange(n) * 2 * pi / n
    pts = [[0, 0, 0, .5, .5]] + [[.5 * sin(a), .5 * cos(a), 0, .5 + .5 * sin(a), .5 - .5 * cos(a)] for a in p]
    return mesh(pts, [[0, i + 1, (i + 1) % n + 1] for i in range(n)])
disc = circle()

def rgb(c):
    return tuple(i / 255 for i in bytes.fromhex(c)) if isinstance(c, str) else tuple(c)

def make(im):
    im = im.convert('RGBA')
    tex = G.texture(im.size, 4, im.tobytes())
    tex.build_mipmaps()
    tex.filter = gl.LINEAR_MIPMAP_LINEAR, gl.LINEAR
    tex.repeat_x = False; tex.repeat_y = False; tex.anisotropy = 4
    return tex

@lru_cache(None)
def texture(n):
    if not n: return make(Image.new('RGB', (2, 2), 'white'))
    for base in [Path('assets') / 'layers', Path('assets'), Path('../assets'), _ENGINE_DIR]:
        p = base / n
        if p.exists(): return make(Image.open(p))
    raise FileNotFoundError(f"Texture not found: {n}")

# Reference-exact DffBJweOo9e font families with safe Windows fallbacks
FONT_MAP = {
    'oblique': ('PragmaticaBlackObl.otf', 'NeueHaasGrotDisp-96BlackItalic-Trial.otf', 'FRAHVIT.TTF', 'arialbi.ttf'),
    'pill':    ('NeueHaasGrotDisp-95Black-Trial.otf', 'FRAHV.TTF', 'arialbd.ttf'),
    'heavy':   ('FRAHV.TTF', 'NeueHaasGrotDisp-95Black-Trial.otf', 'arialbd.ttf'),
    'heavyit': ('FRAHVIT.TTF', 'NeueHaasGrotDisp-96BlackItalic-Trial.otf', 'arialbi.ttf'),
    'retro':   ('COOPBL.TTF', 'FRAHV.TTF', 'arialbd.ttf'),
    'black':   ('NeueHaasGrotDisp-95Black-Trial.otf', 'FRAHV.TTF', 'arialbd.ttf'),
    'italic':  ('timesi.ttf', 'georgiai.ttf', 'ariali.ttf'),
    'georgia': ('georgiai.ttf', 'timesi.ttf', 'ariali.ttf'),
    'url':     ('arialbd.ttf', 'segoeuib.ttf', 'arial.ttf'),
    'mono':    ('consolab.ttf', 'courbd.ttf', 'arialbd.ttf'),
    'serif':   ('timesbd.ttf', 'georgiab.ttf', 'arialbd.ttf'),
    'plain':   ('Pragmatica Black Regular.ttf', 'FRAHV.TTF', 'arialbd.ttf'),
}

_FONT_WARNED = set()
def _resolve_font(face, size):
    cands = FONT_MAP.get(face, ('FRAHV.TTF', 'arialbd.ttf'))
    cands = cands if isinstance(cands, tuple) else (cands,)
    for idx, name in enumerate(cands):
        for root in (Path('C:/Windows/Fonts'), Path('/usr/share/fonts'), Path('/System/Library/Fonts')):
            p = root / name
            if p.exists():
                if idx > 0 and face not in _FONT_WARNED:
                    _FONT_WARNED.add(face)
                    print(f"[FONT_FALLBACK] face='{face}' using '{name}' (preferred '{cands[0]}' not installed)", flush=True)
                return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()

@lru_cache(256)
def glyph(text, face='heavy', track=0):
    f = _resolve_font(face, 148)
    if track == 0:
        l, t, r, b = f.getbbox(text)
        im = Image.new('RGBA', (max(4, r - l + 24), max(4, b - t + 16)), (255, 255, 255, 0))
        ImageDraw.Draw(im).text((12 - l, 8 - t), text, font=f, fill='white')
        return make(im)
    # FIXED v5.0: NEVER apply negative tracking onto space characters (prevents RSLAVALETTE / TENGAHMALAM word fusion!)
    widths = [max(int(f.getlength(ch)), 34 if ch == ' ' else 4) for ch in text]
    sp_track = [0 if (ch == ' ' and track < 0) else track for ch in text]
    total_w = sum(widths) + sum(sp_track[:-1]) + 28
    l, t, r, b = f.getbbox(text)
    h = max(4, b - t + 18)
    im = Image.new('RGBA', (max(4, total_w), h), (255, 255, 255, 0))
    dr = ImageDraw.Draw(im)
    cx = 14
    for ch, w, tr in zip(text, widths, sp_track):
        dr.text((cx, 8 - t), ch, font=f, fill='white')
        cx += w + tr
    return make(im)

def text_fit(m, st, h, max_w=4.15, c='ffffff', font='heavy', a=1.0, shadow=0.0, kind_id=24, track=0):
    """Aspect-ratio-locked typography renderer (v5.0 — PREVENTS 1.7x SPAGHETTI FONT STRETCHING!).
       Computes exact natural width from glyph pixel aspect ratio; if w > max_w, scales h down proportionally!
       Returns (actual_w, actual_h).
    """
    if a <= .002 or not st: return (0.0, 0.0)
    t = glyph(st, font, track)
    nat_aspect = float(t.size[0]) / max(1.0, float(t.size[1]))
    w = h * nat_aspect
    hh = h
    if w > max_w:
        scale_down = max_w / w
        w = max_w
        hh = h * scale_down
    if shadow > 0:
        card(m @ T(.022, -.052, -.018), w, hh, t, '080507', 0, shadow * a)
    card(m, w, hh, t, c, kind_id, a)
    return (w, hh)

def draw(obj, m, c='ffffff', k=0, t='', a=1, d=(0, 0, 0, 0)):
    if a <= .002: return
    matrix(A['M'], m)
    A['color'].value = (*rgb(c), min(a, 1.))
    A['kind'].value = int(k)
    A['deform'].value = d
    (texture(t) if isinstance(t, str) else t).use(0)
    obj.render()

def card(m, w, h, tex='', c='ffffff', k=0, a=1, bend=None):
    draw(quad if not bend else flex, m @ S(w, h, 1), c, k, tex, a, (*bend, 1) if bend else (0, 0, 0, 0))

def text(m, st, w, h, c='ffffff', font='heavy', a=1, shadow=0, kind_id=24, track=0):
    if a <= .002: return
    t = glyph(st, font, track)
    if shadow > 0:
        card(m @ T(.022, -.052, -.018), w, h, t, '080507', 0, shadow * a)
    card(m, w, h, t, c, kind_id, a)

def soft(m, w, h, c='000000', a=.87): card(m, w, h, '', c, 3, a)
def ease(t, a=0, b=1):
    x = min(1., max(0., (t - a) / max(1e-6, b - a)))
    return x * x * x * (x * (6. * x - 15.) + 10.)
def sm(t, a=0, b=1):
    x = min(1., max(0., (t - a) / max(1e-6, b - a)))
    return x * x * (3. - 2. * x)
def dec(t, a, b):
    x = min(1., max(0., (t - a) / max(1e-6, b - a)))
    return 1. - (1. - x) ** 3
def dec4(t, a, b):
    x = min(1., max(0., (t - a) / max(1e-6, b - a)))
    return 1. - (1. - x) ** 4
def spring_pop(t, a, b, over=0.07):
    x = min(1., max(0., (t - a) / max(1e-6, b - a)))
    if x <= 0.: return 0.
    if x >= 1.: return 1.
    return 1. - exp(-6.2 * x) * cos(x * pi * 1.45) * (1. - x) + over * sin(x * pi) * (1. - x)
def mix(a, b, t): return a + (b - a) * t
def peak(t, a, b): return exp(-((t - a) / b) ** 2)
def flat(): G.disable(gl.DEPTH_TEST)
def solid(): G.enable(gl.DEPTH_TEST)

OPT_PROFILE_DEFAULT = 1.0  # 0=clean_3d, 1=halftone_45 (default), 2=dotmatrix_6px, 3=crt_grille

def start(f):
    global blur, flash, grain, smear, redcast, fall, iris, opt_profile, rgb_split
    A['rack'].value = 0.
    ms.use(); ms.clear(.018, .022, .031, 1.)
    G.enable(gl.BLEND); flat(); cam(); A['strength'].value = 0.
    blur = .00045; flash = 0.; grain = .042; smear = 0.; redcast = 0.; fall = .90; iris = 0.
    opt_profile = OPT_PROFILE_DEFAULT; rgb_split = 0.
    A['bw'].value = 0.; A['focus'].value = 3.0; A['time'].value = float(f)
    if 'photo' in A: A['photo'].value = 1

def finish(f):
    flat(); G.disable(gl.BLEND); G.copy_framebuffer(res, ms); tx.build_mipmaps(0, 4); out.use(); tx.use(0)
    B['blur'].value = blur; B['flash'].value = flash; B['tm'].value = f; B['grain'].value = grain
    B['smear'].value = smear; B['red'].value = redcast; B['fall'].value = fall; B['iris'].value = iris
    if 'opt_profile' in B: B['opt_profile'].value = float(opt_profile)
    if 'rgb_split' in B: B['rgb_split'].value = float(rgb_split)
    post.render()
    return out.read(components=3, alignment=1)
