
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
            "Average Monthly Income",
            f"₹{creators['monthly_income'].mean():,.0f}"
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
        "Top 10 creators ranked by monthly income."
    )

    top_creators = creators.sort_values(
        "monthly_income",
        ascending=False
    ).head(10)

    st.table(top_creators)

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

    st.header("Brand Deal Fairness Analysis")

    st.table(fairness)

    st.divider()

    st.metric(
        "Estimated Fair Deal Price",
        f"₹{fairness['estimated_fair_price'].iloc[0]:,.2f}"
    )

    st.metric(
        "Brand Offer Difference",
        f"{fairness['difference_percent'].iloc[0]:.2f}%"
    )

    st.write(
        "Fairness Status:",
        fairness["fairness_status"].iloc[0]
    )

    st.divider()

    st.info(
        "A positive difference means the brand offer is "
        "above the model's estimated fair price. "
        "This is a synthetic prototype estimate, "
        "not a verified market benchmark."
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
