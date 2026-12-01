-- =========================================
-- AMAZON BOOKS DATA ANALYSIS
-- =========================================


-- 1. Total number of records
SELECT COUNT(*) AS total_records
FROM books;


-- 2. Number of unique book titles
SELECT COUNT(DISTINCT name) AS unique_titles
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


-- 5. Top 10 most-reviewed bestseller records
SELECT
    name,
    author,
    year,
    reviews
FROM books
ORDER BY reviews DESC
LIMIT 10;

-- 6. Books appearing most often on the bestseller list
SELECT
    name,
    author,
    COUNT(*) AS years_on_list
FROM books
GROUP BY name, author
ORDER BY years_on_list DESC, name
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

-- 9. Top 10 highest-rated books
SELECT
    name,
    author,
    user_rating,
    reviews,
    year
FROM books
WHERE reviews >= 1000
ORDER BY user_rating DESC, reviews DESC
LIMIT 10;

-- 10. Classify books based on user ratings
SELECT
    name,
    author,
    user_rating,
    CASE
        WHEN user_rating >= 4.7 THEN 'Excellent'
        WHEN user_rating >= 4.5 THEN 'Very Good'
        WHEN user_rating >= 4.0 THEN 'Good'
        ELSE 'Average'
    END AS rating_category
FROM books
ORDER BY user_rating DESC;

-- 11. Genre-wise rating distribution
SELECT
    genre,
    CASE
        WHEN user_rating >= 4.7 THEN 'Excellent'
        WHEN user_rating >= 4.5 THEN 'Very Good'
        WHEN user_rating >= 4.0 THEN 'Good'
        ELSE 'Average'
    END AS rating_category,
    COUNT(*) AS total_books
FROM books
GROUP BY genre, rating_category
ORDER BY genre, total_books DESC;

-- 12. Year-wise average book rating
SELECT
    year,
    ROUND(AVG(user_rating), 2) AS average_rating,
    COUNT(*) AS total_books
FROM books
GROUP BY year
ORDER BY year;

-- 13. Books priced above the average price
SELECT
    name,
    author,
    price,
    genre
FROM books
WHERE price > (
    SELECT AVG(price)
    FROM books
)
ORDER BY price DESC;

-- 14. Most expensive book in each genre
SELECT
    name,
    author,
    genre,
    price
FROM books b
WHERE price = (
    SELECT MAX(price)
    FROM books
    WHERE genre = b.genre
)
ORDER BY genre;

-- 15. Year-over-year average rating comparison
WITH yearly_ratings AS (
    SELECT
        year,
        ROUND(AVG(user_rating), 2) AS average_rating
    FROM books
    GROUP BY year
)
SELECT
    year,
    average_rating,
    LAG(average_rating) OVER (ORDER BY year) AS previous_year_rating,
    ROUND(
        average_rating -
        LAG(average_rating) OVER (ORDER BY year),
        2
    ) AS rating_change
FROM yearly_ratings
ORDER BY year;