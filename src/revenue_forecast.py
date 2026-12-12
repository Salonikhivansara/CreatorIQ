
import numpy as np
import pandas as pd

from src.config import PROCESSED_DATA_DIR
from src.data_loader import load_creator_analytics


def forecast_creator_revenue(analytics, creator_id, forecast_months=3):

    creator_data = analytics[
        analytics["creator_id"] == creator_id
    ].copy()

    creator_data = creator_data.sort_values("month")

    if creator_data.empty:
        raise ValueError("Creator ID not found.")

    monthly_revenue = creator_data["revenue"].astype(float).values

    if len(monthly_revenue) < 3:
        raise ValueError("At least 3 months of history are required.")

    recent_revenue = monthly_revenue[-3:]

    average_revenue = np.mean(recent_revenue)

    trend = (
        recent_revenue[-1] - recent_revenue[0]
    ) / 2

    trend = np.clip(
        trend,
        -average_revenue * 0.25,
        average_revenue * 0.25
    )

    last_month = pd.to_datetime(
        creator_data["month"].iloc[-1]
    )

    forecasts = []

    for month_number in range(1, forecast_months + 1):

        predicted_revenue = average_revenue + (
            trend * month_number
        )

        predicted_revenue = max(0, predicted_revenue)

        forecast_date = (
            last_month + pd.DateOffset(months=month_number)
        )

        forecasts.append({
            "creator_id": creator_id,
            "forecast_month": forecast_date.strftime("%Y-%m"),
            "predicted_revenue": round(predicted_revenue, 2)
        })

    return pd.DataFrame(forecasts)


def forecast_all_creators(analytics, forecast_months=3):

    all_forecasts = []

    creator_ids = sorted(
        analytics["creator_id"].unique()
    )

    for creator_id in creator_ids:

        creator_forecast = forecast_creator_revenue(
            analytics,
            creator_id,
            forecast_months
        )

        all_forecasts.append(creator_forecast)

    return pd.concat(
        all_forecasts,
        ignore_index=True
    )


if __name__ == "__main__":

    analytics = load_creator_analytics()

    forecast = forecast_all_creators(
        analytics,
        forecast_months=3
    )

    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

    output_file = PROCESSED_DATA_DIR / "revenue_forecast.csv"

    forecast.to_csv(
        output_file,
        index=False
    )

    print("CreatorIQ Revenue Forecast")
    print("--------------------------")

    print("Total creators:", forecast["creator_id"].nunique())
    print("Total forecast records:", len(forecast))

    print("\nSample forecasts:")
    print(forecast.head(10).to_string(index=False))

    print("\nForecast saved to:", output_file)
