import pandas as pd

from src.revenue_forecast import (
    forecast_creator_revenue,
    forecast_all_creators
)


def create_sample_data():

    data = {
        "creator_id": [1, 1, 1, 2, 2, 2],
        "month": [
            "2026-10",
            "2026-11",
            "2026-12",
            "2026-10",
            "2026-11",
            "2026-12"
        ],
"revenue": [
            10000, 12000, 14000,
            20000, 22000, 24000
        ]
    }

    return pd.DataFrame(data)


def test_forecast_returns_three_months():

    df = create_sample_data()

    result = forecast_creator_revenue(
        df,
        creator_id=1
    )

    assert len(result) == 3


def test_forecast_contains_required_columns():

    df = create_sample_data()

    result = forecast_creator_revenue(
        df,
        creator_id=1
    )

    assert "creator_id" in result.columns
    assert "forecast_month" in result.columns
    assert "predicted_revenue" in result.columns


def test_forecast_all_creators():

    df = create_sample_data()

    result = forecast_all_creators(df)

    assert result["creator_id"].nunique() == 2
    assert len(result) == 6


def test_forecast_values_are_positive():

    df = create_sample_data()

    result = forecast_all_creators(df)

    assert (result["predicted_revenue"] > 0).all()