import pandas as pd

from healthcare_efficiency.metrics import compute_kpis


def test_compute_kpis_returns_expected_values():
    hospital_waits = pd.DataFrame(
        {
            "hospital_name": ["Ontario", "A", "B", "C"],
            "average_hours": [2.0, 1.0, 2.5, 3.0],
        }
    )
    trend = pd.DataFrame(
        {
            "month": ["202501", "202502"],
            "average_hours": [2.2, 2.0],
        }
    )
    kpis = compute_kpis(hospital_waits, trend)
    assert kpis["provincial_average_hours"] == 2.0
    assert kpis["median_hospital_average_hours"] == 2.5
    assert kpis["hospital_variation_gap_hours"] == 2.0
    assert kpis["share_hospitals_above_provincial_avg"] == 0.667
    assert kpis["month_over_month_change_hours"] == -0.2
