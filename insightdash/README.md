# InsightDash

InsightDash is an interactive CSV data analytics dashboard built with Python, Pandas, Plotly, and Streamlit. Upload a dataset, inspect its quality, clean missing values, explore summary statistics, and create charts without writing code.

## Features

- CSV upload with an included sales dataset
- Dataset metrics and preview table
- Missing-value handling options
- Summary statistics for numeric columns
- Column-level data quality profile
- Interactive bar, line, scatter, histogram, and box charts
- Download cleaned data as a CSV file
- Responsive dark dashboard interface

## Run locally

```bash
git clone https://github.com/YOUR_USERNAME/insightdash-data-analytics.git
cd insightdash-data-analytics
python -m venv .venv
```

Activate the virtual environment:

```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

Install dependencies and start the app:

```bash
pip install -r requirements.txt
streamlit run app.py
```

The dashboard will open at `http://localhost:8501`.

## Deploy on Streamlit Community Cloud

1. Push this project to a public GitHub repository.
2. Open [share.streamlit.io](https://share.streamlit.io/).
3. Connect GitHub and select your repository.
4. Set the main file to `app.py`.
5. Click **Deploy**.

## Project structure

```text
insightdash/
├── app.py
├── requirements.txt
├── README.md
└── sample_data/
    └── sales.csv
```

## Resume description

> Developed an interactive data analytics dashboard using Python, Pandas, and Plotly that enables users to upload CSV files, inspect data quality, clean missing values, analyze statistics, and generate dynamic visual reports.

## License

This project is available for educational and portfolio use.
