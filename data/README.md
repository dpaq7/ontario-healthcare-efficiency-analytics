# Data

This repository does not commit downloaded data.

Run:

```bash
make data
```

The loader reads public tables from Ontario Health:

https://dev-aem.ontariohealth.ca/health-quality-ontario/time-spent-in-emergency-departments

Generated files:

```text
data/processed/hospital_waits.csv
data/processed/provincial_trend.csv
```

If the public page structure changes, manually use the page's "Export to CSV" function and save equivalent files to `data/processed/`.
