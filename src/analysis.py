import pandas as pd


def analyze_data(ev_df, city_df):

    station_count = ev_df.groupby("city").size().reset_index(name="station_count")

    print("\nEV station counts:")
    print(station_count.head(20))

    print("\nCity dataset:")
    print(city_df[["city"]].head(20))

    merged_df = city_df.merge(station_count, on="city", how="left")

    print("\nMerged result:")
    print(merged_df[["city", "station_count"]].head(20))

    merged_df["station_count"] = merged_df["station_count"].fillna(0).astype(int)

    merged_df = merged_df[merged_df["station_count"] > 0]

    merged_df["opportunity_score"] = (
    merged_df["population"] / merged_df["station_count"]
    )

    merged_df["category"] = "Low"

    merged_df.loc[
        merged_df["opportunity_score"] >= 1000000,
        "category"
    ] = "High"

    merged_df.loc[
        (merged_df["opportunity_score"] >= 300000)
        & (merged_df["opportunity_score"] < 1000000),
        "category"
    ] = "Medium"

    merged_df = merged_df.sort_values(
        "opportunity_score",
        ascending=False
    )

    return merged_df


def save_results(df):
    df.to_csv("output/recommended_cities.csv", index=False)