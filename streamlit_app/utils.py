import pandas as pd
from pathlib import Path

# Project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset path
DATA_PATH = BASE_DIR / "data" / "Atlantic_South_Korea.csv"

# KPI file path
KPI_PATH = BASE_DIR / "kpi_results.csv"


def load_data():
    """
    Load the Spotify dataset.
    """
    df = pd.read_csv(DATA_PATH)

    df["date"] = pd.to_datetime(df["date"], dayfirst=True)

    return df


def load_kpi():
    """
    Load KPI results.
    """
    return pd.read_csv(KPI_PATH)


def filter_data(df, artist="All", album="All"):
    """
    Filter dataset.
    """
    filtered = df.copy()

    if artist != "All":
        filtered = filtered[filtered["artist"] == artist]

    if album != "All":
        filtered = filtered[filtered["album_type"] == album]

    return filtered


def calculate_dashboard_metrics(df):
    """
    Dashboard KPIs.
    """
    metrics = {
        "songs": df["song"].nunique(),
        "artists": df["artist"].nunique(),
        "avg_rank": round(df["position"].mean(), 2),
        "avg_popularity": round(df["popularity"].mean(), 2),
        "best_rank": df["position"].min(),
        "highest_popularity": df["popularity"].max(),
    }

    return metrics


def top_songs(df, n=10):
    """
    Top songs by popularity.
    """
    return (
        df.groupby(["song", "artist"])["popularity"]
        .mean()
        .reset_index()
        .sort_values("popularity", ascending=False)
        .head(n)
    )


def artist_summary(df):
    """
    Artist leaderboard.
    """
    return (
        df.groupby("artist")
        .agg(
            Songs=("song", "nunique"),
            AvgPopularity=("popularity", "mean"),
            AvgRank=("position", "mean"),
            BestRank=("position", "min"),
        )
        .reset_index()
        .sort_values("AvgPopularity", ascending=False)
    )


def album_summary(df):
    """
    Album type summary.
    """
    return (
        df.groupby("album_type")
        .agg(
            Songs=("song", "nunique"),
            AvgPopularity=("popularity", "mean"),
            AvgRank=("position", "mean"),
        )
        .reset_index()
    )


def popularity_trend(df):
    """
    Average popularity over time.
    """
    return (
        df.groupby("date")["popularity"]
        .mean()
        .reset_index()
    )


def rank_trend(df):
    """
    Average chart rank over time.
    """
    return (
        df.groupby("date")["position"]
        .mean()
        .reset_index()
    )


def reentry_summary(df):
    """
    Approximate re-entry count based on gaps in chart dates.
    """
    rows = []

    for song, group in df.groupby("song"):

        group = group.sort_values("date")

        gaps = group["date"].diff().dt.days.fillna(1)

        re_entries = (gaps > 1).sum()

        rows.append({
            "Song": song,
            "Artist": group["artist"].iloc[0],
            "ReEntries": int(re_entries),
            "DaysOnChart": len(group),
            "BestRank": group["position"].min(),
        })

    return pd.DataFrame(rows)


def momentum_score(df):
    """
    Simple momentum score.
    """
    score = (
        df.groupby("song")
        .agg(
            AvgPopularity=("popularity", "mean"),
            AvgRank=("position", "mean"),
        )
        .reset_index()
    )

    score["MomentumScore"] = (
        score["AvgPopularity"] - score["AvgRank"]
    )

    return score.sort_values(
        "MomentumScore",
        ascending=False
    )