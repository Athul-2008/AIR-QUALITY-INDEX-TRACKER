"""Creates a SAMPLE air quality dataset (data/air_quality.csv) so the project runs out of the box.
Replace it with a real dataset (e.g. CPCB / Kaggle 'Air Quality Data in India') that has the
columns: City, Date, PM2.5, PM10, NO2 -- then run analysis.py again."""
import numpy as np, pandas as pd, os
rng = np.random.default_rng(42)
cities = {"Delhi": 140, "Jalandhar": 95, "Kochi": 40, "Mumbai": 70, "Chennai": 55}
dates = pd.date_range("2022-01-01", "2024-12-31", freq="D")
rows = []
for city, base in cities.items():
    season = 1 + 0.6 * np.cos((np.asarray(dates.dayofyear) - 20) / 365 * 2 * np.pi)  # winter peak
    pm25 = base * season + rng.normal(0, base * 0.12, len(dates))
    df = pd.DataFrame({"City": city, "Date": dates, "PM2.5": pm25.clip(5),
                       "PM10": (pm25 * 1.7 + rng.normal(0, 10, len(dates))).clip(10),
                       "NO2": (pm25 * 0.35 + rng.normal(0, 5, len(dates))).clip(2)})
    df.loc[rng.choice(len(df), 40, replace=False), "PM2.5"] = np.nan  # missing values
    rows.append(df)
os.makedirs("data", exist_ok=True)
pd.concat(rows).to_csv("data/air_quality.csv", index=False)
print("Sample data written to data/air_quality.csv")
