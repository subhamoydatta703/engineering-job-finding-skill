# Engineering Job Search Playbook

Use these live search patterns to find real-time engineering roles directly on official Applicant Tracking Systems (ATS) and verified tech boards, avoiding aggregator spam and expired reposts.

---

## 1. Official ATS Search Operators

Always combine:
1. An ATS `site:` operator
2. Role title + employment type keywords
3. 1–2 primary stack keywords from the candidate's GitHub/portfolio/resume
4. Location or `"Remote"`
5. Negative exclusions for wrong seniority (e.g., `-Senior -Staff -Principal` for interns/juniors)

### Greenhouse
```text
site:boards.greenhouse.io OR site:job-boards.greenhouse.io "<role>" "<skill1>" "<location_or_remote>"
```
### Lever
```text
site:jobs.lever.co "<role>" "<skill1>" "<location_or_remote>"
```
### Ashby (Popular with modern AI & high-growth startups)
```text
site:jobs.ashbyhq.com "<role>" "<skill1>" "<location_or_remote>"
```
### Workday (Mid-to-large tech & enterprise)
```text
site:myworkdayjobs.com "<role>" "<skill1>" "<location_or_remote>"
```
### SmartRecruiters & Workable
```text
site:jobs.smartrecruiters.com "<role>" "<skill1>" "<location_or_remote>"
site:apply.workable.com "<role>" "<skill1>" "<location_or_remote>"
```
### Y Combinator Startups
```text
site:workatastartup.com "<role>" "<skill1>" "<location_or_remote>"
```

---

## 2. Query Modifiers by Employment Type

### Internships
- Add: `("Intern" OR "Internship" OR "Co-op")`
- Add current/upcoming season when relevant: `("Summer 2026" OR "Fall 2026" OR "2027")`
- Exclude: `-Senior -Staff -Principal -Manager -Director`

### Full-Time (New Grad / Junior)
- Add: `("New Grad" OR "Entry Level" OR "Junior" OR "Software Engineer I" OR "Associate")`
- Exclude: `-Intern -Internship -Staff -Principal -Director`

### Full-Time (Mid / Senior / Staff)
- Add exact level terms: `("Senior" OR "Staff" OR "Lead")` as appropriate
- Exclude: `-Intern -Internship`

### Part-Time / Contract
- Add: `("Part-Time" OR "Part Time" OR "Contract" OR "Freelance" OR "Flexible hours")`
- Note: Many legitimate part-time/contract engineering roles appear on **Ashby**, **Workable**, **YC Work at a Startup**, **HN Who's Hiring**, and **Remotive**.

---

## 3. Role-Specific Keyword Expansions

| Candidate Signal | Suggested Search Terms |
| :--- | :--- |
| React, Next.js, TypeScript, CSS, Tailwind | `"Frontend Engineer"`, `"UI Engineer"`, `"Design Engineer"`, `"Full Stack Engineer"` |
| Go, Rust, Python, Java, Postgres, Kafka, gRPC | `"Backend Engineer"`, `"Systems Engineer"`, `"Distributed Systems"`, `"Platform Engineer"` |
| PyTorch, CUDA, LLMs, RAG, Transformers, Eval | `"AI Engineer"`, `"ML Engineer"`, `"Applied AI Engineer"`, `"Research Engineer"` |
| Kubernetes, Terraform, AWS, GCP, CI/CD, Linux | `"DevOps Engineer"`, `"Site Reliability Engineer"`, `"Infrastructure Engineer"`, `"Cloud Engineer"` |
| Swift, Kotlin, React Native, Flutter | `"iOS Engineer"`, `"Android Engineer"`, `"Mobile Engineer"` |
| dbt, Airflow, Spark, Snowflake, BigQuery | `"Data Engineer"`, `"Analytics Engineer"` |
| C, C++, Rust, Firmware, RTOS, FPGA | `"Embedded Software Engineer"`, `"Firmware Engineer"`, `"Robotics Engineer"` |

---

## 4. Public JSON Endpoints (No API Key Required)

When running in a coding agent with network/shell access (or via `scripts/fetch_ats_jobs.py`), these official ATS endpoints return live, structured JSON directly from the employer:

- **Greenhouse**: `https://boards-api.greenhouse.io/v1/boards/{company_slug}/jobs?content=true`
- **Lever**: `https://api.lever.co/v0/postings/{company_slug}?mode=json`
- **Ashby**: `https://api.ashbyhq.com/posting-api/job-board/{company_slug}`
- **Remotive (Remote Tech)**: `https://remotive.com/api/remote-jobs?category=software-dev`
- **Arbeitnow (EU + Remote)**: `https://www.arbeitnow.com/api/job-board-api`

---

## 5. Freshness & Recency Tips

- Prefer results with explicit recent dates (within the last 30 days, or <= 60 days for specialized roles).
- If your search tool supports date/recency filters, restrict to the past month first, then expand to 60–90 days only if needed.
- Always click/fetch the actual ATS posting page to confirm the role is still accepting applications right now.
