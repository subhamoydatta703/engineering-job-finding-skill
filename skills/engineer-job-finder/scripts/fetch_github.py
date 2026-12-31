#!/usr/bin/env python3
"""
fetch_github.py — Zero-dependency GitHub profile & repository evidence extractor.

Usage:
    python3 fetch_github.py <github_username_or_url> [--max-repos 10] [--readmes 3]

Works without any API key (60 req/hr GitHub public API).
Set GITHUB_TOKEN in your environment for higher rate limits (5000 req/hr).
"""

import argparse
import base64
import json
import os
import re
import sys
import urllib.error
import urllib.request
from collections import Counter
from typing import Any, Dict, List, Optional


USER_AGENT = "engineer-job-finder-skill/1.0"


def parse_username(raw: str) -> str:
    raw = raw.strip().rstrip("/")
    match = re.search(r"github\.com/([A-Za-z0-9-]+)", raw)
    if match:
        return match.group(1)
    return raw.lstrip("@")


def api_get(url: str) -> Any:
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def fetch_readme_excerpt(owner: str, repo: str, max_chars: int = 800) -> Optional[str]:
    url = f"https://api.github.com/repos/{owner}/{repo}/readme"
    try:
        data = api_get(url)
        content = data.get("content", "")
        if not content:
            return None
        decoded = base64.b64decode(content).decode("utf-8", errors="replace")
        # Strip HTML tags and collapse excessive whitespace
        cleaned = re.sub(r"<[^>]+>", " ", decoded)
        cleaned = re.sub(r"\s+", " ", cleaned).strip()
        return cleaned[:max_chars]
    except Exception:
        return None


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract engineering skill signals from a public GitHub profile."
    )
    parser.add_argument("target", help="GitHub username or profile URL")
    parser.add_argument(
        "--max-repos", type=int, default=12, help="Max non-fork repos to include (default: 12)"
    )
    parser.add_argument(
        "--readmes", type=int, default=3, help="Number of top repos to fetch README excerpts for (default: 3)"
    )
    args = parser.parse_args()

    username = parse_username(args.target)
    if not username or not re.match(r"^[A-Za-z0-9-]+$", username):
        print(json.dumps({"error": f"Invalid GitHub username: {args.target}"}))
        return 1

    try:
        profile = api_get(f"https://api.github.com/users/{username}")
        repos_raw = api_get(
            f"https://api.github.com/users/{username}/repos?sort=updated&per_page=30&type=owner"
        )
    except urllib.error.HTTPError as e:
        print(
            json.dumps(
                {
                    "error": f"GitHub API HTTP {e.code}: {e.reason}",
                    "hint": "Check username or set GITHUB_TOKEN if rate-limited.",
                }
            )
        )
        return 1
    except Exception as e:
        print(json.dumps({"error": f"Failed to reach GitHub API: {e}"}))
        return 1

    own_repos = [r for r in repos_raw if not r.get("fork") and not r.get("archived")]
    # Rank by combination of stars + recent activity
    own_repos.sort(
        key=lambda r: (r.get("stargazers_count", 0) * 3 + (1 if r.get("description") else 0), r.get("pushed_at", "")),
        reverse=True,
    )
    selected = own_repos[: args.max_repos]

    lang_counter: Counter = Counter()
    topic_counter: Counter = Counter()
    repo_summaries: List[Dict[str, Any]] = []

    for idx, repo in enumerate(selected):
        lang = repo.get("language")
        if lang:
            lang_counter[lang] += 1
        for topic in repo.get("topics", []):
            topic_counter[topic.lower()] += 1

        summary: Dict[str, Any] = {
            "name": repo.get("name"),
            "url": repo.get("html_url"),
            "description": repo.get("description") or "",
            "language": lang,
            "topics": repo.get("topics", []),
            "stars": repo.get("stargazers_count", 0),
            "pushed_at": (repo.get("pushed_at") or "")[:10],
            "homepage": repo.get("homepage") or "",
        }
        if idx < args.readmes and repo.get("name"):
            excerpt = fetch_readme_excerpt(username, repo["name"])
            if excerpt:
                summary["readme_excerpt"] = excerpt
        repo_summaries.append(summary)

    output = {
        "username": username,
        "profile_url": profile.get("html_url"),
        "name": profile.get("name") or "",
        "bio": profile.get("bio") or "",
        "location": profile.get("location") or "",
        "blog_or_portfolio": profile.get("blog") or "",
        "company": profile.get("company") or "",
        "public_repos": profile.get("public_repos", 0),
        "followers": profile.get("followers", 0),
        "top_languages": [lang for lang, _ in lang_counter.most_common(10)],
        "top_topics": [topic for topic, _ in topic_counter.most_common(15)],
        "repositories": repo_summaries,
    }
    print(json.dumps(output, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
