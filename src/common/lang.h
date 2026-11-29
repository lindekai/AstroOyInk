// =====================================================================
//  lang.h
//  Alle Texte, die auf dem Display (und im Captive Portal) erscheinen.
//  Sprache per DISPLAY_LANG in config.h: LANG_DE (Standard) oder LANG_EN.
//
//  Makros statt Variablen, damit sie in snprintf-Formaten verkettet
//  werden koennen:  snprintf(buf, n, T_UPDATED " %s", hhmm);
//
//  Regeln: keine Umlaute (GFX-Fonts haben keine), Grad als Backtick.
//  Neuer Text → in BEIDEN Bloecken eintragen; tests/test_lang.cpp
//  kompiliert beide Sprachen und faellt sonst um.
// =====================================================================
#ifndef ASTROOYINK_LANG_H
#define ASTROOYINK_LANG_H

#define LANG_DE 0
#define LANG_EN 1

#include "../../config.h"

#ifndef DISPLAY_LANG
#define DISPLAY_LANG LANG_DE
#endif

#if DISPLAY_LANG == LANG_EN
// ---------------------------------------------------------------- EN --
#define T_WEEKDAYS        {"Sun","Mon","Tue","Wed","Thu","Fri","Sat"}
#define T_MONTHS          {"Jan","Feb","Mar","Apr","May","Jun", \
                           "Jul","Aug","Sep","Oct","Nov","Dec"}
#define T_DATE_EN         1          // "Sun 29 Nov" statt "So 29.11."

#define T_MOON_NEW        "New Moon"
#define T_MOON_WAX_CRES   "Wax. Crescent"
#define T_MOON_FIRST_Q    "First Quarter"
#define T_MOON_WAX_GIB    "Wax. Gibbous"
#define T_MOON_FULL       "Full Moon"
#define T_MOON_WAN_GIB    "Wan. Gibbous"
#define T_MOON_LAST_Q     "Last Quarter"
#define T_MOON_WAN_CRES   "Wan. Crescent"

