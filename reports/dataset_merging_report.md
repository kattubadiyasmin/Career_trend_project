# Dataset Merging Report — CareerTrend AI

## Objective
Build **one complete, clean, integrated master dataset** (`careertrend_master_dataset.csv/.xlsx`) that consolidates all relevant information from the available datasets (no unrelated final datasets).

## Integration strategy (ONE master, unified schema)
- **Master file:** `output/careertrend_master_dataset.csv` (and `.xlsx`)
- **Total rows:** 514,522 | **Total columns:** 116
- **Structure:** a single unified-schema table with a `record_type` discriminator. This preserves every useful source in one file while avoiding corrupt cartesian joins between fundamentally different grains (job postings vs. occupation-skill taxonomy vs. time-series snapshots).
- **Record types:**
  - `job_skill_demand` (213,768 rows): one row per (job_id, skill_abr) — the core real job-market demand table.
  - `esco_occupation_skill_reference` (126,407 rows): one row per ESCO occupation-skill relation (essential/optional).
  - `onet_occupation_reference` (155,581 rows): one row per O*NET occupation-element rating/example.
  - `onet_related_occupation_reference` (18,460 rows): related-occupation career links.
  - `skill_demand_trend_snapshot` (228 rows): Jobspiq India skill demand snapshots (real time-stamped).
  - `salary_benchmark_snapshot` (78 rows): Jobspiq salary benchmarks.

## How datasets were integrated
1. **archive/postings.csv (core)** loaded (123,849 postings). Cleaned text fields; parsed epoch-ms timestamps to UTC (`listed_time_utc` etc.); derived `posting_date/year/month/month_name/day_of_week`; derived `salary_mid`, `has_salary_info`, `is_remote`, `experience_level_std`, `description_length/has_description`; truncated `job_description` to 1,500 chars (size control) while keeping full text signal/length.
2. **archive/jobs/job_skills.csv + mappings/skills.csv**: mapped 35 skill abbreviations to standardized `skill_name`; joined to postings on `job_id` (122,096 overlapping job_ids) to produce the **job-skill grain** (213,768 rows). Duplicates on (job_id, skill_abr) removed.
3. **archive/jobs/job_industries.csv + mappings/industries.csv**: mapped industry_id→industry_name; aggregated per job (primary + up to 5 names + count) and joined on `job_id`.
4. **archive/jobs/salaries.csv**: deduped per job (first by salary_id) and reconciled into posting salary fields (prefer posting values, fill missing from salaries table).
5. **archive/jobs/benefits.csv**: aggregated benefit types/count per job; joined on `job_id`.
6. **archive/companies/***: companies master deduped by company_id; company_industries & company_specialities aggregated per company; employee_counts took **latest** record per company (max time_recorded). Joined to postings on `company_id`. Company name reconciled (posting value preferred, fallback to master).
7. **ESCO (v1.2.1, en)**: `occupationSkillRelations` joined to `occupations_en` and `skills_en` on URIs; enriched with `skillsHierarchy` (L0-L3 categories) and collection flags (digital/green/transversal/language/research). Kept as `esco_occupation_skill_reference` rows (no forced join to postings because there is **no shared ID/crosswalk**).
8. **O*NET (5 Excel files)**: Essential Skills, Knowledge, Transferable Skills normalized to a long form (Importance/Level values); Software Skills kept with Hot Technology/In Demand flags and workplace examples; Related Occupations kept as career-path links. Kept as `onet_*` rows (separate US/O*NET taxonomy; no reliable crosswalk to ESCO/postings).
9. **Jobspiq (3 snapshots)**: skills-demand-india (2026-10-18, 2026-11-01, 2026-12-01) and salary benchmarks merged as time-stamped snapshot rows; derived `demand_growth_rate_pct`, `active_jobs_change`, `share_change_pct_points`, `demand_change_flag` (spike/drop/notable/stable/baseline).

## Join keys & integrity
- Exact-key joins only: `job_id`, `company_id`, `skill_abr`, `industry_id`, ESCO URIs. **No fuzzy title joins** (avoids false matches across O*NET/ESCO/postings taxonomies).
- No cartesian explosion: many-to-one sources aggregated before join (industries, benefits, specialities, employee counts).
- Postings deduped by `job_id` (kept most-complete record). job_skills deduped by (job_id, skill_abr).
- All rows carry `source_dataset`, `source_files`, `record_type`, `region` for traceability.

## What was intentionally NOT force-merged
- **O*NET ↔ ESCO ↔ postings**: no shared identifier/crosswalk in inputs. Forced fuzzy merge would create unreliable links; instead all three are integrated into the ONE master as clearly labeled reference/observation sections with standardized fields.
- **developer-roadmap-master** (markdown corpus) and **benchmark-main** (code): not tabular datasets; excluded from row merge (documented).
- **ESCO conceptSchemes/dictionary**: metadata only.

## Output
- `output/careertrend_master_dataset.csv` (single integrated file)
- `output/careertrend_master_dataset.xlsx` (same data, Excel-friendly sheets by record_type + README sheet; Excel cannot store timezone-aware datetimes, so UTC timestamps were normalized for Excel)
