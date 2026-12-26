"""Rebuild the CSV files. Needs: pip install astral"""
import csv
from datetime import date, timedelta, timezone
from astral import Observer
from astral.sun import dawn, sunset

FAJR_ANGLE = 18  # degrees below the horizon
START, DAYS = date(2027, 2, 8), 30
CITIES = {
    "Aberdeen": (57.1497, -2.0943), "Belfast": (54.5973, -5.9301),
    "Birmingham": (52.4862, -1.8904), "Bradford": (53.7960, -1.7594),
    "Cardiff": (51.4816, -3.1791), "Edinburgh": (55.9533, -3.1883),
    "Glasgow": (55.8642, -4.2518), "Inverness": (57.4778, -4.2247),
    "Leeds": (53.8008, -1.5491), "Leicester": (52.6369, -1.1398),
    "Lerwick": (60.1530, -1.1493), "London": (51.5074, -0.1278),
    "Manchester": (53.4808, -2.2426), "Newcastle": (54.9783, -1.6178),
    "Plymouth": (50.3755, -4.1427), "Southampton": (50.9097, -1.4044),
}

def minutes(t):
    return t.hour * 60 + t.minute + round(t.second / 60)

def hhmm(m):
    return f"{m // 60:02d}:{m % 60:02d}"

daily, summary = [], []
for city, (lat, lon) in CITIES.items():
    place, lengths = Observer(lat, lon), []
    for i in range(DAYS):
        day = START + timedelta(days=i)
        fajr = minutes(dawn(place, day, depression=FAJR_ANGLE, tzinfo=timezone.utc))
        sun = minutes(sunset(place, day, tzinfo=timezone.utc))
        lengths.append(sun - fajr)
        daily.append([city, day.isoformat(), hhmm(fajr), hhmm(sun), hhmm(sun - fajr), sun - fajr])
    summary.append([city, lat, lon, hhmm(lengths[0]), hhmm(lengths[-1]), lengths[-1] - lengths[0]])

def save(name, header, rows):
    with open(name, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([header] + rows)

save("daily-times.csv", ["city", "date", "fajr_gmt", "sunset_gmt", "fast_length", "fast_minutes"], daily)
save("city-summary.csv", ["city", "latitude", "longitude", "fast_length_8_feb", "fast_length_9_mar", "increase_minutes"], summary)
