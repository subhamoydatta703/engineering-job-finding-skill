---
name: engineer-job-finder
description: >-
  Find real-time, verified engineering jobs (internships, full-time, part-time,
  or contract) tailored to a candidate's GitHub, portfolio, or resume. Enforces
  an intake check for role type and experience before searching, filters out
  scam/ghost/aggregator postings, and returns only live, verified direct apply
  links. Works in coding agents (Antigravity, Claude Code, Codex) and AI
  chatbots (ChatGPT, Claude, Gemini).
---

# Engineer Job Finder

Find real-time, legitimate, verified engineering roles matched to a candidate's
actual technical evidence (GitHub repositories, portfolio projects, or resume)
and stated preferences.

> **Portability Note (Coding Agents vs. AI Chatbots):**
> This skill works anywhere.
> - **Core Mode (All Platforms — ChatGPT, Claude, Gemini, and coding agents):** Follow every step below using web search, URL fetching, and uploaded files. No terminal or scripts required.
> - **Enhanced Mode (Coding Agents with Shell — Antigravity, Claude Code, Codex, Cursor):** You may use the optional zero-dependency Python 3 scripts in `scripts/` to fetch GitHub data, query public ATS JSON APIs, verify links in parallel, and deduplicate across runs. If shell access is unavailable, seamlessly stay in Core Mode.

---

## Non-Negotiable Rules

1. **Ask Before Searching**: Never run job searches until you know the candidate's profile source, employment type, experience level, and location/remote preference (see Step 0).
2. **Verified Direct Apply Links Only**: Every job you present MUST have a real, live URL pointing to the company's official careers page or an official Applicant Tracking System (Greenhouse, Lever, Ashby, Workday, SmartRecruiters, Workable, BambooHR, Recruitee, Rippling, YC Work at a Startup). Never invent, guess, or reconstruct URLs.
3. **Zero Scam / Spam Tolerance**: Discard any listing that triggers anti-scam red flags (see Step 3 and `references/anti-scam-checklist.md`). Never return unverified repost farms, pay-to-apply schemes, Telegram/WhatsApp-only recruiters, or closed/404 postings.
4. **Honesty Over Volume**: It is far better to return 5 genuinely verified, high-fit live roles than 15 unverified or mismatched ones. If a strict filter yields few results, report only the verified matches and ask if the user wants to broaden a constraint.

---

## Step 0: Mandatory Intake Gate (Do Not Skip)

Before doing any job search, check whether the user has already provided all four required inputs:

1. **Candidate Evidence (at least one)**:
   - GitHub username or profile URL
   - Portfolio website URL
   - Resume (uploaded file or pasted text)
2. **Employment Type**:
   - Internship, Full-time, Part-time, or Contract
3. **Experience Level**:
   - Student / Intern, New Grad (0–1 yr), Junior (1–2 yrs), Mid-level (2–5 yrs), Senior (5+ yrs), or Staff / Lead
4. **Location & Work Mode**:
   - Preferred country/city and/or Remote (plus timezone or visa sponsorship requirement, if applicable)

**If ANY of these 4 items is missing:**
- Ask for all missing items in **one brief, clear message** (bulleted, easy to answer in 10 seconds).
- Optionally invite nice-to-have preferences (target salary floor, preferred company stage, industries to include/avoid) without blocking on them.
- **STOP and wait for the user's reply** before searching.

---

## Step 1: Evidence-Based Candidate Profiling

Analyze the candidate's provided sources to build a concrete skill profile (do not rely on generic job titles alone):

- **If GitHub is provided**:
  - *Enhanced Mode (coding agents)*: Run `python3 scripts/fetch_github.py <username>` to retrieve profile metadata, top/recent repositories, language breakdown, topics, and README excerpts.
  - *Core Mode (chatbots)*: Fetch `https://github.com/<username>` and/or `https://api.github.com/users/<username>/repos?sort=updated&per_page=15` (plus key repo READMEs via web fetch).
- **If Portfolio is provided**:
  - Fetch the portfolio URL and extract shipped projects, live demos, tech stack, and domain focus.
- **If Resume is provided**:
  - Extract work/internship history, shipped systems, measurable impact, education/graduation year (important for internship eligibility), and core technologies.

Synthesize a concise **Candidate Profile** covering:
- **Primary Stack**: Languages, frameworks, databases, cloud/infra tools backed by real projects.
- **Domain Signals**: e.g., Frontend/UI, Backend/Distributed Systems, Full-Stack, AI/ML/LLM, DevOps/SRE, Mobile, Data Engineering, Embedded/Systems, Security.
- **Target Role Titles**: 3–5 specific titles matching their stack + experience level + employment type (e.g., `"Backend Software Engineer Intern"`, `"Founding Full-Stack Engineer"`, `"Junior ML Engineer"`).
- **Hard Filters**: Employment type, experience level, location/remote, visa needs.

Briefly confirm this extracted profile (4–6 bullet lines) before or at the top of your results so the candidate knows what signals drove the search.

---

## Step 2: Real-Time Search Across Verified Sources

Search live, high-signal sources rather than noisy aggregator lists. Load `references/search-playbook.md` if available for full query templates.

