
import pandas as pd
from pathlib import Path

from logger_config import get_logger


# Initialize logger
logger = get_logger("TRANSFORM")

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# File paths
input_path = PROJECT_ROOT / "data/raw/bestsellers with categories.csv"
output_path = PROJECT_ROOT / "data/processed/books_cleaned.csv"


try:
    logger.info("Starting data transformation")

    # 1. Load raw data
    df = pd.read_csv(input_path)
    logger.info("Raw data loaded: %s", df.shape)

    # 2. Standardize column names
    df.columns = (
        df.columns
        .str.lower()
        .str.replace(" ", "_")
    )

    logger.info("Columns standardized: %s", df.columns.tolist())

    # 3. Check missing values
    missing_values = df.isnull().sum()
    logger.info("Missing values:\n%s", missing_values)

    if missing_values.sum() > 0:
        raise ValueError("Data quality check failed: Missing values found.")

    # 4. Check duplicate rows
    duplicate_count = df.duplicated().sum()
    logger.info("Duplicate rows: %s", duplicate_count)

    if duplicate_count > 0:
        logger.warning("Removing %s duplicate rows", duplicate_count)
        df = df.drop_duplicates()

    # 5. Clean text columns
    df["name"] = df["name"].str.strip()
    df["author"] = df["author"].str.strip()
    df["genre"] = df["genre"].str.strip()

    logger.info("Text columns cleaned")

    # 6. Validate numeric values
    invalid_ratings = (~df["user_rating"].between(0, 5)).sum()
    invalid_reviews = (df["reviews"] < 0).sum()
    invalid_prices = (df["price"] < 0).sum()
    invalid_years = (~df["year"].between(2009, 2019)).sum()

    logger.info("Invalid ratings: %s", invalid_ratings)
    logger.info("Invalid reviews: %s", invalid_reviews)
    logger.info("Invalid prices: %s", invalid_prices)
    logger.info("Invalid years: %s", invalid_years)

    if (
        invalid_ratings > 0
        or invalid_reviews > 0
        or invalid_prices > 0
        or invalid_years > 0
    ):
        raise ValueError("Data quality check failed: Invalid values found.")

    # 7. Validate empty names and authors
    if df["name"].str.len().eq(0).any():
        raise ValueError("Data quality check failed: Empty book names found.")

    if df["author"].str.len().eq(0).any():
        raise ValueError("Data quality check failed: Empty authors found.")

    logger.info("All data quality checks passed")

    # 8. Save processed data
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)

    logger.info("Transformation completed successfully")
    logger.info("Final shape: %s", df.shape)
    logger.info("Saved to: %s", output_path)

except Exception:
    logger.exception("Data transformation failed")
    raise
