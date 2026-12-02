# Air Quality Trend Explorer
Analyses multi-year PM2.5 data for Indian cities using Pandas, Matplotlib and Seaborn.

## What it does
- Handles missing values (interpolation) and outliers (IQR capping)
- Classifies days into AQI-style categories
- Finds the most polluted cities and the peak pollution month
- Saves a monthly trend chart, city comparison chart and city-vs-month heatmap

## Run
```
pip install -r requirements.txt
python generate_sample_data.py   # skip if you add your own data/air_quality.csv
python analysis.py
```
Note: the bundled generator creates SAMPLE data for demonstration. Replace it with a real
dataset (columns: City, Date, PM2.5, PM10, NO2) for genuine results.
