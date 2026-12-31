#!/usr/bin/env python3
"""
verify_links.py — Zero-dependency live job URL verifier, anti-scam scanner & deduplicator.

Usage:
    python3 verify_links.py --urls "https://jobs.ashbyhq.com/..." "https://boards.greenhouse.io/..."
    python3 verify_links.py --urls "https://..." --tracker jobs_seen.json --mark-seen
    cat jobs.json | python3 verify_links.py --stdin-json
"""

import argparse
import concurrent.futures
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from typing import Any, Dict, List, Set


USER_AGENT = "Mozilla/5.0 (compatible; engineer-job-finder-skill/1.0)"

TRUSTED_ATS_DOMAINS = (
    "boards.greenhouse.io",
    "job-boards.greenhouse.io",
    "jobs.lever.co",
    "jobs.ashbyhq.com",
    "myworkdayjobs.com",
    "jobs.smartrecruiters.com",
    "apply.workable.com",
    "bamboohr.com",
    "recruitee.com",
    "ats.rippling.com",
    "workatastartup.com",
    "ycombinator.com",
)

CLOSED_PHRASES = [
    "no longer accepting applications",
    "this job has been closed",
    "this position has been filled",
    "position has been filled",
    "job not found",
    "posting has expired",
    "this role is no longer open",
    "sorry, we couldn't find anything here",
    "the job you are looking for is no longer available",
]

SCAM_PHRASES = [
    "telegram only",
    "whatsapp only",
    "contact via telegram",
    "contact via whatsapp",
    "training fee",
    "upfront fee",
    "send you a check",
    "buy your own equipment with our check",
    "guaranteed income",
    "no interview required",
    "pay to apply",
]


def classify_domain(url: str) -> str:
    host = (urllib.parse.urlparse(url).hostname or "").lower()
    for ats in TRUSTED_ATS_DOMAINS:
        if host == ats or host.endswith("." + ats):
            return f"Trusted ATS ({ats})"
    if host:
        return f"Direct Domain ({host}) — confirm official company site"
    return "Unknown"


def verify_single_url(url: str, timeout: int = 12) -> Dict[str, Any]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status = resp.getcode()
            final_url = resp.geturl()
            raw = resp.read(150_000).decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return {
            "url": url,
            "final_url": url,
            "verified_live": False,
            "http_status": e.code,
            "domain_trust": classify_domain(url),
            "reason": f"HTTP {e.code} {e.reason}",
            "scam_flags": [],
        }
    except Exception as e:
        return {
            "url": url,
            "final_url": url,
            "verified_live": False,
            "http_status": None,
            "domain_trust": classify_domain(url),
            "reason": f"Connection error: {e}",
            "scam_flags": [],
        }

    text_lower = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw)).lower()

    closed_hits = [p for p in CLOSED_PHRASES if p in text_lower]
    scam_hits = [p for p in SCAM_PHRASES if p in text_lower]

    parsed_in = urllib.parse.urlparse(url)
    parsed_final = urllib.parse.urlparse(final_url)
    final_qs = urllib.parse.parse_qs(parsed_final.query)
    soft_404_reason = None
    if final_qs.get("error") == ["true"]:
        soft_404_reason = "Redirected to ATS error page (?error=true)"
    elif "/jobs/" in parsed_in.path and "/jobs/" not in parsed_final.path:
        soft_404_reason = "Job posting redirected back to generic job board"

    if status != 200:
        verified = False
        reason = f"Unexpected HTTP {status}"
    elif soft_404_reason:
        verified = False
        reason = soft_404_reason
    elif closed_hits:
        verified = False
        reason = f"Closed job indicator detected: '{closed_hits[0]}'"
    elif scam_hits:
        verified = False
        reason = f"Anti-scam red flag detected: '{scam_hits[0]}'"
    else:
        verified = True
        reason = "Live and active"

    return {
        "url": url,
        "final_url": final_url,
        "verified_live": verified,
        "http_status": status,
        "domain_trust": classify_domain(final_url),
        "reason": reason,
        "scam_flags": scam_hits,
    }


def load_tracker(path: str) -> Dict[str, str]:
    if not path or not os.path.exists(path):
        return {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def save_tracker(path: str, data: Dict[str, str]) -> None:
    parent = os.path.dirname(os.path.abspath(path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, sort_keys=True)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify live job URLs, detect closed/scam postings, and deduplicate."
    )
    parser.add_argument("--urls", nargs="*", default=[], help="Job URLs to verify")
    parser.add_argument(
        "--stdin-json",
        action="store_true",
        help="Read JSON from stdin (either a list of URLs or {jobs: [{url: ...}]})",
    )
    parser.add_argument("--tracker", default="", help="Path to JSON file tracking previously seen URLs")
    parser.add_argument(
        "--mark-seen",
        action="store_true",
        help="Save newly verified URLs into the --tracker file",
    )
    args = parser.parse_args()

    urls: List[str] = list(args.urls)
    if args.stdin_json:
        payload = json.load(sys.stdin)
        if isinstance(payload, list):
            for item in payload:
                if isinstance(item, str):
                    urls.append(item)
                elif isinstance(item, dict) and item.get("url"):
                    urls.append(item["url"])
        elif isinstance(payload, dict) and isinstance(payload.get("jobs"), list):
            for item in payload["jobs"]:
                if isinstance(item, dict) and item.get("url"):
                    urls.append(item["url"])

    # Deduplicate input list while preserving order
    unique_urls: List[str] = []
    seen_in_batch: Set[str] = set()
    for u in urls:
        u = u.strip()
        if u and u not in seen_in_batch:
            seen_in_batch.add(u)
            unique_urls.append(u)

    tracker = load_tracker(args.tracker)
    already_seen = []
    to_check = []
    for u in unique_urls:
        if u in tracker:
            already_seen.append({"url": u, "previously_seen_at": tracker[u]})
        else:
            to_check.append(u)

    results: List[Dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        future_map = {pool.submit(verify_single_url, u): u for u in to_check}
        for fut in concurrent.futures.as_completed(future_map):
            results.append(fut.result())

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if args.tracker and args.mark_seen:
        for r in results:
            if r["verified_live"]:
                tracker[r["url"]] = now_iso
        save_tracker(args.tracker, tracker)

    verified_count = sum(1 for r in results if r["verified_live"])
    output = {
        "checked_at": now_iso,
        "verified_live_count": verified_count,
        "rejected_count": len(results) - verified_count,
        "skipped_already_seen_count": len(already_seen),
        "results": results,
        "already_seen": already_seen,
    }
    print(json.dumps(output, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
