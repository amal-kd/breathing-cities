# Breathing Cities

**Question:** Which Indian cities have the worst air, and at what time of day?

- `index.html`: live view, refreshes every 15 minutes
- `collect.py`: saves readings to `history.csv` and refreshes these findings from the latest 24 hours
- `.github/workflows/collect.yml`: runs the collector about once an hour

## Findings
1. Over the latest 24-hour period (01 January 2027 to 02 January 2027, IST), Kolkata had the highest average PM2.5 at 132.6 µg/m³.
2. The worst AQI reading was 199 in Kolkata at 01 January 2027, 07:30 AM IST.
3. Kozhikode had the lowest average PM2.5 at 24.7 µg/m³. The average PM2.5 across cities was highest around 12:00 AM IST.

## Limitations
Values are model estimates from Open-Meteo (CAMS), not monitoring station readings.
