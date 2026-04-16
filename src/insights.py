def generate_insights(df, forecast_value):

    insight = []

    if df["temperature"].mean() > 25:
        insight.append("Average temperature is relatively high.")

    if df["rainfall"].std() > 40:
        insight.append("Rainfall shows high variability.")

    if df["anomaly"].sum() > 50:
        insight.append("Multiple extreme climate events detected.")

    insight.append(f"Forecasted temperature for 2030: {forecast_value:.2f}")

    return "\n".join(insight)