#define T_UPDATED         "Updated"
#define T_NOW             "NOW"
#define T_NO_DATA         "No data"
#define T_DEW             "Dew"
#define T_INDOOR          "Indoor"
#define T_NIGHT_RATING    "TONIGHT"
#define T_GOOD            "GOOD"
#define T_MODERATE        "FAIR"
#define T_BAD             "POOR"
#define T_NO_NIGHT        "NO NIGHT"
#define T_NIGHT           "Night"
#define T_WARN_WIND_DEW   "Wind + dew risk"
#define T_WARN_WIND       "Wind > 25 km/h"
#define T_WARN_DEW        "Dew risk (> 90 %)"
#define T_CLOUDS_NIGHT    "CLOUDS TONIGHT (%)"
#define T_CLOUDS          "Clouds"
#define T_SEEING          "Seeing"
#define T_TRANSPARENCY    "Transparency"
#define T_NO_NIGHT_HOURS_DS "No night hours in dataset."
#define T_NO_NIGHT_HOURS  "No night hours"
#define T_HOUR            "Time"
#define T_CLOUDS_PCT      "Clouds %"
#define T_MOON_ROW        "Moon"
#define T_CH_TEMP         "Temperature (`C)"
#define T_CH_WIND         "Wind (km/h)"
#define T_CH_HUMIDITY     "Humidity (%)"
#define T_CH_RAIN         "Rain (mm)"
#define T_SKY_DARK        "Sky: dark"
#define T_SKY_MEDIUM      "Sky: medium"
#define T_SKY_BRIGHT      "Sky: BRIGHT"
#define T_MOON            "MOON"
#define T_ILLUMINATED     "illuminated"
#define T_ALTITUDE        "Altitude"
#define T_BELOW_HORIZON   "below horizon"
#define T_NO_WEATHER      "No weather data available"
#define T_FIRST_START     "First start / error"
#define T_PLEASE_WAIT     "Please wait..."
#define T_CHECK_WIFI      "Check WiFi, configuration and internet access."
#define T_PORTAL_TITLE    "AstroOyInk - WiFi setup"
#define T_PORTAL_HEAD     "WiFi configuration required"
#define T_PORTAL_STEP1    "1.  Connect your phone or PC to this WiFi:"
#define T_PORTAL_STEP2    "2.  Open a browser and go to:"
#define T_PORTAL_STEP3    "3.  Fill in the form and save - the device restarts."
#define T_PORTAL_TIMEOUT  "The portal closes after 3 minutes, then retries."
#define T_DIRS            {"N","NE","E","SE","S","SW","W","NW"}
#define T_CAMERA          "CAMERA"
#define T_HFR             "HFR (px)"
#define T_NOT_CONNECTED   "not connected"
#define T_FILTER          "Filter"
#define T_EXPOSURE        "Exposure"
#define T_SENSOR          "Sensor"
#define T_OFF             "off"
#define T_SET_COOLER      "Target / cooler"
#define T_GUIDING         "GUIDING"
#define T_RMS_TOTAL       "RMS total"
#define T_NO_GUIDER       "no guider"
#define T_STATUS          "Status"
#define T_GUIDING_LOST    "Guiding lost"
#define T_GUIDING_ROUGH   "Guiding unsteady"
#define T_GUIDING_OK      "Guiding OK"
#define T_TO_FLIP         "to flip"
#define T_MOUNT           "MOUNT"
#define T_WEST            "West"
#define T_EAST            "East"
#define T_PIER            "Pier"
#define T_SEQUENCE        "SEQUENCE"
#define T_TARGET          "Target"
#define T_REMAINING       "left"
#define T_NIGHT_HEAD      "NIGHT"
#define T_SUNRISE         "Sunrise"
#define T_NINA_UNREACHABLE "N.I.N.A. unreachable"
#define T_NINA_NOT_FOUND  "N.I.N.A. not found"
#define T_NO_WIFI         "No WiFi"
#define T_NO_NTP          "No NTP time"
#define T_NO_WEATHER_SHORT "No weather data"
#define T_ST_ACTIVE       "Active"
#define T_ST_PAUSED       "Paused"
// Captive Portal
#define T_P_LOCATION      "Location"
#define T_P_LAT           "Latitude"
#define T_P_LON           "Longitude"
#define T_P_TZ            "Time zone (POSIX)"
#define T_P_INTERVAL      "Update interval (s)"
#define T_P_NINA_AUTO     "N.I.N.A. host (empty = automatic)"
#define T_P_NINA_OPT      "N.I.N.A. host (optional)"

#else
// ---------------------------------------------------------------- DE --
#define T_WEEKDAYS        {"So","Mo","Di","Mi","Do","Fr","Sa"}
#define T_MONTHS          {"Jan","Feb","Mrz","Apr","Mai","Jun", \
                           "Jul","Aug","Sep","Okt","Nov","Dez"}
#define T_DATE_EN         0

#define T_MOON_NEW        "Neumond"
#define T_MOON_WAX_CRES   "Zun. Sichel"
#define T_MOON_FIRST_Q    "1. Viertel"
#define T_MOON_WAX_GIB    "Zun. Mond"
#define T_MOON_FULL       "Vollmond"
#define T_MOON_WAN_GIB    "Abn. Mond"
#define T_MOON_LAST_Q     "L. Viertel"
#define T_MOON_WAN_CRES   "Abn. Sichel"

