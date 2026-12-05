
import pandas as pd
from pathlib import Path

from logger_config import get_logger


# Initialize logger
logger = get_logger("EXTRACT")

# Get project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Dataset path
file_path = PROJECT_ROOT / "data/raw/bestsellers with categories.csv"


try:
    logger.info("Starting data extraction")

    # Load raw dataset
    df = pd.read_csv(file_path)

    logger.info("Dataset loaded successfully")
    logger.info("Dataset shape: %s", df.shape)

    # Display dataset information
    logger.info("Columns: %s", df.columns.tolist())
    logger.info("Data types:\n%s", df.dtypes)

    # Data quality checks
    missing_values = df.isnull().sum()
    duplicate_rows = df.duplicated().sum()

    logger.info("Missing values:\n%s", missing_values)
    logger.info("Duplicate rows: %s", duplicate_rows)

    # Display first five rows
    logger.info("First 5 rows:\n%s", df.head())

    logger.info("Data extraction completed successfully")

except Exception:
    logger.exception("Data extraction failed")
    raise
