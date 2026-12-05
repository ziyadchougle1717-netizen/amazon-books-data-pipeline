
import os
from pathlib import Path

import pandas as pd
import psycopg2
from dotenv import load_dotenv

from logger_config import get_logger


# Initialize logger
logger = get_logger("LOAD")

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")

# Cleaned CSV path
file_path = PROJECT_ROOT / "data/processed/books_cleaned.csv"

connection = None
cursor = None

try:
    logger.info("Starting data loading")

    # 1. Load cleaned data
    df = pd.read_csv(file_path)

    logger.info("Loaded %s records from cleaned CSV", len(df))

    # Prevent accidental deletion of database data
    if df.empty:
        raise ValueError("Cleaned dataset is empty. Loading cancelled.")

    # 2. Check database configuration
    required_variables = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD"
    ]

    missing_variables = [
        variable for variable in required_variables
        if not os.getenv(variable)
    ]

    if missing_variables:
        raise ValueError(
            f"Missing environment variables: {missing_variables}"
        )

    # 3. Connect to PostgreSQL
    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    cursor = connection.cursor()

    logger.info("PostgreSQL connection successful")

    # 4. Remove existing data
    cursor.execute("TRUNCATE TABLE books RESTART IDENTITY;")

    logger.info("Existing table data cleared")

    # 5. Insert cleaned data
    columns = [
        "name",
        "author",
        "user_rating",
        "reviews",
        "price",
        "year",
        "genre"
    ]

    records = list(
        df[columns].itertuples(index=False, name=None)
    )

    cursor.executemany(
        """
        INSERT INTO books
        (name, author, user_rating, reviews, price, year, genre)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """,
        records
    )

    logger.info("Inserted %s records", len(records))

    # 6. Verify inserted records
    cursor.execute("SELECT COUNT(*) FROM books;")
    total_records = cursor.fetchone()[0]

    if total_records != len(df):
        raise ValueError(
            f"Expected {len(df)} records, but found {total_records}."
        )

    # 7. Commit transaction
    connection.commit()

    logger.info("Data loaded successfully")
    logger.info("Total records in PostgreSQL: %s", total_records)

except Exception:
    if connection:
        connection.rollback()

    logger.exception("Data loading failed")
    raise

finally:
    if cursor:
        cursor.close()

    if connection:
        connection.close()
        logger.info("Database connection closed")
