# Amazon Books Data Pipeline

An end-to-end batch ETL data engineering project using Python, Pandas, and PostgreSQL to extract, clean, validate, store, and analyze Amazon bestselling books data from 2009 to 2019.

## Project Overview

This project demonstrates a practical data engineering workflow:

- Extract data from a raw CSV dataset.
- Transform and clean data using Python and Pandas.
- Perform data quality checks and validation.
- Load processed records into PostgreSQL.
- Analyze the data using SQL.
- Automate the complete ETL workflow.
- Maintain execution logs for monitoring and debugging.

## Dataset

**Dataset:** [Amazon Top 50 Bestselling Books 2009–2019](https://www.kaggle.com/datasets/sootersaalu/amazon-top-50-bestselling-books-2009-2019)

**Dataset information:**

| Property | Value |
|---|---|
| Total records | 550 |
| Time period | 2009–2019 |
| Records per year | 50 |
| Total columns | 7 |
| Genres | Fiction, Non Fiction |
| Missing values | 0 |
| Exact duplicate rows | 0 |

**Columns:**
- Name
- Author
- User Rating
- Reviews
- Price
- Year
- Genre

## Technologies Used

- Python
- Pandas
- Pytest
- Power BI
- PostgreSQL
- SQL
- psycopg2
- python-dotenv
- Python Logging
- Git and GitHub
- Visual Studio Code

## Project Architecture

```text
              Raw CSV Dataset
                     |
                     v
               DATA EXTRACTION
                 extract.py
                     |
                     v
             DATA TRANSFORMATION
                transform.py
                     |
                     v
             Cleaned CSV Dataset
                     |
                     v
                DATA LOADING
                  load.py
                     |
                     v
             PostgreSQL Database
                /           \
               v             v
          SQL ANALYSIS    POWER BI
          analysis.sql    Dashboard
```

The complete workflow is executed through `run_pipeline.py`.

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
│   ├── load.py
│   └── logger_config.py
│
├── sql/
│   └── analysis.sql
│
├── tests/
│   └── test_pipeline.py
│
├── screenshots/
│   ├── books-overview.png
│   └── ratings-price-analysis.png
│
├── logs/                 # Generated during execution
│
├── run_pipeline.py
├── requirements.txt
├── amazon power bi.pbix
├── .gitignore
└── README.md
```

## ETL Process

### 1. Data Extraction

File: `src/extract.py`

The extraction stage reads the raw CSV dataset using Pandas.

Operations performed:
- Load the raw CSV file.
- Inspect dataset dimensions.
- Display column names and data types.
- Check missing values.
- Check exact duplicate rows.
- Log the first five records.

### 2. Data Transformation

File: `src/transform.py`

The transformation stage cleans and validates the extracted data.

Operations performed:
- Standardize column names.
- Check missing values.
- Detect and remove exact duplicate rows.
- Remove unnecessary whitespace from text fields.
- Validate user ratings between 0 and 5.
- Validate non-negative review counts.
- Validate non-negative prices.
- Validate years between 2009 and 2019.
- Check for empty book names and author names.
- Save the cleaned dataset.

Output: `data/processed/books_cleaned.csv`

**Data quality results:**

| Validation | Result |
|---|---:|
| Missing values | 0 |
| Duplicate rows | 0 |
| Invalid ratings | 0 |
| Invalid reviews | 0 |
| Invalid prices | 0 |
| Invalid years | 0 |
| Final records | 550 |

All validation checks passed for the current dataset.

### 3. Data Loading

File: `src/load.py`

The loading stage transfers cleaned data into PostgreSQL.

Operations performed:
- Load database credentials from `.env`.
- Establish a PostgreSQL connection.
- Clear existing table records within the transaction.
- Insert cleaned records using `executemany()`.
- Verify the total inserted record count.
- Commit the transaction.
- Roll back if an error occurs.
- Close the database connection.

**Database details:**
- Database: `amazon_books`
- Table: `books`
- Loaded records: 550

**Loading strategy:** Full refresh. Existing records are cleared and replaced with the current cleaned dataset during each pipeline execution.

Warning: Each pipeline execution replaces the existing records in the books table. Do not run this pipeline against a database containing data you need to preserve.

### 4. Logging and Monitoring

File: `src/logger_config.py`

Python's built-in logging module is used to monitor the ETL process.

The logging system:
- Records INFO-level messages.
- Displays logs in the terminal.
- Saves logs to `logs/etl_pipeline.log`.
- Records extraction, transformation, and loading activities.
- Captures exceptions with detailed error information.

Log files are generated locally and excluded from Git.

### 5. ETL Pipeline Automation

File: `run_pipeline.py`

The pipeline automates all three ETL stages using Python's `subprocess` module.

Execution order:

1. Extract raw data.
2. Transform and validate data.
3. Load processed data into PostgreSQL.

The `check=True` option ensures that a script failure stops the pipeline.

## PostgreSQL Database

The project uses PostgreSQL to store the cleaned dataset.

The `books` table contains the following columns:

| Column | Data Type | Constraint |
|---|---|---|
| id | SERIAL | PRIMARY KEY |
| name | TEXT | NOT NULL |
| author | TEXT | NOT NULL |
| user_rating | NUMERIC(2,1) | — |
| reviews | INTEGER | — |
| price | INTEGER | — |
| year | INTEGER | — |
| genre | TEXT | — |

**SQL Table Schema:**

```sql
CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    author TEXT NOT NULL,
    user_rating NUMERIC(2,1),
    reviews INTEGER,
    price INTEGER,
    year INTEGER,
    genre TEXT
);
```

## SQL Analysis

File: `sql/analysis.sql`

The project includes 15 SQL analysis queries covering:

- Total number of records.
- Number of distinct book titles.
- Fiction vs Non Fiction distribution.
- Average rating by genre.
- Top 10 most-reviewed books.
- Books appearing on the bestseller list across multiple years.
- Average price by genre.
- Year-wise bestseller records.
- Highest-rated books with a minimum review threshold.
- Rating categorization using CASE.
- Genre-wise rating distribution.
- Year-wise average ratings.
- Books priced above the overall average.
- Most expensive books within each genre.
- Year-over-year rating comparison using CTE and LAG().

SQL concepts used include:
`SELECT`, `WHERE`, `COUNT()`, `COUNT(DISTINCT)`, `AVG()`, `ROUND()`, `GROUP BY`, `ORDER BY`, `CASE`, subqueries, correlated subqueries, CTEs, and window functions.


## Automated Testing

The project uses Pytest to validate the processed dataset.

Seven automated tests cover:
- Dataset file existence.
- Expected record count (550).
- Expected column count (7).
- Missing value validation.
- Duplicate row validation.
- Valid rating ranges.
- Valid year ranges.

**Latest test result: 7 passed.**

Note: These tests validate the processed CSV, not the complete ETL workflow.

## Key Findings

- The dataset contains 550 records across 11 years.
- Each year contains 50 bestseller records.
- Non Fiction represents approximately 56.4% of the dataset.
- Fiction represents approximately 43.6% of the dataset.
- Average Non Fiction price is approximately 14.80.
- Average Fiction price is approximately 10.85.
- Some books appear on the bestseller list across multiple years.

*Price values are reported in the dataset's original units.*

## Power BI Dashboard
 
An interactive Power BI dashboard connected to PostgreSQL, containing two report pages with KPIs, charts, and interactive slicers.

### Books Overview
![Books Overview](screenshots/books-overview.png)

### Ratings & Price Analysis
![Ratings & Price Analysis](screenshots/ratings-price-analysis.png)

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ziyadchougle1717-netizen/amazon-books-data-pipeline.git
```

```bash
cd amazon-books-data-pipeline
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database named:

Make sure your PostgreSQL server is installed and running.

```sql
CREATE DATABASE amazon_books;
```

Create the `books` table using the schema described above.

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=amazon_books
DB_USER=your_postgresql_username
DB_PASSWORD=your_postgresql_password
```

Replace the placeholder values with your local PostgreSQL credentials.

**Never upload your `.env` file or database password to GitHub.**

## Run the ETL Pipeline

Execute the complete pipeline from the project root:

```bash
python run_pipeline.py
```

The script executes extraction, transformation, and loading sequentially.

To execute an individual stage:

```bash
python src/extract.py
python src/transform.py
python src/load.py
```
## Future Improvements


- Implement incremental data loading instead of full refresh.
- Add ETL integration tests.
- Automate pipeline execution using Apache Airflow.
- Add GitHub Actions for continuous integration.
- Improve database schema management.
- Add data validation and monitoring.

## Author

**Ziyad Chougle**

GitHub: [ziyadchougle1717-netizen](https://github.com/ziyadchougle1717-netizen)

---

If you find this project useful, feel free to explore the repository and its SQL analysis.

