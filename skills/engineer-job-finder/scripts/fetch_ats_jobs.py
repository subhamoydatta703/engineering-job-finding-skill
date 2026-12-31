#!/usr/bin/env python3
"""
fetch_ats_jobs.py — Zero-dependency real-time engineering job fetcher.

Queries official public ATS JSON APIs (Greenhouse, Lever, Ashby) and curated
remote engineering feeds (Remotive, Arbeitnow) with zero API keys required.

Usage:
    python3 fetch_ats_jobs.py \
        --skills "python,typescript,react" \
        --role-type full-time \
        --level mid \
        --location remote \
        --limit 20
"""

import argparse
import concurrent.futures
import html
import json
import re
import sys
import urllib.error
import urllib.request
from typing import Any, Dict, List, Tuple


USER_AGENT = "engineer-job-finder-skill/1.0"

# Default curated tech companies with public ATS boards (verified official slugs)
DEFAULT_GREENHOUSE = [
    "stripe",
    "cloudflare",
    "figma",
    "datadog",
    "anthropic",
    "discord",
    "coinbase",
    "airtable",
    "scaleai",
    "gitlab",
]
DEFAULT_ASHBY = [
    "linear",
    "vercel",
    "supabase",
    "openai",
    "ramp",
    "perplexity",
    "cursor",
    "replit",
    "notion",
    "posthog",
]
DEFAULT_LEVER = [
    "palantir",
    "netflix",
    "spotify",
    "plaid",
    "mistral",
]

SCAM_RED_FLAGS = [
    "whatsapp only",
    "telegram only",
    "contact on telegram",
    "contact via whatsapp",
    "training fee",
    "upfront fee",
    "send you a check",
    "guaranteed income",
    "no interview required",
    "crypto wallet transfer",
]

ENGINEERING_HINTS = [
    "engineer",
    "developer",
    "swe",
    "software",
    "backend",
    "frontend",
    "full stack",
    "full-stack",
    "fullstack",
    "devops",
    "sre",
    "infrastructure",
    "platform",
    "machine learning",
    "ml ",
    "ai ",
    "data engineer",
    "mobile",
    "ios",
    "android",
    "embedded",
    "firmware",
    "security engineer",
    "systems",
]


def strip_html(text: str) -> str:
    if not text:
        return ""
    unescaped = html.unescape(text)
    cleaned = re.sub(r"<[^>]+>", " ", unescaped)
    return re.sub(r"\s+", " ", cleaned).strip()


def fetch_json(url: str, timeout: int = 12) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def fetch_greenhouse(slug: str) -> List[Dict[str, Any]]:
    url = f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=true"
    try:
        data = fetch_json(url)
    except Exception:
        return []
    jobs = []
    for item in data.get("jobs", []):
        loc = (item.get("location") or {}).get("name", "")
        jobs.append(
            {
                "title": item.get("title", ""),
                "company": slug,
                "location": loc,
                "url": item.get("absolute_url", ""),
                "source": "Official Greenhouse ATS",
                "updated_at": (item.get("updated_at") or "")[:10],
                "description": strip_html(item.get("content", ""))[:2000],
            }
        )
    return jobs


def fetch_ashby(slug: str) -> List[Dict[str, Any]]:
    url = f"https://api.ashbyhq.com/posting-api/job-board/{slug}"
    try:
        data = fetch_json(url)
    except Exception:
        return []
    jobs = []
    for item in data.get("jobs", []):
        loc = item.get("location", "")
        if item.get("isRemote"):
            loc = f"{loc} (Remote)".strip()
        desc = strip_html(item.get("descriptionPlain") or item.get("descriptionHtml") or "")
        jobs.append(
            {
                "title": item.get("title", ""),
                "company": slug,
                "location": loc,
                "url": item.get("jobUrl", ""),
                "source": "Official Ashby ATS",
                "updated_at": (item.get("publishedAt") or "")[:10],
                "employment_type_raw": item.get("employmentType", ""),
                "description": desc[:2000],
            }
        )
    return jobs


def fetch_lever(slug: str) -> List[Dict[str, Any]]:
    url = f"https://api.lever.co/v0/postings/{slug}?mode=json"
    try:
        data = fetch_json(url)
    except Exception:
        return []
    if not isinstance(data, list):
        return []
    jobs = []
    for item in data:
        cats = item.get("categories") or {}
        loc = cats.get("location", "")
        commitment = cats.get("commitment", "")
        desc = strip_html(item.get("descriptionPlain") or item.get("description") or "")
        jobs.append(
            {
                "title": item.get("text", ""),
                "company": slug,
                "location": loc,
                "url": item.get("hostedUrl", ""),
                "source": "Official Lever ATS",
                "updated_at": "",
                "employment_type_raw": commitment,
                "description": desc[:2000],
            }
        )
    return jobs


def fetch_remotive() -> List[Dict[str, Any]]:
    url = "https://remotive.com/api/remote-jobs?category=software-dev&limit=40"
    try:
        data = fetch_json(url)
    except Exception:
        return []
    jobs = []
    for item in data.get("jobs", []):
        jobs.append(
            {
                "title": item.get("title", ""),
                "company": item.get("company_name", ""),
                "location": item.get("candidate_required_location", "Remote"),
                "url": item.get("url", ""),
                "source": "Remotive Feed (Verify Direct Employer Link)",
                "updated_at": (item.get("publication_date") or "")[:10],
                "employment_type_raw": item.get("job_type", ""),
                "salary": item.get("salary", ""),
                "description": strip_html(item.get("description", ""))[:2000],
            }
        )
    return jobs


