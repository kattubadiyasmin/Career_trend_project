USE data_jobs_india;

-- Query 1: Top 15 Most Demanded Skills
SELECT 
    SUBSTRING_INDEX(SUBSTRING_INDEX(skills_required, ',', numbers.n), ',', -1) AS skill,
    COUNT(*) AS skill_count
FROM job_listings
JOIN (SELECT 1 n UNION SELECT 2 UNION SELECT 3 UNION SELECT 4 UNION SELECT 5 UNION SELECT 6 UNION SELECT 7 UNION SELECT 8 UNION SELECT 9 UNION SELECT 10) numbers
WHERE skills_required != 'Not Available' AND CHAR_LENGTH(skills_required) - CHAR_LENGTH(REPLACE(skills_required, ',', '')) >= numbers.n - 1
GROUP BY skill
ORDER BY skill_count DESC
LIMIT 15;

-- Query 2: Jobs by City
SELECT primary_city, COUNT(*) AS job_count
FROM job_listings
GROUP BY primary_city
ORDER BY job_count DESC;

-- Query 3: Jobs by Experience Level
SELECT experience_tier, COUNT(*) AS job_count
FROM job_listings
GROUP BY experience_tier
ORDER BY job_count DESC;

-- Query 4: Fresher Friendly Jobs by City
SELECT primary_city, COUNT(*) AS fresher_friendly_count
FROM job_listings
WHERE is_fresher_friendly = 1
GROUP BY primary_city
ORDER BY fresher_friendly_count DESC;

-- Query 5: Role Category Distribution
SELECT role_category, COUNT(*) AS job_count
FROM job_listings
GROUP BY role_category
ORDER BY job_count DESC;

-- Query 6: Work Mode Distribution
SELECT work_mode, COUNT(*) AS job_count
FROM job_listings
GROUP BY work_mode
ORDER BY job_count DESC;

-- Query 7: Company Size Distribution
SELECT company_size_bucket, COUNT(*) AS job_count
FROM job_listings
GROUP BY company_size_bucket
ORDER BY job_count DESC;

-- Query 8: Experience Level by City (Top 5 Cities)
SELECT primary_city, experience_tier, COUNT(*) AS job_count
FROM job_listings
WHERE primary_city IN ('Bangalore', 'Pune', 'Mumbai', 'Gurgaon', 'Chennai')
GROUP BY primary_city, experience_tier
ORDER BY primary_city, job_count DESC;