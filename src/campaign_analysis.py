
import pandas as pd

from src.config import PROCESSED_DATA_DIR
from src.data_loader import load_campaigns


def calculate_campaign_roi(campaigns):

    result = campaigns.copy()

    # Revenue minus campaign budget
    result["net_return"] = (
        result["revenue"] - result["budget"]
    )

    # ROI percentage
    result["roi_percent"] = (
        result["net_return"] /
        result["budget"].replace(0, 1)
    ) * 100

    # Revenue generated for every rupee spent
    result["revenue_to_spend_ratio"] = (
        result["revenue"] /
        result["budget"].replace(0, 1)
    )

    result["roi_percent"] = result["roi_percent"].round(2)

    result["revenue_to_spend_ratio"] = (
        result["revenue_to_spend_ratio"].round(2)
    )

    return result


def calculate_profitability_summary(campaigns):

    total_campaigns = len(campaigns)

    profitable = (campaigns["roi_percent"] > 0).sum()

    loss_making = (campaigns["roi_percent"] < 0).sum()

    zero_roi = (campaigns["roi_percent"] == 0).sum()

    profitability_rate = (
        profitable / total_campaigns * 100
        if total_campaigns > 0 else 0
    )

    summary = pd.DataFrame({
        "metric": [
            "Total Campaigns",
            "Profitable Campaigns",
            "Loss-Making Campaigns",
            "Zero ROI Campaigns",
            "Profitability Rate (%)"
        ],
        "value": [
            total_campaigns,
            profitable,
            loss_making,
            zero_roi,
            round(profitability_rate, 2)
        ]
    })

    return summary


def summarize_campaign_performance(campaigns):

    summary = campaigns.groupby("category").agg(
        total_campaigns=("campaign_id", "count"),
        total_budget=("budget", "sum"),
        total_revenue=("revenue", "sum"),
        total_conversions=("conversions", "sum"),
        average_roi=("roi_percent", "mean")
    ).reset_index()

    summary["average_roi"] = summary["average_roi"].round(2)

    return summary


if __name__ == "__main__":

    campaigns = load_campaigns()

    campaign_results = calculate_campaign_roi(campaigns)

    category_summary = summarize_campaign_performance(
        campaign_results
    )

    profitability_summary = calculate_profitability_summary(
        campaign_results
    )

    # Create processed data directory
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Save campaign reports
    campaign_results.to_csv(
        PROCESSED_DATA_DIR / "campaign_roi.csv",
        index=False
    )

    category_summary.to_csv(
        PROCESSED_DATA_DIR / "campaign_category_summary.csv",
        index=False
    )

    profitability_summary.to_csv(
        PROCESSED_DATA_DIR / "campaign_profitability_summary.csv",
        index=False
    )

    # Display results
    print("CreatorIQ Campaign ROI Analysis")
    print("--------------------------------")

    print("\nTop 10 Campaigns by ROI:")

    print(
        campaign_results.sort_values(
            "roi_percent",
            ascending=False
        )[
            [
                "campaign_id",
                "category",
                "budget",
                "revenue",
                "roi_percent",
                "revenue_to_spend_ratio"
            ]
        ].head(10).to_string(index=False)
    )

    print("\nROI Summary by Category:")

    print(category_summary.to_string(index=False))

    print("\nCampaign Profitability Summary:")

    print(profitability_summary.to_string(index=False))

    print("\nReports saved:")
    print("- campaign_roi.csv")
    print("- campaign_category_summary.csv")
    print("- campaign_profitability_summary.csv")
