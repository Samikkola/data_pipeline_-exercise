import os
import pytest
from data_pipeline._1_reading_data import read_data
import pandas as pd

@pytest.fixture
#reading decision data
def decision():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    csv_path = os.path.join(base_dir, "data", "decision.csv")
    csv_path = os.path.abspath(csv_path)

    assert os.path.exists(csv_path), f"path not found: {csv_path}"

    return read_data(csv_path)

#checking read data
def test_reading_data(decision):
    assert isinstance(decision, pd.DataFrame )
    assert len(decision) > 0
    assert "date" in decision