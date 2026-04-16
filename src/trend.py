def yearly_trend(df):
    return df.groupby("year")["temperature"].mean()