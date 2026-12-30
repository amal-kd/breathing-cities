# Breathing Cities

**Question:** Which Indian cities have the worst air, and at what time of day?

- `index.html`: live view, refreshes every 15 minutes
- `collect.py`: saves readings to `history.csv` and refreshes these findings from the latest 24 hours
- `.github/workflows/collect.yml`: runs the collector about once an hour

## Findings
1. Over the latest 24-hour period (29 December 2026 to 30 December 2026, IST), Kolkata had the highest average PM2.5 at 181.2 µg/m³.
2. The worst AQI reading was 245 in Kolkata at 29 December 2026, 05:30 PM IST.
3. Bengaluru had the lowest average PM2.5 at 9.4 µg/m³. The average PM2.5 across cities was highest around 8:00 AM IST.

## Limitations
Values are model estimates from Open-Meteo (CAMS), not monitoring station readings.
