USE agri_db;

-- 1. How many records per crop?
SELECT crop, COUNT(*) AS records FROM farm GROUP BY crop ORDER BY records DESC;

-- 2. Which crops are recorded in each location?
SELECT location, crop, COUNT(*) AS records
FROM farm GROUP BY location, crop ORDER BY location, records DESC;

-- 3. Coconut: recorded area and average rainfall by year
SELECT year, COUNT(*) AS records, SUM(area) AS total_area, AVG(rainfall) AS avg_rainfall
FROM farm WHERE crop = 'Coconut' GROUP BY year ORDER BY year;

-- 4. Suspicious values: very high or very low yield per unit area
SELECT year, location, crop, area, yield_value, yield_value / area AS yield_per_area
FROM farm
WHERE yield_value / area > 100 OR yield_value / area < 0.01
ORDER BY yield_per_area DESC;

-- 5. cotton: total area per year in each location --
SELECT location, SUM(area) AS total_area,year
FROM farm
WHERE crop = 'cotton'
GROUP BY location,year
ORDER BY total_area DESC;