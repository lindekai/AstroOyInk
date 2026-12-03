#!/usr/bin/env python3
"""AstroOyInk Instagram-Reel: 1080x1920, 30 fps, 31 s, stumm. Aufruf ueber tools/promo/build_promo.sh.
Aufruf: python3 make_reel.py <asset-dir> <out.mp4> [--frames a,b,c  → nur Standbilder]
       python3 make_reel.py <asset-dir> <out.png> --photo-cover   → Reel-Cover mit echtem Foto
Als Modul (make_story, make_carousel): die Aufrufer haben den Asset-Ordner ebenfalls als
1. Argument, die Assets werden beim Import aus sys.argv[1] geladen.
"""
import math, random, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

A = sys.argv[1]
PHOTOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "photos")

W, H, FPS = 1080, 1920, 30
DUR = 31.0
BG0, BG1 = (8, 11, 24), (20, 27, 51)
WHITE, SUB, RED, RED2 = (241, 243, 248), (154, 164, 192), (255, 90, 95), (200, 16, 46)
PAPER = (236, 235, 228)

AV = "/System/Library/Fonts/Avenir Next.ttc"
_fc = {}
def font(size, w="bold"):
    idx = {"bold": 0, "demi": 2, "medium": 5, "regular": 7, "heavy": 8}[w]
    k = (size, idx)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(AV, size, index=idx)
    return _fc[k]

# ---------------------------------------------------------------- Assets
WEATHER = Image.open(os.path.join(A, "weather-clear.png")).convert("RGB")   # 1600x960
SESSION = Image.open(os.path.join(A, "session.png")).convert("RGB")
BB = Image.open(os.path.join(A, "breadboard.png")).convert("RGB")
BB = BB.crop((140, 108, 2106, 734))
CASE_DESK = Image.open(os.path.join(A, "case_desk.png")).convert("RGBA")
CASE_WALL = Image.open(os.path.join(A, "case_wall.png")).convert("RGBA")
# Echtes Foto (tools/promo/photos): Geraet + Sockel als 4:3-Ausschnitt des 2576x1932-Fotos
PHOTO = Image.open(os.path.join(PHOTOS, "photo_desk_front.jpg")).convert("RGB").crop((230, 250, 2230, 1750))
_case_cache = {}
def case_img(which, w):
    k = (which, w)
    if k not in _case_cache:
        src = CASE_DESK if which == "desk" else CASE_WALL
        _case_cache[k] = src.resize((w, int(src.height * w / src.width)), Image.LANCZOS)
    return _case_cache[k]

_glow = Image.new("L", (1200, 1200), 0)
ImageDraw.Draw(_glow).ellipse([200, 200, 1000, 1000], fill=110)
GLOW = _glow.filter(ImageFilter.GaussianBlur(140))
SW, SH = WEATHER.size
S = SW / 800.0   # Vorschau-Skalierung (Koordinaten unten in 800x480)

def red_mask(img):
    """Maske der roten Pixel (3. Farbe des Panels)."""
    r, g, b = img.split()
    m = ImageChops.subtract(r, g)
    return m.point(lambda v: 255 if v > 60 else 0)

def bw_only(img):
    """Bild ohne Rot (rote Pixel → Papier) – Zwischenstand beim 3-Farb-Refresh."""
    out = img.copy()
    out.paste(Image.new("RGB", img.size, PAPER), mask=red_mask(img))
    return out

WEATHER_BW, SESSION_BW = bw_only(WEATHER), bw_only(SESSION)
BLANK = Image.new("RGB", (SW, SH), PAPER)
BLACK = Image.new("RGB", (SW, SH), (27, 27, 27))
REDF = Image.new("RGB", (SW, SH), (190, 30, 45))

def inverted(img):
    from PIL import ImageOps
    return ImageOps.invert(img)

