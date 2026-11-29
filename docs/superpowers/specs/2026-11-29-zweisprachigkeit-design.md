# Zweisprachigkeit (DE/EN) + Instagram-Video — Design

Datum: 2026-11-29 · Status: freigegeben

## Reihenfolge
1. Display-Sprache (Firmware)  2. englische Vorschau-PNGs
3. zweisprachige Doku + Grafiken  4. Instagram-Reel + Begleittext

## 1. Display-Sprache
- `config.h`: `#define DISPLAY_LANG LANG_DE` (oder `LANG_EN`), mit `#ifndef`-Guard,
  damit Vorschau/Tests per `-DDISPLAY_LANG=LANG_EN` umschalten koennen.
  Default bleibt Deutsch — bestehende Nutzer merken nichts.
- Neue `src/common/lang.h`: alle Display-Texte als `T_*`-Makros (String-Literale,
  damit sie auch in `snprintf`-Formaten verkettet werden koennen), je ein Block fuer
  DE und EN. Wochentage, Monate (EN-Datum "Sun 29 Nov"), Mondphasen, Himmelsrichtungen.
- Betroffen: `display_base.cpp`, `time_utils.cpp` (`shortWeekdayDE` → `shortWeekday`),
  `moon_calc.cpp` (Phasennamen), `AstroOyInk.ino` (Fallback-Meldungen, Portal-Feldnamen).
- Datenmodule bleiben sprachneutral: interne Status-Strings aus `nina_sequence`
  ("Aktiv", "Idle", …) werden erst im Display uebersetzt (`statusLabel()`).
- Pruefung: `tools/preview/build_preview.sh --lang en`, jede Ansicht visuell auf
  Ueberlaeufe; Host-Test `tests/test_lang.cpp` kompiliert beide Sprachen
  (fehlender Schluessel = Compile-Fehler) und prueft Arraylaengen.
- Nicht enthalten: Sprachwahl im Captive Portal (NVS).

## 2./3. Doku
- `README.md`, `INSTALL.md`, `CONTRIBUTING.md`, `hardware/gehaeuse/README.md` werden
  Englisch; Deutsch in `*.de.md`. Sprachumschalter oben in jeder Datei, Links bleiben
  in der jeweiligen Sprache. CHANGELOG bleibt Deutsch.
- `make_readme_svgs.py` / `make_wiring_svgs.py` (+ Gehaeuse-Schnitte, falls Text):
  Sprachparameter, englische Varianten mit `-en`-Suffix; deutsche Dateinamen bleiben.
- Vorschau-PNGs: `display_*_preview_en.png` fuer das englische README.
- GitHub-Beschreibung + Topics: Vorschlag, Setzen erst nach OK.
- CLAUDE.md: Konvention "Doku immer in beiden Sprachen pflegen".

## 4. Video + Story (umgesetzt)
- Vollstaendig generiert (kein Kameramaterial), 9:16, 1080×1920, 28 s, stumm
  (Musik in Instagram), Texte Englisch, Story "Tag → Nacht".
- Reel: E-Ink-Refresh-Hook → WEATHER-Zooms → Refresh auf SESSION → Tisch- und
  Wandgehaeuse → Steckbrett → Logo/GitHub. Story: 5 Bilder mit Sticker-Platz.
- Reproduzierbar mit `tools/promo/build_promo.sh`; Beschreibung EN + DE mit
  5 Hashtags.