#define T_UPDATED         "Stand"
#define T_NOW             "AKTUELL"
#define T_NO_DATA         "Keine Daten"
#define T_DEW             "Tau"
#define T_INDOOR          "Innen"
#define T_NIGHT_RATING    "NACHT-BEWERTUNG"
#define T_GOOD            "GUT"
#define T_MODERATE        "MITTEL"
#define T_BAD             "SCHLECHT"
#define T_NO_NIGHT        "KEINE NACHT"
#define T_NIGHT           "Nacht"
#define T_WARN_WIND_DEW   "Wind + Tau-Gefahr"
#define T_WARN_WIND       "Wind > 25 km/h"
#define T_WARN_DEW        "Tau-Gefahr (> 90 %)"
#define T_CLOUDS_NIGHT    "WOLKEN IN DER NACHT (%)"
#define T_CLOUDS          "Wolken"
#define T_SEEING          "Seeing"
#define T_TRANSPARENCY    "Transparenz"
#define T_NO_NIGHT_HOURS_DS "Keine Nachtstunden im Datensatz."
#define T_NO_NIGHT_HOURS  "Keine Nachtstunden"
#define T_HOUR            "Uhr"
#define T_CLOUDS_PCT      "Wolken %"
#define T_MOON_ROW        "Mond"
#define T_CH_TEMP         "Temperatur (`C)"
#define T_CH_WIND         "Wind (km/h)"
#define T_CH_HUMIDITY     "Feuchte (%)"
#define T_CH_RAIN         "Regen (mm)"
#define T_SKY_DARK        "Himmel: dunkel"
#define T_SKY_MEDIUM      "Himmel: mittel"
#define T_SKY_BRIGHT      "Himmel: HELL"
#define T_MOON            "MOND"
#define T_ILLUMINATED     "beleuchtet"
#define T_ALTITUDE        "Hoehe"
#define T_BELOW_HORIZON   "unter Horizont"
#define T_NO_WEATHER      "Keine Wetterdaten verfuegbar"
#define T_FIRST_START     "Erststart / Fehler"
#define T_PLEASE_WAIT     "Bitte warten..."
#define T_CHECK_WIFI      "Pruefe WLAN, Konfiguration und Internetzugang."
#define T_PORTAL_TITLE    "AstroOyInk - WLAN-Einrichtung"
#define T_PORTAL_HEAD     "WLAN-Konfiguration erforderlich"
#define T_PORTAL_STEP1    "1.  Smartphone oder PC mit folgendem WLAN verbinden:"
#define T_PORTAL_STEP2    "2.  Browser oeffnen und aufrufen:"
#define T_PORTAL_STEP3    "3.  Formular ausfuellen und speichern - das Geraet startet neu."
#define T_PORTAL_TIMEOUT  "Das Portal schliesst nach 3 Minuten, danach neuer Versuch."
#define T_DIRS            {"N","NO","O","SO","S","SW","W","NW"}
#define T_CAMERA          "KAMERA"
#define T_HFR             "HFR (px)"
#define T_NOT_CONNECTED   "nicht verbunden"
#define T_FILTER          "Filter"
#define T_EXPOSURE        "Belichtung"
#define T_SENSOR          "Sensor"
#define T_OFF             "aus"
#define T_SET_COOLER      "Soll / Kuehler"
#define T_GUIDING         "GUIDING"
#define T_RMS_TOTAL       "RMS gesamt"
#define T_NO_GUIDER       "kein Guider"
#define T_STATUS          "Status"
#define T_GUIDING_LOST    "Guiding verloren"
#define T_GUIDING_ROUGH   "Guiding unruhig"
#define T_GUIDING_OK      "Guiding OK"
#define T_TO_FLIP         "bis Flip"
#define T_MOUNT           "MOUNT"
#define T_WEST            "West"
#define T_EAST            "Ost"
#define T_PIER            "Pier"
#define T_SEQUENCE        "SEQUENZ"
#define T_TARGET          "Target"
#define T_REMAINING       "noch"
#define T_NIGHT_HEAD      "NACHT"
#define T_SUNRISE         "Sonnenaufgang"
#define T_NINA_UNREACHABLE "N.I.N.A. nicht erreichbar"
#define T_NINA_NOT_FOUND  "N.I.N.A. nicht gefunden"
#define T_NO_WIFI         "Kein WLAN"
#define T_NO_NTP          "Keine NTP-Zeit"
#define T_NO_WEATHER_SHORT "Keine Wetterdaten"
#define T_ST_ACTIVE       "Aktiv"
#define T_ST_PAUSED       "Pausiert"
// Captive Portal
#define T_P_LOCATION      "Ort"
#define T_P_LAT           "Breitengrad"
#define T_P_LON           "Laengengrad"
#define T_P_TZ            "Zeitzone (POSIX)"
#define T_P_INTERVAL      "Update-Intervall (s)"
#define T_P_NINA_AUTO     "N.I.N.A. Host (leer = automatisch)"
#define T_P_NINA_OPT      "N.I.N.A. Host (opt.)"
#endif

#endif // ASTROOYINK_LANG_H
