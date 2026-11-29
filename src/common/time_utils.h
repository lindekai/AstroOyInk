// =====================================================================
//  time_utils.h
//  Author:  Kai Linde
//  Credits: Dark Matters Discord
// =====================================================================
#ifndef ASTRO_TIME_UTILS_H
#define ASTRO_TIME_UTILS_H

#include <Arduino.h>
#include <time.h>

// Zeit per NTP synchronisieren. Blockiert bis ~10 s.
// posixTz: POSIX-TZ-String, z.B. "CET-1CEST,M3.5.0,M10.5.0/3"
// Liefert true, wenn die Zeit plausibel gesetzt wurde.
bool timeSyncNTP(const char* posixTz);

// Wandelt einen ISO-8601-String "YYYY-MM-DDTHH:MM" (lokal) in time_t (lokal).
// Für Open-Meteo, das bei timezone= Lokalzeit liefert.
time_t parseIsoLocal(const char* iso);

// "HH:MM" formatieren
void   formatHHMM(time_t t, char* out, size_t outLen);

// "Tag DD.MM. HH:MM" formatieren
void   formatLong(time_t t, char* out, size_t outLen);

// "Mo", "Di", ... bzw. "Mon", "Tue", ... je nach DISPLAY_LANG
const char* shortWeekday(time_t t);

// "Mo 29.11." bzw. "Mon 29 Nov" (Lokalzeit)
void formatShortDate(time_t t, char* out, size_t outLen);

#endif // ASTRO_TIME_UTILS_H
