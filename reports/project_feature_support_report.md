# Project Feature Support Report — CareerTrend AI

Legend: **Supported** = directly supported by available data; **Partially supported** = supported with limitations/gaps; **Not supported** = data not available.

## 1) Predictive Skill Gap Analysis — **Partially supported (strong reference, limited posting granularity)**
- **Supporting data:** ESCO occupation-skill relations (essential/optional, 129k rows, 3,039 occupations, 13,485 skills) with skill type/reuse level & categories; O*NET Essential/Knowledge/Transferable skills with Importance/Level ratings per occupation; postings job→skill_name (35 categories).
- **How:** compare a user's skill set against occupation-required (essential/optional) or job-required skills; compute coverage/missing skills.
- **Gap:** per-job skills are coarse (35 categories, not fine-grained extracted skills); `skills_desc` 98% null. No user-profile table (expected). 

## 2) Demand-Based Learning Roadmap — **Partially supported**
- **Supporting data:** skill demand counts/shares from postings (`skill_job_count`, `skill_demand_share_pct`); Jobspiq trend ranks/shares/growth; ESCO skill categories (L0-L3), skill types, digital/green/transversal flags; ESCO skill-skill relations exist in source (reviewed) but not fully exploded into master rows.
- **How:** prioritize skills by demand + growth + category; group into stages (foundational→advanced) using hierarchy/type.
- **Gap:** **No explicit prerequisite/learning-resource data** in inputs; roadmap sequencing is demand/category-informed, not a verified prerequisite graph. (developer-roadmap is unstructured markdown, not safely usable as a table.)

## 3) Emerging Skill Identification — **Partially supported**
- **Supporting data:** Jobspiq 3 real snapshots (2026-10-18/11-01/12-01) with `demand_growth_rate_pct`, `active_jobs_change`, `share_change_pct_points`, `demand_change_flag`; posting skill demand shares.
- **How:** rank skills by growth/share change across snapshots; flag spikes/notable increases.
- **Gap:** only 3 monthly snapshots (India tech only) + postings cover ~1 month (2024-03-24–2024-04-20). Not a long multi-year history.

## 4) Skill Demand Shock Detection and Early Warning — **Partially supported (limited window)**
- **Supporting data:** Jobspiq snapshot-over-snapshot changes with `demand_change_flag` (baseline/spike/drop/notable increase/decrease) computed from real observed counts.
- **How:** detect abnormal period-to-period changes and emit early-warning labels.
- **Gap:** only 2 interval transitions (3 snapshots) and one region/domain; postings lack time depth for shock detection. Labels are **observed historical snapshot changes**, not fabricated forecasts.

## 5) What-If Career Simulator — **Supported (reference-based)**
- **Supporting data:** ESCO occupation↔skill essential/optional relations; O*NET occupation skill/knowledge/software importance & level; related occupations; posting skill profiles.
- **How:** simulate adding a skill by recomputing overlap against target role required skills (essential weighted higher) using ESCO/O*NET reference.
- **Gap:** suitability is a computed score from available reference data (not a validated causal prediction).

## 6) Future Skill Readiness and Career Path Simulator — **Partially supported**
- **Supporting data:** ESCO occupation-skill essentials + categories; O*NET related occupations (career pathways) and skill ratings; demand trend indicators.
- **How:** estimate readiness as coverage of essential skills for a target occupation; suggest related occupations via O*NET relatedness; recommend high-demand missing skills.
- **Gap:** no long-term future demand series; "future" readiness is an estimate based on current essentials + recent trend signals, not a long-horizon forecast.

## 7) Resume-Based Job Recommendation — **Supported**
- **Supporting data:** job postings (title, description, skill_name/category, experience_level, industry, location, company) — 213,768 job-skill rows; standardized skill taxonomy.
- **How:** extract/match user skills to job skill categories & description text; rank jobs by match score; show missing skills.
- **Gap:** skill matching granularity limited to 35 categories + text; `skills_desc` sparse. Resume parsing is an application-layer function.

## Cross-cutting limitations (must be shown in app)
- Postings time window is ~1 month (Apr 2024) — cannot support long-horizon historical forecasting from postings.
- Jobspiq trend is India-tech, 3 snapshots only — real but narrow.
- No O*NET↔ESCO crosswalk in inputs; both kept as reference (no fuzzy merge).
- No prerequisites/learning resources dataset.
- No user/resume dataset (user-provided at runtime).
- Some salary/engagement fields sparse (source reality).
