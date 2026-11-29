// =====================================================================
//  test_lang.cpp
//  Wird zweimal gebaut (DISPLAY_LANG=LANG_DE und =LANG_EN). Fehlt ein
//  T_*-Makro in einer Sprache, bricht schon der Compiler ab. Zur Laufzeit:
//  Arraylaengen, keine leeren Texte, keine Umlaute (GFX-Fonts).
// =====================================================================
#include <cstdio>
#include <cstring>
#include "../src/common/lang.h"

static int fails = 0;

static void check(const char* key, const char* s) {
  bool ok = s && s[0];
  for (const unsigned char* p = (const unsigned char*)s; ok && *p; p++) {
    if (*p >= 0x80) ok = false;   // Nicht-ASCII → kann der Font nicht
  }
  if (!ok) { printf("  %-22s '%s' FAIL\n", key, s ? s : "(null)"); fails++; }
}
#define C(k) check(#k, k)

template <size_t N>
static void checkArr(const char* key, const char* const (&a)[N], size_t want) {
  if (N != want) { printf("  %s: %zu statt %zu Eintraege FAIL\n", key, N, want); fails++; }
  for (size_t i = 0; i < N; i++) check(key, a[i]);
}

int main() {
  printf("DISPLAY_LANG = %s\n", DISPLAY_LANG == LANG_EN ? "EN" : "DE");
  static const char* const WD[] = T_WEEKDAYS;  checkArr("T_WEEKDAYS", WD, 7);
  static const char* const MO[] = T_MONTHS;    checkArr("T_MONTHS",   MO, 12);
  static const char* const DI[] = T_DIRS;      checkArr("T_DIRS",     DI, 8);

  C(T_MOON_NEW); C(T_MOON_WAX_CRES); C(T_MOON_FIRST_Q); C(T_MOON_WAX_GIB);
  C(T_MOON_FULL); C(T_MOON_WAN_GIB); C(T_MOON_LAST_Q); C(T_MOON_WAN_CRES);
  C(T_UPDATED); C(T_NOW); C(T_NO_DATA); C(T_DEW); C(T_INDOOR);
  C(T_NIGHT_RATING); C(T_GOOD); C(T_MODERATE); C(T_BAD); C(T_NO_NIGHT); C(T_NIGHT);
  C(T_WARN_WIND_DEW); C(T_WARN_WIND); C(T_WARN_DEW);
  C(T_CLOUDS_NIGHT); C(T_CLOUDS); C(T_SEEING); C(T_TRANSPARENCY);
  C(T_NO_NIGHT_HOURS_DS); C(T_NO_NIGHT_HOURS); C(T_HOUR); C(T_CLOUDS_PCT); C(T_MOON_ROW);
  C(T_CH_TEMP); C(T_CH_WIND); C(T_CH_HUMIDITY); C(T_CH_RAIN);
  C(T_SKY_DARK); C(T_SKY_MEDIUM); C(T_SKY_BRIGHT); C(T_MOON); C(T_ILLUMINATED);
  C(T_ALTITUDE); C(T_BELOW_HORIZON); C(T_NO_WEATHER); C(T_FIRST_START); C(T_PLEASE_WAIT);
  C(T_CHECK_WIFI); C(T_PORTAL_TITLE); C(T_PORTAL_HEAD); C(T_PORTAL_STEP1);
  C(T_PORTAL_STEP2); C(T_PORTAL_STEP3); C(T_PORTAL_TIMEOUT);
  C(T_CAMERA); C(T_HFR); C(T_NOT_CONNECTED); C(T_FILTER); C(T_EXPOSURE); C(T_SENSOR);
  C(T_OFF); C(T_SET_COOLER); C(T_GUIDING); C(T_RMS_TOTAL); C(T_NO_GUIDER); C(T_STATUS);
  C(T_GUIDING_LOST); C(T_GUIDING_ROUGH); C(T_GUIDING_OK); C(T_TO_FLIP); C(T_MOUNT);
  C(T_WEST); C(T_EAST); C(T_PIER); C(T_SEQUENCE); C(T_TARGET); C(T_REMAINING);
  C(T_NIGHT_HEAD); C(T_SUNRISE); C(T_NINA_UNREACHABLE); C(T_NINA_NOT_FOUND);
  C(T_NO_WIFI); C(T_NO_NTP); C(T_NO_WEATHER_SHORT); C(T_ST_ACTIVE); C(T_ST_PAUSED);
  C(T_P_LOCATION); C(T_P_LAT); C(T_P_LON); C(T_P_TZ); C(T_P_INTERVAL);
  C(T_P_NINA_AUTO); C(T_P_NINA_OPT);

  printf(fails ? "%d FAIL\n" : "alle Texte OK\n", fails);
  return fails ? 1 : 0;
}
