
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data/processed/books_cleaned.csv"


def test_dataset_exists():
    assert DATA_PATH.exists()


def test_dataset_has_550_records():
    df = pd.read_csv(DATA_PATH)
    assert len(df) == 550


def test_dataset_has_7_columns():
    df = pd.read_csv(DATA_PATH)
    assert len(df.columns) == 7


def test_no_missing_values():
    df = pd.read_csv(DATA_PATH)
    assert df.isnull().sum().sum() == 0


def test_no_duplicate_rows():
    df = pd.read_csv(DATA_PATH)
    assert df.duplicated().sum() == 0


def test_valid_ratings():
    df = pd.read_csv(DATA_PATH)
    assert df["user_rating"].between(0, 5).all()


def test_valid_years():
    df = pd.read_csv(DATA_PATH)
    assert df["year"].between(2009, 2019).all()
