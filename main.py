from src.data_loader import load_data
from src.preprocessing import preprocess
from src.eda import plot_all
from src.trend import yearly_trend
from src.anomaly import detect_anomalies
from src.forecast import forecast
from src.insights import generate_insights

df = load_data()
df = preprocess(df)

plot_all(df)

trend = yearly_trend(df)
print("\nYearly Trend:\n", trend)

df = detect_anomalies(df)

future = forecast(df)
print("\nForecast:", future)

insights = generate_insights(df, future)
print("\nINSIGHTS:\n", insights)

# Save insights
with open("outputs/summary.txt", "w") as f:
    f.write(insights)
    