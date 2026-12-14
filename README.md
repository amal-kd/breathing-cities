# Breathing Cities

**Question:** Which Indian cities have the worst air, and at what time of day?

- `index.html`: live view, refreshes every 15 minutes
- `collect.py`: saves readings to `history.csv` and refreshes these findings from the latest 24 hours
- `.github/workflows/collect.yml`: runs the collector about once an hour

## Findings
1. Over the available latest 24-hour period (14 December 2026 to 14 December 2026, IST), Kolkata had the highest average PM2.5 at 171.6 µg/m³.
2. The worst AQI reading was 187 in Kochi at 19:30 IST on 14 December 2026.
3. Chennai had the lowest average PM2.5 at 14.9 µg/m³. The average PM2.5 across cities was highest around 8:00 PM IST.

## Limitations
Values are model estimates from Open-Meteo (CAMS), not monitoring station readings.
