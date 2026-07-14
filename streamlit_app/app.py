import streamlit as st
import plotly.express as px

from utils import (
    load_data,
    calculate_dashboard_metrics,
    top_songs,
    artist_summary,
    album_summary,
    popularity_trend,
    rank_trend,
)
st.set_page_config(
    page_title="K-Pop Comeback Dashboard",
    page_icon="🎵",
    layout="wide"
)

# Load data
df = load_data()

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go To",
    [
        "Home",
        "Dashboard",
        "Momentum Analysis",
        "Artist Leaderboard",
        "Album Analysis",
    ]
)

# ---------------- HOME ----------------

if page == "Home":

    st.title("🎵 K-Pop Comeback Momentum Dashboard")

    st.markdown("""
    Welcome to the analytics dashboard.

    This project analyzes Spotify South Korea Top 50 songs using:

    - Dashboard KPIs
    - Popularity Trends
    - Artist Leaderboard
    - Album Analysis
    - Momentum Analysis
    """)

# ---------------- DASHBOARD ----------------

elif page == "Dashboard":

    st.title("📊 Dashboard")

    metrics = calculate_dashboard_metrics(df)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Songs", metrics["songs"])
    c2.metric("Artists", metrics["artists"])
    c3.metric("Average Popularity", metrics["avg_popularity"])
    c4.metric("Average Rank", metrics["avg_rank"])

    st.divider()

    st.subheader("Top Songs")

    top = top_songs(df)

    fig = px.bar(
        top,
        x="song",
        y="popularity",
        color="artist"
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------- MOMENTUM ----------------

elif page == "Momentum Analysis":

    st.title("📈 Momentum Analysis")

    trend = popularity_trend(df)

    fig = px.line(
        trend,
        x="date",
        y="popularity",
        markers=True
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Average Chart Position")

    rank = rank_trend(df)

    fig2 = px.line(
        rank,
        x="date",
        y="position"
    )

    fig2.update_yaxes(autorange="reversed")

    st.plotly_chart(fig2, use_container_width=True)

# ---------------- ARTIST ----------------

elif page == "Artist Leaderboard":

    st.title("👑 Artist Leaderboard")

    artists = artist_summary(df)

    st.dataframe(artists, use_container_width=True)

    fig = px.bar(
        artists.head(10),
        x="artist",
        y="AvgPopularity"
    )

    st.plotly_chart(fig, use_container_width=True)

# ---------------- ALBUM ----------------

elif page == "Album Analysis":

    st.title("💿 Album Analysis")

    albums = album_summary(df)

    st.dataframe(albums)

    pie = px.pie(
        albums,
        names="album_type",
        values="Songs"
    )

    st.plotly_chart(pie, use_container_width=True)