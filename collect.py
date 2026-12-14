import json, os, sqlite3, urllib.request
from pathlib import Path
import pandas as pd

CITIES = {"Delhi": (28.61, 77.21), "Mumbai": (19.08, 72.88), "Kolkata": (22.57, 88.36),
          "Chennai": (13.08, 80.27), "Bengaluru": (12.97, 77.59), "Hyderabad": (17.39, 78.49),
          "Kochi": (9.93, 76.27), "Kozhikode": (11.26, 75.78)}
ROOT = Path(__file__).resolve().parent
FILE = ROOT / "data" / "history.csv"
if not FILE.exists() and (ROOT / "history.csv").exists():
    FILE = ROOT / "history.csv"
FILE.parent.mkdir(exist_ok=True)

url = ("https://air-quality-api.open-meteo.com/v1/air-quality?current=pm2_5,us_aqi"
       "&timezone=Asia%2FKolkata"
       "&latitude=" + ",".join(str(a) for a, _ in CITIES.values()) +
       "&longitude=" + ",".join(str(b) for _, b in CITIES.values()))
with urllib.request.urlopen(url, timeout=30) as r:
    results = json.load(r)

new = pd.DataFrame([{"city": c, "time": d["current"]["time"], "pm2_5": d["current"]["pm2_5"],
                     "us_aqi": d["current"]["us_aqi"]} for c, d in zip(CITIES, results)])
if os.path.exists(FILE):
    new = pd.concat([pd.read_csv(FILE), new])
history = new.drop_duplicates(["city", "time"], keep="last")
history.to_csv(FILE, index=False)

db = sqlite3.connect(":memory:")
history.to_sql("air", db, index=False)
print(pd.read_sql("""
    SELECT city, COUNT(*) AS readings, ROUND(AVG(pm2_5), 1) AS avg_pm25, MAX(us_aqi) AS worst_aqi
    FROM air GROUP BY city ORDER BY avg_pm25 DESC
""", db).to_string(index=False))

history["timestamp"] = pd.to_datetime(history["time"], errors="coerce")
history = history.dropna(subset=["timestamp"])
latest = history["timestamp"].max()
start = latest - pd.Timedelta(hours=24)
rolling = history[(history["timestamp"] >= start) & (history["timestamp"] <= latest)].copy()

city_means = rolling.groupby("city", as_index=False)["pm2_5"].mean()
worst_city = city_means.loc[city_means["pm2_5"].idxmax()]
cleanest_city = city_means.loc[city_means["pm2_5"].idxmin()]

worst_reading = rolling.loc[rolling["us_aqi"].idxmax()]
rolling["hour"] = rolling["timestamp"].dt.hour
hour_means = rolling.groupby("hour", as_index=False)["pm2_5"].mean()
worst_hour = int(hour_means.loc[hour_means["pm2_5"].idxmax(), "hour"])

date_start = start.strftime("%d %B %Y")
date_end = latest.strftime("%d %B %Y")
hour_label = f"{worst_hour % 12 or 12}:00 {'AM' if worst_hour < 12 else 'PM'}"
findings = (
    f"1. Over the latest 24-hour period ({date_start} to {date_end}, IST), "
    f"{worst_city['city']} had the highest average PM2.5 at {worst_city['pm2_5']:.1f} µg/m³.\n"
    f"2. The worst AQI reading was {int(worst_reading['us_aqi'])} in "
    f"{worst_reading['city']} at {pd.to_datetime(worst_reading['time']).strftime('%d %B %Y, %I:%M %p')} IST.\n"
    f"3. {cleanest_city['city']} had the lowest average PM2.5 at "
    f"{cleanest_city['pm2_5']:.1f} µg/m³. The average PM2.5 across cities was highest around {hour_label} IST."
)

readme = Path(__file__).resolve().parent / "README.md"
if readme.exists():
    text = readme.read_text(encoding="utf-8")
    marker = "## Limitations"
    if marker in text:
        prefix = text.split(marker, 1)[0]
        prefix = prefix.split("## Findings", 1)[0]
        limitations = marker + text.split(marker, 1)[1]
        readme.write_text(
            prefix + "## Findings\n" + findings + "\n\n" + limitations,
            encoding="utf-8",
        )