def eink_refresh(old, new, new_bw, t):
    """Typischer 3-Farb-E-Paper-Refresh, t in 0..1 (≈1,6 s)."""
    seq = [(0.10, inverted(old)), (0.22, BLACK), (0.34, BLANK), (0.44, BLACK),
           (0.56, REDF), (0.66, BLANK), (0.74, inverted(new_bw)), (0.86, new_bw)]
    for end, img in seq:
        if t < end:
            return img
    # Rot erscheint zuletzt und langsam
    k = min(1.0, (t - 0.86) / 0.14)
    return Image.blend(new_bw, new, k)

# ---------------------------------------------------------------- Helpers
def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)

def seg(t, a, b):
    return ease((t - a) / (b - a)) if b > a else float(t >= a)

def lerp(a, b, k):
    return a + (b - a) * k

rnd = random.Random(7)
STARS = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.choice([1, 1, 1.5, 2, 2.5]), rnd.uniform(0, 6.28), rnd.uniform(0.3, 1))
         for _ in range(260)]

def background(t, dark=0.0):
    img = Image.new("RGB", (W, H), BG0)
    d = ImageDraw.Draw(img)
    # vertikaler Verlauf (heller in der Mitte)
    for y in range(0, H, 8):
        k = 1 - abs(y - H * 0.55) / (H * 0.55)
        k = max(0, k) * (1 - dark)
        c = tuple(int(lerp(BG0[i], BG1[i], k)) for i in range(3))
        d.rectangle([0, y, W, y + 8], fill=c)
    for (x, y, r, ph, br) in STARS:
        a = br * (0.55 + 0.45 * math.sin(t * 2.2 + ph))
        c = tuple(int(lerp(BG0[i], 233, a)) for i in range(3))
        y2 = (y - t * 6) % H   # ganz leichte Drift
        d.ellipse([x - r, y2 - r, x + r, y2 + r], fill=c)
    return img

def rounded(size, r, fill):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], r, fill=255)
    return m

