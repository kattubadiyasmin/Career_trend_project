import pandas as pd
import mysql.connector
from mysql.connector import Error

# Read cleaned data
df = pd.read_csv('data_analytics_roles_cleaned.csv')

# Select only columns we need
columns_needed = ['job_id', 'job_title', 'company_name', 'primary_city', 'experience_tier', 
                  'experience_min_yrs', 'experience_max_yrs', 'skills_required', 'work_mode', 
                  'company_size_bucket', 'is_fresher_friendly', 'posted_date_raw', 'role_category', 'salary_disclosed']

df = df[columns_needed]

# Connect to MySQL
try:
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='123456'  # Change this
    )
    
    cursor = connection.cursor()
    
    # Create database
    cursor.execute("CREATE DATABASE IF NOT EXISTS data_jobs_india")
    cursor.execute("USE data_jobs_india")
    
    # Create table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS job_listings (
        job_id INT PRIMARY KEY,
        job_title VARCHAR(255),
        company_name VARCHAR(255),
        primary_city VARCHAR(100),
        experience_tier VARCHAR(50),
        experience_min_yrs FLOAT,
        experience_max_yrs FLOAT,
        skills_required LONGTEXT,
        work_mode VARCHAR(50),
        company_size_bucket VARCHAR(50),
        is_fresher_friendly BOOLEAN,
        posted_date_raw VARCHAR(100),
        role_category VARCHAR(100),
        salary_disclosed BOOLEAN
    )
    """)
    
    # Insert data
    for i, row in df.iterrows():
        sql = """INSERT INTO job_listings VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
        values = tuple(row)
        cursor.execute(sql, values)
    
    connection.commit()
    print(f"✅ Successfully imported {len(df)} records into MySQL")
    print(f"Database: data_jobs_india")
    print(f"Table: job_listings")
    
except Error as e:
    print(f"❌ Error: {e}")
finally:
    cursor.close()
    connection.close()