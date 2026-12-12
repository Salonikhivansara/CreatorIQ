
import pandas as pd

from src.config import PROCESSED_DATA_DIR


def calculate_creator_metrics(creators, analytics):

    performance = analytics.groupby("creator_id").agg(
        total_views=("views", "sum"),
        total_revenue=("revenue", "sum"),
        total_brand_deals=("brand_deals", "sum"),
        average_engagement=("engagement_rate", "mean")
    ).reset_index()

    result = creators.merge(
        performance,
        on="creator_id",
        how="left"
    )

    metric_columns = [
        "total_views",
        "total_revenue",
        "total_brand_deals",
        "average_engagement"
    ]

    result[metric_columns] = result[metric_columns].fillna(0)

    return result


def calculate_revenue_per_view(df):

    df = df.copy()

    df["revenue_per_1000_views"] = (
        df["total_revenue"] /
        df["total_views"].replace(0, 1)
    ) * 1000

    return df


def rank_creators(df):

    df = df.copy()

    df["revenue_rank"] = (
        df["total_revenue"]
        .rank(method="dense", ascending=False)
        .astype(int)
    )

    df["engagement_rank"] = (
        df["average_engagement"]
        .rank(method="dense", ascending=False)
        .astype(int)
    )

    return df


def analyze_creator_performance(creators, analytics):

    result = calculate_creator_metrics(
        creators,
        analytics
    )

    result = calculate_revenue_per_view(result)

    result = rank_creators(result)

    return result


if __name__ == "__main__":

    from src.data_loader import (
        load_creators,
        load_creator_analytics
    )

    creators = load_creators()
    analytics = load_creator_analytics()

    performance = analyze_creator_performance(
        creators,
        analytics
    )

    # Create processed data folder
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Save creator performance results
    performance.to_csv(
        PROCESSED_DATA_DIR / "creator_performance.csv",
        index=False
    )

    print("Creator Performance Analysis Successful!")
    print("-----------------------------------------")

    print("Total creators analyzed:", len(performance))

    print("\nSaved file: data/processed/creator_performance.csv")

    print("\nTop 10 Creators by Revenue:")

    top_creators = performance.sort_values(
        "total_revenue",
        ascending=False
    ).head(10)

    print(
        top_creators[
            [
                "creator_id",
                "platform",
                "category",
                "followers",
                "total_revenue",
                "total_views",
                "average_engagement",
                "revenue_rank"
            ]
        ].to_string(index=False)
    )
