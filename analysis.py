import pandas as pd

# ----------------------------
# Load and prepare dataset
# ----------------------------
df = pd.read_csv("data/Atlantic_South_Korea.csv")

# Convert date to datetime
df["date"] = pd.to_datetime(df["date"], format="%d-%m-%Y")

# Sort data
df = df.sort_values(["song", "date"])

# ----------------------------
# KPI Calculation
# ----------------------------

results = []

for song, group in df.groupby("song"):

    group = group.sort_values("date")

    dates = group["date"].tolist()
    positions = group["position"].tolist()

    # KPI 1: Re-entry Frequency
    re_entries = 0

    for i in range(1, len(dates)):
        gap = (dates[i] - dates[i-1]).days
        if gap > 1:
            re_entries += 1

    # KPI 2: Best Rank
    best_rank = min(positions)

    # KPI 3: Average Rank
    avg_rank = round(group["position"].mean(), 2)

    # KPI 4: Retention Days
    retention_days = len(group)

    # KPI 5: Peak Popularity
    peak_popularity = group["popularity"].max()

    # KPI 6: Album Type
    album_type = group["album_type"].iloc[0]

    results.append({
        "Song": song,
        "Artist": group["artist"].iloc[0],
        "ReEntryFrequency": re_entries,
        "BestRank": best_rank,
        "AverageRank": avg_rank,
        "RetentionDays": retention_days,
        "PeakPopularity": peak_popularity,
        "AlbumType": album_type
    })

kpi_df = pd.DataFrame(results)

print(kpi_df.head())

# Save results
kpi_df.to_csv("kpi_results.csv", index=False)

print("\n✅ KPI file saved as kpi_results.csv")