import os

import pandas as pd
import psycopg2
from dotenv import load_dotenv


# Load environment variables
load_dotenv()


# Load cleaned data
file_path = "data/processed/books_cleaned.csv"
df = pd.read_csv(file_path)

print(f"Loaded {len(df)} records from cleaned CSV.")


# Connect to PostgreSQL
connection = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

cursor = connection.cursor()


try:
    # Remove existing data
    cursor.execute("TRUNCATE TABLE books RESTART IDENTITY;")

    # Insert cleaned data
    for _, row in df.iterrows():
        cursor.execute(
            """
            INSERT INTO books
            (name, author, user_rating, reviews, price, year, genre)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """,
            (
                row["name"],
                row["author"],
                row["user_rating"],
                row["reviews"],
                row["price"],
                row["year"],
                row["genre"]
            )
        )

    connection.commit()

    print(f"{len(df)} records loaded successfully!")

except Exception as error:
    connection.rollback()
    print("Error loading data:", error)

finally:
    cursor.close()
    connection.close()