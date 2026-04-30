from __future__ import annotations

from pathlib import Path

import pandas as pd


def compute_kpis(hospital_waits: pd.DataFrame, trend: pd.DataFrame) -> dict[str, float]:
    hospital_waits = hospital_waits.copy()
    trend = trend.copy()
    hospital_waits["average_hours"] = pd.to_numeric(hospital_waits["average_hours"])
    trend["average_hours"] = pd.to_numeric(trend["average_hours"])
    provincial_avg = float(
        hospital_waits.loc[hospital_waits["hospital_name"].str.lower() == "ontario", "average_hours"].iloc[0]
    )
    hospital_only = hospital_waits[hospital_waits["hospital_name"].str.lower() != "ontario"]
    trend_sorted = trend.sort_values("month")
    latest = float(trend_sorted["average_hours"].iloc[-1])
    previous = float(trend_sorted["average_hours"].iloc[-2]) if len(trend_sorted) > 1 else latest
    return {
        "provincial_average_hours": round(provincial_avg, 2),
        "median_hospital_average_hours": round(float(hospital_only["average_hours"].median()), 2),
        "p90_hospital_average_hours": round(float(hospital_only["average_hours"].quantile(0.9)), 2),
        "hospital_variation_gap_hours": round(
            float(hospital_only["average_hours"].max() - hospital_only["average_hours"].min()), 2
        ),
        "share_hospitals_above_provincial_avg": round(
            float((hospital_only["average_hours"] > provincial_avg).mean()), 3
        ),
        "month_over_month_change_hours": round(latest - previous, 2),
        "reported_hospital_count": int(len(hospital_only)),
    }


def run_duckdb_analysis(
    sql_dir: str | Path = "sql",
    reports_dir: str | Path = "reports",
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    import duckdb

    reports_path = Path(reports_dir)
    reports_path.mkdir(parents=True, exist_ok=True)
    conn = duckdb.connect()
    for sql_file in ["01_cleaning.sql", "02_kpis.sql", "03_summary_tables.sql"]:
        conn.execute((Path(sql_dir) / sql_file).read_text(encoding="utf-8"))
    kpis = conn.execute("select * from kpis").fetchdf()
    hospital_summary = conn.execute("select * from hospital_summary").fetchdf()
    wait_band_summary = conn.execute("select * from wait_band_summary").fetchdf()
    kpis.to_csv(reports_path / "kpis.csv", index=False)
    hospital_summary.to_csv(reports_path / "hospital_summary.csv", index=False)
    wait_band_summary.to_csv(reports_path / "wait_band_summary.csv", index=False)
    _write_reports(reports_path, kpis, hospital_summary, wait_band_summary)
    return kpis, hospital_summary, wait_band_summary


def _write_reports(
    reports_path: Path,
    kpis: pd.DataFrame,
    hospital_summary: pd.DataFrame,
    wait_band_summary: pd.DataFrame,
) -> None:
    kpi_map = dict(zip(kpis["metric"], kpis["value"], strict=False))
    top_slowest = hospital_summary.head(5)[["hospital_name", "average_hours"]].to_markdown(index=False)
    fastest = hospital_summary.tail(5).sort_values("average_hours")[["hospital_name", "average_hours"]].to_markdown(
        index=False
    )
    reports_path.joinpath("executive_summary.md").write_text(
        "\n".join(
            [
                "# Executive Summary",
                "",
                "Ontario's latest public emergency department reporting shows meaningful variation in time to first assessment by a doctor across hospitals.",
                "",
                f"- Provincial average wait: {kpi_map['provincial_average_hours']:.1f} hours.",
                f"- Median reported hospital wait: {kpi_map['median_hospital_average_hours']:.1f} hours.",
                f"- 90th percentile hospital wait: {kpi_map['p90_hospital_average_hours']:.1f} hours.",
                f"- Fastest-to-slowest hospital variation gap: {kpi_map['hospital_variation_gap_hours']:.1f} hours.",
                f"- Share of hospitals above provincial average: {kpi_map['share_hospitals_above_provincial_avg']:.1%}.",
                f"- Latest month-over-month provincial change: {kpi_map['month_over_month_change_hours']:+.1f} hours.",
                "",
                "## Highest Reported Wait Sites",
                "",
                top_slowest,
                "",
                "## Lowest Reported Wait Sites",
                "",
                fastest,
                "",
                "## Decision Notes",
                "",
                "The highest-wait sites are candidates for deeper operational review, but site comparisons should account for acuity, patient volume, staffing, geography, and reporting changes.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    reports_path.joinpath("technical_appendix.md").write_text(
        "\n".join(
            [
                "# Technical Appendix",
                "",
                "## Source",
                "",
                "Ontario Health public reporting page: Time Spent in Emergency Departments.",
                "",
                "## SQL Workflow",
                "",
                "- `sql/01_cleaning.sql` normalizes public table exports.",
                "- `sql/02_kpis.sql` creates KPI outputs.",
                "- `sql/03_summary_tables.sql` creates hospital and wait-band summary tables.",
                "",
                "## KPI Table",
                "",
                kpis.to_markdown(index=False),
                "",
                "## Wait Band Summary",
                "",
                wait_band_summary.to_markdown(index=False),
                "",
                "## Caveats",
                "",
                "- Aggregated public reporting cannot adjust for patient-level acuity or operational complexity.",
                "- Data refresh changes can affect comparability across exports.",
                "- This analysis is descriptive and should be paired with local operational context.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main() -> None:
    run_duckdb_analysis()
    print("Wrote reports/kpis.csv, reports/hospital_summary.csv, and markdown reports.")


if __name__ == "__main__":
    main()
