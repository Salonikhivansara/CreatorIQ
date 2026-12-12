
import streamlit as st
import pandas as pd

from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"

st.set_page_config(
    page_title="CreatorIQ Dashboard",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("CreatorIQ")
st.sidebar.caption("Creator Economy Intelligence")

st.sidebar.divider()

st.sidebar.subheader("Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "Overview",
        "Creator Performance",
        "Campaign Analytics",
        "Revenue Forecast",
        "Brand Deal Fairness"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("Project Overview")

st.sidebar.write(
    "Analyze creator performance, "
    "forecast revenue, evaluate brand deals, "
    "and measure campaign ROI."
)

st.sidebar.divider()

st.sidebar.subheader("Data Information")
st.sidebar.write("Creators: 500")
st.sidebar.write("Analytics Records: 6,000")
st.sidebar.write("Campaigns: 1,000")

st.sidebar.divider()

st.sidebar.caption("Version 1.0.0")
st.sidebar.caption("Synthetic demonstration data")

# --------------------------------------------------
# LOAD PROCESSED DATASETS
# --------------------------------------------------

creators = pd.read_csv(
    PROCESSED_DIR / "creator_performance.csv"
)

platform_revenue = pd.read_csv(
    PROCESSED_DIR / "platform_revenue.csv"
)

campaigns = pd.read_csv(
    PROCESSED_DIR / "campaign_roi.csv"
)

profitability = pd.read_csv(
    PROCESSED_DIR / "campaign_profitability_summary.csv"
)

forecast = pd.read_csv(
    PROCESSED_DIR / "revenue_forecast.csv"
)

fairness = pd.read_csv(
    PROCESSED_DIR / "deal_fairness.csv"
)

# --------------------------------------------------
# MAIN DASHBOARD HEADER
# --------------------------------------------------

st.title("CreatorIQ")

st.subheader(
    "Creator Economy Analytics & Revenue Intelligence"
)

st.markdown(
    "Analyze creator performance, forecast revenue, "
    "evaluate brand deals, and measure campaign ROI."
)

# --------------------------------------------------
# OVERVIEW
# --------------------------------------------------

if page == "Overview":

    st.header("Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Creators",
            f"{len(creators):,}"
        )

    with col2:
        st.metric(
            "Average Engagement",
            f"{creators['engagement_rate'].mean():.2f}%"
        )

    with col3:
        st.metric(
            "Average Monthly Revenue per Creator",
            f"₹{(creators['total_revenue'].sum() / 12 / len(creators)):,.0f}"
        )

    with col4:
        st.metric(
            "Total Campaigns",
            f"{len(campaigns):,}"
        )

    st.divider()

    st.header("Revenue by Platform")

    st.bar_chart(
        platform_revenue.set_index("platform")["total_revenue"]
    )

    st.divider()

    st.header("Campaign ROI Overview")

    st.metric(
        "Average Campaign ROI",
        f"{campaigns['roi_percent'].mean():.2f}%"
    )

    st.bar_chart(
        campaigns.groupby("category")["roi_percent"].mean()
    )

    st.divider()

    st.header("Campaign Profitability Summary")

    st.table(profitability)

    st.bar_chart(
        profitability.set_index("metric")["value"].iloc[1:4]
    )

# --------------------------------------------------
# CREATOR PERFORMANCE
# --------------------------------------------------

elif page == "Creator Performance":

    st.header("Creator Performance Analysis")

    st.write(
        "Top 10 creators ranked by total revenue across 12 months."
    )

    top_creators = creators.sort_values(
        "total_revenue",
        ascending=False
    ).head(10)

    st.table(
        top_creators[
            [
                "creator_id",
                "platform",
                "category",
                "followers",
                "total_views",
                "total_revenue",
                "average_engagement",
                "revenue_rank"
            ]
        ]
    )

    st.divider()

    st.subheader("Creator Category Distribution")

    st.bar_chart(
        creators["category"].value_counts()
    )

    st.subheader("Platform Distribution")

    st.bar_chart(
        creators["platform"].value_counts()
    )

# --------------------------------------------------
# CAMPAIGN ANALYTICS
# --------------------------------------------------

elif page == "Campaign Analytics":

    st.header("Campaign Analytics")

    st.metric(
        "Total Campaigns",
        f"{len(campaigns):,}"
    )

    st.metric(
        "Average Campaign ROI",
        f"{campaigns['roi_percent'].mean():.2f}%"
    )

    st.divider()

    st.subheader("Campaign ROI by Category")

    st.bar_chart(
        campaigns.groupby("category")["roi_percent"].mean()
    )

    st.divider()

    st.subheader("Campaign Profitability")

    st.table(profitability)

    st.bar_chart(
        profitability.set_index("metric")["value"].iloc[1:4]
    )

    st.divider()

    st.subheader("Campaign ROI Details")

    st.table(
        campaigns.sort_values(
            "roi_percent",
            ascending=False
        ).head(20)
    )

# --------------------------------------------------
# REVENUE FORECAST
# --------------------------------------------------

elif page == "Revenue Forecast":

    st.header("Creator Revenue Forecast")

    st.write(
        "Select a creator to view their illustrative "
        "three-month revenue forecast."
    )

    creator_ids = sorted(
        forecast["creator_id"].unique()
    )

    selected_creator_id = st.selectbox(
        "Select Creator ID",
        creator_ids
    )

    selected_forecast = forecast[
        forecast["creator_id"] == selected_creator_id
    ]

    st.subheader(
        f"Revenue Forecast - Creator {selected_creator_id}"
    )

    st.table(selected_forecast)

    total_forecast = selected_forecast[
        "predicted_revenue"
    ].sum()

    st.metric(
        "Total Three-Month Forecast Revenue",
        f"₹{total_forecast:,.2f}"
    )

    st.divider()

    st.subheader("Monthly Forecast Trend")

    st.line_chart(
        selected_forecast.set_index(
            "forecast_month"
        )["predicted_revenue"]
    )

# --------------------------------------------------
# BRAND DEAL FAIRNESS
# --------------------------------------------------


elif page == "Brand Deal Fairness":

    st.header("Interactive Brand Deal Fairness Calculator")

    st.write(
        "Estimate a creator's illustrative brand deal price "
        "using average views, category CPM and content deliverables."
    )

    st.info(
        "The CPM values and deliverable multipliers below are "
        "demonstration assumptions, not verified market benchmarks."
    )

    st.divider()

    st.subheader("Creator Information")

    col1, col2 = st.columns(2)

    with col1:
        followers = st.number_input(
            "Creator Followers",
            min_value=1,
            value=100000,
            step=1000
        )

        average_views = st.number_input(
            "Average Views per Content",
            min_value=1,
            value=40000,
            step=1000
        )

    with col2:
        engagement_rate = st.number_input(
            "Engagement Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=8.5,
            step=0.1
        )

        category = st.selectbox(
            "Content Category",
            [
                "Beauty",
                "Fashion",
                "Fitness",
                "Food",
                "Technology",
                "Travel"
            ]
        )

    st.divider()

    st.subheader("Brand Deal Information")

    deliverable = st.selectbox(
        "Content Deliverable",
        [
            "Instagram Reel",
            "Instagram Story",
            "Reel + 3 Stories",
            "YouTube Integration",
            "Dedicated YouTube Video"
        ]
    )

    offer_price = st.number_input(
        "Brand Offer (₹)",
        min_value=0,
        value=25000,
        step=1000
    )

    # Demonstration CPM assumptions (₹ per 1,000 views)
    category_cpm = {
        "Beauty": 500,
        "Fashion": 450,
        "Fitness": 400,
        "Food": 350,
        "Technology": 700,
        "Travel": 450
    }

    # Demonstration deliverable multipliers
    deliverable_multiplier = {
        "Instagram Reel": 1.5,
        "Instagram Story": 0.5,
        "Reel + 3 Stories": 2.0,
        "YouTube Integration": 2.5,
        "Dedicated YouTube Video": 4.0
    }

    cpm = category_cpm[category]
    multiplier = deliverable_multiplier[deliverable]

    base_price = (
        average_views / 1000
        * cpm
        * multiplier
    )

    lower_price = base_price * 0.80
    upper_price = base_price * 1.20

    difference_percent = (
        (offer_price - base_price) / base_price
    ) * 100

    if offer_price > upper_price:
        fairness_status = "Above Estimated Range"

    elif offer_price < lower_price:
        fairness_status = "Below Estimated Range"

    else:
        fairness_status = "Within Estimated Range"

    st.divider()

    st.subheader("Creator Profile Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Followers", f"{followers:,}")
    col2.metric("Average Views", f"{average_views:,}")
    col3.metric("Engagement Rate", f"{engagement_rate:.2f}%")

    st.divider()

    st.subheader("Estimated Brand Deal Value")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Lower Estimate",
        f"₹{lower_price:,.0f}"
    )

    col2.metric(
        "Base Estimate",
        f"₹{base_price:,.0f}"
    )

    col3.metric(
        "Upper Estimate",
        f"₹{upper_price:,.0f}"
    )

    st.metric(
        "Brand Offer",
        f"₹{offer_price:,.0f}"
    )

    st.metric(
        "Offer Difference from Base Estimate",
        f"{difference_percent:+.2f}%"
    )

    st.subheader("Fairness Assessment")

    st.write(f"**Status:** {fairness_status}")

    st.divider()

    st.subheader("Calculation Assumptions")

    st.write(f"Category CPM: ₹{cpm:,.0f}")
    st.write(f"Deliverable Multiplier: {multiplier}x")

    st.caption(
        "Engagement rate and follower count are displayed as "
        "creator context but are not directly used in this "
        "prototype pricing formula. The price range is illustrative. "
        "Actual rates should be calibrated using authorized real deal data."
    )

# --------------------------------------------------
# DISCLAIMER
# --------------------------------------------------

st.divider()

st.caption(
    "CreatorIQ uses synthetic demonstration data. "
    "Forecasts, campaign ROI and deal fairness estimates "
    "are illustrative and are not guaranteed outcomes."
)
