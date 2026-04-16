import pandas as pd
import numpy as np

dates = pd.date_range(start="2005-01-01", periods=7300)

np.random.seed(42)

temperature = 25 + np.sin(np.linspace(0, 50, 7300)) * 5 + np.random.randn(7300)
rainfall = np.random.randint(0, 150, 7300)
humidity = 60 + np.random.randn(7300) * 10

# Add anomalies
temperature[1000:1010] += 8
rainfall[3000:3010] += 100

df = pd.DataFrame({
    "date": dates,
    "temperature": temperature,
    "rainfall": rainfall,
    "humidity": humidity
})

df.to_csv("data/climate_data.csv", index=False)

print("Dataset generated successfully!")