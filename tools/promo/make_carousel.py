#!/usr/bin/env python3
"""AstroOyInk Instagram-Feed-Beitrag: Karussell aus 6 Bildern 1080x1350 (4:5) im Look des Reels.
Aufruf: python3 make_carousel.py <asset-dir> <out-dir>
Slide 1 und 6 nutzen die echten Fotos (tools/promo/photos), der Rest die Projektgrafiken.
"""
import os, sys
from functools import partial
import make_reel as R          # laedt die Assets aus sys.argv[1]
from PIL import Image, ImageDraw

OUTDIR = sys.argv[2]
W, H = 1080, 1350
OFF = 285                     # Ausschnitt aus dem 1920er Reel-Hintergrund (Verlauf bleibt mittig)
os.makedirs(OUTDIR, exist_ok=True)
ANGLE = Image.open(os.path.join(R.PHOTOS, "photo_desk_angle.jpg")).convert("RGB")
eyebrow = partial(R.eyebrow, y=110)
pills = partial(R.pills, gap=92, size=34)


def base(seed_t=0.0):
    img = R.background(seed_t, 0.15).crop((0, OFF, W, OFF + H))
    return img, ImageDraw.Draw(img)


def save(img, d, n, name, total=6):
    """Seitenzahl unten rechts (ab Folie 2) und als JPEG speichern."""
    if n > 1:
        f = R.font(26, "demi")
        s = f"{n}/{total}"
        d.text((W - 60 - d.textlength(s, font=f), H - 64), s, font=f, fill=R.SUB)
    img.save(os.path.join(OUTDIR, f"post_{n}_{name}.jpg"), quality=94)


def dark_fade(img, y0, y1, top=True, strength=235):
    """Dunkler Verlauf ueber dem Foto, damit weisse Schrift lesbar bleibt."""
    m = Image.new("L", (W, y1 - y0), 0)
    md = ImageDraw.Draw(m)
    for y in range(y1 - y0):
        k = 1 - y / (y1 - y0) if top else y / (y1 - y0)
        md.line([(0, y), (W, y)], fill=int(strength * min(1, k * 1.4)))
    img.paste(R.BG0, (0, y0), m)


# 1 – Hook: echtes Foto, vollflaechig
x0, ah = 560, ANGLE.height                 # Geraet mittig im 4:5-Ausschnitt
crop = ANGLE.crop((x0, 0, x0 + ah * 4 // 5, ah)).resize((W, H), Image.LANCZOS)
PY = 250                                   # Foto nach unten versetzt, oben Platz fuer die Frage
img, _ = base(0.3)
img.paste(crop, (0, PY))                   # unten schneidet paste von selbst ab
dark_fade(img, PY, PY + 220, top=True)
dark_fade(img, H - 300, H, top=False, strength=200)
d = ImageDraw.Draw(img)
eyebrow(d, "NEW PROJECT · OPEN SOURCE", y=70)
R.text_block(d, ["Is tonight worth", "setting up the scope?"], 130, 74, R.WHITE, "heavy")
R.text_block(d, ["My desk already knows."], H - 110, 40, R.WHITE, "demi")
save(img, d, 1, "hook")

# 2 – Wetter
img, d = base(1.1)
eyebrow(d, "WHEN THE SCOPE SLEEPS")
R.text_block(d, ["Astro weather for", "your night window"], 165, 68, R.WHITE, "heavy")
R.device(img, R.WEATHER, W / 2, 640, 900)
pills(d, ["Night rating: GOOD / FAIR / POOR", "Clouds, seeing & transparency", "Moon altitude, hour by hour"],
      960)
save(img, d, 2, "weather")

# 3 – Session
img, d = base(2.3)
eyebrow(d, "WHEN N.I.N.A. IS IMAGING")
R.text_block(d, ["Live telemetry.", "Switches by itself."], 165, 68, R.WHITE, "heavy")
R.device(img, R.SESSION, W / 2, 640, 900)
pills(d, ["Target, sub count & progress", "HFR & guiding RMS", "Countdown to meridian flip"], 960)
save(img, d, 3, "session")

# 4 – Gehaeuse
img, d = base(3.1)
eyebrow(d, "3D-PRINTED, NO GLUE")
R.text_block(d, ["Desk or wall –", "your choice."], 165, 68, R.WHITE, "heavy")
R.case_glow(img, "desk", W / 2 - 50, 610, 540)
R.case_glow(img, "wall", W / 2 + 70, 905, 500)
pills(d, ["Desk stand · 15° tilt, battery in the base", "Wall frame · flat as a picture frame"], 1150)
save(img, d, 4, "cases")

# 5 – Selbstbau
img, d = base(3.7)
eyebrow(d, "DIY")
R.text_block(d, ["Build it yourself."], 165, 72, R.WHITE, "heavy")
ch = R.card(img, R.BB, 1000, 300, 24)
pills(d, ['ESP32 + Waveshare 7.5" 3-color e-paper', "Deep sleep · runs on a LiPo",
          "Optional BME280 indoor sensor", "Arduino IDE · no PlatformIO needed"], 300 + ch + 70)
save(img, d, 5, "build")

# 6 – CTA mit echtem Foto
img, d = base(4.9)
R.card(img, R.PHOTO, 860, 110)
R.logo(d, 800, 110)
R.text_block(d, ["Free & open source · MIT", "Docs in English & German"], 950, 40, R.SUB, "demi")
R.text_block(d, ["github.com/lindekai/AstroOyInk"], 1065, 42, R.WHITE, "bold")
R.pill(d, W / 2, 1150, "Save this for your next build", 1.0, size=34)
save(img, d, 6, "cta")

print("ok", OUTDIR)
