import pandas as pd
from sklearn.linear_model import LinearRegression

def forecast(df):

    df = df.copy()

   
    df["date"] = pd.to_datetime(df["date"])

    df["year"] = df["date"].dt.year

    X = df[["year"]]
    y = df["temperature"]

    model = LinearRegression()
    model.fit(X, y)

    future = pd.DataFrame({"year": [2030]})
    return model.predict(future)[0]