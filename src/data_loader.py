import pandas as pd

def load_data(path="data/climate_data.csv"):
    return pd.read_csv(path, parse_dates=["date"])