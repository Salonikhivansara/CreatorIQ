
import numpy as np
import pandas as pd

from src.config import RAW_DATA_DIR

# Reproducible random data
rng = np.random.default_rng(42)

RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)


def generate_creators(number_of_creators=500):

    platforms = ["Instagram", "YouTube"]
    categories = [
        "Fashion", "Beauty", "Technology",
        "Fitness", "Food", "Travel"
    ]

    creators = []

    for i in range(1, number_of_creators + 1):

        followers = int(rng.integers(5000, 1000000))
        avg_views = int(followers * rng.uniform(0.15, 0.65))
        avg_likes = int(avg_views * rng.uniform(0.02, 0.12))
        avg_comments = int(avg_views * rng.uniform(0.001, 0.015))

        engagement_rate = (
            (avg_likes + avg_comments) / max(avg_views, 1)
        ) * 100

        creators.append({
            "creator_id": i,
            "platform": rng.choice(platforms),
            "category": rng.choice(categories),
            "followers": followers,
            "avg_views": avg_views,
            "avg_likes": avg_likes,
            "avg_comments": avg_comments,
            "engagement_rate": round(engagement_rate, 2),
            "monthly_income": int(rng.integers(5000, 150000)),
            "average_deal_price": int(rng.integers(2000, 100000))
        })

    return pd.DataFrame(creators)


def generate_creator_analytics(creators):

    records = []

    months = pd.date_range(
        end="2026-12-01",
        periods=12,
        freq="MS"
    )

    for _, creator in creators.iterrows():

        for month in months:

            views = int(
                creator["avg_views"] * rng.uniform(0.7, 1.3)
            )

            engagement = round(
                creator["engagement_rate"] * rng.uniform(0.8, 1.2),
                2
            )

            brand_deals = int(rng.integers(0, 5))

            revenue = int(
                brand_deals
                * creator["average_deal_price"]
                * rng.uniform(0.8, 1.2)
            )

            records.append({
                "creator_id": creator["creator_id"],
                "month": month.strftime("%Y-%m"),
                "views": views,
                "engagement_rate": engagement,
                "brand_deals": brand_deals,
                "revenue": revenue
            })

    return pd.DataFrame(records)


def generate_campaigns(number_of_campaigns=1000):

    categories = [
        "Fashion", "Beauty", "Technology",
        "Fitness", "Food", "Travel"
    ]

    campaigns = []

    for i in range(1, number_of_campaigns + 1):

        budget = int(rng.integers(10000, 200001))

        # Illustrative advertising cost per 1,000 impressions.
        cpm = rng.uniform(150, 300)

        expected_reach = int((budget / cpm) * 1000)

        click_through_rate = round(
            rng.uniform(0.005, 0.02), 4
        )

        conversion_rate = round(
            rng.uniform(0.005, 0.02), 4
        )

        clicks = int(expected_reach * click_through_rate)
        conversions = int(clicks * conversion_rate)

        average_order_value = int(rng.integers(500, 1501))
        revenue = conversions * average_order_value

        campaigns.append({
            "campaign_id": i,
            "category": rng.choice(categories),
            "budget": budget,
            "expected_reach": expected_reach,
            "cpm": round(cpm, 2),
            "click_through_rate": click_through_rate,
            "conversion_rate": conversion_rate,
            "clicks": clicks,
            "conversions": conversions,
            "average_order_value": average_order_value,
            "revenue": revenue
        })

    return pd.DataFrame(campaigns)


if __name__ == "__main__":

    print("Generating CreatorIQ datasets...")

    creators_df = generate_creators()
    analytics_df = generate_creator_analytics(creators_df)
    campaigns_df = generate_campaigns()

    creators_df.to_csv(
        RAW_DATA_DIR / "creators.csv",
        index=False
    )

    analytics_df.to_csv(
        RAW_DATA_DIR / "creator_analytics.csv",
        index=False
    )

    campaigns_df.to_csv(
        RAW_DATA_DIR / "campaigns.csv",
        index=False
    )

    print("CreatorIQ datasets generated successfully!")
    print("Creators:", len(creators_df))
    print("Analytics records:", len(analytics_df))
    print("Campaigns:", len(campaigns_df))
