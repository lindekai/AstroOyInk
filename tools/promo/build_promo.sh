#!/usr/bin/env bash
# =====================================================================
#  tools/promo/build_promo.sh
#  Erzeugt das Instagram-Reel (1080x1920, 31 s, stumm), die
#  Story-Serie (5 Bilder 1080x1920) und den Feed-Beitrag (Karussell,
#  6 Bilder 1080x1350) aus den Projektgrafiken + echten Fotos (photos/).
#
#  Aufruf:  tools/promo/build_promo.sh [ausgabe-ordner]
#  Default: tools/promo/out/   (in .gitignore)
#
#  Voraussetzungen (macOS):
#    - Adafruit GFX (wie tools/preview), python3 mit PIL + numpy, ffmpeg
#    - OpenSCAD (Homebrew: openscad@snapshot), Pfad per OPENSCAD
#    - Google Chrome (rendert breadboard-en.svg als PNG)
#    - Schrift "Avenir Next" (macOS-Systemschrift)
# =====================================================================
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
OUT="${1:-$HERE/out}"
ASSETS="$OUT/assets"
OPENSCAD="${OPENSCAD:-/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD}"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
mkdir -p "$ASSETS"

# Feste Zeitpunkte: Wetter am 22.11.2026 18:00, Session um 22:30 (MEZ)
T_WEATHER=1795366800
T_SESSION=1795383000

echo "=== Display-Vorschauen (EN, 3x) ==="
"$ROOT/tools/preview/build_preview.sh" "$OUT/pv_weather" --lang en --scale 3 --time $T_WEATHER >/dev/null
"$ROOT/tools/preview/build_preview.sh" "$OUT/pv_session" --lang en --scale 3 --time $T_SESSION >/dev/null
cp "$OUT/pv_weather/weather-clear.png" "$ASSETS/weather-clear.png"
cp "$OUT/pv_session/session.png"       "$ASSETS/session.png"

echo "=== Steckbrett-Bild (Chrome headless) ==="
"$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1.5 \
  --window-size=1440,840 --screenshot="$ASSETS/breadboard.png" \
  "file://$ROOT/docs/images/breadboard-en.svg" 2>/dev/null

echo "=== Gehaeuse freigestellt (OpenSCAD) ==="
OPENSCAD="$OPENSCAD" python3 - "$ROOT" "$ASSETS" <<'EOF'
import sys, os
root, assets = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(root, "tools"))
sys.argv = ["x"]
import make_gehaeuse_mockups as m
m.hero("gehaeuse_tisch.scad", "92,25,50,68,0,24,410", os.path.join(assets, "weather-clear.png"),
       os.path.join(assets, "_tisch_hero.png"), "x", [], [],
       obj_out=os.path.join(assets, "case_desk.png"), zoom=3)
m.hero("gehaeuse_wand.scad", "90,0,67,86,0,160,480", os.path.join(assets, "session.png"),
       os.path.join(assets, "_wand_hero.png"), "x", [], [], schatten="wand",
       obj_out=os.path.join(assets, "case_wall.png"), zoom=3)
EOF

echo "=== Reel ==="
python3 "$HERE/make_reel.py" "$ASSETS" "$OUT/AstroOyInk_reel.mp4"
python3 "$HERE/make_reel.py" "$ASSETS" "$OUT/AstroOyInk_cover.mp4" --frames 3.2 >/dev/null
mv "$OUT/AstroOyInk_cover_003.2.png" "$OUT/AstroOyInk_cover.png"
python3 "$HERE/make_reel.py" "$ASSETS" "$OUT/AstroOyInk_cover_photo.png" --photo-cover >/dev/null

echo "=== Story ==="
python3 "$HERE/make_story.py" "$ASSETS" "$OUT/story"

echo "=== Feed-Karussell ==="
python3 "$HERE/make_carousel.py" "$ASSETS" "$OUT/post"

echo
echo "Fertig: $OUT/AstroOyInk_reel.mp4, $OUT/AstroOyInk_cover*.png, $OUT/story/, $OUT/post/"
