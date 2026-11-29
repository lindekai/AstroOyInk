<p align="center"><b>🇬🇧 English</b> · <a href="README.de.md">🇩🇪 Deutsch</a></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/hero-en-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/images/hero-en-light.svg">
    <img alt="AstroOyInk – astro weather by day, live telemetry from your N.I.N.A. session by night, on E-Ink" src="docs/images/hero-en-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <img alt="Platform ESP32" src="https://img.shields.io/badge/Platform-ESP32-C8102E?style=flat-square&logo=espressif&logoColor=white">
  <img alt="Arduino IDE" src="https://img.shields.io/badge/Arduino%20IDE-2.x-00878F?style=flat-square&logo=arduino&logoColor=white">
  <img alt="Display Waveshare 7.5 inch" src="https://img.shields.io/badge/Display-Waveshare%207.5%E2%80%B3%20B%2FW%2FR-1B1B1B?style=flat-square">
  <img alt="N.I.N.A. Advanced API" src="https://img.shields.io/badge/N.I.N.A.-Advanced%20API%20v2-0B1020?style=flat-square">
  <img alt="Open-Meteo" src="https://img.shields.io/badge/Weather-Open--Meteo-2F6FDE?style=flat-square">
  <img alt="Display language English / German" src="https://img.shields.io/badge/Display-EN%20%7C%20DE-5B6672?style=flat-square">
  <a href="LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-5B6672?style=flat-square"></a>
</p>

<p align="center">
  <a href="#-the-two-modes"><b>Modes</b></a> ·
  <a href="#-features"><b>Features</b></a> ·
  <a href="#-hardware"><b>Hardware</b></a> ·
  <a href="#-power-supply"><b>Power</b></a> ·
  <a href="INSTALL.md"><b>Installation</b></a> ·
  <a href="#%EF%B8%8F-configuration"><b>Configuration</b></a> ·
  <a href="#%EF%B8%8F-roadmap"><b>Roadmap</b></a> ·
  <a href="CONTRIBUTING.md"><b>Contributing</b></a>
</p>

<p align="center">
  <b>An E-Ink display on your wall that knows whether tonight is worth it – and what your telescope is up to right now.</b><br>
  An ESP32 with a Waveshare 7.5″ e-paper panel shows the astro weather for your location during the day.<br>
  As soon as <a href="https://nighttime-imaging.eu/">N.I.N.A.</a> runs a sequence, it switches by itself to live telemetry from your session.
</p>

---

## 🔁 The two modes

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/modes-en-dark.svg">
    <img alt="WEATHER mode and SESSION mode with automatic switching" src="docs/images/modes-en-light.svg" width="100%">
  </picture>
</p>

One device, two code paths. At the start of every cycle AstroOyInk checks
whether the N.I.N.A. Advanced API is reachable **and** a sequence is running.

| | ☁️ **WEATHER** | 🔭 **SESSION** |
|---|---|---|
| **When** | Default – whenever no session is running | N.I.N.A. reachable and sequence active |
| **Sources** | Open-Meteo, 7Timer!, Moon computed locally | N.I.N.A. Advanced API v2 (port 1888) |
| **Refresh** | hourly, deep sleep in between | every 5 min, deep sleep in between |
| **Back** | – | automatically, as soon as N.I.N.A. is gone |

### ☁️ WEATHER

<p align="center">
  <img src="docs/images/display_weather_preview_en.png" alt="AstroOyInk in WEATHER mode, pixel-accurate preview of the Waveshare 7.5″ B/W/R display" width="85%">
  <br><sub>Pixel-accurate preview (<code>tools/preview</code>) – Waveshare 7.5″ V3, black/white/red</sub>
</p>

### 🔭 SESSION

<p align="center">
  <img src="docs/images/display_session_preview_en.png" alt="AstroOyInk in SESSION mode, pixel-accurate preview with sample data from a running N.I.N.A. sequence" width="85%">
  <br><sub>Pixel-accurate preview with sample data from a running sequence</sub>
</p>

> [!TIP]
> **The display speaks English.** Set `#define DISPLAY_LANG LANG_EN` in
> `config.h` and every on-screen text – plus the field labels in the captive
> portal – switches to English. The default is German (`LANG_DE`).

