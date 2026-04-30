# Ontario Healthcare Efficiency Analytics

Analyzed Ontario healthcare efficiency patterns using SQL, Python, KPI design, and stakeholder-ready reporting.

**Hiring signal:** SQL, Python, data visualization, KPI design, executive communication, reproducible analytics workflow.

## What This Project Measures

This project analyzes Ontario Health public reporting for emergency department wait time to first assessment by a doctor. It builds a small KPI workflow that a healthcare operations leader could use to understand system-level trend and hospital-level variation.

## Data

- Source: Ontario Health, "Time Spent in Emergency Departments"
- URL: https://dev-aem.ontariohealth.ca/health-quality-ontario/time-spent-in-emergency-departments
- Data source cited by Ontario Health: National Ambulatory Care Reporting System (NACRS), Canadian Institute for Health Information (CIHI)
- Default indicator: average time to first assessment by a doctor in emergency, all patients

The loader reads public HTML tables from the Ontario Health page and writes normalized CSV files under `data/processed/`.

## KPIs

The analysis computes:

- Latest provincial average wait time
- Median hospital wait time
- 90th percentile hospital wait time
- Hospital variation gap between fastest and slowest reported sites
- Share of hospitals above the current provincial average
- Month-over-month provincial trend change
- Best and worst reported hospital sites for the selected indicator

## Quickstart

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

## Outputs

- `reports/executive_summary.md`
- `reports/technical_appendix.md`
- `reports/kpis.csv`
- `reports/hospital_summary.csv`
- `reports/figures/hospital_wait_distribution.png`
- `reports/figures/top_wait_sites.png`
- `reports/figures/provincial_trend.png`

## Caveats

- The source page reports public, aggregated operational indicators; it is not patient-level data.
- Hospitals differ by size, acuity mix, geography, staffing, and service model.
- A lower wait time is not automatically better quality; interpretation needs clinical and operational context.
- Ontario Health notes that December 2025 data refresh added 43 additional sites to current and historical reporting, so exports before and after that refresh should not be compared directly.
