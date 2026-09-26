git status
## Project Overview

This project is an end-to-end data engineering pipeline built using Python and PostgreSQL. It uses the Amazon Top 50 Bestselling Books dataset from 2009 to 2019. The raw CSV data is extracted, cleaned, and transformed using Python and Pandas, loaded into a PostgreSQL database, and analyzed using SQL.

The main objective of this project is to demonstrate a practical data pipeline workflow, from raw data ingestion and data cleaning to database storage and analytical querying.
## Dataset

The dataset contains Amazon's Top 50 bestselling books for each year from 2009 to 2019.

- **Total records:** 550
- **Years covered:** 2009–2019
- **Records per year:** 50
- **Columns:** 7
- **Genres:** Fiction and Non Fiction

The dataset contains information such as book title, author, user rating, number of reviews, price, year, and genre.

## Technologies Used

- Python
- Pandas
- NumPy
- PostgreSQL
- SQL
- psycopg2
- python-dotenv
- Git
- GitHub
- VS Code

## Project Structure

```text
amazon-books-data-pipeline/
│
├── data/
│   ├── raw/
│   │   └── bestsellers with categories.csv
│   │
│   └── processed/
│       └── books_cleaned.csv
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── sql/
│   └── analysis.sql
│
├── notebooks/
│
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```
## Data Pipeline

The project follows a simple ETL workflow:

```text
Raw CSV Dataset
      ↓
   Extract
      ↓
  Transform
      ↓
Cleaned CSV Dataset
      ↓
     Load
      ↓
PostgreSQL Database
      ↓
  SQL Analysis
```
## 1. Data Extraction

The `extract.py` script loads the raw CSV dataset using Pandas.

During the extraction stage, the script checks:

- Dataset shape
- Column names
- Data types
- Missing values
- Duplicate records
- Initial dataset records

The raw dataset contains 550 records and 7 columns. No missing values or exact duplicate rows were found during the initial data inspection.
## 2. Data Transformation

The `transform.py` script performs data cleaning and transformation.

The transformation process includes:

- Standardizing column names
- Removing duplicate records
- Validating user ratings
- Validating review counts
- Validating prices
- Validating year values
- Removing unnecessary whitespace from text fields
- Saving the cleaned dataset

The cleaned dataset is stored as:

```text
data/processed/books_cleaned.csv
```

### Data Quality Validation

The transformation stage also performs data-quality validation before saving the processed dataset.

The pipeline checks:

- Missing values
- Duplicate rows
- User ratings within the valid 0–5 range
- Non-negative review counts
- Non-negative prices
- Valid years between 2009 and 2019
- Empty book names
- Empty author names

For the current dataset, all validation checks passed successfully, and the final processed dataset contains 550 records.
## 3. PostgreSQL Database

The cleaned data is loaded into a PostgreSQL database named `amazon_books`.

A table named `books` is used to store the cleaned dataset.

The table contains the following columns:

- `id`
- `name`
- `author`
- `user_rating`
- `reviews`
- `price`
- `year`
- `genre`

The final database contains **550 records**.

Database credentials are stored in a `.env` file instead of being hard-coded in the Python source code. The `.env` file is excluded from Git using `.gitignore` to prevent sensitive credentials from being committed to the repository.
## 4. SQL Analysis

The cleaned Amazon Bestselling Books dataset was loaded into PostgreSQL and analyzed using SQL to identify important patterns and trends. The dataset contains 550 records covering the period from 2009 to 2019, with 50 bestseller records for each year.

The analysis first determined the total number of records and the number of unique book titles using `COUNT()` and `COUNT(DISTINCT)`. The genre distribution showed that Non Fiction contains 310 records, representing approximately 56.4% of the dataset, while Fiction contains 240 records, representing approximately 43.6%.

The average user rating was calculated separately for Fiction and Non Fiction books using `AVG()`, `GROUP BY`, and `ROUND()`. The analysis also identified the top 10 most-reviewed books by sorting the records according to the number of reviews in descending order.

Another analysis grouped books by title and author to identify books that appeared on the Amazon Top 50 bestseller list across multiple years. These repeated appearances represent multiple yearly bestseller records rather than duplicate data.

The average price was also calculated for each genre. Non Fiction books had an average price of approximately **14.80**, while Fiction books had an average price of **10.85**. This indicates that Non Fiction books were more expensive on average within this dataset.

Finally, the number of bestseller records was grouped by year to verify the yearly distribution. The analysis confirmed that each year from 2009 to 2019 contains 50 records.

The SQL analysis demonstrates practical use of PostgreSQL and SQL concepts including `SELECT`, `COUNT()`, `COUNT(DISTINCT)`, `AVG()`, `ROUND()`, `GROUP BY`, `ORDER BY`, `WHERE`, `DISTINCT`, and `LIMIT`.
## Key Findings

- The dataset contains **550 bestseller records**.
- The dataset covers **11 years**, from 2009 to 2019.
- Each year contains **50 bestseller records**.
- Non Fiction represents approximately **56.4%** of the records.
- Fiction represents approximately **43.6%** of the records.
- Non Fiction books have a higher average price than Fiction books.
- The average price of Non Fiction books is approximately **14.80**.
- The average price of Fiction books is **10.85**.
- Several books appeared on the bestseller list across multiple years.
- No exact duplicate rows were found during the initial data inspection.