<div align="center">

# Engineer Job Finder

**An open Agent Skill that finds real-time, verified, non-scam engineering jobs matched to your actual GitHub, portfolio, or resume.**

[![GitHub Stars](https://img.shields.io/github/stars/subhamoydatta703/engineering-job-finding-skill?style=flat-square&logo=github)](https://github.com/subhamoydatta703/engineering-job-finding-skill/stargazers)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-Compatible-0f172a?style=flat-square)](https://skills.sh)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero_(Python_Stdlib)-10b981?style=flat-square)](#optional-cli-scripts)
[![Platforms](https://img.shields.io/badge/Works_In-Coding_Agents_%26_Chatbots-6366f1?style=flat-square)](#works-everywhere)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](#license)

```bash
npx skills add subhamoydatta703/engineering-job-finding-skill
```

[Quick Start](#quick-start) • [How It Works](#how-it-works) • [Example Output](#example-output) • [Anti-Scam Engine](#anti-scam--live-verification) • [Use in Chatbots](#ai-chatbots-chatgpt-claudeai-gemini)

</div>

---

## Why This Exists

Job hunting as an engineer is noisy: expired reposts, aggregator redirect farms, ghost jobs, and Telegram/check scams waste hours—while generic title searches miss roles that actually fit what you've built.

**Engineer Job Finder** turns any AI coding agent or chatbot into a disciplined technical sourcer:

- **Asks before searching** — Always clarifies employment type (`internship`, `full-time`, `part-time`, `contract`), experience level, and location/remote before running a single query.
- **Matches real evidence** — Reads your GitHub repositories, languages, READMEs, portfolio, or resume instead of guessing from a vague title.
- **Verified direct apply links only** — Targets official ATS boards (**Greenhouse, Lever, Ashby, Workday, SmartRecruiters, Workable, YC Work at a Startup**) and official company career pages. Never fabricates URLs.
- **Filters out scams & dead links** — Detects HTTP 404s, ATS soft-404 redirects (such as Greenhouse `?error=true`), closed-job banners, and scam red flags before showing you a single link.
- **Zero lock-in, zero API keys** — Runs in **Core Mode** in ChatGPT/Claude/Gemini (no terminal needed) and automatically unlocks **Enhanced Mode** with zero-dependency Python 3 scripts in coding agents.

---

## How It Works

```mermaid
flowchart LR
    A["Step 0: Intake Gate<br/>Role Type • Level • Location"] --> B["Step 1: Evidence Profile<br/>GitHub • Portfolio • Resume"]
    B --> C["Step 2: Live ATS Search<br/>Greenhouse • Lever • Ashby • YC"]
    C --> D["Step 3: Anti-Scam & Liveness<br/>HTTP • Soft-404 • Scam Screen"]
    D --> E["Step 4: Ranked Shortlist<br/>0–100 Fit • Direct Apply Links"]
```

1. **Mandatory Intake Gate** — Missing your role type, experience level, location, or profile link? The agent asks once, concisely, and waits before searching.
2. **Evidence-Based Profiling** — Extracts your actual stack, domains, and shipped projects from GitHub, portfolio, or resume.
3. **Real-Time Official Sourcing** — Searches live ATS boards and public ATS JSON APIs directly (skipping noisy aggregator reposts).
4. **Live Verification & Anti-Scam Gate** — Verifies every URL is active right now, screens for soft-404 redirects and scam indicators, and deduplicates against previously seen jobs.
5. **Actionable Match Cards** — Scores each verified role (`0–100`) and explains *why* you fit—citing specific repos/projects—plus honest gaps to watch out for.

---

## Example Output

```markdown
## Candidate Profile Snapshot
- Core Stack: TypeScript, React, Next.js, Node.js, Python, PostgreSQL, Docker
- Domain Strengths: Full-Stack Web, Developer Tools, Applied AI
- Search Targets: Full-Time • Mid-Level • Remote (US / Europe)
- Evidence Reviewed: GitHub (@username) + Resume

---

## Verified Job Matches

### 1. Fullstack Engineer (TypeScript), AI Engineering — GitLab (91/100)
- Status: Verified Live • Official Greenhouse ATS
- Apply: https://job-boards.greenhouse.io/gitlab/jobs/8698330002
- Details: Full-Time | Mid-Level | Remote | Compensation listed on posting
- Why You Fit: Strong match for your TypeScript SDK and Next.js repos; directly aligns with client-side AI tooling experience.
- Gaps / Watch-Outs: Posting prefers Ruby/Rails familiarity as a nice-to-have.
```

---

## Works Everywhere

| Platform | Mode | Setup |
| :--- | :--- | :--- |
| **Antigravity** | Enhanced (Scripts + Search) | `npx skills add subhamoydatta703/engineering-job-finding-skill` |
| **Claude Code** | Enhanced (Scripts + Search) | `npx skills add subhamoydatta703/engineering-job-finding-skill` |
| **Codex CLI** | Enhanced (Scripts + Search) | `npx skills add subhamoydatta703/engineering-job-finding-skill` |
| **Cursor / Other Agents** | Enhanced (Scripts + Search) | `npx skills add subhamoydatta703/engineering-job-finding-skill` |
| **ChatGPT** | Core (Web Search + Upload) | Paste `SKILL.md` into Project / Custom GPT instructions |
| **Claude.ai** | Core (Web Search + Upload) | Add `SKILL.md` & `references/` to Project Knowledge |
| **Gemini** | Core (Web Search + Upload) | Paste `SKILL.md` into a Gem's instructions |

---

## Quick Start

### Coding Agents (One-Line Install)

Install into your current project:
```bash
npx skills add subhamoydatta703/engineering-job-finding-skill
```

Or install globally across all projects:
```bash
npx skills add subhamoydatta703/engineering-job-finding-skill -g
```

<details>
<summary>Manual install (clone & copy)</summary>

```bash
git clone https://github.com/subhamoydatta703/engineering-job-finding-skill.git

# Antigravity / Universal (.agents/skills)
mkdir -p ~/.agents/skills && cp -r engineering-job-finding-skill/skills/engineer-job-finder ~/.agents/skills/

# Claude Code
mkdir -p ~/.claude/skills && cp -r engineering-job-finding-skill/skills/engineer-job-finder ~/.claude/skills/

# Codex CLI
mkdir -p ~/.codex/skills && cp -r engineering-job-finding-skill/skills/engineer-job-finder ~/.codex/skills/
```

</details>

**Example prompts:**
- *"Use engineer-job-finder to find verified jobs for my GitHub `https://github.com/<username>`."*
- *"Find remote summer engineering internships matching my portfolio `https://myportfolio.dev`."*
- *"Find verified part-time backend roles (2+ yrs experience, Europe/Remote) using my attached resume."*

### AI Chatbots (ChatGPT, Claude.ai, Gemini)

No terminal, Python, or API keys required:

1. Open [`skills/engineer-job-finder/SKILL.md`](skills/engineer-job-finder/SKILL.md) and copy its contents into your **ChatGPT Project / Custom GPT**, **Claude Project**, or **Gemini Gem** instructions.
2. *(Optional)* Upload the 3 guides in [`skills/engineer-job-finder/references/`](skills/engineer-job-finder/references/) as knowledge files.
3. Enable **Web Search**, share your GitHub/portfolio URL or upload your resume PDF, and start chatting.

---

## Anti-Scam & Live Verification

Every job must pass strict checks before it is shown (full rubric in [`anti-scam-checklist.md`](skills/engineer-job-finder/references/anti-scam-checklist.md)):

- **Trusted Direct Apply Links**: Prioritizes `greenhouse.io`, `lever.co`, `ashbyhq.com`, `myworkdayjobs.com`, `smartrecruiters.com`, `workable.com`, `bamboohr.com`, `recruitee.com`, `rippling.com`, `workatastartup.com`, and verified employer domains.
- **Soft-404 & Closed-Job Detection**: Catches HTTP 404/410s, ATS redirects back to generic job boards (`?error=true`), and closed-posting phrases (`"no longer accepting applications"`, `"position has been filled"`).
- **Scam Red-Flag Screening**: Rejects upfront/training fees, equipment-check scams, Telegram/WhatsApp-only recruiters, personal `@gmail.com` hiring, and "guaranteed income" task traps.
- **Honesty Over Volume**: Never invents URLs—if strict filters return only 4 verified live matches, it returns those 4 honestly.

---

## Optional CLI Scripts

For coding agents (or direct CLI use), [`skills/engineer-job-finder/scripts/`](skills/engineer-job-finder/scripts/) includes three **Python 3 standard-library-only** scripts (no `pip install`, no API keys):

```bash
# 1. Extract languages, topics, top repos, and README excerpts from GitHub
python3 skills/engineer-job-finder/scripts/fetch_github.py <username>

# 2. Query live Greenhouse, Ashby, Lever, and Remotive engineering boards
python3 skills/engineer-job-finder/scripts/fetch_ats_jobs.py \
  --skills "typescript,react,python,postgres" \
  --role-type full-time \
  --level mid \
  --location remote \
  --limit 15

# 3. Verify live HTTP status, detect soft-404s & scam flags, and deduplicate seen jobs
python3 skills/engineer-job-finder/scripts/verify_links.py \
  --urls "https://jobs.ashbyhq.com/..." "https://job-boards.greenhouse.io/..." \
  --tracker jobs_seen.json \
  --mark-seen
```

*(Tip: set `GITHUB_TOKEN` in your environment if you hit GitHub's unauthenticated 60 req/hr limit.)*

---

## Repository Structure

```text
engineering-job-finding-skill/
├── README.md
└── skills/
    └── engineer-job-finder/
        ├── SKILL.md                    # Core skill instructions (chatbots + coding agents)
        ├── references/
        │   ├── search-playbook.md      # Official ATS search dorks & role keyword maps
        │   ├── anti-scam-checklist.md  # Trusted domains, scam red flags & ghost-job rules
        │   └── output-template.md      # 0–100 scoring rubric & match card template
        └── scripts/
            ├── fetch_github.py         # GitHub profile & repo evidence extractor
            ├── fetch_ats_jobs.py       # Multi-ATS live engineering job fetcher
            └── verify_links.py         # Live URL, soft-404, anti-scam & dedupe verifier
```

---

## Contributing

Contributions are welcome! High-impact ways to help:
- Add verified tech company ATS slugs (Greenhouse, Lever, Ashby) to `fetch_ats_jobs.py`.
- Expand regional/niche engineering job boards in `references/search-playbook.md`.
- Add new scam patterns or ATS soft-404 signatures to `verify_links.py` and `references/anti-scam-checklist.md`.

---

## License

MIT — use, modify, and share freely.

<div align="center">
  <br />
  If this skill helped you land an interview or dodge a scam listing, consider giving the repo a ⭐!
</div>
