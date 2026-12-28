# Final Dataset Quality Report — CareerTrend AI

## Master dataset
- **File:** `output/careertrend_master_dataset.csv` (and `.xlsx` with sheets by record_type + README)
- **Rows:** 514,522
- **Columns:** 116
- **Record-type composition:** {
  "job_skill_demand": 213768,
  "esco_occupation_skill_reference": 126407,
  "onet_occupation_reference": 155581,
  "onet_related_occupation_reference": 18460,
  "skill_demand_trend_snapshot": 228,
  "salary_benchmark_snapshot": 78
}

## Quality checks
- **Single integrated master:** yes (one file, unified schema, `record_type` discriminator).
- **Traceability:** every row has `record_type`, `source_dataset`, `source_files`, `region`.
- **Deduplication:** postings deduped by job_id; job_skills deduped by (job_id,skill_abr); companies deduped; latest employee counts used.
- **Join integrity:** exact-key joins only; many-to-one aggregated before merge; no cartesian explosion; no fuzzy cross-taxonomy joins.
- **Time coverage (postings):** 2024-03-24 to 2024-04-20 (1-month window) — honestly limited.
- **Time coverage (Jobspiq trend):** 2026-10-18, 2026-11-01, 2026-12-01 (3 monthly snapshots, India tech).
- **Skill demand signal (postings):** 35 standardized skill categories mapped to 213,768 job-skill rows across 122k+ overlapping jobs.
- **No fabricated values:** confirmed.
- **Originals modified:** none.

## Column groups (high level)
Job/posting + time + salary + engagement + company enrichment + skill/industry + ESCO occupation-skill taxonomy + O*NET ratings/relations + trend/growth/shock indicators + salary benchmarks + traceability.

## Suitability
- Suitable for: descriptive analytics, demand ranking, skill-gap reference (ESCO/O*NET), trend/growth/shock analysis on Jobspiq snapshots, resume-to-job matching (content/skill/category), dashboarding.
- Limited for: long-horizon forecasting / robust shock detection from postings alone (insufficient posting time depth); fine-grained per-job skill extraction (skills_desc mostly null; 35-category taxonomy only); prerequisite-based learning paths (no prerequisite data).

## Validation notes
- Core job-skill overlap verified: job_skills 122,096 of 126,807 job_ids overlap postings; job_industries 122,413 overlap.
- Skill mapping complete (35/35). Industry names: 34 source IDs missing names (kept as null/mapped where absent).
- Excel saved as multi-sheet-by-record-type (same integrated data) because timezone normalization and size are required for Excel; CSV is the single flat master.
