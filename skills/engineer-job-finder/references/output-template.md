# Scoring Rubric & Output Format

Use this rubric and template so results are consistent, transparent, and immediately actionable across all agents and chatbots.

---

## 1. Match Scoring Rubric (0–100)

| Dimension | Weight | What to Evaluate |
| :--- | :---: | :--- |
| **Technical Stack Match** | 40 pts | Overlap between required/preferred tech in the posting and skills evidenced in the candidate's GitHub repos, portfolio, or resume. |
| **Role & Level Alignment** | 25 pts | Matches requested employment type (internship / full-time / part-time), experience level, and engineering domain. |
| **Preference Fit** | 20 pts | Matches location, remote/hybrid preference, timezone, visa sponsorship (if needed), and comp range (if stated). |
| **Freshness & Signal Quality** | 15 pts | Recently posted, clear technical scope, verified direct ATS/company page, transparent team/compensation. |

**Filtering threshold**: Only present roles scoring **>= 65/100** unless the user asks to broaden criteria.

---

## 2. Output Template

```markdown
## Candidate Profile Snapshot
- **Core Stack**: <top languages, frameworks, infra from GitHub/portfolio/resume>
- **Domain Strengths**: <e.g., Full-Stack Web, Backend/Distributed Systems, Applied AI>
- **Search Targets**: <Employment Type> • <Experience Level> • <Location / Remote>
- **Evidence Reviewed**: <GitHub / Portfolio / Resume>

---

## Verified Job Matches

### 1. <Role Title> — <Company Name> (`<Score>/100`)
- **Status**: `Verified Live • Official <ATS / Company Careers>`
- **Apply**: [<Direct Official Apply Link>](<url>)
- **Details**: <Employment Type> | <Experience Level> | <Location / Remote> | <Compensation if listed, else "Not listed">
- **Why You Fit**: <1–2 concise sentences referencing specific repos, projects, or resume experience>
- **Gaps / Watch-Outs**: <Honest note on any missing skill, stretch requirement, or location caveat — or "None major">

### 2. ...
```

---

## 3. Summary Table (Optional for >5 Matches)

If returning 6–10 roles, include a quick scan table at the top before the detailed cards:

| # | Role | Company | Type | Location | Score | Verification | Direct Link |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- | :--- |
| 1 | ... | ... | ... | ... | 92 | Official Ashby | [Apply](https://...) |

---

## 4. Closing Offer

End with a brief, optional next-step prompt:
- Ask if they want to **expand the search** (more companies or adjusted filters), **tailor resume bullets** for one of the roles, or **draft a short outreach message** to the hiring team.
