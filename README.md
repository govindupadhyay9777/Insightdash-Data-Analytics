# InsightDash — CSV Data Analytics

A local-first interactive analytics dashboard built with **Python, Streamlit, Pandas and Plotly**.

## Features
- CSV import (10 MB maximum, 100,000 rows, 200 columns)
- Data preview, column types, missing values and duplicate counts
- Numeric statistics and interactive histograms
- Correlation heatmap when numeric columns are available
- Export deduplicated CSV (original data stays unchanged)
- Helpful upload validation messages

## Quick start

```bash
python -m venv .venv
python -m pip install -r requirements.txt
streamlit run app.py
```

Open the local address Streamlit prints, normally http://localhost:8501.

## Test

```bash
python -m pytest -q
```

## Data privacy and limits
Uploads are processed in the active Streamlit session and are not deliberately saved to disk. Streamlit may cache parsed content in server memory; do not upload sensitive personal data to untrusted public deployments. This project does not provide authentication or private user accounts. CSV exports remove exact duplicate rows only; no missing values are silently filled.

## Deployment
Deploy with Streamlit Community Cloud or any Python hosting service that supports Streamlit, with `app.py` as the entry point. A public deployment has **not** been verified.

## Future work
Per-column filters, configurable outlier handling, safe download previews, stronger tests, larger files via chunked processing, and role-protected dashboards.

## Tech
Python · Streamlit · Pandas · Plotly
