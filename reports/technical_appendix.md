# Technical Appendix

## Source

Ontario Health public reporting page: Time Spent in Emergency Departments.

## SQL Workflow

- `sql/01_cleaning.sql` normalizes public table exports.
- `sql/02_kpis.sql` creates KPI outputs.
- `sql/03_summary_tables.sql` creates hospital and wait-band summary tables.

## KPI Table

| metric                               |      value |
|:-------------------------------------|-----------:|
| provincial_average_hours             |   1.7      |
| median_hospital_average_hours        |   1.6      |
| p90_hospital_average_hours           |   2.6      |
| hospital_variation_gap_hours         |   2.7      |
| share_hospitals_above_provincial_avg |   0.393939 |
| month_over_month_change_hours        |  -0.4      |
| reported_hospital_count              | 165        |

## Wait Band Summary

| wait_band                   |   hospital_count |   average_hours |
|:----------------------------|-----------------:|----------------:|
| at_or_below_provincial      |              100 |            1.25 |
| moderately_above_provincial |               36 |            1.99 |
| well_above_provincial       |               29 |            2.69 |

## Caveats

- Aggregated public reporting cannot adjust for patient-level acuity or operational complexity.
- Data refresh changes can affect comparability across exports.
- This analysis is descriptive and should be paired with local operational context.
