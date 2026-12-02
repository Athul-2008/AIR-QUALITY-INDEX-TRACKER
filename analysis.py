"""Air Quality Trend Explorer: clean, analyse and visualise PM2.5 trends across cities."""
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

DATA = "data/air_quality.csv"
OUT = "output"
os.makedirs(OUT, exist_ok=True)
sns.set_theme(style="whitegrid")

# 1. Load
df = pd.read_csv(DATA, parse_dates=["Date"])
print("Rows:", len(df), "| Missing PM2.5:", df["PM2.5"].isna().sum())

# 2. Clean: fill gaps per city with interpolation, cap extreme outliers (IQR rule)
df = df.sort_values(["City", "Date"])
df["PM2.5"] = df.groupby("City")["PM2.5"].transform(lambda s: s.interpolate().bfill().ffill())
q1, q3 = df["PM2.5"].quantile([0.25, 0.75])
upper = q3 + 1.5 * (q3 - q1)
df["PM2.5"] = df["PM2.5"].clip(upper=upper)

# 3. Feature engineering
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month

def category(v):  # simplified AQI-style bands for PM2.5 (ug/m3)
    return ("Good" if v <= 30 else "Satisfactory" if v <= 60 else "Moderate" if v <= 90
            else "Poor" if v <= 120 else "Very Poor" if v <= 250 else "Severe")
df["Category"] = df["PM2.5"].apply(category)

# 4. Summary statistics
city_stats = df.groupby("City")["PM2.5"].agg(["mean", "median", "max"]).round(1).sort_values("mean", ascending=False)
print("\nCity-wise PM2.5 summary:\n", city_stats)
city_stats.to_csv(f"{OUT}/city_summary.csv")

peak = df.groupby("Month")["PM2.5"].mean().idxmax()
print(f"\nMonth with the highest average PM2.5 across all cities: {peak}")

# 5. Visualisations
plt.figure(figsize=(10, 5))
monthly = df.groupby(["Month", "City"])["PM2.5"].mean().reset_index()
sns.lineplot(data=monthly, x="Month", y="PM2.5", hue="City", marker="o")
plt.title("Average Monthly PM2.5 by City"); plt.xticks(range(1, 13))
plt.tight_layout(); plt.savefig(f"{OUT}/monthly_trend.png", dpi=150); plt.close()

plt.figure(figsize=(8, 5))
sns.barplot(x=city_stats.index, y=city_stats["mean"], hue=city_stats.index, legend=False)
plt.title("Average PM2.5 by City"); plt.ylabel("PM2.5 (ug/m3)")
plt.tight_layout(); plt.savefig(f"{OUT}/city_comparison.png", dpi=150); plt.close()

plt.figure(figsize=(9, 5))
heat = df.pivot_table(index="City", columns="Month", values="PM2.5", aggfunc="mean")
sns.heatmap(heat, annot=True, fmt=".0f", cmap="YlOrRd")
plt.title("PM2.5 Heatmap: City vs Month")
plt.tight_layout(); plt.savefig(f"{OUT}/heatmap.png", dpi=150); plt.close()
print(f"\nCharts saved in '{OUT}/'")
