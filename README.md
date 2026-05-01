# Ontario Healthcare Efficiency Analytics

Descriptive analytics project that turns Ontario Health public emergency department reporting into SQL/Python KPIs, charts, and stakeholder-ready summaries.

## Recruiter Summary

This project demonstrates an end-to-end public-sector analytics workflow: collect public healthcare tables, normalize the data, compute operational KPIs, create visual summaries, and communicate limitations clearly. It is designed for analyst and junior data science roles where SQL, Python, reproducible reporting, and cautious interpretation matter.

## Problem

Emergency department wait-time reporting is public, but the raw tables are not immediately decision-ready. This project builds a small workflow that a healthcare operations leader could use to understand system-level trends and hospital-level variation in time to first physician assessment.

## Technical Stack

- Python, pandas, DuckDB, matplotlib, seaborn
- SQL transformations for cleaning, KPI generation, and summary tables
- Streamlit dashboard for local exploration
- pytest tests for KPI logic
- Markdown executive summary and technical appendix for stakeholder communication

## Data

- Source: Ontario Health, "Time Spent in Emergency Departments"
- URL: https://dev-aem.ontariohealth.ca/health-quality-ontario/time-spent-in-emergency-departments
- Data source cited by Ontario Health: National Ambulatory Care Reporting System (NACRS), Canadian Institute for Health Information (CIHI)
- Default indicator: average time to first assessment by a doctor in emergency, all patients

The loader reads public HTML tables from the Ontario Health page and writes normalized CSV files under `data/processed/`.

## Reproducible Quickstart

```bash
make setup
make data
make analyze
make test
```

Optional dashboard:

```bash
streamlit run dashboard/app.py
```

## Metrics and Results

The committed report outputs show:

- Provincial average wait: 1.7 hours.
- Median reported hospital wait: 1.6 hours.
- 90th percentile hospital wait: 2.6 hours.
- Fastest-to-slowest hospital variation gap: 2.7 hours.
- Share of hospitals above provincial average: 39.4%.
- Latest month-over-month provincial change: -0.4 hours.
- Reported hospital count: 165.

The analysis computes:

- Latest provincial average wait time
- Median hospital wait time
- 90th percentile hospital wait time
- Hospital variation gap between fastest and slowest reported sites
- Share of hospitals above the current provincial average
- Month-over-month provincial trend change
- Best and worst reported hospital sites for the selected indicator

## Screenshots and Report Links

- [Executive summary](reports/executive_summary.md)
- [Technical appendix](reports/technical_appendix.md)
- [KPI table](reports/kpis.csv)
- [Hospital summary](reports/hospital_summary.csv)
- [Wait-band summary](reports/wait_band_summary.csv)
- [Provincial trend chart](reports/figures/provincial_trend.png)
- [Hospital wait distribution](reports/figures/hospital_wait_distribution.png)
- [Top wait sites chart](reports/figures/top_wait_sites.png)
- [Resume alignment notes](docs/resume_alignment.md)

## Project Structure

```
sql/                         SQL cleaning and KPI queries
src/healthcare_efficiency/   Data loading, KPI, and plotting code
reports/                     Generated CSV, chart, and Markdown outputs
dashboard/                   Local Streamlit dashboard
tests/                       KPI unit tests
```

## Limitations

- The source page reports public, aggregated operational indicators; this is not patient-level data.
- Hospitals differ by size, acuity mix, geography, staffing, and service model.
- A lower wait time is not automatically better quality; interpretation needs clinical and operational context.
- Ontario Health notes that December 2025 data refresh added 43 additional sites to current and historical reporting, so exports before and after that refresh should not be compared directly.
- This is descriptive analytics only; it does not estimate causal effects or predict future waits.