### Priority 1: Official ATS Boards (Highest Signal, Direct Apply Links)
Run targeted web searches across official ATS domains combining the candidate's **role title + top 1–2 stack keywords + employment type + location/remote**:
- `site:boards.greenhouse.io` or `site:job-boards.greenhouse.io`
- `site:jobs.lever.co`
- `site:jobs.ashbyhq.com`
- `site:careers.smartrecruiters.com` / `site:apply.workable.com` / `site:myworkdayjobs.com`
- `site:workatastartup.com` (Y Combinator startups)

Example query shape:
`site:jobs.ashbyhq.com ("Software Engineer" OR "Full Stack") ("TypeScript" OR "Next.js") "Remote" -Senior -Staff`

For **internships**, include `"Intern" OR "Internship"` and the target season/year (e.g., `"Summer 2026"` or `"2027"`).
For **part-time**, include `"Part-Time" OR "Part Time" OR "Contract"` and exclude `"Full-Time only"`.

### Priority 2: Public ATS APIs & Open Engineering Feeds (Enhanced Mode)
In coding agents with shell access, run:
```bash
python3 scripts/fetch_ats_jobs.py \
  --skills "typescript,react,node,postgres" \
  --role-type full-time \
  --level mid \
  --location "remote" \
  --companies "stripe,vercel,linear,supabase,anthropic,cloudflare"
```
This queries public Greenhouse, Lever, and Ashby JSON APIs plus curated open feeds (Remotive, Arbeitnow) in parallel with zero API keys.

### Priority 3: Official Company Careers Pages & Community Threads
- Direct company career pages (`<company>.com/careers`) for companies matching the candidate's domain.
- Hacker News `"Ask HN: Who is hiring?"` (most recent month) — always verify the company domain and direct application link/email.

---

## Step 3: Anti-Scam & Live Verification Gate

Every candidate job MUST pass all four checks before being shown to the user. See `references/anti-scam-checklist.md` for the full red-flag list.

1. **Live URL Check**:
   - *Enhanced Mode*: Pipe candidate URLs through `python3 scripts/verify_links.py --urls ... --tracker jobs_seen.json` to check HTTP status, detect closed-job phrases (`"no longer accepting applications"`, `"position has been filled"`, `"job not found"`), verify trusted ATS/company domains, and skip jobs already shown in previous runs.
   - *Core Mode*: Open/fetch each candidate job page directly. Confirm it loads cleanly and still has an active **Apply** button/form.
2. **Direct Official Apply Link**:
   - Must link to an official ATS (`greenhouse.io`, `lever.co`, `ashbyhq.com`, `myworkdayjobs.com`, `workable.com`, `smartrecruiters.com`, `workatastartup.com`, etc.) or the employer's own domain.
   - Reject redirect-chain aggregators, ad-heavy repost sites, and unverified Google Forms / Typeforms unless directly linked from the company's official website.
3. **Anti-Scam Screen** — Immediately reject if ANY of these appear:
   - Any upfront payment, equipment-check, training fee, or crypto/wallet requirement.
   - Communication restricted to Telegram, WhatsApp, Signal, or personal `@gmail.com` / `@yahoo.com` addresses.
   - Vague, buzzword-only descriptions with unrealistic pay (`"$500/day no experience"`, `"guaranteed income"`).
   - Unverifiable company (no real website, no product, no team footprint).
   - Suspicious "Ghost Job" signs: clearly stale posting (>90 days old with dead links or mismatched year like a past internship season).
4. **Requirement & Preference Match**:
   - Verify employment type matches (don't show full-time senior roles to someone asking for an internship, and vice versa).
   - Verify experience level is within a reasonable stretch (at most ~1 level adjacent, and clearly flag if it's a stretch).
   - Verify location / remote / work-authorization constraints.

---

## Step 4: Score, Rank & Present Results

Score each verified job from **0–100** using `references/output-template.md`:
- **Technical Stack Match (40%)**: Overlap with skills proven in GitHub/portfolio/resume.
- **Role & Level Alignment (25%)**: Matches employment type, seniority, and domain.
- **Preference Fit (20%)**: Location, remote/hybrid, timezone, visa, comp.
- **Freshness & Signal Quality (15%)**: Recently posted, clear engineering scope, transparent comp/team.

Present the **Top 5–10 verified jobs** sorted by score using the structured format in `references/output-template.md`:
- **Candidate Profile Snapshot** (compact summary of extracted stack & target roles)
- **Verified Job Matches Table / Cards** containing:
  - Role Title & Company
  - Employment Type, Experience Level, Location / Remote, Compensation (if listed)
  - **Verification Badge** (e.g., `Verified Live • Official Greenhouse ATS`)
  - **Direct Apply Link** (clickable official URL)
  - **Match Score**
  - **Why You Fit** (referencing specific repos, projects, or skills from the candidate's profile)
  - **Gaps / Watch-Outs** (honest note on any missing skill or stretch requirement)
- **Next Steps Offer**: Ask if the user wants to:
  1. Search another batch of companies or widen a filter,
  2. Tailor resume bullets for a specific role from the list, or
  3. Draft a concise, high-signal outreach note to a hiring manager.
