# Quality and release notes

## Initial implementation
Streamlit CSV dashboard, file limits, column profiling, duplicate/missing counts, numeric summaries, histogram, correlation heatmap and deduplicated CSV download.

## Boundaries
CSV parsing is bounded by 10 MB, 100,000 rows, and 200 columns. Uploaded content is processed server-side in a Streamlit session. Avoid sensitive uploads to untrusted deployments. No authentication, data warehouse, scheduled reports, or public deployment is included.

## Validate
```bash
python -m pip install -r requirements.txt
python -m pytest -q
streamlit run app.py
```

## Before release
Check data isolation and resource limits on the deployment platform; add browser screenshot tests, sample CSV files, safe upload request telemetry and a verified demo URL.
