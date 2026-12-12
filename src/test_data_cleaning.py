
import pandas as pd

from src.data_cleaning import (
    clean_creators,
    clean_creator_analytics,
    clean_campaigns
)


def test_clean_creators():

    df = pd.DataFrame({
        "creator_id": [1, 1, 2],
        "platform": ["Instagram", "Instagram", "YouTube"],
        "category": ["Beauty", "Beauty", "Technology"],
        "followers": [10000, 10000, 20000],
        "avg_views": [5000, 5000, 12000],
        "avg_likes": [500, 500, 1000],
        "avg_comments": [50, 50, 100],
        "engagement_rate": [11, 11, 9],
        "monthly_income": [20000, 20000, 30000],
        "average_deal_price": [10000, 10000, 15000]
    })

    result = clean_creators(df)

    assert len(result) == 2
    assert result["creator_id"].nunique() == 2


def test_clean_creator_analytics():

    df = pd.DataFrame({
        "creator_id": [1, 1, 2],
        "month": ["2026-01", "2026-01", "invalid"],
        "views": [5000, 5000, 3000],
        "engagement_rate": [10, 10, 8],
        "brand_deals": [2, 2, 1],
        "revenue": [10000, 10000, 5000]
    })

    result = clean_creator_analytics(df)

    assert len(result) == 1
    assert pd.api.types.is_datetime64_any_dtype(result["month"])


def test_clean_campaigns():

    df = pd.DataFrame({
        "campaign_id": [1, 1, 2],
        "budget": [50000, 50000, 0],
        "expected_reach": [100000, 100000, 50000],
        "conversion_rate": [0.02, 0.02, 0.01],
        "conversions": [2000, 2000, 500],
        "average_order_value": [500, 500, 300],
        "revenue": [1000000, 1000000, 150000]
    })

    result = clean_campaigns(df)

    assert len(result) == 1
    assert result.iloc[0]["campaign_id"] == 1
