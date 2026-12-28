# Data Cleaning Report — CareerTrend AI

## Cleaning actions applied (all on copies; originals untouched)
1. **Text normalization:** trimmed whitespace, collapsed internal whitespace, converted empty strings to null for key text fields (titles, names, locations, descriptions, categories).
2. **Column standardization:** unified naming to snake_case-style descriptive names in the master (e.g., `title`→`job_title`, `location`→`job_location`, `formatted_experience_level`→`experience_level_std/raw`).
3. **Timestamp parsing:** converted `listed_time`, `original_listed_time`, `expiry`, `closed_time` from epoch milliseconds to UTC datetimes; derived `posting_date/year/month/month_name/day_of_week`.
4. **Deduplication:** postings deduped by `job_id` keeping the most-complete record; job_skills deduped by (`job_id`,`skill_abr`); companies deduped by `company_id`; employee_counts reduced to latest per company; salaries reduced to one record per job.
5. **Salary reconciliation:** merged `archive/jobs/salaries.csv` into posting salary fields (preferred posting values; filled gaps from salaries table). Derived `salary_mid` and `has_salary_info`.
6. **Missing values handling (no fabrication):**
   - Left as null where information is genuinely absent (e.g., closed_time ~99% null, med_salary ~95% null, remote_allowed ~88% null).
   - `skill_name` filled from mapping; unmapped fallback to `skill_abr`.
   - No imputation of salaries, dates, skills, or demand values.
7. **Out-of-scope / noisy fields removed:** `application_url`, `zip_code`, `fips`, `sponsored`, raw `skills_desc` (98% null), O*NET statistical CI/SE/N/Not Relevant/Recommend Suppress columns, internal `salary_id` after merge, bulky company description/url/address from master rows.
8. **Description handling:** `job_description` truncated to 1,500 chars for master manageability; `description_length` and `has_description` retained.
9. **Type normalization:** numeric coercion for IDs/timestamps/counts; boolean normalization for `is_remote`; consistent string categories.
10. **Aggregation to prevent duplication:** company_specialities (top 15), company_industries, job industries, and benefits aggregated into delimited fields + counts before joining.

## Known remaining nulls (expected, not errors)
- Posting salary/closed_time/applies/views/remote_allowed are sparse in source (documented in inventory). 
- ESCO definition/scopeNote/hiddenLabels have source nulls.
- Reference rows (ESCO/O*NET/trend) naturally have null job-posting columns and vice versa (by `record_type` design).

## No fabricated data
No synthetic job records, no invented skills, no imputed historical demand values, and no guessed cross-taxonomy links were created.
