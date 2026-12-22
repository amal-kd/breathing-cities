# Breathing Cities

**Question:** Which Indian cities have the worst air, and at what time of day?

- `index.html`: live view, refreshes every 15 minutes
- `collect.py`: saves readings to `history.csv` and refreshes these findings from the latest 24 hours
- `.github/workflows/collect.yml`: runs the collector about once an hour

## Findings
1. Over the latest 24-hour period (21 December 2026 to 22 December 2026, IST), Delhi had the highest average PM2.5 at 225.3 µg/m³.
2. The worst AQI reading was 286 in Delhi at 22 December 2026, 11:30 PM IST.
3. Bengaluru had the lowest average PM2.5 at 43.3 µg/m³. The average PM2.5 across cities was highest around 11:00 PM IST.

## Limitations
Values are model estimates from Open-Meteo (CAMS), not monitoring station readings.
