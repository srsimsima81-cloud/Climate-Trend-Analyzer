import pandas as pd

def preprocess(df):
    df = df.dropna()

    df["date"] = pd.to_datetime(df["date"])

 
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month

    return df