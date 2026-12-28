import pandas as pd
import numpy as np

# Load the dataset
df = pd.read_csv('C:/Users/aneec/Downloads/indian_tech_jobs_2026.csv')

# 1. Basic info
print("Dataset Shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

# 2. Filter for Data/Analytics roles
data_keywords = ['data analyst', 'data scientist', 'analytics', 'bi ', 'business intelligence']
data_df = df[df['job_title'].str.lower().str.contains('|'.join(data_keywords), na=False)]
print(f"\n\nData/Analytics roles found: {len(data_df)}")

# 3. Check salary distribution
print("\nSalary Stats (in LPA):")
print(data_df['salary_midpoint_lpa'].describe())

# 4. Check locations (cities)
print("\nTop 10 cities:")
print(data_df['primary_city'].value_counts().head(10))

# 5. Check experience levels
print("\nExperience distribution:")
print(data_df['experience_tier'].value_counts())

# 6. Check skills column
print("\nSample skills_required (first 3):")
print(data_df['skills_required'].head(3))



import pandas as pd

df = pd.read_csv('C:/Users/aneec/Downloads/indian_tech_jobs_2026.csv')

# Filter for data roles
data_keywords = ['data analyst', 'data scientist', 'analytics', 'bi ', 'business intelligence']
data_df = df[df['job_title'].str.lower().str.contains('|'.join(data_keywords), na=False)]

# Check salary disclosure
print("Salary Disclosed breakdown:")
print(data_df['salary_disclosed'].value_counts())

# Filter for only disclosed salaries
disclosed_df = data_df[data_df['salary_disclosed'] == True]
print(f"\nData/Analytics roles WITH disclosed salary: {len(disclosed_df)}")

print("\nSalary Stats (ONLY disclosed):")
print(disclosed_df['salary_midpoint_lpa'].describe())

