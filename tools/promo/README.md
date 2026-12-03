**🇬🇧 English** · German notes are in the script headers

# Promo: Instagram reel, story & carousel

Generates the social-media assets from the real project graphics and two real
photos (`photos/`, metadata stripped) – nothing is hand-drawn, so they stay in
sync with the firmware and the case models. Captions, alt texts, sticker ideas
and the posting schedule are in `posting_kit.md` (German notes, captions EN + DE).

```bash
tools/promo/build_promo.sh            # → tools/promo/out/
```

| Output | Format |
|---|---|
| `AstroOyInk_reel.mp4` | 1080 × 1920, 30 fps, 31 s, H.264, silent (add music in Instagram) |
| `AstroOyInk_cover.png` | Reel cover (frame at 3.2 s) |
| `AstroOyInk_cover_photo.png` | Alternative reel cover with the real photo |
| `post/post_1_hook.jpg` … `post_6_cta.jpg` | Feed carousel, 1080 × 1350 (4:5) |
| `story/story_1_hook.png` … `story_5_link.png` | Story series, 1080 × 1920, top 250 px / bottom 340 px kept free for Instagram UI and stickers |

**Reel storyboard:** e-ink refresh hook → WEATHER view with zooms (night
rating, clouds/seeing, moon altitude) → N.I.N.A. starts, refresh to SESSION
(HFR, guiding RMS, flip countdown) → desk stand and wall frame → breadboard
build → real photo on the desk → logo + GitHub link.

**Inputs:** English display previews (`tools/preview`, `--lang en --scale 3`,
fixed times), `docs/images/breadboard-en.svg` (rendered via headless Chrome)
and the OpenSCAD case renders (`tools/make_gehaeuse_mockups.py`).

**Requirements (macOS):** everything `tools/preview` needs, `python3` with
PIL + numpy, `ffmpeg`, OpenSCAD (`brew install --cask openscad@snapshot` – the
plain `openscad` cask is disabled), Google Chrome, the system font Avenir Next.

Texts, timings and camera moves live at the top of `make_reel.py`
(`WEATHER_SHOTS`, `SESSION_SHOTS`, `headline(...)`) and in `make_story.py`.
