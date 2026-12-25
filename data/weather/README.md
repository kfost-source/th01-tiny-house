# Weather for the five study cities

Five files, 1.9 MB together, zipped with gzip. The rebuild unpacks them into `_scratch/weather/` by itself, so **no internet is needed for them**. They were fetched on 2026-12-24 by `reports/gate-0/budget_check.py`; with them that script gives exactly the stored `budget_results.json` and `climate_monthly.csv` again.

| | |
| --- | --- |
| Source | NASA Langley Research Center, [POWER Project](https://power.larc.nasa.gov/), hourly point data, community RE |
| Address the script asks | `https://power.larc.nasa.gov/api/temporal/hourly/point` |
| Years, time | 2023, 2024, 2025, every hour, UTC |
| Places | Denver 39.74, -104.99; Minneapolis 44.98, -93.27; Seattle 47.61, -122.33; Phoenix 33.45, -112.07; Atlanta 33.75, -84.39 |
| Columns | `ghi`, `dni`, `dhi`: sun on flat ground, straight from the sun, from the sky; `temp_air` °C; `relative_humidity` %; `pressure` Pa |
| Changes we make | Gaps of up to 6 hours filled in a straight line; pressure from kPa to Pa |

**To fetch them again:** delete the file here and in `_scratch/weather/`, then run the script. It needs the internet, no account and no key. NASA may correct old values, so a fresh copy can differ a little.

**Still unknown:** the version number of NASA's hourly data on that day. The script did not write it down.

**Terms, read on 2026-12-24:** the [registry of open data](https://registry.opendata.aws/nasa-power/) says "There are no restrictions on the use, access, and/or download of data from the NASA POWER Project" and lists CC BY 4.0, so copies are stored here with this [credit](https://power.larc.nasa.gov/docs/referencing/): *The data was obtained from the National Aeronautics and Space Administration (NASA) Langley Research Center (LaRC) Prediction of Worldwide Energy Resource (POWER) Project's Hourly data on 2026/12/24.* The files keep NASA's terms; the project's own licenses do not cover them. It also asks, as a courtesy, for a message when the data is passed on. Nobody has been written to.