_card_cache = {}
def card(img, src, w, top, r=26, alpha=1.0):
    """src als abgerundete Karte der Breite w, horizontal zentriert. Gibt die Hoehe zurueck."""
    k = (id(src), w, r)
    if k not in _card_cache:
        h = int(w * src.height / src.width)
        _card_cache[k] = (src.resize((w, h), Image.LANCZOS), rounded((w, h), r, 255))
    im, m = _card_cache[k]
    img.paste(im, ((W - w) // 2, int(top)), m if alpha >= 1 else m.point(lambda v: int(v * alpha)))
    return im.height

SHADOW_CACHE = {}
def device(frame, screen, cx, cy, sw, zoom=None, alpha=1.0):
    """Geraet mit Rahmen. Ohne zoom: Panelbreite sw, Mitte (cx, cy).
    Mit zoom=(x0,y0,x1,y1) in 800x480: Kamera faehrt so nah heran, dass dieser
    Ausschnitt sw breit ist und seine Mitte auf (cx, cy) liegt – der Rahmen
    bleibt sichtbar bzw. laeuft aus dem Bild.
    Rueckgabe: (Panel→Frame-Abbildung, Bounding-Box des Ausschnitts)."""
    if zoom is None:
        zoom = (0, 0, 800, 480)
    zx0, zy0, zx1, zy1 = zoom
    k = sw / (zx1 - zx0)                          # Frame-Pixel je Panel-Einheit
    ox = cx - (zx0 + zx1) / 2 * k                 # Frame-Position Panel (0,0)
    oy = cy - (zy0 + zy1) / 2 * k
    pw, ph = 800 * k, 480 * k
    bez = 0.045 * 800 * 0.94 * k                  # Rahmenbreite skaliert mit
    chin = bez * 0.6
    L, T, R, B = ox - bez, oy - bez, ox + pw + bez, oy + ph + bez + chin
    full = (zx1 - zx0) > 760
    if full:
        key = (int(R - L), int(B - T))
        if key not in SHADOW_CACHE:
            sm = Image.new("L", (key[0] + 160, key[1] + 160), 0)
            ImageDraw.Draw(sm).rounded_rectangle([80, 100, 80 + key[0], 100 + key[1]], 34, fill=170)
            SHADOW_CACHE[key] = sm.filter(ImageFilter.GaussianBlur(36))
        sm = SHADOW_CACHE[key]
        if alpha < 1:
            sm = sm.point(lambda v: int(v * alpha))
        frame.paste((0, 0, 0), (int(L) - 80, int(T) - 80), sm)
    # Rahmen (auf eigene Ebene, damit alpha geht)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    rr = 30 * k / (sw / 800 * 1.0) if full else 30 * k / 1.2
    ld.rounded_rectangle([L, T, R, B], max(12, min(rr, 120)), fill=(30, 32, 38, 255),
                         outline=(62, 66, 76, 255), width=max(3, int(k / 1.2 * 3)))
    # sichtbarer Teil des Panels
    vx0, vy0 = max(0.0, (0 - ox) / k), max(0.0, (0 - oy) / k)
    vx1, vy1 = min(800.0, (W - ox) / k), min(480.0, (H - oy) / k)
    if vx1 > vx0 and vy1 > vy0:
        crop = screen.crop((int(vx0 * S), int(vy0 * S), int(math.ceil(vx1 * S)), int(math.ceil(vy1 * S))))
        tw, th = int(round((vx1 - vx0) * k)), int(round((vy1 - vy0) * k))
        crop = crop.resize((max(1, tw), max(1, th)), Image.LANCZOS)
        layer.paste(crop.convert("RGBA"), (int(round(ox + vx0 * k)), int(round(oy + vy0 * k))))
    if alpha < 1:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    frame.paste(layer, (0, 0), layer)
    pos = lambda px, py: (ox + px * k, oy + py * k)
    p0, p1 = pos(zx0, zy0), pos(zx1, zy1)
    return pos, (p0[0], p0[1], p1[0], min(p1[1], B))


def text_block(d, lines, y, size, color, w="bold", alpha=1.0, spacing=1.18, center=True, x=None):
    f = font(size, w)
    c = tuple(int(lerp(BG0[i], color[i], alpha)) for i in range(3))
    for ln in lines:
        tw = d.textlength(ln, font=f)
        xx = (W - tw) / 2 if center else x
        d.text((xx, y), ln, font=f, fill=c)
        y += int(size * spacing)
    return y

def rich_line(d, parts, y, size, w="heavy", alpha=1.0):
    """parts = [(text, color)], zentriert."""
    f = font(size, w)
    total = sum(d.textlength(p, font=f) for p, _ in parts)
    x = (W - total) / 2
    for p, col in parts:
        c = tuple(int(lerp(BG0[i], col[i], alpha)) for i in range(3))
        d.text((x, y), p, font=f, fill=c)
        x += d.textlength(p, font=f)

def logo(d, y, size, alpha=1.0):
    rich_line(d, [("Astro", WHITE), ("Oy", RED), ("Ink", WHITE)], y, size, "heavy", alpha)

def eyebrow(d, text, y):
    """Rote Dachzeile in Sperrsatz (Story, Karussell)."""
    f = font(30, "demi")
    x = (W - d.textlength(text, font=f) - len(text) * 4) / 2
    for ch in text:                       # Sperrsatz von Hand
        d.text((x, y), ch, font=f, fill=RED)
        x += d.textlength(ch, font=f) + 4

def pills(d, labels, y, gap, size):
    for i, lab in enumerate(labels):
        pill(d, W / 2, y + i * gap, lab, 1.0, size=size)

def case_glow(img, which, cx, cy, w):
    """Gehaeuse freigestellt mit Lichtkegel dahinter. Gibt die Unterkante zurueck."""
    im = case_img(which, w)
    img.paste((70, 86, 140), (int(cx - 600), int(cy - 600)), GLOW)
    img.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)
    return cy + im.height / 2

def pill(d, cx, y, label, alpha=1.0, accent=RED, size=38):
    """Pill mit echter Transparenz (eigene Ebene), kein dunkler Fleck beim Einblenden."""
    if alpha <= 0.01:
        return
    f = font(size, "demi")
    tw = d.textlength(label, font=f)
    pw, ph = int(tw + 92), size + 40
    lay = Image.new("RGBA", (pw + 4, ph + 4), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle([0, 0, pw, ph], ph / 2, fill=(22, 28, 52, 255), outline=(64, 76, 120, 255), width=2)
    ld.ellipse([30, ph / 2 - 9, 48, ph / 2 + 9], fill=tuple(accent) + (255,))
    ld.text((64, (ph - size) / 2 - size * 0.12), label, font=f, fill=WHITE + (255,))
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * alpha)))
    base = d._image
    base.paste(lay, (int(cx - pw / 2), int(y)), lay)

