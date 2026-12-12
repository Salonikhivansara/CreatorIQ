import pandas as pd


def clean_creators(df):

    df = df.copy()

    # Remove duplicate creators
    df = df.drop_duplicates(subset=["creator_id"])

    # Handle missing values
    numeric_columns = [
        "followers",
        "avg_views",
        "avg_likes",
        "avg_comments",
        "engagement_rate",
        "monthly_income",
        "average_deal_price"
    ]

    for column in numeric_columns:
        df[column] = df[column].fillna(0)

    # Standardize text columns
    df["platform"] = df["platform"].astype(str).str.strip()
    df["category"] = df["category"].astype(str).str.strip()

    # Remove invalid records
    df = df[df["followers"] > 0]

    return df


def clean_creator_analytics(df):

    df = df.copy()

    df = df.drop_duplicates(
        subset=["creator_id", "month"]
    )

    df["month"] = pd.to_datetime(
        df["month"],
        errors="coerce"
    )

    numeric_columns = [
        "views",
        "engagement_rate",
        "brand_deals",
        "revenue"
    ]

    for column in numeric_columns:
        df[column] = df[column].fillna(0)

    df = df.dropna(subset=["month"])

    return df


def clean_campaigns(df):

    df = df.copy()

    df = df.drop_duplicates(
        subset=["campaign_id"]
    )

    numeric_columns = [
        "budget",
        "expected_reach",
        "conversion_rate",
        "conversions",
        "average_order_value",
        "revenue"
    ]

    for column in numeric_columns:
        df[column] = df[column].fillna(0)

    df = df[df["budget"] > 0]

    return df