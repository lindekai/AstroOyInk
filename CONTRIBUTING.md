**🇬🇧 English** · [🇩🇪 Deutsch](CONTRIBUTING.de.md)

# Contributing to AstroOyInk

Thanks for your interest! This document summarizes how you can
contribute.

## Setup

```bash
git clone https://github.com/<your-user>/AstroOyInk.git
cd AstroOyInk
cp secrets.h.example secrets.h   # do not commit
# edit secrets.h with your own Wi-Fi credentials
```

Open Arduino IDE 2.x, select `AstroOyInk.ino`, compile.
See [INSTALL.md](INSTALL.md) for details.

## Architecture

Before making larger changes, please read **[CLAUDE.md](CLAUDE.md)** (German).
It lists the architecture principles:

1. Strict module boundaries (`display_*` knows nothing about Wi-Fi, `*_api` knows nothing about the display)
2. Static / heap instead of stack for large structs (`WeatherData`, `NinaData`)
3. Paged rendering (`HEIGHT/4` buffer because of the DRAM limit)
4. No green — the display can only do B/W/R; with `DISPLAY_HAS_RED=0` only B/W
5. Manual BUSY wait for V3 panels

## Tests

Host tests run on any Linux/macOS machine with g++:

```bash
cd tests
./build_and_run.sh
```

They validate:
- The astro verdict in 8 scenarios (clear, cirrus, stratus, overcast, +wind, +dew, ...)
- The moon calculation against the 2026 full/new moons, daily altitude cycle

GitHub Actions additionally builds the Arduino sketch.

## Pull requests

1. Create a branch: `git checkout -b feat/battery-indicator`
2. Make your changes and update the tests
3. `./tests/build_and_run.sh` must pass
4. If possible: attach a photo of the display
5. Open a PR describing "what" and "why"

## Style

- 2-space indentation, K&R braces
- `snake_case` for locals, `camelCase` for functions, `PascalCase` for types
- Avoid umlauts in code (the fonts don't have them)
- Log prefix in square brackets: `[WIFI]`, `[API]`, `[EPD]`

## Bilingual docs and display

- **Always make documentation changes in both languages:** `X.md` is English
  (the main language), `X.de.md` is German — e.g. `README.md` / `README.de.md`.
  Keep both versions in sync. Exception: `CHANGELOG.md` stays German.
- **New on-screen texts** go into `src/common/lang.h`, in **both** the DE and
  the EN block. `tests/test_lang.cpp` checks that both are complete.
- Check the layout in both languages: `tools/preview/build_preview.sh` (German)
  and `tools/preview/build_preview.sh --lang en` (English) — English strings
  are often longer.

## Roadmap

All 8 roadmap items are done. Further development (new features, bug fixes,
layout improvements) is welcome as an issue labeled `enhancement`.

Known ideas for extensions:
- Partial B/W refresh in SESSION mode for faster updates
- Splitting `display_base.cpp` into `view_weather.cpp` + `view_session.cpp`
- Adding Starlink passes
