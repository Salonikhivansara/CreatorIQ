
import pandas as pd

from src.config import PROCESSED_DATA_DIR
from src.data_loader import load_creators, load_creator_analytics


def analyze_platform_revenue(performance):

    result = performance.groupby("platform").agg(
        total_creators=("creator_id", "count"),
        total_revenue=("total_revenue", "sum"),
        average_revenue=("total_revenue", "mean"),
        total_views=("total_views", "sum")
    ).reset_index()

    return result


def analyze_category_revenue(performance):

    result = performance.groupby("category").agg(
        total_creators=("creator_id", "count"),
        total_revenue=("total_revenue", "sum"),
        average_revenue=("total_revenue", "mean"),
        average_engagement=("average_engagement", "mean")
    ).reset_index()

    return result


def analyze_monthly_revenue(analytics):

    result = analytics.groupby("month").agg(
        total_revenue=("revenue", "sum"),
        total_brand_deals=("brand_deals", "sum"),
        total_views=("views", "sum")
    ).reset_index()

    return result.sort_values("month")


if __name__ == "__main__":

    from src.data_analysis import analyze_creator_performance

    creators = load_creators()
    analytics = load_creator_analytics()

    performance = analyze_creator_performance(
        creators,
        analytics
    )

    platform_results = analyze_platform_revenue(performance)
    category_results = analyze_category_revenue(performance)
    monthly_results = analyze_monthly_revenue(analytics)

    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

    platform_results.to_csv(
        PROCESSED_DATA_DIR / "platform_revenue.csv",
        index=False
    )

    category_results.to_csv(
        PROCESSED_DATA_DIR / "category_revenue.csv",
        index=False
    )

    monthly_results.to_csv(
        PROCESSED_DATA_DIR / "monthly_revenue.csv",
        index=False
    )

    print("Revenue Analysis Successful!")
    print("Three CSV reports saved in data/processed:")
    print("- platform_revenue.csv")
    print("- category_revenue.csv")
    print("- monthly_revenue.csv")
