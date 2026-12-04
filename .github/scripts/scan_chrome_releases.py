#!/usr/bin/env python3
"""
Find Chrome CVEs credited to OpenAI in the Chrome Releases blog.

Why this exists
---------------
Chrome's CNA publishes CVE records with no `credits` field, so scan_cves.py can
never see who reported a Chrome bug. The credit lives only in the "Security
Fixes and Rewards" list of each Chrome Releases post, one line per fix:

  [$N/A][585614985] High CVE-2026-141748: Type confusion in V8. Reported by
  OpenAI Codex Security (amyb) on 2026-11-14

This script reads the blog's Blogger JSON feed (search query "OpenAI" plus the
newest posts), parses every fix line, and keeps the ones whose "Reported by"
credit matches keywords.yaml. Matches are written straight to cves/ (they are
high-confidence by construction: the credit itself names OpenAI or a listed
researcher), and render-readme.yml regenerates README.md.

Usage (from the repo root):
  scan_chrome_releases.py [--write] [--max-results N]
"""

from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scan_cves import (  # noqa: E402
    cve_file_path,
    http_get_json,
    load_cves_yaml,
    load_keywords,
    record_url_for,
    write_cve_entry,
)
from entry_fields import normalize  # noqa: E402

FEED = "https://chromereleases.googleblog.com/feeds/posts/default"

FIX_RE = re.compile(
    r"\[(?P<reward>[^\]]*)\]\s*\[(?P<bug>\d+)\]\s*"
    r"(?P<severity>Critical|High|Medium|Low)\s+"
    r"(?P<cve>CVE-\d{4}-\d{4,}):\s*(?P<title>.+?)\.\s*"
    r"Reported by\s+(?P<credit>.+?)\s+on\s+(?P<reported>\d{4}-\d{2}-\d{2})",
    re.IGNORECASE)

# Handles that appear without the org name in Chrome credits
# (e.g. "Reported by kylebot"). Matched as whole words.
HANDLE_TERMS = ("kylebot", "amyb")


def post_text(content_html: str) -> str:
    """Flatten a post's HTML into plain text, one fix per line."""
    text = re.sub(r"(?i)<br\s*/?>|</(p|div|li)>", "\n", content_html)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text).replace("\xa0", " ")
    return re.sub(r"[ \t]+", " ", text)


def parse_fixes(text: str) -> list[dict]:
    return [m.groupdict() for line in text.splitlines()
            for m in [FIX_RE.search(line)] if m]


def credit_matches(credit: str, keywords: list[str]) -> bool:
    low = credit.lower()
    return (any(k in low for k in keywords)
            or any(re.search(rf"\b{h}\b", low) for h in HANDLE_TERMS))


def fetch_posts(max_results: int) -> list[dict]:
    """Posts that mention OpenAI, plus the newest posts (a just-published post
    may not be in the search index yet)."""
    posts: dict[str, dict] = {}
    for query in ("&q=OpenAI", ""):
        url = (f"{FEED}?alt=json&max-results={max_results}{query}")
        feed = http_get_json(url).get("feed", {})
        for e in feed.get("entry") or []:
            link = next((l["href"] for l in e.get("link", [])
                         if l.get("rel") == "alternate"), "")
            posts[link] = {"url": link,
                           "date": e.get("published", {}).get("$t", "")[:10],
                           "html": e.get("content", {}).get("$t", "")}
    return list(posts.values())


def cve_state(cve_id: str) -> str:
    """published when the CVE record is out, else reserved (recheck_reserved.py
    flips it later). Best effort: any fetch error counts as reserved."""
    try:
        rec = http_get_json(record_url_for(cve_id), retries=1)
    except RuntimeError:
        return "reserved"
    state = rec.get("cveMetadata", {}).get("state")
    return "published" if state == "PUBLISHED" else "reserved"


def build_entry(fix: dict, post: dict, status: str) -> dict:
    cve_id = fix["cve"].upper()
    return normalize({
        "cve": cve_id,
        "ghsa": None,
        "date": post["date"] or None,
        "vendor": "Google",
        "product": "Chrome",
        "cvss": None,  # backfill_cvss.py fills it from NVD once published
        "credit": fix["credit"].strip(),
        "status": status,
        "cve_link": f"https://www.cve.org/CVERecord?id={cve_id}",
        "ghsa_link": None,
        "notes": f"{fix['severity'].title()}: {fix['title'].strip()} "
                 f"(crbug {fix['bug']}; {post['url']})",
        "auto_discovered": True,
    })


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--max-results", type=int, default=50)
    args = ap.parse_args()

    keywords = load_keywords()
    try:
        posts = fetch_posts(args.max_results)
    except RuntimeError as e:
        print(f"::warning::Chrome Releases feed unreachable: {e}")
        return 0
    print(f"  {len(posts)} Chrome Releases post(s) to check")

    tracked = {e.get("cve") for e in load_cves_yaml()}
    added = 0
    for post in posts:
        for fix in parse_fixes(post_text(post["html"])):
            if not credit_matches(fix["credit"], keywords):
                continue
            cve_id = fix["cve"].upper()
            if cve_id in tracked or cve_file_path(cve_id).exists():
                continue
            print(f"  {cve_id}: {fix['credit']}  ({post['url']})")
            if args.write:
                write_cve_entry(build_entry(fix, post, cve_state(cve_id)))
            tracked.add(cve_id)
            added += 1
    print(f"Done. {added} new Chrome CVE(s)"
          f"{'' if args.write else ' (dry run; pass --write to apply)'}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
