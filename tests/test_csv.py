import pytest
from csv_utils import read_csv

def test_valid_csv():
    result = read_csv(b"name,amount\na,1\nb,2\n")
    assert result.shape == (2, 2)

def test_empty_upload():
    with pytest.raises(ValueError):
        read_csv(b"")

def test_header_only():
    with pytest.raises(ValueError):
        read_csv(b"name,amount\n")

def test_too_many_columns():
    data = (",".join(f"c{i}" for i in range(201)) + "\n" + ",".join("1" for _ in range(201))).encode()
    with pytest.raises(ValueError):
        read_csv(data)

def test_malformed_csv():
    with pytest.raises(ValueError):
        read_csv(b"a,b\n\x00\xff\n")
