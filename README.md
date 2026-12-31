# Engineer Job Finder Skill

A portable AI skill that finds **real-time, verified, non-scam engineering jobs** tailored to a candidate's **GitHub, portfolio, or resume** and stated preferences (**internship, full-time, part-time, or contract**, experience level, and location/remote).

Works everywhere:
- **Coding Agents**: Antigravity, Claude Code, Codex, Cursor, and any Agent Skills-compatible agent.
- **AI Chatbots**: ChatGPT, Claude.ai, and Gemini (zero terminal or scripts required).

---

## Quick Install (Coding Agents)

Install in one command using the Agent Skills CLI:

```bash
npx skills add subhamoydatta703/engineering-job-finding-skill
```

To install globally across all projects:

```bash
npx skills add subhamoydatta703/engineering-job-finding-skill -g
```

<details>
<summary>Manual install (copy folder directly)</summary>

- **Antigravity / Universal (`.agents/skills`)**:
  ```bash
  mkdir -p ~/.agents/skills && cp -r skills/engineer-job-finder ~/.agents/skills/
  ```
- **Claude Code**:
  ```bash
  mkdir -p ~/.claude/skills && cp -r skills/engineer-job-finder ~/.claude/skills/
  ```
- **Codex CLI**:
  ```bash
  mkdir -p ~/.codex/skills && cp -r skills/engineer-job-finder ~/.codex/skills/
  ```

</details>

Then prompt your agent naturally:
> *"Use the engineer-job-finder skill to find roles for my GitHub `https://github.com/<username>`."*

---

## Use in AI Chatbots (ChatGPT, Claude.ai, Gemini)

No terminal or Python scripts needed—`SKILL.md` runs standalone in **Core Mode** using native web search and file upload:

- **ChatGPT (Project or Custom GPT)**: Paste `skills/engineer-job-finder/SKILL.md` into Instructions, upload `skills/engineer-job-finder/references/*.md` as Knowledge files, and enable **Web Search**.
- **Claude.ai (Project or Chat)**: Add `skills/engineer-job-finder/SKILL.md` and `skills/engineer-job-finder/references/*.md` to Project Knowledge (or attach them to a chat) with **Web Search** enabled.
- **Gemini (Gem)**: Paste `skills/engineer-job-finder/SKILL.md` into a Gem's instructions (and optionally attach `skills/engineer-job-finder/references/*.md`).

---

## Key Guarantees

1. **Asks Before Searching**: If the user hasn't specified their profile source (GitHub / portfolio / resume), employment type (internship / full-time / part-time / contract), experience level, or location/remote preference, the agent asks concisely before searching.
2. **Evidence-Based Matching**: Matches roles to real languages, frameworks, and projects found in the candidate's GitHub repos, portfolio, or resume.
3. **Verified Direct Apply Links Only**: Prioritizes official ATS boards (Greenhouse, Lever, Ashby, Workday, SmartRecruiters, Workable, YC Work at a Startup) and official company career pages. Never fabricates URLs.
4. **Anti-Scam & Liveness Filtering**: Filters out closed/404 postings, soft-404 redirects (`?error=true`), ghost jobs, repost farms, pay-to-apply schemes, and Telegram/WhatsApp-only scams.

---

## Repository Structure

```text
job-finding-skill/
├── README.md
└── skills/
    └── engineer-job-finder/
        ├── SKILL.md                    # Self-contained skill (chatbots & coding agents)
        ├── references/
        │   ├── search-playbook.md      # Official ATS search queries & role expansions
        │   ├── anti-scam-checklist.md  # Scam red flags, trusted ATS domains, closed-job checks
        │   └── output-template.md      # Scoring rubric (0–100) & match card format
        └── scripts/                    # Optional zero-dependency Python 3 helpers
            ├── fetch_github.py         # Extracts GitHub profile, languages, top repos & READMEs
            ├── fetch_ats_jobs.py       # Queries Greenhouse, Lever, Ashby & Remotive JSON APIs
            └── verify_links.py         # Verifies live HTTP status, soft-404s, scam signals & dedupes
```

---

## Optional Helper Scripts (Coding Agents)

All scripts in `skills/engineer-job-finder/scripts/` use **Python 3 standard library only** (no `pip install`, no API keys required):

```bash
# 1. Extract candidate signals from GitHub
python3 skills/engineer-job-finder/scripts/fetch_github.py octocat

# 2. Query live engineering jobs from public ATS JSON APIs
python3 skills/engineer-job-finder/scripts/fetch_ats_jobs.py \
  --skills "typescript,react,node,postgres" \
  --role-type full-time \
  --level mid \
  --location remote \
  --limit 15

# 3. Verify live URLs, screen for closed/scam indicators, and deduplicate
python3 skills/engineer-job-finder/scripts/verify_links.py \
  --urls "https://jobs.ashbyhq.com/..." \
  --tracker jobs_seen.json \
  --mark-seen
```
