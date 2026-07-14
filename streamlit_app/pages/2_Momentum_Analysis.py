import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Momentum Analysis", layout="wide")

BASE_DIR = Path(__file__).resolve().parent.parent.parent

df = pd.read_csv(BASE_DIR / "data" / "Atlantic_South_Korea.csv")

st.title("📈 Comeback Momentum Analysis")

st.markdown("""
This page analyzes popularity trends and momentum of songs over time.
""")

# ---------------- Sidebar ----------------

st.sidebar.header("Filters")

artists = ["All"] + sorted(df["artist"].unique().tolist())

artist = st.sidebar.selectbox("Artist", artists)

if artist != "All":
    df = df[df["artist"] == artist]

# ---------------- KPIs ----------------

c1, c2, c3 = st.columns(3)

c1.metric("Average Popularity", round(df["popularity"].mean(),1))
c2.metric("Highest Popularity", int(df["popularity"].max()))
c3.metric("Average Rank", round(df["position"].mean(),1))

st.divider()

# Convert date
df["date"] = pd.to_datetime(df["date"], dayfirst=True)

# ---------------- Popularity Trend ----------------

st.subheader("Popularity Trend")

trend = (
    df.groupby("date")["popularity"]
      .mean()
      .reset_index()
)

fig = px.line(
    trend,
    x="date",
    y="popularity",
    markers=True,
    title="Average Popularity Over Time"
)

st.plotly_chart(fig, use_container_width=True)

# ---------------- Daily Average Rank ----------------

st.subheader("Average Chart Rank")

rank = (
    df.groupby("date")["position"]
      .mean()
      .reset_index()
)

fig2 = px.line(
    rank,
    x="date",
    y="position",
    markers=True,
    title="Average Chart Position"
)

fig2.update_yaxes(autorange="reversed")

st.plotly_chart(fig2, use_container_width=True)

# ---------------- Top Artists ----------------

st.subheader("Top Artists by Average Popularity")

artist_pop = (
    df.groupby("artist")["popularity"]
      .mean()
      .sort_values(ascending=False)
      .head(10)
      .reset_index()
)

fig3 = px.bar(
    artist_pop,
    x="artist",
    y="popularity",
    color="popularity",
    text="popularity"
)

st.plotly_chart(fig3, use_container_width=True)

# ---------------- Scatter ----------------

st.subheader("Popularity vs Chart Position")

fig4 = px.scatter(
    df,
    x="position",
    y="popularity",
    color="album_type",
    hover_data=["song","artist"]
)

fig4.update_xaxes(autorange="reversed")

st.plotly_chart(fig4, use_container_width=True)