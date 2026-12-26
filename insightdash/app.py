import io
from typing import Optional

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="InsightDash | Data Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


def load_csv(uploaded_file) -> pd.DataFrame:
    """Read an uploaded CSV and return a clean dataframe."""
    return pd.read_csv(uploaded_file)


def profile_dataframe(data: pd.DataFrame) -> pd.DataFrame:
    profile = pd.DataFrame(
        {
            "column": data.columns,
            "data_type": data.dtypes.astype(str).values,
            "non_null": data.notna().sum().values,
            "missing": data.isna().sum().values,
            "missing_%": (data.isna().mean().mul(100).round(2)).values,
            "unique_values": data.nunique(dropna=True).values,
        }
    )
    return profile


def format_number(value) -> str:
    if pd.isna(value):
        return "—"
    if isinstance(value, (int, np.integer)):
        return f"{value:,}"
    return f"{value:,.2f}"


def make_chart(data: pd.DataFrame, chart_type: str, x: str, y: Optional[str], color: Optional[str]):
    if chart_type == "Bar chart":
        figure = px.bar(data, x=x, y=y, color=color, template="plotly_dark")
    elif chart_type == "Line chart":
        figure = px.line(data, x=x, y=y, color=color, markers=True, template="plotly_dark")
    elif chart_type == "Scatter plot":
        figure = px.scatter(data, x=x, y=y, color=color, template="plotly_dark")
    elif chart_type == "Histogram":
        figure = px.histogram(data, x=x, color=color, template="plotly_dark")
    else:
        figure = px.box(data, x=x, y=y, color=color, template="plotly_dark")
    figure.update_layout(margin=dict(l=10, r=10, t=45, b=10), height=430)
    return figure


st.markdown(
    """
    <style>
    .main { background: #0b1020; }
    [data-testid="stMetric"] { background: linear-gradient(135deg, #141d35, #10182c); padding: 18px; border: 1px solid #263452; border-radius: 16px; }
    [data-testid="stMetricLabel"] { color: #94a3b8; }
    h1, h2, h3 { letter-spacing: -0.03em; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("📊 InsightDash")
st.caption("Turn raw CSV files into clear, interactive insights.")

with st.sidebar:
    st.header("Data source")
    uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])
    st.divider()
    st.markdown("**Quick start**")
    st.write("Upload your own dataset or use the included sales sample.")

if uploaded_file is not None:
    try:
        raw_data = load_csv(uploaded_file)
    except Exception as error:
        st.error(f"Could not read this CSV: {error}")
        st.stop()
else:
    raw_data = pd.read_csv("sample_data/sales.csv")
    st.info("Showing the included sample dataset. Upload a CSV from the sidebar to analyze your own data.")

if raw_data.empty:
    st.warning("The dataset is empty. Please upload a CSV containing at least one row.")
    st.stop()

data = raw_data.copy()

with st.sidebar:
    st.header("Cleaning options")
    missing_action = st.selectbox(
        "Missing-value handling",
        ["Keep missing values", "Drop rows with missing values", "Fill numeric values with median"],
    )
    if missing_action == "Drop rows with missing values":
        data = data.dropna()
    elif missing_action == "Fill numeric values with median":
        numeric_columns = data.select_dtypes(include="number").columns
        data[numeric_columns] = data[numeric_columns].fillna(data[numeric_columns].median())

numeric_columns = data.select_dtypes(include="number").columns.tolist()
categorical_columns = data.select_dtypes(exclude="number").columns.tolist()

st.subheader("Dataset overview")
metric_columns = st.columns(4)
metric_columns[0].metric("Rows", f"{len(data):,}")
metric_columns[1].metric("Columns", f"{len(data.columns):,}")
metric_columns[2].metric("Numeric columns", f"{len(numeric_columns):,}")
metric_columns[3].metric("Missing cells", f"{int(data.isna().sum().sum()):,}")

overview_tab, chart_tab, profile_tab = st.tabs(["📋 Data preview", "📈 Visual explorer", "🔎 Data quality"])

with overview_tab:
    st.subheader("Preview")
    st.dataframe(data.head(100), use_container_width=True, height=380)
    download = data.to_csv(index=False).encode("utf-8")
    st.download_button("Download cleaned CSV", download, "insightdash-cleaned.csv", "text/csv")

    if numeric_columns:
        st.subheader("Summary statistics")
        st.dataframe(data[numeric_columns].describe().T.round(2), use_container_width=True)
    else:
        st.info("No numeric columns were found for summary statistics.")

with chart_tab:
    st.subheader("Build a chart")
    if not data.columns.tolist():
        st.warning("No columns are available.")
    else:
        controls = st.columns(4)
        chart_type = controls[0].selectbox("Chart type", ["Bar chart", "Line chart", "Scatter plot", "Histogram", "Box plot"])
        x_column = controls[1].selectbox("X-axis", data.columns.tolist())
        y_options = ["None"] + numeric_columns
        y_column = controls[2].selectbox("Y-axis", y_options)
        color_options = ["None"] + categorical_columns
        color_column = controls[3].selectbox("Color", color_options)

        if chart_type in {"Bar chart", "Line chart", "Scatter plot", "Box plot"} and y_column == "None":
            st.warning("Choose a numeric Y-axis column for this chart type.")
        else:
            chart_data = data.copy()
            if chart_type == "Histogram":
                chart_data = chart_data.dropna(subset=[x_column])
            figure = make_chart(
                chart_data,
                chart_type,
                x_column,
                None if y_column == "None" else y_column,
                None if color_column == "None" else color_column,
            )
            st.plotly_chart(figure, use_container_width=True)

with profile_tab:
    st.subheader("Column quality profile")
    quality = profile_dataframe(data)
    st.dataframe(quality, use_container_width=True, hide_index=True)
    st.subheader("Missing values by column")
    missing = data.isna().sum().sort_values(ascending=False).reset_index()
    missing.columns = ["column", "missing_values"]
    missing = missing[missing["missing_values"] > 0]
    if missing.empty:
        st.success("No missing values found in this dataset.")
    else:
        st.bar_chart(missing.set_index("column"))

st.divider()
st.caption("InsightDash • Built with Python, Pandas, Plotly, and Streamlit")
