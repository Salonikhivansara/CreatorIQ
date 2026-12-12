
import pandas as pd

from src.config import PROCESSED_DATA_DIR
from src.data_loader import load_creators


def calculate_fair_deal_price(
    followers,
    avg_views,
    engagement_rate,
    category,
    creators
):

    category_data = creators[
        creators["category"].str.lower() == category.lower()
    ]

    if category_data.empty:
        raise ValueError("Creator category not found.")

    category_rate = (
        category_data["average_deal_price"] /
        category_data["followers"].replace(0, 1)
    )

    benchmark_rate = category_rate.median()

    follower_based_price = followers * benchmark_rate

    if followers > 0:
        view_ratio = avg_views / followers
    else:
        view_ratio = 0

    view_adjustment = min(max(view_ratio, 0.1), 0.8)

    engagement_adjustment = min(
        max(engagement_rate / 5, 0.5),
        1.5
    )

    fair_price = (
        follower_based_price
        * (0.7 + view_adjustment * 0.3)
        * engagement_adjustment
    )

    return round(fair_price, 2)


def score_brand_offer(offer_price, fair_price):

    if fair_price <= 0:
        raise ValueError("Fair price must be greater than zero.")

    difference_percent = (
        (offer_price - fair_price) / fair_price
    ) * 100

    if difference_percent < -15:
        status = "Underpriced"

    elif difference_percent <= 15:
        status = "Fair"

    else:
        status = "Above Market Estimate"

    return {
        "offer_price": round(offer_price, 2),
        "estimated_fair_price": round(fair_price, 2),
        "difference_percent": round(difference_percent, 2),
        "fairness_status": status
    }


if __name__ == "__main__":

    creators = load_creators()

    followers = 100000
    avg_views = 40000
    engagement_rate = 8.5
    category = "Beauty"
    brand_offer = 25000

    fair_price = calculate_fair_deal_price(
        followers,
        avg_views,
        engagement_rate,
        category,
        creators
    )

    result = score_brand_offer(
        brand_offer,
        fair_price
    )

    result["creator_followers"] = followers
    result["average_views"] = avg_views
    result["engagement_rate"] = engagement_rate
    result["category"] = category

    report = pd.DataFrame([result])

    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

    output_file = PROCESSED_DATA_DIR / "deal_fairness.csv"

    report.to_csv(
        output_file,
        index=False
    )

    print("CreatorIQ Brand Deal Fairness")
    print("-----------------------------")

    print(report.to_string(index=False))

    print("\nReport saved to:", output_file)
