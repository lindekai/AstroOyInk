**🇬🇧 English** · [🇩🇪 Deutsch](INSTALL.de.md)

# Installation Guide — AstroOyInk

This guide walks you step by step through the complete build — even if
you have **never done anything with Arduino or an ESP32 before**.

> **Estimated time:** 30–45 minutes the first time.

---

## Table of contents

1. [What you need](#1-what-you-need)
2. [Wiring](#2-wiring)
3. [Install the Arduino IDE](#3-install-the-arduino-ide)
4. [Install the ESP32 board package](#4-install-the-esp32-board-package)
5. [Install the libraries](#5-install-the-libraries)
6. [Open the project files](#6-open-the-project-files)
7. [Edit `config.h`](#7-edit-configh)
8. [Select board and port](#8-select-board-and-port)
9. [Compile and flash](#9-compile-and-flash)
10. [Configure WiFi via the captive portal](#10-configure-wifi-via-the-captive-portal)
11. [OTA updates (firmware over the network)](#11-ota-updates-firmware-over-the-network)
12. [SESSION mode: connecting N.I.N.A.](#12-session-mode-connecting-nina)
13. [First boot behavior](#13-first-boot-behavior-after-wifi-setup)
14. [Troubleshooting](#14-troubleshooting)

---

## 1. What you need

### Hardware

- ESP32 development board
  *(e.g. ESP32-WROOM-32 DevKit V1, Lolin D32, or the **Waveshare ESP32
  e-Paper Driver Board** – the latter is the easiest choice, because the
  display connector and voltage regulator are already on the board)*
- Waveshare **7.5″ E-Paper (B)**, 800 × 480, 3 colors (black/white/red)
- Connection cable (the HAT cable is included with the Waveshare display)
- USB cable for programming (usually Micro-USB or USB-C, **not a
  charge-only cable!** — it has to carry data)
- Optional: battery operation – TC4056 charger module, 3500 mAh LiPo,
  TPS62827 buck converter, 1500 µF electrolytic capacitor, 2 × 100 kΩ
  (see "Optional: battery operation" in section 2)
- Optional: a 7 × 5″ picture frame for a nice look – or the 3D-printed
  enclosure from [`hardware/gehaeuse/`](hardware/gehaeuse/README.md)

### Software

- A computer running Windows / macOS / Linux
- Internet connection (for the downloads and later for the weather data)
- ~500 MB of free disk space

---

## 2. Wiring

**With the Waveshare ESP32 e-Paper Driver Board** there is nothing to
wire — just plug the display in with the 24-pin flat ribbon cable.
Skip straight to step 3.

The complete build is available as an annotated **wiring diagram** and as a
**breadboard view** – including battery operation, battery gauge, USB
detection and BME280 (optional parts drawn dashed):

[![Wiring diagram](docs/images/wiring-diagram.svg)](docs/images/wiring-diagram.svg)

[![Breadboard build](docs/images/breadboard-en.svg)](docs/images/breadboard-en.svg)

> **Building on a single breadboard:** the 38-pin DevKitC is so wide that on
> one breadboard only one side has a free hole next to each pin. That's why
> all signals sit on one pin header there – using four different pins than in
> the table below. Enter them in `config.h`:
>
> ```cpp
> #define EPD_PIN_CS        33   // instead of 15
> #define EPD_PIN_BUSY      39   // instead of 25 (VN, input only – fine for BUSY)
> #define LOCAL_SENSOR_SDA  32   // instead of 21
> #define LOCAL_SENSOR_SCL  25   // instead of 22
> ```

**With a standard ESP32 DevKit**, connect it as follows:

| E-Paper pin | ESP32 GPIO | Note |
|---|---|---|
| `VCC`  | `3V3` | **NOT 5V!** |
| `GND`  | `GND` | |
| `DIN`  | `GPIO 14` | MOSI (`EPD_PIN_MOSI` in `config.h`) |
| `CLK`  | `GPIO 13` | SCK  (`EPD_PIN_SCK`) |
| `CS`   | `GPIO 15` | Chip select (`EPD_PIN_CS`) |
| `DC`   | `GPIO 27` | Data/command (`EPD_PIN_DC`) |
| `RST`  | `GPIO 26` | Reset (`EPD_PIN_RST`) |
| `BUSY` | `GPIO 25` | Busy signal (`EPD_PIN_BUSY`) |

> You can choose any GPIOs you like — they are all configurable in
> `config.h`. Just avoid the **strapping pins** GPIO 0, 2, 12, 15 (15 is OK
> as CS, because it is only briefly HIGH-active right after boot) and the
> pins used by flash/PSRAM (6–11).

### Optional: BME280 indoor sensor

For indoor temperature, humidity and air pressure (shown as the "Indoor" row
on the dashboard):

| BME280 pin | ESP32 GPIO | Note |
|---|---|---|
| `VCC` | `3V3` | **Not 5 V!** |
| `GND` | `GND` | |
| `SDA` | `GPIO 21` | Default I²C SDA |
| `SCL` | `GPIO 22` | Default I²C SCL |
| `SDO` | `GND` | I²C address 0x76 |

If `SDO` is tied to `VCC`, the I²C address is 0x77 → adjust it in `config.h`:
```cpp
#define LOCAL_SENSOR_ADDR  0x77
```

Then enable the sensor:
```cpp
#define LOCAL_SENSOR_ENABLED  1
```

Without a sensor: leave `LOCAL_SENSOR_ENABLED 0` — the dashboard then shows no indoor row.

### Optional: battery operation with charge indicator

The reference build is the same as in the DoorSign door-sign project. All
the details and the reasoning behind them are in the README under
[**Power supply**](README.md#-power-supply).

```
USB-C ──> TC4056 ──> LiPo 3500 mAh ──> TPS62827 buck ──> 3.3 V ──> ESP32 3V3 pin
                          │                                   └── 1500 µF ── GND
                          └── 100 kΩ ── GPIO34 ── 100 kΩ ── GND
```

| Connection | Note |
|---|---|
| TC4056 `B+`/`B−` → LiPo cell | Cell on the charger module, charged via USB-C on the TC4056 |
| TC4056 `OUT+`/`OUT−` → TPS62827 `VIN`/`GND` | Output of the charger module (with over-discharge protection) |
| TPS62827 `VOUT` → ESP32 **`3V3`** | **not** to `VIN`/5V – otherwise everything runs through the on-board LDO |
| 1500 µF electrolytic cap between `3V3` and `GND` | close to the ESP32, positive lead to 3V3 |
| Battery+ → 100 kΩ → GPIO34 → 100 kΩ → GND | Voltage divider for the gauge |

In `config.h`:

```cpp
#define BATT_ENABLED         1
#define BATT_ADC_PIN         34
#define BATT_VOLTAGE_DIVIDER 2.0f
#define BATT_USB_SENSE_PIN   -1   // optional: 35, see below
```

**Optional "USB" in the header:** a second divider on the TC4056's 5 V input,
`USB 5V → 100 kΩ → GPIO35 → 100 kΩ → GND`, then `BATT_USB_SENSE_PIN 35`.

> **Flashing via USB:** when the board is on the USB cable, the on-board LDO
> and the buck converter both feed 3V3 at the same time. To flash via cable,
> disconnect the buck output first – or flash via OTA (section 11).

Without a battery (power supply on USB): `BATT_ENABLED 0` – then no battery widget is drawn.

---

## 3. Install the Arduino IDE

1. Open <https://www.arduino.cc/en/software>
2. Download **Arduino IDE 2.x** for your operating system.
3. Run the installer and accept the defaults.
4. Open the IDE — it should show an empty `sketch_*.ino`.

---

## 4. Install the ESP32 board package

Out of the box, the Arduino IDE doesn't know about the ESP32. Let's add it:

1. **File → Preferences** (macOS: *Arduino IDE → Settings*).
2. In the **"Additional boards manager URLs"** field, add this entry:

   ```
   https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
   ```

   If there are already other URLs, separate them with a comma.
3. Click **OK**.
4. **Tools → Board → Boards Manager…**
5. Type `esp32` into the search field.
6. Select **"esp32 by Espressif Systems"** → **Install**
   (choose version **2.0.14 or newer**).
7. Wait until the installation has finished (can take ~5 minutes).

---

## 5. Install the libraries

> **WiFiManager** is required since roadmap feature 2. Install it together
> with the other libraries in this step.

Open **Tools → Manage Libraries…** and install the following libraries
(search term → Install):

| Search for | Author | Version |
|---|---|---|
| `GxEPD2`        | Jean-Marc Zingg  | latest (≥ 1.5.x) |
| `Adafruit GFX`  | Adafruit         | latest (≥ 1.11.x) |
| `ArduinoJson`   | Benoit Blanchon  | **7.x** (important!) |
| `WiFiManager`   | tzapu / tablatronics | latest (≥ 2.0) |
| `Adafruit BME280 Library` | Adafruit | latest (only if the sensor is fitted) |
| `Adafruit Unified Sensor` | Adafruit | (dependency of BME280 → accept) |
| `Adafruit BusIO` | Adafruit        | (usually offered automatically as a dependency of GFX → accept) |

> **WiFi**, **HTTPClient** and **WiFiClientSecure** are already part of
> the ESP32 core and don't need to be installed separately.

---

## 6. Open the project files

1. Download the project (ZIP from GitHub or `git clone`).
2. Make sure the **folder name** matches the `.ino` file name — like
   this:

   ```
   AstroOyInk/
     ├── AstroOyInk.ino    ← same name as the folder!
     ├── config.h
     ├── src/
     ├── ...
   ```

3. Double-click `AstroOyInk.ino`.
4. The Arduino IDE automatically opens **all** `.ino`/`.h`/`.cpp` files of
   the folder in tabs.

---

## 7. Edit `config.h`

In the **`config.h`** tab, enter the following values:

```cpp
#define WIFI_SSID       "MyWiFi"
#define WIFI_PASSWORD   "mypassword123"

#define LOCATION_NAME   "Berlin"          // display name
#define LOCATION_LAT    52.5200f          // latitude
#define LOCATION_LON    13.4050f          // longitude
```

> **Finding your coordinates:** right-click your location on
> <https://www.google.com/maps> — the first numbers are lat / lon.

If you use a **different pin** for the display, change it here:

```cpp
#define EPD_PIN_BUSY    25
#define EPD_PIN_RST     26
// ...
```

> **Never commit real WiFi credentials to a public repo!**
> See the security note in the [README](README.md).

### Display language (German / English)

All on-screen texts are available in German or English. The default is
German — for English, set:

```cpp
#define DISPLAY_LANG    LANG_EN   // default: LANG_DE (German)
```

With `LANG_EN`, all on-screen texts, the date format ("Sun 29 Nov" instead
of "So 29.11."), the weekday names, the moon phases and the field labels in
the captive portal switch to English. The texts themselves live in
`src/common/lang.h`. You can check the layout beforehand without an ESP32:

```bash
tools/preview/build_preview.sh --lang en   # → tools/preview/out/*.png
```

> The on-screen texts quoted in this guide are the English ones
> (`LANG_EN`). With the default `LANG_DE` the display shows their German
> equivalents.

---

## 8. Select board and port

1. **Tools → Board → esp32** → choose your board:
   - Standard DevKit → `ESP32 Dev Module`
   - Waveshare Driver Board → `ESP32 Dev Module`
   - Lolin D32 → `WEMOS LOLIN32`
2. **Tools → Port** → choose the matching serial port
   *(Windows: `COM3` or similar; macOS: `/dev/cu.usbserial-…`;
   Linux: `/dev/ttyUSB0`).*
3. Recommended additional settings (also under **Tools**):
   - **Upload Speed:** `921600`
   - **Flash Frequency:** `80 MHz`
   - **Partition Scheme:** `Minimal SPIFFS (1.9MB APP with OTA)` —
     **important:** with ESP32 core 3.x the firmware is ~1.34 MB and no
     longer fits into the default partition (1.25 MB). OTA keeps working
     with this scheme.
   - **PSRAM:** *Disabled* (a standard WROOM has no PSRAM; on a WROVER
     you can leave it *Enabled*)

---

## 9. Compile and flash

1. Click the **checkmark icon** at the top left (✓) → **Verify**.
   The first time this takes ~1–2 minutes. At the end you should see:

   ```
   Sketch uses XXX bytes (XX%) of program storage space.
   Global variables use YYY bytes (YY%) of dynamic memory.
   ```

2. If your board has **"BOOT" / "EN" buttons**: put the ESP32 into flash
   mode by **holding BOOT** and briefly pressing **EN/RST** (many boards
   do this automatically).
3. Click the **arrow icon** (→) → **Upload**.
4. You'll see:

   ```
   Connecting....__
   Writing at 0x00010000...
   ...
   Hash of data verified.
   Leaving... Hard resetting via RTS pin...
   ```

5. Done — the ESP32 restarts automatically.

---

## 10. Configure WiFi via the captive portal

On **first boot** (or when the saved WiFi network can't be reached),
AstroOyInk automatically opens its own WiFi access point and shows the
connection instructions on the e-paper:

1. **The e-paper shows:** `WiFi configuration required`
   together with the AP name (e.g. `AstroOyInk-AB12CD`) and the IP `192.168.4.1`.
2. **Phone or PC:** connect to the WiFi network `AstroOyInk-XXXXXX`.
3. **Open a browser:** go to `192.168.4.1`.
   *(On Android/iOS a "sign in to network" popup often appears automatically.)*
4. **Fill in the form:**
   - WiFi SSID and password (required)
   - Location, latitude, longitude
   - Time zone (POSIX string, e.g. `CET-1CEST,M3.5.0,M10.5.0/3`)
   - Update interval in seconds (default: 3600)
   - N.I.N.A. host and port (optional, for SESSION mode — see step 12)
5. **Click "Save"** — the ESP32 restarts and connects automatically.

> **Portal timeout:** after **3 minutes** without input the portal closes.
> The ESP32 goes into deep sleep and tries again on the next wake-up.

> **Changing the configuration:** switching WiFi networks or correcting the
> location? Call `clearConfig()` from the Serial Monitor, or set
> `WIFI_MANAGER_TIMEOUT_S` to 0 and flash — this erases the NVS values and
> opens the portal again on the next boot.

---

## 11. OTA updates (firmware over the network)

With OTA (over-the-air) you can install new firmware **without connecting
the ESP32 via USB** — as long as it is logged into your WiFi.

### Prerequisites

Arduino IDE 2.x is open and on the same WiFi network as the ESP32.
**ArduinoOTA** is part of the ESP32 core and doesn't need to be installed
separately.

### How it works

After a **cold start** (reset button or power on), AstroOyInk opens an OTA
receive window for **30 seconds**. Not after waking from deep sleep – each
window costs about 1 mAh of battery. In `DEBUG_MODE` it is open on every
cycle. During this time the ESP32 is visible on the network as
**`astrooyink`** (mDNS: `astrooyink.local`).

### Installing an OTA update

1. Press **RST** on the ESP32 (or briefly cut the power).
2. In the Serial Monitor (optional) you'll see (the firmware's log messages
   are in German):
   ```
   [OTA] Bereit — Hostname: 'astrooyink'
   [OTA] Wartenfenster 30000 ms ...
   ```
3. In the Arduino IDE: **Tools → Port** — in addition to the serial port,
   a network entry `astrooyink at 192.168.x.x` appears there.
   Select it.
4. Upload the sketch as usual (→). The upload now goes over the network.
5. After the update the ESP32 restarts automatically.

> **Missed the window?** Just press RST again.

### Setting a password (optional)

In `config.h`:

```cpp
#define OTA_PASSWORD    "mySecretPassword"
```

The Arduino IDE then asks for the password on the first OTA upload.
Leaving it empty (`""`) disables password protection.

### Changing the hostname

```cpp
#define OTA_HOSTNAME    "my-astro-display"
```

The ESP32 is then reachable as `my-astro-display.local`.

---

## 12. SESSION mode: connecting N.I.N.A.

SESSION mode shows live telemetry of a running N.I.N.A. sequence right on
the display. Switching WEATHER ↔ SESSION happens **automatically** — as
soon as N.I.N.A. is reachable and a sequence is running.

### Prerequisites

- **N.I.N.A. 3.x** with the **Advanced API plugin** installed
  (search for "Advanced API" in the N.I.N.A. plugin manager)
- ESP32 and N.I.N.A. PC on the **same home network**
- Only for a fixed host: the N.I.N.A. PC's hostname or IP (e.g. `astro-pc.local` or `192.168.1.42`).
  Without an entry, AstroOyInk finds the PC on its own via **auto-discovery**.

### N.I.N.A. host: automatic or fixed

**Automatic (default):** leave the **"N.I.N.A. host"** field in the portal empty.
On every wake-up AstroOyInk checks the last address it found. If that doesn't
answer, it scans its own /24 network (e.g. `192.168.1.x`) for port 1888 and
confirms each hit via the Advanced API. The scan takes about 8 s and only runs
from 1 h before sunset until 1 h after sunrise:

```cpp
#define NINA_AUTO_DISCOVERY  1      // 0 = off, empty host = no SESSION mode
#define NINA_SCAN_MARGIN_S   3600   // margin around sunset/sunrise
```

In the Serial Monitor the search shows up as `[NINA] Suche N.I.N.A. in …`
("searching") or `[NINA] Gefunden: …` ("found").

**Fixed host — WiFiManager portal (no re-flash):**

1. Open the portal (disconnect WiFi, or set `WIFI_MANAGER_TIMEOUT_S 0` → re-flash).
2. Fill in the **"N.I.N.A. host"** and **"N.I.N.A. Port"** fields in the form.
3. The port defaults to **1888**.
4. Save → the device restarts.

**Fixed host — `config.h`:**

```cpp
// In config.h, uncomment the line and adjust it:
// #define NINA_HOST_DEFAULT   "astro-pc.local"
// #define NINA_PORT_DEFAULT   1888
```

> **Note:** `config.h` values only serve as initial values when NVS is empty.
> After that, the portal settings take precedence.

### What the display shows in SESSION mode

![SESSION mode, pixel-accurate preview](docs/images/display_session_preview_en.png)

- **SEQUENCE:** current target in large type, target i/n, status and a
  progress bar of the subs in the current target.
- **CAMERA / GUIDING / MOUNT:** one key value each in large type — HFR of
  the last frame, total RMS, time until the meridian flip with the
  approximate clock time ("to flip ~23:15", rounded to 5 min) — with the
  details below (filter, exposure, sensor temperature actual/target and
  cooler power; RA/Dec RMS, status; RA/Dec, Alt/Az, pier side).
- **NIGHT:** moon phase, moon altitude and sky brightening (computed
  locally, no network needed) plus the sunrise from the last weather fetch.

### Warnings in SESSION mode

| Condition | BWR display | B/W display |
|---|---|---|
| Guiding RMS ≥ 1.0″ | RMS value **red**, "Guiding unsteady" **red** | "Guiding unsteady" inverted |
| Guiding lost | RMS value **red**, "Guiding lost" **red** | "Guiding lost" inverted |
| Flip in < 10 min | Flip countdown **red** | Flip countdown black |
| Target altitude < 20° | Alt/Az **red** | Alt/Az black |
| Sensor > 1.5 K off target or cooler off | Sensor temperature **red** | Sensor temperature black |
| Slewing / paused | Status text **red** | Status text black |

To adjust the guiding threshold:

```cpp
#define GUIDING_WARN_RMS_ARCSEC  1.0f   // default: 1.0 arcseconds
```

### B/W display (no red)

If you use a pure black/white e-paper display:

```cpp
#define DISPLAY_HAS_RED  0   // 0 = no red, warnings inverted instead of red
```

### Update interval

In SESSION mode the device wakes up every 5 minutes, refreshes, and sleeps
in deep sleep in between.
The interval is adjustable:

```cpp
#define SESSION_REFRESH_INTERVAL_S  300UL   // 5 minutes (default)
```

When N.I.N.A. is no longer reachable or no sequence is running, the device
**automatically** switches back to WEATHER mode and goes into deep sleep.

---

## 13. First boot behavior (after WiFi setup)

Right after uploading, the following happens:

1. Open the **Serial Monitor** (magnifying glass at the top right or
   `Ctrl/Cmd+Shift+M`) and set the baud rate to **115200**.
2. You'll see output like:

   ```
   === AstroOyInk Boot #1 ===
   [WIFI] Connecting to MyWiFi .....
   [WIFI] OK, IP: 192.168.1.42
   [TIME] NTP sync ok: 1745247600
   [API] URL: https://api.open-meteo.com/v1/forecast?latitude=...
   [HTTP] payload bytes: 28534
   [API] OK: 120 hourly, 5 daily
   [RENDER] Dashboard …
   [SLEEP] going to sleep for 3500 s ...
   ```

3. During `[RENDER] Dashboard …` the display hums for ~15–25 seconds
   and flashes several times (black → red → white phase). This is
   **normal** for 3-color e-paper.
4. Then you'll see the finished dashboard.
5. The LED on the board goes off (deep sleep), and the display keeps its
   image without power.
6. On the **next wake-up** (scheduled for the next full hour) the
   process repeats.

### What happens if something fails?

- **No WiFi on first boot** → fallback screen "First start / error —
  No WiFi", then sleep, retry in 1 h.
- **No WiFi on a later boot** → the display stays as it is (e-ink keeps
  the last image), the logs show the error, and the device retries in 1 h.
- **Open-Meteo reachable, but JSON error** → reported in the log, the
  display stays as it is.

---

## 14. Troubleshooting

| Symptom | Possible cause & fix |
|---|---|
| During upload: `A fatal error occurred: Failed to connect to ESP32` | Hold the BOOT button during the upload, or try a different USB cable/port (some cables are charge-only without data lines). |
| Display stays **completely white** | Check the pin assignment in `config.h`; VCC must **NOT be 5 V** — 3.3 V only. |
| Display shows **stripes / ghosting** | Wait for one complete refresh (15–25 s). If the ghosting persists: disconnect the display from power for 30 s, then start again. |
| Serial output: `[HTTP] GET failed: -1` | Open-Meteo not reachable (DNS problem? WiFi without internet?). Try the URL from the log in a browser. |
| Serial output: `[API] JSON parse error: NoMemory` | ArduinoJson **6.x** installed instead of **7.x**. Update to 7.x in the Library Manager. |
| `Brownout detector was triggered` in the Serial Monitor | The power supply can't handle the WiFi current peaks (~500 mA). Check or enlarge the buffer capacitor (1500 µF on 3V3). |
| Battery gauge jumps around or shows nonsense | Is the divider really 2 × 100 kΩ on GPIO34? Is `BATT_VOLTAGE_DIVIDER` correct? Compare `[BATT] V=…` in the Serial Monitor with a multimeter reading at the battery. |
| Display **frozen for hours**, no update | Check the Serial Monitor (connect USB → press RST). The device only wakes from deep sleep via its internal timer; if the battery is heavily drained, recharge it. |
| Daylight saving time is wrong | Is `TIMEZONE_POSIX` set correctly in `config.h`? The default `CET-1CEST,M3.5.0,M10.5.0/3` is correct for Central Europe. |
| Compile error `'GxEPD2_750c_Z08' was not declared` | Update the GxEPD2 library to ≥ 1.5.x. For 800×480 B/W/R, `Z08` is correct (in `src/rendering/display_base.cpp`). |
| Compile error `'JsonDocument' was not declared` | ArduinoJson **7.x** is required. Update via the Library Manager. |
| Compile error `WiFiManager.h: No such file or directory` (or `Adafruit_BME280.h`) | Library missing, e.g. after reinstalling the Arduino IDE. Reinstall it via the Library Manager as described in [section 5](#5-install-the-libraries). |
| Error `Sketch too big` / `text section exceeds available space` | Set the partition scheme to `Minimal SPIFFS (1.9MB APP with OTA)` (see [section 8](#8-select-board-and-port)). |
| Display looks as intended, but **the values look wrong** | Coordinates checked? Lat/lon swapped? A first test: `LOCATION_LAT=52.52` and `LOCATION_LON=13.405` should give plausible weather for "Berlin". |
| **SESSION mode never appears**, even though N.I.N.A. is running | Advanced API plugin installed and started in N.I.N.A.? Port 1888 allowed through the Windows firewall? Host entry in the portal/`config.h` correct? With auto-discovery: N.I.N.A. PC on the same /24 network, and was it started during the day? Then wait until evening or reset the ESP32 (a cold start always scans). Test with `http://HOST:1888/v2/api/version` in a browser. |
| SESSION mode shows **"N.I.N.A. unreachable"** or stays in WEATHER | Is the sequence really started? The display only switches when a node in `sequence/state` has the status `RUNNING` (merely having it open is not enough). The serial log distinguishes between "N.I.N.A. not reachable" (`[NINA] sequence/state nicht abrufbar …`) and "reachable, but no sequence with status RUNNING" (`[MODE] Keine laufende N.I.N.A.-Sequenz → WEATHER`). |
| **Guiding values always 0** | The N.I.N.A. guider (PHD2 / DirectGuider) must be connected to N.I.N.A. and active. The value stays 0 as long as no guider is connected. |
| **Meridian flip countdown missing** | Some mount drivers don't provide `TimeToMeridianFlip`. Known API limitation — the value then shows "--". |

---

## You made it 🌌

Hang the display by the window, plug in the power, and the next time the
sky is clear you'll see at a glance: **GOOD** with stars → get the
telescope out!

Questions / bugs / suggestions for improvement: open a GitHub issue — see
also [CONTRIBUTING.md](CONTRIBUTING.md).
Clear skies!
