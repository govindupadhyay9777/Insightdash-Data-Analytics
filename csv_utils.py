"""Pure CSV parsing and validation helpers for the InsightDash app."""
from io import BytesIO
import pandas as pd

MAX_BYTES = 10 * 1024 * 1024
MAX_ROWS = 100_000
MAX_COLUMNS = 200

def read_csv(data: bytes) -> pd.DataFrame:
    """Parse bounded UTF-8 CSV content, rejecting invalid or oversized input."""
    if not data or len(data) > MAX_BYTES:
        raise ValueError("Upload must contain between 1 byte and 10 MB.")
    try:
        frame = pd.read_csv(BytesIO(data), nrows=MAX_ROWS + 1, low_memory=False)
    except (UnicodeError, pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        raise ValueError(f"Invalid CSV file: {error}") from error
    if frame.empty or len(frame.columns) == 0:
        raise ValueError("CSV must contain at least one data row.")
    if len(frame) > MAX_ROWS or len(frame.columns) > MAX_COLUMNS:
        raise ValueError("CSV exceeds the supported row or column limit.")
    frame.columns = [str(c) for c in frame.columns]
    return frame
