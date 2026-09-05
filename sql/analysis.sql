-- =========================================
-- AMAZON BOOKS DATA ANALYSIS
-- =========================================


-- 1. Total number of records
SELECT COUNT(*) AS total_records
FROM books;


-- 2. Number of unique book titles
SELECT COUNT(DISTINCT name) AS unique_books
FROM books;


-- 3. Fiction vs Non-Fiction
SELECT
    genre,
    COUNT(*) AS total_books
FROM books
GROUP BY genre
ORDER BY total_books DESC;


-- 4. Average rating by genre
SELECT
    genre,
    ROUND(AVG(user_rating), 2) AS average_rating
FROM books
GROUP BY genre
ORDER BY average_rating DESC;


-- 5. Top 10 most-reviewed books
SELECT
    name,
    author,
    reviews
FROM books
ORDER BY reviews DESC
LIMIT 10;


-- 6. Books appearing most often on the bestseller list
SELECT
    name,
    COUNT(*) AS years_on_list
FROM books
GROUP BY name
ORDER BY years_on_list DESC
LIMIT 10;


-- 7. Average price by genre
SELECT
    genre,
    ROUND(AVG(price), 2) AS average_price
FROM books
GROUP BY genre
ORDER BY average_price DESC;


-- 8. Number of books listed each year
SELECT
    year,
    COUNT(*) AS total_books
FROM books
GROUP BY year
ORDER BY year;