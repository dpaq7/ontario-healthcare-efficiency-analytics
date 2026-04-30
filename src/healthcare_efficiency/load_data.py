from __future__ import annotations

from pathlib import Path

import pandas as pd

SOURCE_URL = "https://dev-aem.ontariohealth.ca/health-quality-ontario/time-spent-in-emergency-departments"


def fetch_public_tables(url: str = SOURCE_URL) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Fetch hospital wait and provincial trend tables from Ontario Health public reporting."""
    tables = pd.read_html(url)
    if len(tables) < 3:
        raise ValueError("Expected at least three public tables from Ontario Health page.")

    hospital_waits = tables[1].rename(
        columns={"Hospital name": "hospital_name", "Average (Hours)": "average_hours"}
    )
    hospital_waits = hospital_waits[["hospital_name", "average_hours"]].dropna()
    hospital_waits["average_hours"] = pd.to_numeric(hospital_waits["average_hours"], errors="coerce")
    hospital_waits = hospital_waits.dropna(subset=["average_hours"])

    trend = tables[2].rename(columns={tables[2].columns[0]: "month", "Ontario": "average_hours"})
    trend = trend[["month", "average_hours"]].dropna()
    trend["month"] = trend["month"].astype(str)
    trend["average_hours"] = pd.to_numeric(trend["average_hours"], errors="coerce")
    trend = trend.dropna(subset=["average_hours"])
    return hospital_waits, trend


def write_processed(output_dir: str | Path = "data/processed", url: str = SOURCE_URL) -> tuple[Path, Path]:
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    hospital_waits, trend = fetch_public_tables(url)
    hospital_path = output_path / "hospital_waits.csv"
    trend_path = output_path / "provincial_trend.csv"
    hospital_waits.to_csv(hospital_path, index=False)
    trend.to_csv(trend_path, index=False)
    return hospital_path, trend_path


def main() -> None:
    hospital_path, trend_path = write_processed()
    print(f"Wrote {hospital_path}")
    print(f"Wrote {trend_path}")


if __name__ == "__main__":
    main()