## ✨ Features

<table>
<tr>
<td width="50%" valign="top">

### ☁️ WEATHER mode

- ⭐ **Night rating** from weighted cloud cover<br><sub>Low 0.5 · Mid 0.3 · High 0.2 → GOOD / FAIR / POOR</sub>
- 🕘 **Real night window** – sunset +2 h to sunrise −2 h
- 🌙 **Moon after Meeus**, computed locally: phase, illumination, altitude, sky brightening
- 📈 **Cloud curve** for the night (weighted cloud score)
- 🪐 **Seeing & transparency** from 7Timer! as curves in the chart
- 🌙 **Moon altitude per night hour** in the hourly table, red from 30°
- ⚠️ **Wind and dew warnings** above 25 km/h or 90 % humidity
- 📊 Mini charts (temperature, wind, humidity, rain) and a **6-day forecast**

</td>
<td width="50%" valign="top">

### 🔭 SESSION mode

- 📋 **Sequence:** target in large type, target i/n, status, progress bar sub i/n
- 📷 **Camera:** HFR of the last frame in large type, plus name, filter, exposure,
  sensor temperature actual/target and cooler power
- 🧭 **Guiding:** total RMS in large type, plus RA/Dec and "OK / unsteady / lost"
- 🌐 **Mount:** time to meridian flip in large type with approximate clock time, plus RA/Dec, Alt/Az, pier side
- 🌙 **Night:** moon phase, altitude and sky brightening (computed locally), sunrise
- 🚨 **Warnings** highlighted in red: RMS ≥ 1.0″, flip < 10 min, altitude < 20°,
  sensor > 1.5 K off target or cooler off, slewing, paused
- 📡 **Auto-discovery** – finds the N.I.N.A. PC on your home network by itself

### 🧰 Around the device

- 📶 **WiFiManager** – captive portal, all settings without re-flashing
- 📤 **OTA updates** – 30 s window after every WiFi connect
- 🌐 **Display language** English or German – `DISPLAY_LANG` in `config.h`
- 🌡️ **BME280** – indoor temperature, humidity, air pressure
- 🔋 **Battery operation** with a low-Iq buck – months per charge on paper
- 🪫 **Battery gauge** in the header, optionally with USB detection
- 💤 **Deep sleep** between updates, in both modes

</td>
</tr>
</table>

> [!NOTE]
> **Three colours, no green.** The panel can only do black, white and red. So
> AstroOyInk shows "good" states with stars, frames and bold type – red is
> reserved for warnings. For pure B/W panels there is `DISPLAY_HAS_RED 0`.

## 🔩 Hardware

