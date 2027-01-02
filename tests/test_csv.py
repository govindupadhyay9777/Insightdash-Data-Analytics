from io import BytesIO
import pandas as pd
import pytest

# Test upload validation independently of the UI to keep tests fast.
def validate_csv(data: bytes):
    if not data or len(data) > 10 * 1024 * 1024:
        raise ValueError("invalid file size")
    frame = pd.read_csv(BytesIO(data), nrows=100_001)
    if frame.empty or len(frame) > 100_000 or len(frame.columns) > 200:
        raise ValueError("invalid dimensions")
    return frame

def test_valid_csv():
    result = validate_csv(b"name,amount\na,1\nb,2\n")
    assert result.shape == (2, 2)

def test_empty_upload():
    with pytest.raises(ValueError):
        validate_csv(b"")

def test_header_only():
    with pytest.raises(ValueError):
        validate_csv(b"name,amount\n")
