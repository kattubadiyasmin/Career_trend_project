# India Data/Analytics Job Market Analysis 2026

## Project Overview
Analyzed 3,255 data and analytics job listings from India to identify:
- Most demanded skills
- Geographic job distribution
- Experience level trends
- Fresher-friendly opportunities
- Role category breakdown

## Dataset
- **Source:** Kaggle - India Tech Job Market 2026
- **Records:** 3,255 job listings
- **URL:** https://www.kaggle.com/datasets/shree0910/india-tech-job-market-2026-23k-records
- **Note:** Salary analysis excluded (87% missing data)

## Key Findings
See `Project_Summary.txt` for detailed insights

### Quick Stats:
- Machine Learning is the top demanded skill
- Bangalore leads with approximately 24% of all jobs
- 50.51% of roles require 3-5 years experience
- Only 6.73% of roles are fresher-level
- Data Scientist roles dominate (2,177 roles)

## Files in This Project

### Data Files
- `data_analytics_roles_cleaned.csv` - Cleaned dataset (3,255 records)
- `top_skills.csv` - Top 15 most demanded skills
- `jobs_by_city.csv` - Job distribution by city
- `jobs_by_experience.csv` - Jobs by experience level
- `fresher_friendly_by_city.csv` - Fresher-friendly roles by city
- `role_category_distribution.csv` - Roles by category

### Code Files
- `explore_data.py` - Initial data exploration
- `clean_data.py` - Data filtering and cleaning
- `import_to_mysql.py` - Import CSV to MySQL database
- `export_results.py` - Export SQL query results to CSV
- `analysis_queries.sql` - SQL queries for analysis

### Output Files
- `Data_Jobs_Dashboard.pdf` - Power BI dashboard (visualization)

## How to Run This Project

### Prerequisites
- Python 3.x
- MySQL Server
- Pandas library (`pip install pandas`)
- MySQL Connector (`pip install mysql-connector-python`)

### Steps
1. Run `explore_data.py` to explore raw data
2. Run `clean_data.py` to filter and clean data
3. Update MySQL password in `import_to_mysql.py`
4. Run `import_to_mysql.py` to load data into MySQL
5. Run SQL queries in `analysis_queries.sql` in MySQL Workbench
6. Run `export_results.py` to generate CSV outputs
7. Open `Data_Jobs_Dashboard.pdf` to see visualizations

## Tech Stack
- **Language:** Python
- **Database:** MySQL
- **Visualization:** Power BI
- **Analysis:** SQL

## Key Insights
See `Project_Summary.txt` for detailed findings and interpretations.

## Author
Anee Chaudhary

## Date
September 2026