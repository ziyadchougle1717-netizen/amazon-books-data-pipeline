import os

import pandas as pd
import psycopg2
from dotenv import load_dotenv


# 1. Load environment variables
load_dotenv()


# 2. Load cleaned data
file_path = "data/processed/books_cleaned.csv"
df = pd.read_csv(file_path)

print(f"Loaded {len(df)} records from cleaned CSV.")


# 3. Connect to PostgreSQL
connection = None
cursor = None

try:
    # Check database configuration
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

    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    cursor = connection.cursor()

    print("PostgreSQL connection successful!")


    # 4. Remove existing data
    cursor.execute("TRUNCATE TABLE books RESTART IDENTITY;")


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


    # 6. Verify inserted records
    cursor.execute("SELECT COUNT(*) FROM books;")
    total_records = cursor.fetchone()[0]

    if total_records != len(df):
        raise ValueError(
            f"Expected {len(df)} records, but found {total_records}."
        )

    connection.commit()

    print("Data loaded successfully!")
    print(f"Total records in PostgreSQL: {total_records}")


except Exception as error:

    if connection:
        connection.rollback()

    print("Error loading data:", error)


finally:

    if cursor:
        cursor.close()

    if connection:
        connection.close()

    print("Database connection closed.")