#!/usr/bin/env python3
"""AstroOyInk Instagram-Story: 5 Bilder 1080x1920 im Look des Reels.
Aufruf: python3 make_story.py <asset-dir> <out-dir>
Sichere Zone: oben 250 px (Profilzeile), unten 340 px (Antwortfeld) frei.
"""
import os, sys
from functools import partial
import make_reel as R          # laedt die Assets aus sys.argv[1]
from PIL import ImageDraw

OUTDIR = sys.argv[2]
W, H = R.W, R.H
os.makedirs(OUTDIR, exist_ok=True)
eyebrow = partial(R.eyebrow, y=290)
pills = partial(R.pills, gap=96, size=36)


def base(seed_t=0.0):
    img = R.background(seed_t, 0.15)
    return img, ImageDraw.Draw(img)


def arrow_down(d, cx, y, size=46, col=R.RED):
    d.line([(cx, y), (cx, y + size)], fill=col, width=7)
    d.line([(cx - 20, y + size - 20), (cx, y + size)], fill=col, width=7)
    d.line([(cx + 20, y + size - 20), (cx, y + size)], fill=col, width=7)


# 1 – Hook + Platz fuer Umfrage-Sticker
img, d = base(0.3)
eyebrow(d, "NEW PROJECT")
R.text_block(d, ["Is tonight worth", "setting up the scope?"], 350, 76, R.WHITE, "heavy")
R.card(img, R.PHOTO, 960, 560)            # echtes Foto (tools/promo/photos)
R.text_block(d, ["My desk already knows."], 1320, 52, R.SUB, "demi")
img.save(os.path.join(OUTDIR, "story_1_hook.png"))

# 2 – Tags: Wetter, Tischgehaeuse
img, d = base(1.1)
eyebrow(d, "BY DAY")
R.text_block(d, ["Astro weather for", "your night window"], 350, 72, R.WHITE, "heavy")
bottom = R.case_glow(img, "desk", W / 2, 935, 720)
pills(d, ["Cloud score: GOOD / FAIR / POOR", "Seeing & transparency", "Moon altitude, hour by hour"],
      bottom + 40)
img.save(os.path.join(OUTDIR, "story_2_weather.png"))

# 3 – Nachts: Session, Wandgehaeuse
img, d = base(2.3)
eyebrow(d, "BY NIGHT")
R.text_block(d, ["Live telemetry from", "your N.I.N.A. session"], 350, 72, R.WHITE, "heavy")
bottom = R.case_glow(img, "wall", W / 2, 935, 790)
pills(d, ["HFR & guiding RMS", "Countdown to meridian flip", "Switches modes by itself"], bottom + 40)
img.save(os.path.join(OUTDIR, "story_3_session.png"))

# 4 – Selbstbau
img, d = base(3.7)
eyebrow(d, "DIY")
R.text_block(d, ["Build it yourself."], 350, 76, R.WHITE, "heavy")
ch = R.card(img, R.BB, 1000, 500, 24)
pills(d, ['ESP32 + Waveshare 7.5" 3-color e-paper', "Deep sleep · runs on a LiPo",
          "Desk stand or wall frame, 3D-printed", "Arduino IDE · no PlatformIO needed"], 500 + ch + 60)
img.save(os.path.join(OUTDIR, "story_4_build.png"))

# 5 – CTA + Platz fuer Link-Sticker
img, d = base(4.9)
R.device(img, R.WEATHER, W / 2, 610, 640)
R.logo(d, 920, 118)
R.text_block(d, ["Free & open source · MIT", "Docs in English & German"], 1080, 42, R.SUB, "demi")
R.text_block(d, ["github.com/lindekai/AstroOyInk"], 1210, 44, R.WHITE, "bold")
arrow_down(d, W / 2, 1300)
img.save(os.path.join(OUTDIR, "story_5_link.png"))

print("ok", OUTDIR)
