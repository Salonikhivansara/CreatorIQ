
import pandas as pd

from src.config import RAW_DATA_DIR
from src.data_cleaning import (
    clean_creators,
    clean_creator_analytics,
    clean_campaigns
)


def load_creators():

    file_path = RAW_DATA_DIR / "creators.csv"

    df = pd.read_csv(file_path)

    return clean_creators(df)


def load_creator_analytics():

    file_path = RAW_DATA_DIR / "creator_analytics.csv"

    df = pd.read_csv(file_path)

    return clean_creator_analytics(df)


def load_campaigns():

    file_path = RAW_DATA_DIR / "campaigns.csv"

    df = pd.read_csv(file_path)

    return clean_campaigns(df)


def load_all_data():

    creators = load_creators()

    analytics = load_creator_analytics()

    campaigns = load_campaigns()

    return creators, analytics, campaigns


if __name__ == "__main__":

    creators, analytics, campaigns = load_all_data()

    print("CreatorIQ Data Loading Successful!")
    print("----------------------------------")

    print("Creators:", len(creators))
    print("Analytics:", len(analytics))
    print("Campaigns:", len(campaigns))

    print("\nCreator Data Preview:")
    print(creators.head())

    print("\nAnalytics Data Preview:")
    print(analytics.head())

    print("\nCampaign Data Preview:")
    print(campaigns.head())
