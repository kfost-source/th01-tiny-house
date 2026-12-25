# Weather for the five study cities

**No weather file is stored here yet.** You do not have to do anything: the first time `python tools/rebuild.py` (or `python reports/gate-0/budget_check.py`) runs, it fetches the weather from NASA and keeps it in `_scratch/weather/`. That needs the internet, no account and no key. It worked on a clean machine on 2026-12-25, see [the clean rebuild report](../../reports/gate-4/clean-rebuild.md).

| | |
| --- | --- |
| Source | NASA Langley Research Center, [POWER Project](https://power.larc.nasa.gov/), hourly point data, community RE |
| Address the script asks | `https://power.larc.nasa.gov/api/temporal/hourly/point` |
| Years, time | 2023, 2024, 2025, every hour, UTC |
| Places | Denver 39.74, -104.99; Minneapolis 44.98, -93.27; Seattle 47.61, -122.33; Phoenix 33.45, -112.07; Atlanta 33.75, -84.39 |
| Columns | `ghi`, `dni`, `dhi`: sun on flat ground, straight from the sun, from the sky; `temp_air` °C; `relative_humidity` %; `pressure` Pa |
| Changes we make | Gaps of up to 6 hours filled in a straight line; pressure from kPa to Pa |

**If NASA's address is blocked or gone:** put a copy of each file here as `Denver.csv.gz` and so on, made with gzip from a `_scratch/weather/Denver.csv` of a computer that has it. The script uses a file in this folder first.

**Terms, read on 2026-12-24:** the [registry of open data](https://registry.opendata.aws/nasa-power/) says "There are no restrictions on the use, access, and/or download of data from the NASA POWER Project" and lists CC BY 4.0, so a copy may be stored here with credit. NASA [asks for this credit](https://power.larc.nasa.gov/docs/referencing/), with version and date: *The data was obtained from the National Aeronautics and Space Administration (NASA) Langley Research Center (LaRC) Prediction of Worldwide Energy Resource (POWER) Project.* It also asks, as a courtesy, for a message when the data is passed on. Nobody has been written to.