def matches_role_type(job: Dict[str, Any], role_type: str) -> bool:
    if role_type == "any":
        return True
    blob = f"{job.get('title', '')} {job.get('employment_type_raw', '')} {job.get('description', '')[:400]}".lower()
    is_intern = any(k in blob for k in ["intern", "internship", "co-op", "coop"])
    is_part_time = any(k in blob for k in ["part-time", "part time", "part_time"])
    is_contract = any(k in blob for k in ["contract", "freelance", "contractor"])

    if role_type == "internship":
        return is_intern
    if role_type == "part-time":
        return is_part_time
    if role_type == "contract":
        return is_contract
    if role_type == "full-time":
        return not is_intern and not is_part_time
    return True


def matches_level(job: Dict[str, Any], level: str) -> bool:
    if level == "any":
        return True
    title = job.get("title", "").lower()
    if level == "intern":
        return any(k in title for k in ["intern", "co-op", "student"])
    if level in ("new-grad", "junior"):
        if any(k in title for k in ["senior", "staff", "principal", "lead", "director", "vp", "manager", "head of"]):
            return False
        return True
    if level == "mid":
        if any(k in title for k in ["intern", "staff", "principal", "director", "vp", "head of"]):
            return False
        return True
    if level == "senior":
        if any(k in title for k in ["intern", "new grad", "junior", "entry"]):
            return False
        return True
    if level == "staff":
        return any(k in title for k in ["staff", "principal", "lead", "architect", "distinguished"])
    return True


def matches_location(job: Dict[str, Any], location: str) -> bool:
    if not location or location.lower() == "any":
        return True
    loc_blob = f"{job.get('location', '')} {job.get('title', '')}".lower()
    tokens = [t.strip().lower() for t in location.split(",") if t.strip()]
    return any(t in loc_blob for t in tokens)


def has_scam_signals(job: Dict[str, Any]) -> bool:
    blob = f"{job.get('title', '')} {job.get('description', '')}".lower()
    return any(flag in blob for flag in SCAM_RED_FLAGS)


def is_engineering_role(job: Dict[str, Any]) -> bool:
    title = job.get("title", "").lower()
    return any(h in title for h in ENGINEERING_HINTS)


def score_job(job: Dict[str, Any], skills: List[str]) -> Tuple[int, List[str]]:
    title = job.get("title", "").lower()
    desc = job.get("description", "").lower()
    matched = []
    score = 0
    for skill in skills:
        s = skill.lower()
        if not s:
            continue
        pattern = r"\b" + re.escape(s) + r"\b"
        if re.search(pattern, title):
            score += 20
            matched.append(skill)
        elif re.search(pattern, desc):
            score += 10
            matched.append(skill)
    if "Official" in job.get("source", ""):
        score += 10
    return min(score, 100), matched


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Fetch live engineering jobs from official public ATS boards and open feeds."
    )
    parser.add_argument("--skills", default="", help="Comma-separated skills (e.g. python,react,postgres)")
    parser.add_argument(
        "--role-type",
        default="any",
        choices=["any", "internship", "full-time", "part-time", "contract"],
        help="Employment type filter",
    )
    parser.add_argument(
        "--level",
        default="any",
        choices=["any", "intern", "new-grad", "junior", "mid", "senior", "staff"],
        help="Experience level filter",
    )
    parser.add_argument("--location", default="any", help="Location/remote filter (comma-separated, e.g. remote,us)")
    parser.add_argument("--greenhouse", default="", help="Extra Greenhouse board slugs (comma-separated)")
    parser.add_argument("--ashby", default="", help="Extra Ashby board slugs (comma-separated)")
    parser.add_argument("--lever", default="", help="Extra Lever board slugs (comma-separated)")
    parser.add_argument("--include-remotive", action="store_true", help="Also query Remotive remote software feed")
    parser.add_argument("--limit", type=int, default=20, help="Max results to output (default: 20)")
    args = parser.parse_args()

    skills = [s.strip() for s in args.skills.split(",") if s.strip()]
    gh_slugs = [s.strip() for s in args.greenhouse.split(",") if s.strip()] or DEFAULT_GREENHOUSE
    ashby_slugs = [s.strip() for s in args.ashby.split(",") if s.strip()] or DEFAULT_ASHBY
    lever_slugs = [s.strip() for s in args.lever.split(",") if s.strip()] or DEFAULT_LEVER

    all_jobs: List[Dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        futures = []
        for s in gh_slugs:
            futures.append(pool.submit(fetch_greenhouse, s))
        for s in ashby_slugs:
            futures.append(pool.submit(fetch_ashby, s))
        for s in lever_slugs:
            futures.append(pool.submit(fetch_lever, s))
        if args.include_remotive:
            futures.append(pool.submit(fetch_remotive))

        for fut in concurrent.futures.as_completed(futures):
            try:
                all_jobs.extend(fut.result())
            except Exception:
                continue

    filtered = []
    seen_urls = set()
    for job in all_jobs:
        url = job.get("url", "").strip()
        if not url or url in seen_urls:
            continue
        if not is_engineering_role(job):
            continue
        if has_scam_signals(job):
            continue
        if not matches_role_type(job, args.role_type):
            continue
        if not matches_level(job, args.level):
            continue
        if not matches_location(job, args.location):
            continue

        score, matched_skills = score_job(job, skills)
        if skills and not matched_skills:
            continue

        seen_urls.add(url)
        filtered.append(
            {
                "title": job["title"],
                "company": job["company"],
                "location": job["location"],
                "url": url,
                "source": job["source"],
                "updated_at": job.get("updated_at", ""),
                "matched_skills": matched_skills,
                "skill_signal_score": score,
            }
        )

    filtered.sort(key=lambda j: (j["skill_signal_score"], j.get("updated_at", "")), reverse=True)
    result = {
        "total_scanned": len(all_jobs),
        "total_matched": len(filtered),
        "jobs": filtered[: args.limit],
    }
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
