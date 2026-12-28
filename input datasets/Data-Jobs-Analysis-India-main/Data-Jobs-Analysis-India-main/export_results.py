import pandas as pd
import mysql.connector

connection = mysql.connector.connect(
    host='localhost',
    user='root',
    password='123456',
    database='data_jobs_india'
)

# Query 1: Top Skills
query1 = """
SELECT 
    SUBSTRING_INDEX(SUBSTRING_INDEX(skills_required, ',', numbers.n), ',', -1) AS skill,
    COUNT(*) AS skill_count
FROM job_listings
JOIN (SELECT 1 n UNION SELECT 2 UNION SELECT 3 UNION SELECT 4 UNION SELECT 5 UNION SELECT 6 UNION SELECT 7 UNION SELECT 8 UNION SELECT 9 UNION SELECT 10) numbers
WHERE skills_required != 'Not Available' AND CHAR_LENGTH(skills_required) - CHAR_LENGTH(REPLACE(skills_required, ',', '')) >= numbers.n - 1
GROUP BY skill
ORDER BY skill_count DESC
LIMIT 15
"""

# Query 2: Jobs by City
query2 = "SELECT primary_city, COUNT(*) AS job_count FROM job_listings GROUP BY primary_city ORDER BY job_count DESC"

# Query 3: Jobs by Experience
query3 = "SELECT experience_tier, COUNT(*) AS job_count FROM job_listings GROUP BY experience_tier ORDER BY job_count DESC"

# Query 4: Fresher Friendly
query4 = "SELECT primary_city, COUNT(*) AS fresher_friendly_count FROM job_listings WHERE is_fresher_friendly = 1 GROUP BY primary_city ORDER BY fresher_friendly_count DESC"

# Query 5: Role Category
query5 = "SELECT role_category, COUNT(*) AS job_count FROM job_listings GROUP BY role_category ORDER BY job_count DESC"

# Export all
df1 = pd.read_sql(query1, connection)
df2 = pd.read_sql(query2, connection)
df3 = pd.read_sql(query3, connection)
df4 = pd.read_sql(query4, connection)
df5 = pd.read_sql(query5, connection)

df1.to_csv('top_skills.csv', index=False)
df2.to_csv('jobs_by_city.csv', index=False)
df3.to_csv('jobs_by_experience.csv', index=False)
df4.to_csv('fresher_friendly_by_city.csv', index=False)
df5.to_csv('role_category_distribution.csv', index=False)

print("✅ All CSV files exported:")
print("- top_skills.csv")
print("- jobs_by_city.csv")
print("- jobs_by_experience.csv")
print("- fresher_friendly_by_city.csv")
print("- role_category_distribution.csv")

connection.close()