def headline(d, t, items, y=300):
    """items = [(t0, t1, lines, size, color, weight)] – Ein-/Ausblenden mit leichtem Hub."""
    for (t0, t1, lines, size, col, w) in items:
        if t0 - 0.01 <= t <= t1:
            a = min(seg(t, t0, t0 + 0.35), 1 - seg(t, t1 - 0.3, t1))
            dy = int((1 - seg(t, t0, t0 + 0.35)) * 30)
            text_block(d, lines, y + dy, size, col, w, a)

# ---------------------------------------------------------------- Kamera-Fahrten
FULL = (0, 0, 800, 480)
def zbox(x0, y0, x1, y1, pad=14, aspect=800 / 480):
    """Ausschnitt um eine Box mit Display-Seitenverhaeltnis."""
    x0, y0, x1, y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
    w, h = x1 - x0, y1 - y0
    if w / h < aspect:
        nw = h * aspect; x0 -= (nw - w) / 2; x1 = x0 + nw
    else:
        nh = w / aspect; y0 -= (nh - h) / 2; y1 = y0 + nh
    dx = max(0, -x0) - max(0, x1 - 800); dy = max(0, -y0) - max(0, y1 - 480)
    return (x0 + dx, y0 + dy, x1 + dx, y1 + dy)

def zlerp(a, b, k):
    return tuple(lerp(a[i], b[i], k) for i in range(4))

# Regionen (800x480-Koordinaten der EN-Vorschau)
R_TONIGHT = (258, 30, 542, 160)
R_CHART   = (4, 165, 796, 272)
R_TABLE   = (4, 276, 796, 344)
R_SEQ     = (4, 30, 796, 126)
R_CAM     = (4, 130, 268, 236)
R_GUIDE   = (270, 130, 530, 236)
R_MOUNT   = (532, 130, 796, 236)

WEATHER_SHOTS = [  # (t0, t1, region, label)
    (3.6, 5.0, R_TONIGHT, "Rates YOUR night window"),
    (5.0, 6.5, R_CHART, "Clouds, seeing & transparency"),
    (6.5, 8.0, R_TABLE, "Moon altitude, hour by hour"),
]
SESSION_SHOTS = [
    (11.9, 13.2, R_CAM, "HFR of the latest sub"),
    (13.2, 14.5, R_GUIDE, "Guiding RMS at a glance"),
    (14.5, 15.8, R_MOUNT, "Countdown to meridian flip"),
]

CLIP_T, CLIP_B = 600, 1420          # Kamerafenster (Ueberschrift oben, Label unten frei)
FULLV = (400.0, 240.0, 940 / 800)   # (Panel-Mitte x, y, Pixel je Einheit)

def view_for(reg):
    rw, rh = reg[2] - reg[0], reg[3] - reg[1]
    return ((reg[0] + reg[2]) / 2, (reg[1] + reg[3]) / 2, min(960 / rw, 700 / rh, 3.2))

def vlerp(a, b, k):
    return (lerp(a[0], b[0], k), lerp(a[1], b[1], k), math.exp(lerp(math.log(a[2]), math.log(b[2]), k)))