| Component | Model | Note |
|---|---|---|
| Microcontroller | ESP32-WROOM-32 | tested with the Waveshare ESP32 e-Paper Driver Board |
| Display | Waveshare **7.5″ E-Paper V3**, B/W/R, 800×480 | driver `GxEPD2_750c_Z08` |
| Power supply | USB 5 V **or** LiPo battery | see [Power supply](#-power-supply) |
| *optional* | BME280 (I²C) | indoor climate in the NOW block |
| *optional* | 7×5″ picture frame | for the wall |

> [!TIP]
> A full three-colour refresh takes **25–30 seconds** on the V3 panel.
> The flickering during the refresh is normal.

### Display pinout

| Signal | BUSY | RST | DC | CS | SCK | MOSI |
|---|---|---|---|---|---|---|
| GPIO | 25 | 26 | 27 | 15 | 13 | 14 |

### Wiring diagram and breadboard build

Fully annotated, including battery operation, battery gauge, USB detection
and BME280 (optional parts dashed). The breadboard build fits on **a single**
breadboard and uses four different pins for that (CS 33, BUSY 39, SDA 32,
SCL 25) – details in [INSTALL.md](INSTALL.md#2-wiring).

<p align="center">
  <a href="docs/images/wiring-diagram.svg"><img src="docs/images/wiring-diagram.svg" alt="Annotated wiring diagram: ESP32, Waveshare display, TC4056 charger module, TPS62827 buck, battery voltage divider, BME280" width="100%"></a>
</p>
<p align="center">
  <a href="docs/images/breadboard-en.svg"><img src="docs/images/breadboard-en.svg" alt="Breadboard build with an ESP32 DevKitC on a single breadboard and all connections" width="100%"></a>
</p>

Generated with `python3 tools/make_wiring_svgs.py docs/images`.

## 🔋 Power supply

### Power adapter

USB 5 V straight into the board. That's all you need – in that case disable
the battery gauge with `BATT_ENABLED 0`.

### Battery – reference build

Same parts and circuit as in the door-sign project **DoorSign**, where it was
measured and has been in continuous use. Battery life is not decided by the
ESP32 but by the **quiescent current of the power supply**.

```
USB-C ──> TC4056 ──> LiPo 3.7 V ──┬──> TPS62827 buck ──> 3.3 V ──> ESP32 3V3 pin
          charger    3500 mAh     │    Iq ~4 µA              │
                                  │                          └── 1500 µF cap ── GND
                                  └── 100 kΩ ──┬── GPIO34
                                               └── 100 kΩ ── GND
```

| Part | Type | Why this one |
|---|---|---|
| Charger module | TC4056, USB-C, 1 A | 4.2 V end-of-charge, over-discharge protection built in |
| Cell | LiPo 3.7 V – EEMB LP104567, 3500 mAh | capacity according to desired runtime |
| Voltage regulator | **TPS62827** buck 3.3 V / 2 A (Adafruit 4920) | quiescent current ~4 µA, delivers 3.3 V directly |
| Buffer capacitor | 1500 µF between 3V3 and GND at the ESP32 | absorbs WiFi peaks (~500 mA) |
| Voltage divider | 2 × 100 kΩ, battery+ → GPIO34 → GND | battery gauge, constantly draws ~20 µA |

> [!IMPORTANT]
> **The 3.3 V go to the `3V3` pin, not to `VIN`/5V.** Via `VIN` the current
> would pass through the board's AMS1117 LDO, which burns off voltage as heat and
> draws quiescent current itself. Nothing needs to be desoldered on the Waveshare
> board: the LDO is bypassed, and the USB chip hangs off USB 5 V, which is
> absent in battery operation.

#### Substitutes, limits and USB detection

**Substitutes for the TPS62827:** what matters is a quiescent current (Iq) in
the single-digit µA range, 3.3 V directly at the output and a LiPo-compatible
input (3.0–4.2 V). Suitable parts include the TPS62827, TPS62840 or TPS63802.
**LM2596 modules are not suitable** ("3 A step-down", 150 kHz) – ~5 mA of
self-consumption, many times that of the sleeping ESP32. No boost to 5 V either.

**Lower limit:** below ~3.4 V the buck goes into pass-through and the output
follows the cell. WiFi needs a stable ~3.0 V – so the cell is usable down to
about 3.0 V, where the gauge reads 0 %. The measurement uses
`analogReadMilliVolts()` with factory calibration and therefore stays accurate
even as the supply voltage drops.

**USB detection (optional):** the battery voltage alone doesn't tell you
whether it's charging. If you want to see "USB" in the header, add a second
divider on the 5 V input of the TC4056 – `USB 5V → 100 kΩ → GPIO35 → 100 kΩ → GND` –
and set `BATT_USB_SENSE_PIN 35` in `config.h`.

**Flashing via USB:** while the board is connected to a USB cable, the board
LDO and the buck both feed into 3V3 at the same time. It's safer to disconnect
the buck output for flashing – or to flash via OTA.

**Brownout:** `Brownout detector was triggered` in the Serial Monitor means the
supply can't handle the WiFi peaks – check the buffer capacitor.

### Battery life

> [!NOTE]
> These figures are **calculated, not measured**. The quiescent current comes
> from the DoorSign measurement with an identical supply; the wake-up costs are
> estimates.

| Item | Assumption | mAh/day |
|---|---|---|
| Quiescent current | 0.4 mA (measured on DoorSign) + 0.02 mA divider | ~10 |
| WEATHER wake-ups | 24 × (~10 s WiFi at 120 mA + 30 s refresh at ~50 mA) ≈ 24 × 0.75 mAh | ~18 |
| **Total** | | **~28** |

On paper, 3500 mAh (~90 % usable) is enough for **around 110 days** of
WEATHER operation. In practice DoorSign only reached a good third of its own
projection – so **1–2 months** is more realistic.

A **session night** (8 h, update every 5 min) costs roughly an extra
**60 mAh**, i.e. about two days of WEATHER operation.

What the firmware does to get there:

- **Deep sleep in SESSION mode too**, between the 5-minute updates
- **WiFi off before the refresh** – the data has already been fetched, the 30 s refresh runs with the radio off
- **OTA window only on cold boot** – briefly press RST for an update

## 🏠 Enclosure (3D printing)

Two enclosures for the same electronics, parametric in OpenSCAD and assembled
without glue. Ready-made STLs, parts list, printing and assembly notes are in
[hardware/gehaeuse](hardware/gehaeuse/README.md).

### Desk enclosure

<p align="center">
  <img src="docs/images/gehaeuse_tisch_hero_en.png" alt="Desk enclosure: the display stands free, held only at the bottom in a slot tilted by 15°, the electronics sit in the flat base" width="85%">
</p>

The glass panel sits only in a slot at the bottom tilted by 15°; the top is
completely free. Battery, driver board, charge controller and BME280 disappear
into the 21 mm flat base; the only connector is the USB-C charging port at the back.
[Cross-section drawing](docs/images/gehaeuse_tisch_schnitt.svg)

### Wall enclosure

<p align="center">
  <img src="docs/images/gehaeuse_wand_hero_en.png" alt="Wall enclosure: flat frame with a narrow bezel, showing the SESSION view" width="85%">
</p>

As flat as a picture frame (181 × 134 × 24 mm), hung on two keyhole slots.
The electronics sit on the back cover, the USB-C charging port on the bottom
edge. [Cross-section drawing](docs/images/gehaeuse_wand_schnitt.svg) ·
[Drilling template (A4 PDF, 1:1)](hardware/gehaeuse/bohrschablone_wand.pdf)

Both enclosures have a separate, ventilated chamber for the BME280 so that the
waste heat from the electronics doesn't skew the indoor temperature.

## 🚀 Quick start

The detailed guide is in **[INSTALL.md](INSTALL.md)**. In short:

1. Install **Arduino IDE 2.x** and the **ESP32 board package** (≥ 2.0.14)
2. Libraries via the Library Manager: `GxEPD2`, `Adafruit GFX`, **`ArduinoJson 7.x`**, `WiFiManager` (tzapu)
3. Optional: set `#define DISPLAY_LANG LANG_EN` in `config.h` for an English display
4. Select the board **"ESP32 Dev Module"**, open `AstroOyInk.ino` and flash it
5. Connect to the WiFi network **`AstroOyInk-XXXXXX`** (the name is also shown on the display) and enter your WiFi, location and optionally the N.I.N.A. host in the portal (empty = automatic discovery)
6. Done – the first dashboard appears after about a minute

## ⚙️ Configuration

Everything can be set in the **WiFiManager portal**. The defaults for the
initial setup live in `config.h`:

```cpp
// Location
#define LOCATION_NAME   "Berlin"
#define LOCATION_LAT    52.5200f
#define LOCATION_LON    13.4050f
#define TIMEZONE_POSIX  "CET-1CEST,M3.5.0,M10.5.0/3"

// Update intervals
#define REFRESH_INTERVAL_S          3600UL  // WEATHER: 1 hour, deep sleep
#define SESSION_REFRESH_INTERVAL_S   300UL  // SESSION: 5 minutes, deep sleep

// Display: 1 = black/white/red (default), 0 = B/W only
#define DISPLAY_HAS_RED  1

// Display language: LANG_DE (default) or LANG_EN
#define DISPLAY_LANG     LANG_EN

// Guiding warning threshold in SESSION mode
#define GUIDING_WARN_RMS_ARCSEC  1.0f

// Battery gauge (see Power supply)
#define BATT_ENABLED         1
#define BATT_ADC_PIN         34
#define BATT_VOLTAGE_DIVIDER 2.0f
#define BATT_USB_SENSE_PIN   -1     // 35 = USB detection fitted
```

**Display language:** `DISPLAY_LANG LANG_EN` switches every text on the display
and the field labels in the captive portal to English (default: German). The
texts live in `src/common/lang.h`; `tools/preview/build_preview.sh --lang en`
renders an English preview.

### Enabling SESSION mode

1. Install and enable the **Advanced API** plugin in N.I.N.A. (port 1888).
2. **Leave** the **"N.I.N.A. host"** field in the portal **empty** – AstroOyInk will
   then find the N.I.N.A. PC by itself (see below). If you prefer a fixed host,
   enter a hostname or IP, e.g. `nina-pc.local` or `192.168.1.42`.
3. Start a sequence. On the next cycle the display switches over by itself.

### 📡 Auto-discovery

If no host is configured, AstroOyInk looks for the N.I.N.A. PC by itself:

1. First it checks the **last address found** (stored in flash) – this happens on every wake-up and takes hardly any time.
2. If that doesn't answer, every address in **its own /24 network** is probed for an open port 1888 (8 parallel connection attempts, approx. 8 s).
3. Every hit is confirmed with a `GET` to the Advanced API before it is accepted.

The network scan only runs from **1 h before sunset to 1 h after sunrise**, so no battery is wasted during the day. After a cold boot the sun times are still unknown, so it always searches. `NINA_AUTO_DISCOVERY 0` in `config.h` disables the search, `NINA_SCAN_MARGIN_S` changes the margin.

## 🖼️ Display layout

Shown with `DISPLAY_LANG LANG_EN`.

### WEATHER mode (800 × 480)

```
┌─ Saarmund ────────────── 22:41 ───────── [### ] 72 %  Updated 22:41 ─┐
│ NOW                │ TONIGHT               │ MOON                    │
│  3.7 C    6 km/h   │  ( 8% )  GOOD         │  (  Wax. Crescent       │
│           78 %     │          *****        │     25 % illuminated    │
│  Indoor: 21 C 45 % │  Night 22:17-03:54    │     Sky: dark           │
├────────────────────┴───────────────────────┴─────────────────────────┤
│ CLOUDS TONIGHT (%)             Clouds / Seeing / Transparency        │
├──────────────────────────────────────────────────────────────────────┤
│ Time / Clouds % / Moon (altitude per night hour)                     │
├──────────────────────────────────────────────────────────────────────┤
│ Temperature │ Wind │ Humidity │ Rain     (24 h mini charts)          │
├──────────────────────────────────────────────────────────────────────┤
│   Wed     Thu     Fri     Sat     Sun     Mon   (Tmin/Tmax/night)  │
└──────────────────────────────────────────────────────────────────────┘
```

### SESSION mode (800 × 480)

```
┌─ Saarmund ────────────── Sun 22 Nov ───── [### ] 72 %  Updated 23:12 ─┐
│ SEQUENCE                                                 Target 1 / 3 │
│ M31-LRGB                                                      Imaging │
│ Sub 42 / 120  [##############..............................]          │
├───────────────────────┬───────────────────────┬───────────────────────┤
│ CAMERA                │ GUIDING               │ MOUNT                 │
│        2.10           │        0.57"          │       1h 12m          │
│      HFR (px)         │       RMS total       │   to flip ~00:25      │
│ ZWO ASI2600MM         │ RA              0.42" │ EQ6-R Pro             │
│ Filter              L │ Dec             0.38" │ RA          00h 43m   │
│ Exposure        180 s │ Status       Guiding  │ Dec         +41° 16'  │
│ Sensor         -9.8°C │ Guiding OK            │ Alt / Az  58° / 112°  │
│ Target/cooler -10°/42%│                       │ Pier             East │
├───────────────────────┴───────────────────────┴───────────────────────┤
│ NIGHT  ( ) Wax. Gibbous, 69 % illuminated               Sunrise 07:42 │
│            Altitude 12°   Sky: medium                                 │
└───────────────────────────────────────────────────────────────────────┘
```

## 🗂️ Project structure

```
AstroOyInk/
├── AstroOyInk.ino            # setup() / loop() / doCycle() with mode switch
├── config.h                  # location, pins, thresholds, defaults, DISPLAY_LANG
├── src/                      # compiled recursively by the Arduino IDE
│   ├── common/               # data types, time, astro logic, moon, battery,
│   │                         # NVS config, OTA, BME280, lang.h (display texts EN/DE)
│   ├── data_sources/         # Open-Meteo, 7Timer!, N.I.N.A. (+ open-notify, currently off)
│   ├── modes/                # mode_state_machine: WEATHER ↔ SESSION
│   └── rendering/            # GxEPD2, weather and session dashboards
├── tests/                    # host tests with g++, no ESP32 needed
├── hardware/gehaeuse/        # 3D-printed enclosures (OpenSCAD + STL), desk and wall
├── tools/                    # generators for graphics, wiring diagram, enclosure mock-ups, preview
└── docs/images/              # hero, mode graphic, display previews, wiring diagram, enclosures
```

## 🧪 Tests

```bash
cd tests
./build_and_run.sh
```

Checks the astro rating (8 scenarios) and the moon calculation against known
lunar events in 2026 – entirely on your computer, no hardware required.

## 🗺️ Roadmap

| # | Feature | Status |
|---|---|---|
| 1 | 🔋 Battery gauge in the header | ✅ |
| 2 | 📶 WiFiManager (captive portal) | ✅ |
| 3 | 📤 OTA updates | ✅ |
| 4 | 🌡️ Local sensor (BME280) | ✅ |
| 5 | 🪐 7Timer! seeing & transparency | ✅ |
| 6 | 🛰️ ISS passes | ⏸️ paused – open-notify has shut down its pass predictions |
| 7 | 📷 Screenshot export to SD | ❌ dropped |
| 8 | 🔭 SESSION mode (N.I.N.A. Advanced API) | ✅ |

The version history is in the [changelog (German)](CHANGELOG.md).

## 🤔 Why "AstroOyInk"?

The name combines the Yiddish exclamation **Oy Vey** – roughly *"Oh no. Not
again."* – with **Ink** for the E-Ink technology. "Oy Vey" describes the state
of mind of many astrophotographers with remarkable precision:

> usually shortly after a successful polar alignment,
> during the meridian flip, or at exactly the moment,
> 6 h into the session, when you realise you forgot the dew heater,
> when clouds roll in despite a perfect weather forecast.

AstroOyInk stands for that special mix of technology, hope, sleep deprivation
and mild madness that makes up astrophotography. Or, in short:
**a small e-paper astro display for people who consider "clear skies" more of a
theoretical concept.**

### Background: AstroWeatherEPD

AstroOyInk grew out of its unreleased predecessor **AstroWeatherEPD v1.0**,
where the WEATHER mode was born. The road there is documented in the
[changelog (German)](CHANGELOG.md). AstroOyInk is the official line.

## 🙏 Credits

- **Author:** Kai Linde – [github.com/lindekai](https://github.com/lindekai)
- **Community:** Dark Matters Discord
- **Data:** [Open-Meteo](https://open-meteo.com), [7Timer!](https://www.7timer.info)
- **Software:** [N.I.N.A.](https://nighttime-imaging.eu/) with [Advanced API](https://github.com/christian-photo/ninaAPI), [GxEPD2](https://github.com/ZinggJM/GxEPD2), [Adafruit GFX](https://github.com/adafruit/Adafruit-GFX-Library), [ArduinoJson](https://arduinojson.org), [WiFiManager](https://github.com/tzapu/WiFiManager), [Adafruit BME280](https://github.com/adafruit/Adafruit_BME280_Library)

Questions, ideas or photos of your setup? Feel free to open an [issue](https://github.com/lindekai/AstroOyInk/issues).

## 📄 License

[MIT](LICENSE) © 2026 Kai Linde. Open-Meteo data is subject to the terms of
<https://open-meteo.com>.

---

<p align="center"><sub>N.I.N.A. is an independent open-source project. This project has no official affiliation with N.I.N.A. or Waveshare.</sub></p>
