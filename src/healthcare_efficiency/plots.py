from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def create_figures(
    data_dir: str | Path = "data/processed",
    reports_dir: str | Path = "reports",
) -> None:
    data_path = Path(data_dir)
    reports_path = Path(reports_dir)
    figures_path = reports_path / "figures"
    figures_path.mkdir(parents=True, exist_ok=True)

    hospital = pd.read_csv(data_path / "hospital_waits.csv")
    trend = pd.read_csv(data_path / "provincial_trend.csv")
    hospital_only = hospital[hospital["hospital_name"].str.lower() != "ontario"].copy()

    plt.figure(figsize=(7, 4))
    sns.histplot(hospital_only["average_hours"], bins=18)
    plt.axvline(
        hospital.loc[hospital["hospital_name"].str.lower() == "ontario", "average_hours"].iloc[0],
        color="red",
        linestyle="--",
        label="Ontario average",
    )
    plt.title("Hospital wait-time distribution")
    plt.xlabel("Average hours to first assessment")
    plt.ylabel("Hospital count")
    plt.legend()
    plt.tight_layout()
    plt.savefig(figures_path / "hospital_wait_distribution.png", dpi=160)
    plt.close()

    top_sites = hospital_only.sort_values("average_hours", ascending=False).head(12)
    plt.figure(figsize=(8, 5))
    sns.barplot(data=top_sites, y="hospital_name", x="average_hours", color="#5b8ff9")
    plt.title("Highest reported wait sites")
    plt.xlabel("Average hours")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(figures_path / "top_wait_sites.png", dpi=160)
    plt.close()

    trend = trend.sort_values("month")
    plt.figure(figsize=(7, 4))
    sns.lineplot(data=trend, x="month", y="average_hours", marker="o")
    plt.title("Provincial trend")
    plt.xlabel("Month")
    plt.ylabel("Average hours")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(figures_path / "provincial_trend.png", dpi=160)
    plt.close()


def main() -> None:
    create_figures()
    print("Wrote report figures.")


if __name__ == "__main__":
    main()
