#!/usr/bin/env python3
"""
Find Microsoft CVEs credited to OpenAI in the MSRC Security Update Guide.

Why this exists
---------------
Microsoft's CVE records in cvelistV5 carry no `credits`; the finder credit lives
only in the Security Update Guide "Acknowledgements", e.g.
"Khai Tran with OpenAI" or "Hung Nguyen (mov) of Calif.io in collaboration with
OpenAI Codex Security". The guide is published as CVRF documents, one per
monthly release, at api.msrc.microsoft.com (no key needed).

This script reads the newest CVRF documents, keeps every vulnerability whose
acknowledgement matches keywords.yaml, and writes it to cves/ (the credit names
OpenAI or a listed researcher, so it is high-confidence by construction).

Usage (from the repo root):
  scan_msrc.py [--write] [--months N]
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scan_cves import (  # noqa: E402
    USER_AGENT,
    cve_file_path,
    load_cves_yaml,
    load_keywords,
    write_cve_entry,
)
from entry_fields import normalize  # noqa: E402

UPDATES_URL = "https://api.msrc.microsoft.com/cvrf/v3.0/updates"
# "Visual Studio Code Remote Code Execution Vulnerability" -> "Visual Studio Code"
IMPACT_RE = re.compile(
    r"\s+(Remote Code Execution|Elevation of Privilege|Security Feature Bypass|"
    r"Information Disclosure|Denial of Service|Spoofing|Tampering)?\s*"
    r"Vulnerability\s*$", re.IGNORECASE)


def get_json(url: str, retries: int = 3) -> dict:
    last: Exception | None = None
    for attempt in range(retries):
        try:
            req = Request(url, headers={"User-Agent": USER_AGENT,
                                        "Accept": "application/json"})
            with urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8-sig"))
        except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as e:
            last = e
            time.sleep(2 ** attempt)
    raise RuntimeError(f"Failed to fetch {url}: {last}")


def ack_names(vuln: dict) -> list[str]:
    names = []
    for ack in vuln.get("Acknowledgments") or []:
        for n in ack.get("Name") or []:
            v = (n.get("Value") if isinstance(n, dict) else str(n)) or ""
            # MSRC names often wrap the person in <a href=...> links.
            v = html.unescape(re.sub(r"<[^>]+>", "", v)).strip()
            if v:
                names.append(v)
    return names


def best_score(vuln: dict) -> float | None:
    scores = [s.get("BaseScore") for s in vuln.get("CVSSScoreSets") or []
              if isinstance(s.get("BaseScore"), (int, float))]
    return float(max(scores)) if scores else None


def release_date(vuln: dict, doc: dict) -> str | None:
    hist = vuln.get("RevisionHistory") or []
    dates = sorted(h.get("Date", "") for h in hist if h.get("Date"))
    if dates:
        return dates[0][:10]
    return (doc.get("DocumentTracking", {}).get("InitialReleaseDate") or "")[:10] or None


def build_entry(vuln: dict, doc: dict, credit: str) -> dict:
    cve_id = vuln["CVE"]
    title = (vuln.get("Title") or {}).get("Value") or ""
    product = IMPACT_RE.sub("", title).strip() or "Microsoft"
    return normalize({
        "cve": cve_id,
        "ghsa": None,
        "date": release_date(vuln, doc),
        "vendor": "Microsoft",
        "product": product,
        "cvss": best_score(vuln),
        "credit": credit,
        "status": "published",
        "cve_link": f"https://msrc.microsoft.com/update-guide/vulnerability/{cve_id}",
        "ghsa_link": None,
        "notes": "Credit from MSRC Security Update Guide acknowledgments",
        "auto_discovered": True,
    })


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--months", type=int, default=3,
                    help="how many of the newest monthly documents to read")
    args = ap.parse_args()

    keywords = load_keywords()
    try:
        updates = get_json(UPDATES_URL).get("value") or []
    except RuntimeError as e:
        print(f"::warning::MSRC CVRF API unreachable: {e}")
        return 0
    updates.sort(key=lambda u: u.get("InitialReleaseDate") or "", reverse=True)

    tracked = {e.get("cve") for e in load_cves_yaml()}
    added = 0
    for upd in updates[:args.months]:
        try:
            doc = get_json(upd["CvrfUrl"])
        except (RuntimeError, KeyError) as e:
            print(f"::warning::skipping MSRC document {upd.get('ID')}: {e}")
            continue
        for vuln in doc.get("Vulnerability") or []:
            cve_id = vuln.get("CVE")
            names = ack_names(vuln)
            if not cve_id or not any(k in n.lower() for n in names for k in keywords):
                continue
            if cve_id in tracked or cve_file_path(cve_id).exists():
                continue
            credit = " | ".join(names)
            print(f"  {cve_id} ({upd.get('ID')}): {credit}")
            if args.write:
                write_cve_entry(build_entry(vuln, doc, credit))
            tracked.add(cve_id)
            added += 1
    print(f"Done. {added} new Microsoft CVE(s)"
          f"{'' if args.write else ' (dry run; pass --write to apply)'}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
