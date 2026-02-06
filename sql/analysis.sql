USE movie_analysis;

SELECT COUNT(*) AS total_movies
FROM telugu_movies;

SELECT
    verdict,
    COUNT(*) AS movie_count
FROM telugu_movies
GROUP BY verdict;


SELECT
    name,
    budget,
    collection,
    (collection - budget) AS profit
FROM telugu_movies
ORDER BY profit DESC;


SELECT
    name,
    ROUND((collection - budget) / budget * 100, 2) AS roi_percentage
FROM telugu_movies
ORDER BY roi_percentage DESC;

SELECT
    release_year,
    ROUND(AVG(budget), 2) AS avg_budget,
    ROUND(AVG(collection), 2) AS avg_collection
FROM telugu_movies
GROUP BY release_year
ORDER BY release_year;


SELECT
    name,
    (collection - budget) AS profit
FROM telugu_movies
ORDER BY profit DESC
LIMIT 3;

