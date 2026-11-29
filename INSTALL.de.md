[🇬🇧 English](INSTALL.md) · **🇩🇪 Deutsch**

# Installationsanleitung — AstroOyInk

Diese Anleitung führt Schritt für Schritt durch den kompletten Aufbau —
auch wenn du **noch nie etwas mit Arduino oder ESP32 gemacht hast**.

> **Geschätzte Dauer:** 30–45 Minuten beim ersten Mal.

---

## Inhaltsverzeichnis

1. [Was du brauchst](#1-was-du-brauchst)
2. [Verkabelung](#2-verkabelung)
3. [Arduino IDE installieren](#3-arduino-ide-installieren)
4. [ESP32-Board-Paket installieren](#4-esp32-board-paket-installieren)
5. [Bibliotheken installieren](#5-bibliotheken-installieren)
6. [Projektdateien öffnen](#6-projektdateien-öffnen)
7. [`config.h` anpassen](#7-configh-anpassen)
8. [Board und Port auswählen](#8-board-und-port-auswählen)
9. [Kompilieren und Flashen](#9-kompilieren-und-flashen)
10. [WLAN per Captive Portal konfigurieren](#10-wlan-per-captive-portal-konfigurieren)
11. [OTA-Updates (Firmware per Netzwerk)](#11-ota-updates-firmware-per-netzwerk)
12. [SESSION-Modus: N.I.N.A. einbinden](#12-session-modus-nina-einbinden)
13. [Erstes Startverhalten](#13-erstes-startverhalten-nach-wlan-konfiguration)
14. [Fehlerbehebung](#14-fehlerbehebung)

---

## 1. Was du brauchst

### Hardware

- ESP32 Entwicklerboard
  *(z. B. ESP32-WROOM-32 DevKit V1, Lolin D32, oder das **Waveshare ESP32
  e-Paper Driver Board** – letzteres ist die einfachste Wahl, weil
  Display-Pins und Spannungsregler bereits auf der Platine sitzen)*
- Waveshare **7.5″ E-Paper (B)**, 800 × 480, 3-Farben (Schwarz/Weiß/Rot)
- Verbindungsleitung (HAT-Kabel ist im Waveshare-Lieferumfang dabei)
- USB-Kabel zum Programmieren (meist Micro-USB oder USB-C, **kein reines
  Ladekabel!** — es muss Datenübertragung können)
- Optional: Akkubetrieb – TC4056-Lademodul, LiPo 3500 mAh, TPS62827-Buck,
  1500-µF-Elko, 2 × 100 kΩ (siehe „Optional: Akkubetrieb“ in Abschnitt 2)
- Optional: 7 × 5″ Bilderrahmen für die schöne Optik – oder das
  3D-Druck-Gehäuse aus [`hardware/gehaeuse/`](hardware/gehaeuse/README.de.md)

### Software

- Computer mit Windows / macOS / Linux
- Internetverbindung (für Download und später für die Wetterdaten)
- ~500 MB freier Speicher

---

## 2. Verkabelung

**Beim Waveshare ESP32 e-Paper Driver Board** musst du nichts verkabeln —
das Display wird einfach mit dem 24-Pin-Flachbandkabel angesteckt.
Spring direkt zu Schritt 3.

Den kompletten Aufbau gibt es als kommentierten **Schaltplan** und als
**Steckbrett-Bild** – mit Akkubetrieb, Akkuanzeige, USB-Erkennung und BME280
(optionale Teile gestrichelt):

[![Schaltplan](docs/images/schaltplan.svg)](docs/images/schaltplan.svg)

[![Steckbrett-Aufbau](docs/images/breadboard.svg)](docs/images/breadboard.svg)

> **Aufbau auf einem Steckbrett:** Das 38-Pin-DevKitC ist so breit, dass auf
> einem Brett nur auf einer Seite ein Loch je Pin frei bleibt. Deshalb liegen
> dort alle Signale auf einer Stiftleiste – mit vier anderen Pins als in der
> Tabelle unten. In `config.h` eintragen:
>
> ```cpp
> #define EPD_PIN_CS        33   // statt 15
> #define EPD_PIN_BUSY      39   // statt 25 (VN, nur Eingang – reicht für BUSY)
> #define LOCAL_SENSOR_SDA  32   // statt 21
> #define LOCAL_SENSOR_SCL  25   // statt 22
> ```

**Bei einem Standard-ESP32-DevKit** verbindest du wie folgt:

| E-Paper Pin | ESP32 GPIO | Bemerkung |
|---|---|---|
| `VCC`  | `3V3` | **NICHT 5V!** |
| `GND`  | `GND` | |
| `DIN`  | `GPIO 14` | MOSI (in `config.h` als `EPD_PIN_MOSI`) |
| `CLK`  | `GPIO 13` | SCK  (`EPD_PIN_SCK`) |
| `CS`   | `GPIO 15` | Chip-Select (`EPD_PIN_CS`) |
| `DC`   | `GPIO 27` | Data/Command (`EPD_PIN_DC`) |
| `RST`  | `GPIO 26` | Reset (`EPD_PIN_RST`) |
| `BUSY` | `GPIO 25` | Busy-Signal (`EPD_PIN_BUSY`) |

> Du kannst alle GPIOs frei wählen — sie sind in `config.h` konfigurierbar.
> Vermeide nur die **Strapping-Pins** GPIO 0, 2, 12, 15 (15 ist OK als
> CS, weil er nur HIGH-aktiv kurz nach dem Boot ist) und Pins, die mit
> Flash/PSRAM belegt sind (6–11).

### Optional: BME280-Innensensor

Für Innentemperatur, Feuchte und Luftdruck (angezeigt als „IN:"-Zeile im Dashboard):

| BME280 Pin | ESP32 GPIO | Bemerkung |
|---|---|---|
| `VCC` | `3V3` | **Nicht 5 V!** |
| `GND` | `GND` | |
| `SDA` | `GPIO 21` | Standard-I²C-SDA |
| `SCL` | `GPIO 22` | Standard-I²C-SCL |
| `SDO` | `GND` | I²C-Adresse 0x76 |

Wenn `SDO` an `VCC` liegt, ist die I²C-Adresse 0x77 → in `config.h` anpassen:
```cpp
#define LOCAL_SENSOR_ADDR  0x77
```

Danach Sensor aktivieren:
```cpp
#define LOCAL_SENSOR_ENABLED  1
```

Ohne Sensor: `LOCAL_SENSOR_ENABLED 0` lassen — das Dashboard zeigt dann keine INNEN-Zeile.

### Optional: Akkubetrieb mit Ladestandsanzeige

Der Referenzaufbau ist derselbe wie beim Türschild-Projekt DoorSign. Alle
Details mit Begründung stehen im README unter
[**Stromversorgung**](README.de.md#-stromversorgung).

```
USB-C ──> TC4056 ──> LiPo 3500 mAh ──> TPS62827 Buck ──> 3,3 V ──> ESP32 3V3-Pin
                          │                                   └── 1500 µF ── GND
                          └── 100 kΩ ── GPIO34 ── 100 kΩ ── GND
```

| Verbindung | Bemerkung |
|---|---|
| TC4056 `B+`/`B−` → LiPo-Zelle | Zelle am Lademodul, geladen wird per USB-C am TC4056 |
| TC4056 `OUT+`/`OUT−` → TPS62827 `VIN`/`GND` | Ausgang des Lademoduls (mit Tiefentladeschutz) |
| TPS62827 `VOUT` → ESP32 **`3V3`** | **nicht** an `VIN`/5V – sonst läuft alles über den Board-LDO |
| 1500 µF Elko zwischen `3V3` und `GND` | nah am ESP32, Plus an 3V3 |
| Akku+ → 100 kΩ → GPIO34 → 100 kΩ → GND | Spannungsteiler für die Anzeige |

In `config.h`:

```cpp
#define BATT_ENABLED         1
#define BATT_ADC_PIN         34
#define BATT_VOLTAGE_DIVIDER 2.0f
#define BATT_USB_SENSE_PIN   -1   // optional: 35, siehe unten
```

**Optional „USB“ im Header:** zweiter Teiler am 5-V-Eingang des TC4056,
`USB 5V → 100 kΩ → GPIO35 → 100 kΩ → GND`, dann `BATT_USB_SENSE_PIN 35`.

> **Flashen per USB:** Hängt das Board am USB-Kabel, speisen Board-LDO und
> Buck gleichzeitig in 3V3. Zum Flashen per Kabel den Buck-Ausgang
> abklemmen – oder per OTA flashen (Abschnitt 11).

Ohne Akku (Netzteil an USB): `BATT_ENABLED 0` – dann wird kein Widget gezeichnet.

---

## 3. Arduino IDE installieren

1. Öffne <https://www.arduino.cc/en/software>
2. Lade **Arduino IDE 2.x** für dein Betriebssystem herunter.
3. Installation starten und den Voreinstellungen folgen.
4. IDE öffnen — sie sollte ein leeres `sketch_*.ino` zeigen.

---

## 4. ESP32-Board-Paket installieren

Die Arduino IDE kennt von Haus aus keinen ESP32. Wir fügen ihn hinzu:

1. **Datei → Voreinstellungen** (macOS: *Arduino IDE → Settings*).
2. Im Feld **„Zusätzliche Boardverwalter-URLs"** diesen Eintrag einfügen:

   ```
   https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
   ```

   Falls schon andere URLs dort stehen, mit Komma trennen.
3. **OK** klicken.
4. **Werkzeuge → Board → Boardverwalter…**
5. Im Suchfeld `esp32` eintippen.
6. Eintrag **„esp32 by Espressif Systems"** auswählen → **Installieren**
   (Version **2.0.14 oder neuer** wählen).
7. Warte, bis die Installation fertig ist (kann ~5 Minuten dauern).

---

## 5. Bibliotheken installieren

> **WiFiManager** ist ab Roadmap-Feature 2 erforderlich. Installiere es
> zusammen mit den anderen Bibliotheken in diesem Schritt.

**Werkzeuge → Bibliotheken verwalten** öffnen und die folgenden
Bibliotheken installieren (Suchbegriff → Installieren):

| Suche nach | Autor | Version |
|---|---|---|
| `GxEPD2`        | Jean-Marc Zingg  | aktuelle (≥ 1.5.x) |
| `Adafruit GFX`  | Adafruit         | aktuelle (≥ 1.11.x) |
| `ArduinoJson`   | Benoit Blanchon  | **7.x** (wichtig!) |
| `WiFiManager`   | tzapu / tablatronics | aktuelle (≥ 2.0) |
| `Adafruit BME280 Library` | Adafruit | aktuelle (nur wenn Sensor verbaut) |
| `Adafruit Unified Sensor` | Adafruit | (Abhängigkeit von BME280 → annehmen) |
| `Adafruit BusIO` | Adafruit        | (wird meist als Abhängigkeit von GFX automatisch vorgeschlagen → annehmen) |

> **WiFi**, **HTTPClient** und **WiFiClientSecure** sind bereits
> Bestandteil des ESP32-Cores und müssen nicht separat installiert werden.

---

## 6. Projektdateien öffnen

1. Lade das Projekt herunter (ZIP von GitHub oder `git clone`).
2. Stelle sicher, dass der **Ordnername** mit dem
   `.ino`-Dateinamen übereinstimmt — also:

   ```
   AstroOyInk/
     ├── AstroOyInk.ino    ← gleicher Name wie Ordner!
     ├── config.h
     ├── src/
     ├── ...
   ```

3. Doppelklick auf `AstroOyInk.ino`.
4. Die Arduino IDE öffnet **alle** `.ino`/`.h`/`.cpp`-Dateien des Ordners
   automatisch in Tabs.

---

## 7. `config.h` anpassen

Im Tab **`config.h`** die folgenden Werte eintragen:

```cpp
#define WIFI_SSID       "MeinWLAN"
#define WIFI_PASSWORD   "meinpasswort123"

#define LOCATION_NAME   "Berlin"          // Anzeigename
#define LOCATION_LAT    52.5200f          // Breitengrad
#define LOCATION_LON    13.4050f          // Längengrad
```

> **Koordinaten finden:** auf <https://www.google.com/maps> einen Rechtsklick
> an deinen Standort machen — die ersten Zahlen sind Lat / Lon.

Falls du einen **anderen Pin** für das Display verwendest, hier ändern:

```cpp
#define EPD_PIN_BUSY    25
#define EPD_PIN_RST     26
// ...
```

> **Niemals echte WLAN-Daten in ein öffentliches Repo committen!**
> Siehe Sicherheits-Hinweis im [README](README.de.md).

### Display-Sprache (Deutsch / Englisch)

Alle Texte auf dem Display sind wahlweise deutsch oder englisch:

```cpp
#define DISPLAY_LANG    LANG_DE   // Standard; LANG_EN = Englisch
```

Mit `LANG_EN` erscheinen alle Bildschirmtexte, das Datumsformat
(„Sun 29 Nov“ statt „So 29.11.“), die Wochentage, die Mondphasen und die
Feldbezeichnungen im Captive Portal auf Englisch. Die Texte selbst stehen in
`src/common/lang.h`. Das Layout lässt sich vorab ohne ESP32 prüfen:

```bash
tools/preview/build_preview.sh --lang en   # → tools/preview/out/*.png
```

---

## 8. Board und Port auswählen

1. **Werkzeuge → Board → esp32** → Wähle dein Board:
   - Standard-DevKit → `ESP32 Dev Module`
   - Waveshare Driver Board → `ESP32 Dev Module`
   - Lolin D32 → `WEMOS LOLIN32`
2. **Werkzeuge → Port** → den passenden COM-Port wählen
   *(Windows: `COM3` o. ä.; macOS: `/dev/cu.usbserial-…`;
   Linux: `/dev/ttyUSB0`).*
3. Empfohlene weitere Einstellungen:
   - **Upload Speed:** `921600`
   - **Flash Frequency:** `80 MHz`
   - **Partition Scheme:** `Minimal SPIFFS (1.9MB APP with OTA)` —
     **wichtig:** Mit ESP32-Core 3.x ist die Firmware ~1,34 MB groß und
     passt nicht mehr in die Default-Partition (1,25 MB). OTA bleibt mit
     diesem Schema erhalten.
   - **PSRAM:** *Disabled* (ein Standard-WROOM hat kein PSRAM; bei
     einem WROVER kann es *Enabled* bleiben)

---

## 9. Kompilieren und Flashen

1. Klick auf das **Häkchen-Symbol** oben links (✓) → **Überprüfen**.
   Beim ersten Mal dauert es ~1–2 Minuten. Am Ende sollte unten stehen:

   ```
   Sketch uses XXX bytes (XX%) of program storage space.
   Global variables use YYY bytes (YY%) of dynamic memory.
   ```

2. Falls **„BOOT" / „EN"-Tasten** auf deinem Board sind: ESP32 in den
   Flash-Modus bringen, indem du **BOOT gedrückt hältst** und kurz
   **EN/RST** drückst (manche Boards machen das automatisch).
3. Klick auf das **Pfeil-Symbol** (→) → **Hochladen**.
4. Es erscheint:

   ```
   Connecting....__
   Writing at 0x00010000...
   ...
   Hash of data verified.
   Leaving... Hard resetting via RTS pin...
   ```

5. Fertig — der ESP32 startet automatisch neu.

---

## 10. WLAN per Captive Portal konfigurieren

Beim **ersten Start** (oder wenn das gespeicherte WLAN nicht erreichbar ist)
öffnet AstroOyInk automatisch ein eigenes WLAN-Netz und zeigt die
Verbindungsanleitung auf dem E-Paper:

1. **E-Paper zeigt:** `WLAN-Konfiguration erforderlich`
   sowie den AP-Namen (z. B. `AstroOyInk-AB12CD`) und die IP `192.168.4.1`.
2. **Smartphone oder PC:** Mit dem WLAN `AstroOyInk-XXXXXX` verbinden.
3. **Browser öffnen:** `192.168.4.1` aufrufen.
   *(Bei Android/iOS erscheint oft automatisch ein „Login erforderlich"-Popup.)*
4. **Formular ausfüllen:**
   - WLAN-SSID und Passwort (Pflichtfelder)
   - Ort, Breitengrad, Längengrad
   - Zeitzone (POSIX-String, z. B. `CET-1CEST,M3.5.0,M10.5.0/3`)
   - Update-Intervall in Sekunden (Standard: 3600)
   - N.I.N.A. Host und Port (optional, für SESSION-Modus — siehe Schritt 12)
5. **„Speichern" klicken** — der ESP32 startet neu und verbindet sich automatisch.

> **Portal-Timeout:** Nach **3 Minuten** ohne Eingabe schließt das Portal.
> Der ESP32 geht in Deep-Sleep und versucht beim nächsten Aufwachen erneut.

> **Konfiguration ändern:** WLAN wechseln oder Standort korrigieren?
> Im Seriellen Monitor `clearConfig()` aufrufen oder `WIFI_MANAGER_TIMEOUT_S`
> auf 0 setzen, dann flashen — das löscht die NVS-Werte und öffnet beim
> nächsten Start erneut das Portal.

---

## 11. OTA-Updates (Firmware per Netzwerk)

Mit OTA (Over-The-Air) kannst du neue Firmware einspielen, **ohne den ESP32
per USB anzuschließen** — solange er im WLAN eingebucht ist.

### Voraussetzung

Arduino IDE 2.x ist geöffnet und im gleichen WLAN wie der ESP32.
**ArduinoOTA** ist Bestandteil des ESP32-Cores und muss nicht separat
installiert werden.

### Wie es funktioniert

Nach einem **Kaltstart** (Reset-Taste oder Strom an) öffnet AstroOyInk
**30 Sekunden** lang ein OTA-Empfangsfenster. Nach dem Aufwachen aus dem
Deep-Sleep nicht – jedes Fenster kostet rund 1 mAh Akku. Im `DEBUG_MODE`
ist es bei jedem Zyklus offen. In dieser Zeit ist der ESP32 als
**`astrooyink`** (mDNS: `astrooyink.local`) im Netz sichtbar.

### OTA-Update einspielen

1. **RST** am ESP32 drücken (oder Strom kurz trennen).
2. Im Seriellen Monitor (optional) siehst du:
   ```
   [OTA] Bereit — Hostname: 'astrooyink'
   [OTA] Wartenfenster 30000 ms ...
   ```
3. In der Arduino IDE: **Werkzeuge → Port** — dort erscheint zusätzlich
   zum COM-Port ein Netzwerk-Eintrag `astrooyink at 192.168.x.x`.
   Diesen auswählen.
4. Sketch wie gewohnt hochladen (→). Der Upload läuft nun per Netzwerk.
5. Nach dem Update startet der ESP32 automatisch neu.

> **Fenster verpasst?** Einfach noch einmal RST drücken.

### Passwort setzen (optional)

In `config.h`:

```cpp
#define OTA_PASSWORD    "meinGeheimesPasswort"
```

Die Arduino IDE fragt dann beim ersten OTA-Upload nach dem Passwort.
Leer lassen (`""`) deaktiviert den Passwortschutz.

### Hostname ändern

```cpp
#define OTA_HOSTNAME    "mein-astro-display"
```

Der ESP32 ist dann als `mein-astro-display.local` erreichbar.

---

## 12. SESSION-Modus: N.I.N.A. einbinden

Der SESSION-Modus zeigt Live-Telemetrie einer laufenden N.I.N.A.-Sequenz
direkt auf dem Display. Der Wechsel WEATHER ↔ SESSION passiert **automatisch**
— sobald N.I.N.A. erreichbar ist und eine Sequenz läuft.

### Voraussetzungen

- **N.I.N.A. 3.x** mit installiertem **Advanced API Plugin**
  (im N.I.N.A. Plugin-Manager suchen: „Advanced API")
- ESP32 und N.I.N.A.-PC im **gleichen Heimnetz**
- Nur für einen festen Host: N.I.N.A.-PC-Hostname oder IP (z. B. `astro-pc.local` oder `192.168.1.42`).
  Ohne Eintrag findet AstroOyInk den PC per **Auto-Discovery** selbst.

### N.I.N.A.-Host: automatisch oder fest

**Automatisch (Standard):** Das Feld **„N.I.N.A. Host"** im Portal leer lassen.
AstroOyInk prüft bei jedem Aufwachen die zuletzt gefundene Adresse. Antwortet
sie nicht, durchsucht es das eigene /24-Netz (z. B. `192.168.1.x`) nach Port
1888 und bestätigt jeden Treffer über die Advanced API. Der Scan dauert ca. 8 s
und läuft nur von 1 h vor Sonnenuntergang bis 1 h nach Sonnenaufgang:

```cpp
#define NINA_AUTO_DISCOVERY  1      // 0 = aus, leerer Host = kein SESSION-Modus
#define NINA_SCAN_MARGIN_S   3600   // Puffer um Sonnenuntergang/-aufgang
```

Im Serial Monitor erscheint die Suche als `[NINA] Suche N.I.N.A. in …` bzw.
`[NINA] Gefunden: …`.

**Fester Host — WiFiManager-Portal (kein Re-Flash):**

1. Portal öffnen (WLAN trennen oder `WIFI_MANAGER_TIMEOUT_S 0` setzen → neu flashen).
2. Im Formular die Felder **„N.I.N.A. Host"** und **„N.I.N.A. Port"** ausfüllen.
3. Port ist standardmäßig **1888**.
4. Speichern → Gerät startet neu.

**Fester Host — `config.h`:**

```cpp
// In config.h die Zeile auskommentieren und anpassen:
// #define NINA_HOST_DEFAULT   "astro-pc.local"
// #define NINA_PORT_DEFAULT   1888
```

> **Hinweis:** `config.h`-Werte gelten nur als Erstwert wenn NVS leer ist.
> Danach haben die Portal-Einstellungen Vorrang.

### Was das Display im SESSION-Modus zeigt

![SESSION-Modus, pixelgenaue Vorschau](docs/images/display_session_preview.png)

- **SEQUENZ:** aktuelles Target groß, Target i/n, Status und ein
  Fortschrittsbalken der Subs im aktuellen Target.
- **KAMERA / GUIDING / MOUNT:** je ein Leitwert groß — HFR des letzten
  Bildes, RMS gesamt, Zeit bis zum Meridian-Flip mit ungefährer Uhrzeit
  („bis Flip ~23:15“, auf 5 min gerundet) — darunter die Details (Filter,
  Belichtung, Sensor-Temperatur ist/soll und Kühlerleistung; RA/Dec-RMS,
  Status; RA/Dec, Alt/Az, Pier-Seite).
- **NACHT:** Mondphase, Mondhöhe und Himmelsaufhellung (lokal berechnet,
  kein Netz nötig) sowie der Sonnenaufgang aus dem letzten Wetterabruf.

### Warnungen im SESSION-Modus

| Zustand | Anzeige BWR | Anzeige B/W |
|---|---|---|
| Guiding RMS ≥ 1,0″ | RMS-Wert **rot**, „Guiding unruhig“ **rot** | „Guiding unruhig“ invertiert |
| Guiding verloren | RMS-Wert **rot**, „Guiding verloren“ **rot** | „Guiding verloren“ invertiert |
| Flip in < 10 min | Flip-Countdown **rot** | Flip-Countdown schwarz |
| Objekthöhe < 20° | Alt/Az **rot** | Alt/Az schwarz |
| Sensor > 1,5 K vom Soll oder Kühler aus | Sensor-Temperatur **rot** | Sensor-Temperatur schwarz |
| Slewing / Pausiert | Status-Text **rot** | Status-Text schwarz |

Den Guiding-Schwellwert anpassen:

```cpp
#define GUIDING_WARN_RMS_ARCSEC  1.0f   // Standard: 1,0 Bogensekunden
```

### B/W-Display (kein Rot)

Wer ein reines Schwarz/Weiß-E-Paper-Display verwendet:

```cpp
#define DISPLAY_HAS_RED  0   // 0 = kein Rot, Warnungen invertiert statt rot
```

### Update-Intervall

Im SESSION-Modus wacht das Gerät alle 5 Minuten auf, aktualisiert und
schläft dazwischen im Deep-Sleep.
Das Intervall ist anpassbar:

```cpp
#define SESSION_REFRESH_INTERVAL_S  300UL   // 5 Minuten (Standard)
```

Wenn N.I.N.A. nicht mehr erreichbar ist oder keine Sequenz läuft, wechselt
das Gerät **automatisch** zurück in den WEATHER-Modus und geht in Deep-Sleep.

---

## 13. Erstes Startverhalten (nach WLAN-Konfiguration)

Direkt nach dem Hochladen passiert Folgendes:

1. **Seriellen Monitor** öffnen (Lupe oben rechts oder `Strg/Cmd+Shift+M`),
   Baudrate auf **115200** stellen.
2. Du siehst Ausgaben wie:

   ```
   === AstroOyInk Boot #1 ===
   [WIFI] Connecting to MeinWLAN .....
   [WIFI] OK, IP: 192.168.1.42
   [TIME] NTP sync ok: 1745247600
   [API] URL: https://api.open-meteo.com/v1/forecast?latitude=...
   [HTTP] payload bytes: 28534
   [API] OK: 120 hourly, 5 daily
   [RENDER] Dashboard …
   [SLEEP] going to sleep for 3500 s ...
   ```

3. Während `[RENDER] Dashboard …` brummt das Display ~15–25 Sekunden
   und blinkt mehrfach (Schwarz → Rot → Weiß-Phase). Das ist **normal**
   bei 3-Color-E-Paper.
4. Anschließend siehst du das fertige Dashboard.
5. Die LED auf dem Board geht aus (Deep-Sleep), das Display behält die
   Anzeige stromlos bei.
6. Beim **nächsten Aufwachen** (planmäßig zur nächsten vollen Stunde)
   wiederholt sich der Vorgang.

### Was passiert, wenn etwas fehlschlägt?

- **Kein WLAN beim Erststart** → Fallback-Bildschirm „Erststart / Fehler —
  Kein WLAN", danach Schlafen, in 1 h erneuter Versuch.
- **Kein WLAN beim x-ten Start** → Anzeige bleibt stehen (E-Ink behält
  letztes Bild), Logs zeigen den Fehler, Gerät versucht es in 1 h erneut.
- **Open-Meteo erreichbar, aber JSON-Fehler** → wird im Log gemeldet,
  Anzeige bleibt stehen.

---

## 14. Fehlerbehebung

| Symptom | Mögliche Ursache & Lösung |
|---|---|
| Beim Hochladen: `A fatal error occurred: Failed to connect to ESP32` | BOOT-Taste während des Uploads gedrückt halten, oder USB-Kabel/Port wechseln (manche Kabel sind reine Ladekabel ohne Daten). |
| Display bleibt **komplett weiß** | Pinbelegung in `config.h` prüfen, VCC darf **NICHT 5 V** sein — nur 3.3 V. |
| Display zeigt **Streifen / Geisterbild** | Einmal komplettes Refresh abwarten (15–25 s). Bei dauerhaftem Geisterbild: Display 30 s vom Strom trennen, danach erneut starten. |
| Serielle Ausgabe: `[HTTP] GET failed: -1` | Open-Meteo nicht erreichbar (DNS-Problem? WLAN ohne Internet?). Versuche die URL aus dem Log im Browser. |
| Serielle Ausgabe: `[API] JSON parse error: NoMemory` | ArduinoJson **6.x** statt **7.x** installiert. Im Library Manager auf 7.x updaten. |
| `Brownout detector was triggered` im Serial Monitor | Die Versorgung schafft die WLAN-Spitzen (~500 mA) nicht. Pufferelko (1500 µF an 3V3) prüfen bzw. vergrößern. |
| Akkuanzeige springt oder zeigt Unsinn | Teiler wirklich 2 × 100 kΩ an GPIO34? `BATT_VOLTAGE_DIVIDER` passend? Im Serial Monitor `[BATT] V=…` mit Multimeter am Akku vergleichen. |
| Anzeige steht **stundenlang still**, kein Update | Im seriellen Monitor prüfen (USB anschließen → RST drücken). Gerät kommt aus Deep-Sleep nur über internen Timer; bei stark verbrauchter Batterie ggf. neu laden. |
| Sommer/Winter-Zeit stimmt nicht | `TIMEZONE_POSIX` in `config.h` korrekt gesetzt? Default `CET-1CEST,M3.5.0,M10.5.0/3` ist für Mitteleuropa korrekt. |
| Kompilierfehler `'GxEPD2_750c_Z08' was not declared` | GxEPD2-Bibliothek auf ≥ 1.5.x aktualisieren. Für 800×480 B/W/R ist `Z08` korrekt (in `src/rendering/display_base.cpp`). |
| Kompilierfehler `'JsonDocument' was not declared` | ArduinoJson **7.x** notwendig. Update über Library Manager. |
| Kompilierfehler `WiFiManager.h: No such file or directory` (oder `Adafruit_BME280.h`) | Bibliothek fehlt, z. B. nach Neuinstallation der Arduino IDE. Laut [Abschnitt 5](#5-bibliotheken-installieren) über den Library Manager nachinstallieren. |
| Fehler `Der Sketch ist zu groß` / `Textbereich überschreitet den verfügbaren Platz` | Partition Scheme auf `Minimal SPIFFS (1.9MB APP with OTA)` stellen (siehe [Abschnitt 8](#8-board-und-port-auswählen)). |
| Display sieht aus wie gewünscht, aber **Werte sehen falsch aus** | Koordinaten geprüft? Lat/Lon vertauscht? Der erste Test: `LOCATION_LAT=52.52` und `LOCATION_LON=13.405` sollte „Berlin" plausibles Wetter geben. |
| **SESSION-Modus erscheint nie**, obwohl N.I.N.A. läuft | Advanced API Plugin in N.I.N.A. installiert und gestartet? Port 1888 in der Windows-Firewall freigegeben? Host-Eintrag im Portal/`config.h` korrekt? Bei Auto-Discovery: N.I.N.A.-PC im gleichen /24-Netz und tagsüber gestartet? Dann bis zum Abend warten oder ESP32 per Reset neu starten (Kaltstart sucht immer). Mit `http://HOST:1888/v2/api/version` im Browser testen. |
| SESSION-Modus zeigt **„N.I.N.A. nicht erreichbar"** oder bleibt bei WEATHER | Sequenz wirklich gestartet? Umgeschaltet wird nur, wenn ein Knoten in `sequence/state` den Status `RUNNING` hat (nur geöffnet reicht nicht). Das serielle Log unterscheidet „N.I.N.A. nicht erreichbar“ und „Erreichbar, aber keine Sequenz mit Status RUNNING“. |
| **Guiding-Werte immer 0** | N.I.N.A. Guider (PHD2 / DirectGuider) muss mit N.I.N.A. verbunden und aktiv sein. Wert bleibt 0 solange kein Guider angebunden ist. |
| **Meridian-Flip-Countdown fehlt** | Einige Mount-Treiber liefern `TimeToMeridianFlip` nicht. Bekanntes API-Limit — Wert zeigt dann „--". |

---

## Du hast es geschafft 🌌

Hänge das Display ans Fenster, schließe Strom an, und beim nächsten
klaren Wetter siehst du sofort: **GUT** mit Sternen → Teleskop raus!

Bei Fragen / Bugs / Verbesserungsvorschlägen: GitHub-Issue eröffnen —
siehe auch [CONTRIBUTING.de.md](CONTRIBUTING.de.md).
Clear skies!
