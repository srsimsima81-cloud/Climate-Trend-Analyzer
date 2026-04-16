import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.data_loader import load_data
from src.preprocessing import preprocess
from src.anomaly import detect_anomalies
from src.forecast import forecast
from src.insights import generate_insights

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="Climate Trend Analyzer", layout="wide")

st.title("🌍 Climate Trend Analyzer Dashboard")

# -----------------------------
# LOAD + PREPROCESS
# -----------------------------
df = load_data()
df = preprocess(df)

# -----------------------------
# SAFETY CLEANING (IMPORTANT FIX)
# ensures no 00:00:00 issue ever appears
# -----------------------------
df["date"] = pd.to_datetime(df["date"]).dt.date
df["year"] = pd.to_datetime(df["date"]).apply(lambda x: x.year if not pd.isna(x) else None)

# -----------------------------
# ANOMALY DETECTION
# -----------------------------
df = detect_anomalies(df)

# -----------------------------
# SIDEBAR FILTER
# -----------------------------
st.sidebar.title("Filters")

year_range = st.sidebar.slider(
    "Select Year Range",
    int(df["year"].min()),
    int(df["year"].max()),
    (int(df["year"].min()), int(df["year"].max()))
)

filtered_df = df[
    (df["year"] >= year_range[0]) &
    (df["year"] <= year_range[1])
]

# -----------------------------
# FORECAST + INSIGHTS (ON FILTERED DATA)
# -----------------------------
future = forecast(filtered_df)
insights = generate_insights(filtered_df, future)

# -----------------------------
# METRICS
# -----------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Forecast 2030", f"{future:.2f} °C")
col2.metric("Avg Temp", f"{filtered_df['temperature'].mean():.2f} °C")
col3.metric("Anomalies", int(filtered_df["anomaly"].sum()))

# -----------------------------
# DATA PREVIEW
# -----------------------------
st.subheader("📊 Dataset Preview")
st.dataframe(filtered_df.head())

# -----------------------------
# TEMPERATURE TREND
# -----------------------------
st.subheader("📈 Temperature Trend")

fig1, ax1 = plt.subplots()
ax1.plot(filtered_df["date"], filtered_df["temperature"])
ax1.set_title("Temperature Over Time")
ax1.tick_params(axis='x', rotation=45)

st.pyplot(fig1)

# -----------------------------
# RAINFALL TREND
# -----------------------------
st.subheader("🌧️ Rainfall Trend")

fig2, ax2 = plt.subplots()
ax2.plot(filtered_df["date"], filtered_df["rainfall"])
ax2.set_title("Rainfall Over Time")
ax2.tick_params(axis='x', rotation=45)

st.pyplot(fig2)

# -----------------------------
# ANOMALY DETECTION VISUAL
# -----------------------------
st.subheader("⚠️ Anomalies")

fig3, ax3 = plt.subplots()

ax3.plot(filtered_df["date"], filtered_df["temperature"])

anomalies = filtered_df[filtered_df["anomaly"] == True]

ax3.scatter(
    anomalies["date"],
    anomalies["temperature"],
    color="red"
)

ax3.set_title("Temperature Anomalies")
ax3.tick_params(axis='x', rotation=45)

st.pyplot(fig3)

# -----------------------------
# FORECAST
# -----------------------------
st.subheader("🔮 Forecast")

st.success(f"Predicted temperature (2030): {future:.2f} °C")

# -----------------------------
# INSIGHTS
# -----------------------------
st.subheader("🧠 Insights")
st.text(insights)

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")
st.caption("🌱 Climate Trend Analyzer | Data Science Project")
