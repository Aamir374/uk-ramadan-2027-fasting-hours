# UK Ramadan 2027 fasting hours

Fajr, sunset and fast length for 16 UK towns and cities, for each day from 8 February to 9 March 2027.

## What the data shows

Fasts start shorter in the north of the UK and finish longer there. The order switches around 1 March.

| City | 8 February | 9 March | Increase |
|---|---|---|---|
| Lerwick | 10h 57m | 13h 31m | 2h 34m |
| Glasgow | 11h 14m | 13h 22m | 2h 08m |
| Bradford | 11h 21m | 13h 20m | 1h 59m |
| Birmingham | 11h 25m | 13h 17m | 1h 52m |
| London | 11h 28m | 13h 17m | 1h 49m |
| Plymouth | 11h 31m | 13h 16m | 1h 45m |

## Files

| File | Contents |
|---|---|
| `daily-times.csv` | Fajr, sunset and fast length for every city and day (480 rows) |
| `city-summary.csv` | First and last fast for each city, with coordinates |
| `calculate.py` | Python script that rebuilds both CSV files |

To rebuild the data:

```bash
pip install astral
python calculate.py
```

## Method

- Fast length runs from Fajr to sunset.
- Fajr is when the sun is 18 degrees below the horizon.
- Times are calculated for each city centre with the [astral](https://pypi.org/project/astral/) library.
- All times are in GMT, rounded to the nearest minute.

## Before you use these times

- **Dates are provisional.** The start and end of Ramadan depend on the moon sighting and may move by a day.
- **Mosque timetables can differ.** Mosques use different Fajr methods, so follow your local mosque for fasting and prayer.
- **The Fajr angle matters.** With 15 degrees instead of 18, fasts are about 20 to 25 minutes shorter, and the north-south switch comes around 4 March. Change `FAJR_ANGLE` in `calculate.py` to test this.

## Reuse

The data is free to use under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please credit [Masjid Times](https://masjidtimes.uk).

Found an error, or want another town added? Open an issue in this repository.
