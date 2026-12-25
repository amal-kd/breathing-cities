# Breathing Cities

**Question:** Which Indian cities have the worst air, and at what time of day?

- `index.html`: live view, refreshes every 15 minutes
- `collect.py`: saves readings to `history.csv` and refreshes these findings from the latest 24 hours
- `.github/workflows/collect.yml`: runs the collector about once an hour

## Findings
1. Over the latest 24-hour period (24 December 2026 to 25 December 2026, IST), Kolkata had the highest average PM2.5 at 189.9 µg/m³.
2. The worst AQI reading was 387 in Delhi at 24 December 2026, 11:30 AM IST.
3. Chennai had the lowest average PM2.5 at 28.8 µg/m³. The average PM2.5 across cities was highest around 1:00 AM IST.

## Limitations
Values are model estimates from Open-Meteo (CAMS), not monitoring station readings.
