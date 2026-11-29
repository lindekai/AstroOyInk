#!/usr/bin/env python3
"""AstroOyInk Instagram-Story: 5 Bilder 1080x1920 im Look des Reels.
Aufruf: python3 make_story.py <asset-dir> <out-dir>
Sichere Zone: oben 250 px (Profilzeile), unten 340 px (Antwortfeld) frei.
"""
import os, sys
ASSETS, OUTDIR = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], ASSETS, os.path.join(OUTDIR, "unused.mp4")]
import make_reel as R
from PIL import Image, ImageDraw

W, H = R.W, R.H
os.makedirs(OUTDIR, exist_ok=True)


def base(seed_t=0.0):
    img = R.background(seed_t, 0.15)
    return img, ImageDraw.Draw(img)


def eyebrow(d, text, y=290):
    f = R.font(30, "demi")
    tw = d.textlength(text, font=f) + len(text) * 4
    x = (W - tw) / 2
    for ch in text:                       # Sperrsatz von Hand
        d.text((x, y), ch, font=f, fill=R.RED)
        x += d.textlength(ch, font=f) + 4


def case(img, which, cx, cy, w):
    im = R.case_img(which, w)
    g = R.GLOW
    img.paste((70, 86, 140), (int(cx - 600), int(cy - 600)), g)
    img.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)
    return cy + im.height / 2


def arrow_down(d, cx, y, size=46, col=R.RED):
    d.line([(cx, y), (cx, y + size)], fill=col, width=7)
    d.line([(cx - 20, y + size - 20), (cx, y + size)], fill=col, width=7)
    d.line([(cx + 20, y + size - 20), (cx, y + size)], fill=col, width=7)


def pills(d, labels, y, gap=96, size=36):
    for i, lab in enumerate(labels):
        R.pill(d, W / 2, y + i * gap, lab, 1.0, size=size)


# 1 – Hook + Platz fuer Umfrage-Sticker
img, d = base(0.3)
eyebrow(d, "NEW PROJECT")
R.text_block(d, ["Is tonight worth", "setting up the scope?"], 350, 76, R.WHITE, "heavy")
R.device(img, R.WEATHER, W / 2, 900, 900)
R.text_block(d, ["My wall already knows."], 1260, 52, R.SUB, "demi")
img.save(os.path.join(OUTDIR, "story_1_hook.png"))

# 2 – Tags: Wetter, Tischgehaeuse
img, d = base(1.1)
eyebrow(d, "BY DAY")
R.text_block(d, ["Astro weather for", "your night window"], 350, 72, R.WHITE, "heavy")
bottom = case(img, "desk", W / 2, 935, 720)
pills(d, ["Cloud score: GOOD / FAIR / POOR", "Seeing & transparency", "Moon altitude, hour by hour"],
      bottom + 40)
img.save(os.path.join(OUTDIR, "story_2_weather.png"))

# 3 – Nachts: Session, Wandgehaeuse
img, d = base(2.3)
eyebrow(d, "BY NIGHT")
R.text_block(d, ["Live telemetry from", "your N.I.N.A. session"], 350, 72, R.WHITE, "heavy")
bottom = case(img, "wall", W / 2, 935, 790)
pills(d, ["HFR & guiding RMS", "Countdown to meridian flip", "Switches modes by itself"], bottom + 40)
img.save(os.path.join(OUTDIR, "story_3_session.png"))

# 4 – Selbstbau
img, d = base(3.7)
eyebrow(d, "DIY")
R.text_block(d, ["Build it yourself."], 350, 76, R.WHITE, "heavy")
cw = 1000
ch = int(cw * R.BB.size[1] / R.BB.size[0])
card = R.BB.resize((cw, ch), Image.LANCZOS)
img.paste(card, ((W - cw) // 2, 500), R.rounded((cw, ch), 24, 255))
pills(d, ['ESP32 + Waveshare 7.5" 3-color e-paper', "Deep sleep · runs on a LiPo",
          "Desk stand or wall frame, 3D-printed", "Arduino IDE · no PlatformIO needed"], 500 + ch + 60)
img.save(os.path.join(OUTDIR, "story_4_build.png"))

# 5 – CTA + Platz fuer Link-Sticker
img, d = base(4.9)
R.device(img, R.WEATHER, W / 2, 610, 640)
R.rich_line(d, [("Astro", R.WHITE), ("Oy", R.RED), ("Ink", R.WHITE)], 920, 118, "heavy")
R.text_block(d, ["Free & open source · MIT", "Docs in English & German"], 1080, 42, R.SUB, "demi")
R.text_block(d, ["github.com/lindekai/AstroOyInk"], 1210, 44, R.WHITE, "bold")
arrow_down(d, W / 2, 1300)
img.save(os.path.join(OUTDIR, "story_5_link.png"))

print("ok", OUTDIR)