def camera(t, shots, t_in=None, t_out=None):
    """Kamera zur Zeit t: Vollbild → Shots → Vollbild."""
    if t < shots[0][0] or t > shots[-1][1] + 0.5:
        return FULLV, None, 0
    for i, (a, b, reg, lab) in enumerate(shots):
        if a <= t < b:
            prev = FULLV if i == 0 else view_for(shots[i - 1][2])
            k = seg(t, a, a + 0.5)
            la = min(seg(t, a + 0.35, a + 0.6), 1 - seg(t, b - 0.2, b))
            return vlerp(prev, view_for(reg), k), (reg, lab), la
    k = seg(t, shots[-1][1], shots[-1][1] + 0.5)
    return vlerp(view_for(shots[-1][2]), FULLV, k), None, 0

_band = Image.new("L", (W, H), 0)
for y in range(CLIP_T, CLIP_B):
    e = min(y - CLIP_T, CLIP_B - y)
    ImageDraw.Draw(_band).line([(0, y), (W, y)], fill=int(255 * min(1.0, e / 50)))
BAND = _band

def device_view(frame, screen, v, cy=None, alpha=1.0):
    """Geraet durch das Kamerafenster: Panelpunkt (v[0], v[1]) liegt auf Fenstermitte."""
    cy = cy or (CLIP_T + CLIP_B) / 2
    tmp = frame.copy()
    k = v[2]
    pos, _ = device(tmp, screen, W / 2, cy, 1000, (v[0] - 500 / k, v[1] - 1, v[0] + 500 / k, v[1] + 1))
    frame.paste(tmp, (0, 0), BAND if alpha >= 1 else BAND.point(lambda x: int(x * alpha)))
    return pos


# ---------------------------------------------------------------- Frame
DEV_W = 940         # Panelbreite im Vollbild
DEV_CY = 1010

CASE_T0, CASE_LEN = 16.45, 4.0

def case_scene(img, d, t):
    """Die zwei 3D-Druck-Gehaeuse nacheinander, mit Lichtkegel hinter dem Objekt."""
    t0 = CASE_T0
    a_all = min(seg(t, t0 + 0.05, t0 + 0.45), 1 - seg(t, t0 + CASE_LEN - 0.35, t0 + CASE_LEN))
    text_block(d, ["Print a case for it."], 300 + int((1 - seg(t, t0 + 0.05, t0 + 0.45)) * 30), 74, WHITE, "heavy", a_all)
    shots = [("desk", t0 + 0.15, t0 + 2.15, "Desk stand · 15° tilt, battery in the base"),
             ("wall", t0 + 1.95, t0 + 3.95, "Wall frame · flat as a picture frame")]
    for which, s0, s1, label in shots:
        if not (s0 <= t <= s1):
            continue
        k_in, k_out = seg(t, s0, s0 + 0.45), seg(t, s1 - 0.4, s1)
        a = min(k_in, 1 - k_out)
        if a <= 0:
            continue
        w = 900 if which == "desk" else 940
        im = case_img(which, w)
        drift = (t - s0) * 14                       # langsames Hineinschweben
        dx = (1 - k_in) * (-140 if which == "desk" else 140) + k_out * (140 if which == "desk" else -140)
        cx, cy = W / 2 + dx, 1000 - drift * 0.4
        # Lichtkegel, damit das dunkle Gehaeuse vom Nachthimmel abhebt
        g = GLOW.point(lambda v: int(v * a))
        img.paste((70, 86, 140), (int(W / 2 - 600), int(cy - 600)), g)
        al = im.getchannel("A").point(lambda v: int(v * a))
        img.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), al)
        pill(d, W / 2, CLIP_B + 30, label, a, size=36)


PHOTO_T0, PHOTO_LEN = CASE_T0 + CASE_LEN, 3.2
INSERT_LEN = CASE_LEN + PHOTO_LEN     # nachtraeglich eingeschobene Szenen vor Hardware + CTA
PHOTO_W, PHOTO_H = 1000, 750
PHOTO_ZOOM = 0.07                     # 7 % Zoom ueber die Szene
# Einmal vorskaliert, gross genug fuer den vollen Zoom ohne Hochskalieren
PHOTO_KB = PHOTO.resize((int(PHOTO_W * (1 + PHOTO_ZOOM)), int(PHOTO_H * (1 + PHOTO_ZOOM))), Image.LANCZOS)
PHOTO_MASK = rounded((PHOTO_W, PHOTO_H), 28, 255)

