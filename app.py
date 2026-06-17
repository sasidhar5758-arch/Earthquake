import streamlit as st
import pandas as pd
import plotly.express as px

# Load data safely
@st.cache_data
def load_data():
    return pd.read_csv("data/earthquakes_clean.csv")

df = load_data()

st.set_page_config(page_title="Earthquake Dashboard", layout="wide")

st.title("🌍 Advanced Earthquake Analytics Dashboard")

# -----------------------
# Filters
# -----------------------
col1, col2 = st.columns(2)

with col1:
    year = st.slider(
        "Select Year",
        int(df["year"].min()),
        int(df["year"].max()),
        int(df["year"].max())
    )

with col2:
    mag = st.slider(
        "Minimum Magnitude",
        0.0,
        10.0,
        4.0
    )

filtered = df[(df["year"] == year) & (df["mag"] >= mag)]

# -----------------------
# Handle empty data
# -----------------------
if filtered.empty:
    st.warning("No data available for selected filters")
    st.stop()

# -----------------------
# KPIs
# -----------------------
k1, k2, k3 = st.columns(3)

k1.metric("Total Earthquakes", len(filtered))
k2.metric("Max Magnitude", round(filtered["mag"].max(), 2))
k3.metric("Avg Depth (km)", round(filtered["depth_km"].mean(), 2))

# -----------------------
# Map
# -----------------------
st.subheader("🌎 Earthquake Map")

fig = px.scatter_geo(
    filtered,
    lat="latitude",
    lon="longitude",
    color="mag",
    size="mag",
    hover_name="place",
    projection="natural earth"
)

st.plotly_chart(fig, use_container_width=True)

# -----------------------
# Charts
# -----------------------
col3, col4 = st.columns(2)

with col3:
    st.subheader("🌍 Top Countries")
    country_data = filtered["country"].value_counts().head(10)
    st.bar_chart(country_data)

with col4:
    st.subheader("📊 Depth Distribution")
    depth_data = filtered["depth_category"].value_counts()
    st.bar_chart(depth_data)

# -----------------------
# Extra Insight Chart
# -----------------------
st.subheader("📈 Magnitude Distribution")

fig2 = px.histogram(filtered, x="mag", nbins=30)
st.plotly_chart(fig2, use_container_width=True)