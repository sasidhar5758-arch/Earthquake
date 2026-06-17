SELECT place, mag
FROM earthquakes
ORDER BY mag DESC
LIMIT 10;
SELECT year, COUNT(*) as total
FROM earthquakes
GROUP BY year
ORDER BY total DESC;
SELECT country, COUNT(*) as total
FROM earthquakes
GROUP BY country
ORDER BY total DESC
LIMIT 10;
SELECT country,
SUM(CASE WHEN depth_category='Shallow' THEN 1 ELSE 0 END) /
SUM(CASE WHEN depth_category='Deep' THEN 1 ELSE 0 END) AS ratio
FROM earthquakes
GROUP BY country;