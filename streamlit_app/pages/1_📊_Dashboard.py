import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(layout="wide")

BASE_DIR = Path(__file__).resolve().parent.parent.parent

kpi = pd.read_csv(BASE_DIR / "kpi_results.csv")
data = pd.read_csv(BASE_DIR / "data" / "Atlantic_South_Korea.csv")

st.title("📊 Dashboard")

# -----------------------------
# Sidebar Filters
# -----------------------------

st.sidebar.header("Filters")

artists = sorted(data["artist"].unique())

artist = st.sidebar.selectbox(
    "Artist",
    ["All"] + artists
)

album = st.sidebar.selectbox(
    "Album Type",
    ["All"] + list(data["album_type"].unique())
)

filtered = data.copy()

if artist != "All":
    filtered = filtered[
        filtered["artist"] == artist
    ]

if album != "All":
    filtered = filtered[
        filtered["album_type"] == album
    ]

# -----------------------------
# KPI Cards
# -----------------------------

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Songs",
    filtered["song"].nunique()
)

c2.metric(
    "Artists",
    filtered["artist"].nunique()
)

c3.metric(
    "Average Popularity",
    round(filtered["popularity"].mean(),1)
)

c4.metric(
    "Average Position",
    round(filtered["position"].mean(),1)
)

st.divider()

# -----------------------------
# Popular Songs
# -----------------------------

st.subheader("Top 10 Most Popular Songs")

top = (
    filtered.groupby("song")["popularity"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    top,
    x="song",
    y="popularity",
    color="popularity",
    text="popularity"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# -----------------------------
# Album Type
# -----------------------------

left,right = st.columns(2)

with left:

    pie = px.pie(
        filtered,
        names="album_type",
        title="Album Type Distribution"
    )

    st.plotly_chart(
        pie,
        use_container_width=True
    )

with right:

    hist = px.histogram(
        filtered,
        x="position",
        nbins=50,
        title="Chart Position Distribution"
    )

    st.plotly_chart(
        hist,
        use_container_width=True
    )

st.divider()

st.subheader("Dataset")

st.dataframe(
    filtered,
    use_container_width=True
)