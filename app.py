"""InsightDash: local-first CSV exploration. No uploaded data is persisted."""
from io import BytesIO
import pandas as pd
import plotly.express as px
import streamlit as st

MAX_UPLOAD_MB = 10
MAX_ROWS = 100_000

st.set_page_config(page_title="InsightDash | Data Analytics", page_icon="📊", layout="wide")
st.title("InsightDash")
st.caption("Explore a CSV privately in your browser session. Uploaded files are not saved by this application.")

@st.cache_data(show_spinner=False)
def read_csv(data: bytes) -> pd.DataFrame:
    if len(data) > MAX_UPLOAD_MB * 1024 * 1024:
        raise ValueError("File exceeds the 10 MB limit.")
    if not data:
        raise ValueError("The file is empty.")
    frame = pd.read_csv(BytesIO(data), nrows=MAX_ROWS + 1, low_memory=False)
    if frame.empty or len(frame.columns) == 0:
        raise ValueError("No data rows found.")
    if len(frame) > MAX_ROWS:
        raise ValueError("File exceeds the 100,000 row limit.")
    if len(frame.columns) > 200:
        raise ValueError("File has more than 200 columns.")
    frame.columns = [str(c) for c in frame.columns]
    return frame

uploaded = st.file_uploader("Upload CSV (maximum 10 MB and 100,000 rows)", type=["csv"])
if not uploaded:
    st.info("Upload a CSV file to see statistics, data-quality checks, and interactive charts.")
    st.stop()

try:
    df = read_csv(uploaded.getvalue())
except (ValueError, UnicodeError, pd.errors.ParserError, pd.errors.EmptyDataError) as error:
    st.error(f"Could not read CSV: {error}")
    st.stop()

rows, columns, missing, duplicates = st.columns(4)
rows.metric("Rows", f"{len(df):,}")
columns.metric("Columns", len(df.columns))
missing.metric("Missing cells", f"{int(df.isna().sum().sum()):,}")
duplicates.metric("Duplicate rows", f"{int(df.duplicated().sum()):,}")

st.subheader("Dataset preview")
st.dataframe(df.head(250), use_container_width=True)
st.subheader("Column profile")
profile = pd.DataFrame({
    "column": df.columns,
    "dtype": df.dtypes.astype(str).to_numpy(),
    "missing": df.isna().sum().to_numpy(),
    "unique": df.nunique(dropna=True).to_numpy(),
})
st.dataframe(profile, use_container_width=True, hide_index=True)

numerics = df.select_dtypes(include="number").columns.tolist()
if numerics:
    st.subheader("Numeric summary")
    st.dataframe(df[numerics].describe().T, use_container_width=True)
    selected = st.selectbox("Select a numeric column", numerics)
    chart_data = df[[selected]].dropna()
    if not chart_data.empty:
        st.plotly_chart(px.histogram(chart_data, x=selected, title=f"Distribution of {selected}"), use_container_width=True)
    if len(numerics) >= 2:
        st.subheader("Correlation heatmap")
        matrix = df[numerics].corr(numeric_only=True)
        st.plotly_chart(px.imshow(matrix, text_auto=True, aspect="auto", zmin=-1, zmax=1), use_container_width=True)
else:
    st.info("There are no numeric columns to chart.")

cleaned = df.drop_duplicates()
st.download_button("Download deduplicated CSV", cleaned.to_csv(index=False).encode("utf-8"), "insightdash-cleaned.csv", mime="text/csv")
st.caption("Preview is limited to 250 rows. No automatic imputation or destructive cleanup is performed.")