def photo_scene(img, d, t):
    """Echtes Foto vom Schreibtisch, langsame Ken-Burns-Fahrt."""
    t0 = PHOTO_T0
    p = (t - t0) / PHOTO_LEN
    fade_in = seg(t, t0 + 0.05, t0 + 0.45)
    a = min(fade_in, 1 - seg(t, t0 + PHOTO_LEN - 0.35, t0 + PHOTO_LEN))
    text_block(d, ["Printed. Flashed.", "On my desk."], 300 + int((1 - fade_in) * 30), 74, WHITE, "heavy", a)
    if a <= 0:
        return
    sw, sh = PHOTO_KB.size
    z = 1.0 + PHOTO_ZOOM * p
    cw, ch = sw / z, sh / z
    cx, cy = sw / 2, sh / 2 + 40 * p * sw / PHOTO.width   # 40 px (Originalfoto) nach unten
    im = PHOTO_KB.resize((PHOTO_W, PHOTO_H), Image.BICUBIC,
                         box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))
    top = int(560 + (1 - seg(t, t0, t0 + 0.5)) * 50)
    img.paste(im, ((W - PHOTO_W) // 2, top), PHOTO_MASK.point(lambda v: int(v * a)))
    pill(d, W / 2, top + PHOTO_H + 50, "Real photo · German UI, English built in", a, size=34)


def photo_cover():
    """Alternatives Reel-Cover mit echtem Foto (1080x1920). Instagram zeigt im Profilraster
    nur die Mitte 1080x1440 (y 240…1680) – alles Wichtige liegt dort."""
    img = background(0.3, 0.15)
    d = ImageDraw.Draw(img)
    text_block(d, ["Is tonight worth", "setting up the scope?"], 330, 76, WHITE, "heavy")
    card(img, PHOTO, 1000, 600, 28)
    logo(d, 1420, 100)
    return img


def frame_at(t):
    dark = seg(t, 8.4, 9.6) * 0.6 * (1 - seg(t, 16.2, 17.0))
    img = background(t, dark)
    d = ImageDraw.Draw(img)
    if CASE_T0 <= t < CASE_T0 + CASE_LEN:
        case_scene(img, d, t)
        return img
    if PHOTO_T0 <= t < PHOTO_T0 + PHOTO_LEN:
        photo_scene(img, d, t)
        return img
    if t >= PHOTO_T0 + PHOTO_LEN:
        t -= INSERT_LEN             # Hardware- und Abschluss-Szene wie vorher, nur spaeter

    # ---- Bildschirminhalt + Refresh
    if t < 0.5:
        screen = BLANK
    elif t < 2.1:
        screen = eink_refresh(BLANK, WEATHER, WEATHER_BW, (t - 0.5) / 1.6)
    elif t < 9.7:
        screen = WEATHER
    elif t < 11.3:
        screen = eink_refresh(WEATHER, SESSION, SESSION_BW, (t - 9.7) / 1.6)
    else:
        screen = SESSION

    # ---- Szenen 1–4: Geraet gross
    if t < 16.45:
        if t < 9.0:
            zoom, focus, la = camera(t, WEATHER_SHOTS, 3.6, 8.5)
        else:
            zoom, focus, la = camera(t, SESSION_SHOTS, 11.9, 16.3)
        pos = device_view(img, screen, zoom, alpha=1 - seg(t, 15.9, 16.4))
        if focus and la > 0:
            reg, lab = focus
            p0, p1 = pos(reg[0], reg[1]), pos(reg[2], reg[3])
            col = tuple(int(lerp(PAPER[i], RED2[i], la)) for i in range(3))
            hl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(hl).rounded_rectangle([p0[0] - 6, p0[1] - 6, p1[0] + 6, p1[1] + 6], 14,
                                                 outline=col + (255,), width=7)
            hl.putalpha(ImageChops.multiply(hl.getchannel("A"), BAND))
            img.paste(hl, (0, 0), hl)
            pill(d, W / 2, CLIP_B + 30, lab, la)

        headline(d, t, [
            (0.0, 2.6, ["Is tonight worth", "setting up the scope?"], 74, WHITE, "heavy"),
            (2.6, 8.6, ["My wall already knows."], 70, WHITE, "heavy"),
            (8.6, 11.4, ["Later that night,", "N.I.N.A. starts imaging…"], 74, WHITE, "heavy"),
            (11.4, 16.2, ["…and it flips to live", "telemetry. By itself."], 70, WHITE, "heavy"),
        ])
        if 8.8 <= t <= 11.2:
            a = min(seg(t, 8.8, 9.1), 1 - seg(t, 10.9, 11.2))
            blink = 0.6 + 0.4 * math.sin(t * 9)
            pill(d, W / 2, CLIP_B + 30, "SEQUENCE RUNNING", a, accent=tuple(int(c * blink) for c in RED))
        if t < 1.4:
            a = 1 - seg(t, 1.0, 1.4)
            text_block(d, ["E-ink · 3 colors · ESP32"], CLIP_B + 40, 36, SUB, "demi", a)

    # ---- Szene 5: Hardware / Open Source
    if 16.45 <= t < 20.8:
        a = min(seg(t, 16.5, 17.0), 1 - seg(t, 20.4, 20.8))
        text_block(d, ["Build it yourself."], 300 + int((1 - seg(t, 16.4, 16.9)) * 30), 74, WHITE, "heavy", a)
        ky = 470 + int((1 - seg(t, 16.5, 17.1)) * 60)
        ch = card(img, BB, 1040, ky, 24, a)            # Steckbrett-Karte
        chips = ["ESP32 + Waveshare 7.5\" 3-color e-paper", "Deep sleep · runs on a LiPo",
                 "3D-printable case, no glue", "Arduino IDE · N.I.N.A. API"]
        for i, c in enumerate(chips):
            t0 = 17.1 + i * 0.45
            ca = min(seg(t, t0, t0 + 0.35), 1 - seg(t, 20.4, 20.8))
            if ca > 0:
                pill(d, W / 2, ky + ch + 60 + i * 112 + int((1 - seg(t, t0, t0 + 0.35)) * 20), c, ca, size=36)

    # ---- Szene 6: CTA
    if t >= 20.6:
        a = seg(t, 20.6, 21.1)
        pos, box = device(img, WEATHER, W / 2, 760, 700, alpha=a)
        logo(d, 1180, 112, a)
        b = seg(t, 21.2, 21.6)
        text_block(d, ["Free & open source · MIT"], 1340, 44, SUB, "demi", b)
        c = seg(t, 21.7, 22.1)
        text_block(d, ["github.com/lindekai/AstroOyInk"], 1420, 44, WHITE, "bold", c)
        e = seg(t, 22.2, 22.6)
        if e > 0:
            pill(d, W / 2, 1520, "Link in bio", e, size=40)
        text_block(d, ["Clear skies!"], 330, 60, SUB, "demi", seg(t, 20.8, 21.3))

    return img


def main():
    OUT = sys.argv[2]
    if sys.argv[3:4] == ["--photo-cover"]:
        photo_cover().save(OUT)
        print("ok", OUT)
        return
    if sys.argv[3:4] == ["--frames"]:
        for s in (float(x) for x in sys.argv[4].split(",")):
            p = OUT.replace(".mp4", f"_{s:05.1f}.png")
            frame_at(s).save(p)
            print(p)
        return
    n = int(DUR * FPS)
    ff = subprocess.Popen([
        "ffmpeg", "-loglevel", "error", "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
        "-shortest", "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-profile:v", "high",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", OUT],
        stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(frame_at(i / FPS).tobytes())
        if i % 60 == 0:
            print(f"{i}/{n}", flush=True)
    ff.stdin.close()
    ff.wait()
    print("ok", OUT)


if __name__ == "__main__":
    main()
