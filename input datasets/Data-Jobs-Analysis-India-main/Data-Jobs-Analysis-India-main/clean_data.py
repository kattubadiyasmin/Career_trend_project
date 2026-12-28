import pandas as pd
import numpy as np

# Load
df = pd.read_csv('C:/Users/aneec/Downloads/indian_tech_jobs_2026.csv')

# Filter for data/analytics roles
data_keywords = ['data analyst', 'data scientist', 'analytics', 'bi ', 'business intelligence']
data_df = df[df['job_title'].str.lower().str.contains('|'.join(data_keywords), na=False)].copy()

print(f"Filtered to {len(data_df)} data/analytics roles")

# Save cleaned data
data_df.to_csv('data_analytics_roles_cleaned.csv', index=False)
print("Cleaned data saved as: data_analytics_roles_cleaned.csv")

# Preview what we have
print("\nData ready for analysis:")
print(data_df[['job_title', 'primary_city', 'experience_tier', 'skills_required', 'is_fresher_friendly']].head(10))