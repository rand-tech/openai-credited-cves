#!/usr/bin/env python3
"""
Find Linux kernel CVEs whose fix commit credits an OpenAI researcher, by joining
the kernel's own git history with the Linux CNA's CVE records.

Why this exists
---------------
The Linux CNA strips reporter/author credit from its CVE records; the credit
lives only in the fix commit's trailers (`Reported-by:`, author `Signed-off-by:`,
...). scan_lore.py + promote_lore_cves.py try to bridge that through the mailing
list, but the bridge is a fuzzy subject search on linux-cve-announce, so most
CVEs never get promoted (73 of 75 such CVEs were untracked when this was added).

Every Linux CNA record does list the fixing commits (git.kernel.org/stable/c/<sha>
references), including the mainline sha. So the join is exact:

  1. Walk mainline commits (a blobless clone of torvalds/linux is enough: only
     commit messages are read) and keep those whose trailers credit a researcher
     from keywords.yaml, or that carry an org credit phrase such as "OpenAI
     Security Research" in the body.
  2. Index every Linux CNA record in cvelistV5 by the commit shas it references.
  3. Emit one entry per CVE that maps to a credited commit.

Signed-off-by only counts when it is the commit author's own sign-off (the
person who wrote the fix), not a maintainer passing it along. Reviewed-by,
Acked-by and AI-assist trailers (`Assisted-by: OpenAI Codex`) never count.

Usage (from the repo root):
  scan_kernel_git.py --linux <torvalds/linux clone> --cves <cvelistV5 dir or snapshot zip>
                     [--write] [--no-nvd]

Without --write it only prints what it found. With --write it adds
cves/<CVE>.yaml for every untracked match and fills an empty `credit` on
already-tracked Linux entries.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scan_cves  # noqa: E402
from scan_cves import (  # noqa: E402
    KEYWORDS_PATH,
    cve_file_path,
    extract_summary,
    load_cves_yaml,
    write_cve_entry,
)
from entry_fields import normalize  # noqa: E402

import yaml  # noqa: E402

# Trailers that say the person found, reported or wrote the fix.
CREDIT_TRAILERS = ("reported-by", "signed-off-by", "co-developed-by",
                   "co-authored-by", "found-by", "reported-and-tested-by",
                   "suggested-by", "tested-by")
TRAILER_RE = re.compile(r"^\s*([A-Za-z-]+-by):\s*(.+?)\s*$")
SHA_RE = re.compile(r"/c/([0-9a-f]{40})\b")
# Commits older than this cannot credit anyone at OpenAI's security team.
DEFAULT_SINCE = "2025-01-01"


def load_terms() -> tuple[list[str], list[str]]:
    """(researcher names, org credit phrases) from keywords.yaml, lowercased.
    Single words ("OpenAI") are skipped: too broad for commit bodies, where
    "OpenAI Codex assisted with ..." is common for non-OpenAI authors."""
    raw = yaml.safe_load(KEYWORDS_PATH.read_text(encoding="utf-8")) or {}
    kws = [str(k).strip() for k in raw.get("keywords") or [] if str(k).strip()]
    phrases = [k.lower() for k in kws if " " in k and "openai" in k.lower()
               or "codex security" in k.lower()]
    names = [k.lower() for k in kws if " " in k and k.lower() not in phrases]
    return names, phrases


def credited_commits(linux: Path, since: str, names: list[str],
                     phrases: list[str]) -> dict[str, dict]:
    """{sha: {"subject", "credit"}} for mainline commits crediting OpenAI."""
    greps = []
    for t in names + phrases:
        greps += ["--grep", t]
    out = subprocess.run(
        ["git", "-C", str(linux), "log", f"--since={since}", "-i", *greps,
         "--format=%H%x1f%an%x1f%s%x1f%B%x1e"],
        capture_output=True, text=True, check=True).stdout
    commits: dict[str, dict] = {}
    for rec in out.split("\x1e"):
        rec = rec.strip("\n")
        if not rec:
            continue
        sha, author, subject, body = rec.split("\x1f", 3)
        credit = []
        lines = body.splitlines()
        for i, line in enumerate(lines):
            low = line.lower()
            m = TRAILER_RE.match(line)
            if m:
                tag, who = m.group(1).lower(), m.group(2)
                if tag not in CREDIT_TRAILERS:
                    continue
                if not any(n in who.lower() for n in names + phrases):
                    continue
                if tag == "signed-off-by" and author.lower() not in who.lower():
                    continue  # a maintainer's sign-off, not the fix author
                credit.append(line.strip())
            elif (any(p in low for p in phrases)
                  or any(f"{n} reported" in low for n in names)):
                # Prose credit ("Bug found and triaged by OpenAI Security
                # Research and\nvalidated by ...", "Kyle Zeng reported that
                # ..."): keep the whole sentence.
                para = [line.strip()]
                for nxt in lines[i + 1:]:
                    if not nxt.strip() or TRAILER_RE.match(nxt):
                        break
                    para.append(nxt.strip())
                credit.append(" ".join(para))
        if credit:
            commits[sha] = {"subject": subject,
                            "credit": " | ".join(dict.fromkeys(credit))}
    return commits


def iter_linux_records(source: Path):
    """Yield every Linux-CNA CVE record from a cvelistV5 checkout or the daily
    snapshot zip."""
    needle = b'"assignerShortName": "Linux"'
    if source.is_dir():
        for path in source.glob("cves/*/*/CVE-*.json"):
            raw = path.read_bytes()
            if needle in raw:
                yield json.loads(raw)
        return
    with zipfile.ZipFile(source) as z:
        for name in z.namelist():
            if not name.endswith(".json") or "CVE-" not in name:
                continue
            raw = z.read(name)
            if needle in raw:
                yield json.loads(raw)


def kernel_matches(source: Path, commits: dict[str, dict]) -> dict[str, tuple[dict, dict]]:
    """{cve_id: (record, commit)} for Linux CVEs fixed by a credited commit."""
    hits: dict[str, tuple[dict, dict]] = {}
    for record in iter_linux_records(source):
        cna = record.get("containers", {}).get("cna", {}) or {}
        for ref in cna.get("references") or []:
            m = SHA_RE.search(ref.get("url", ""))
            if m and m.group(1) in commits:
                hits[record["cveMetadata"]["cveId"]] = (record, commits[m.group(1)])
                break
    return hits


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--linux", type=Path, required=True)
    ap.add_argument("--cves", type=Path, required=True)
    ap.add_argument("--since", default=DEFAULT_SINCE)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--no-nvd", action="store_true",
                    help="skip the NVD CVSS lookup (backfill_cvss.py fills it later)")
    args = ap.parse_args()
    if args.no_nvd:
        scan_cves.fetch_nvd_cvss = lambda _cve: None

    names, phrases = load_terms()
    commits = credited_commits(args.linux, args.since, names, phrases)
    print(f"  {len(commits)} mainline commit(s) credit OpenAI researchers")
    hits = kernel_matches(args.cves, commits)
    print(f"  {len(hits)} of them map to Linux CVE records")

    tracked = {e.get("cve"): e for e in load_cves_yaml()}
    added = filled = 0
    for cve_id in sorted(hits, key=lambda c: (len(c), c)):
        record, commit = hits[cve_id]
        current = tracked.get(cve_id)
        if current is not None:
            if not current.get("credit"):
                print(f"  {cve_id}: tracked, filling empty credit")
                if args.write:
                    current["credit"] = commit["credit"]
                    current["vendor"] = current.get("vendor") or "Linux"
                    current["product"] = current.get("product") or "Linux"
                    write_cve_entry(normalize(current))
                filled += 1
            continue
        print(f"  {cve_id}: NEW  {commit['subject'][:70]}  [{commit['credit'][:80]}]")
        if args.write:
            s = extract_summary(record)
            entry = {k: s[k] for k in ("cve", "ghsa", "date", "vendor", "product",
                                       "cvss", "credit", "status", "cve_link",
                                       "ghsa_link", "notes", "auto_discovered")}
            entry["vendor"] = entry["vendor"] or "Linux"
            entry["product"] = entry["product"] or "Linux"
            entry["credit"] = commit["credit"]
            if not cve_file_path(cve_id).exists():
                write_cve_entry(normalize(entry))
        added += 1
    print(f"Done. {added} new, {filled} credit fill(s)"
          f"{'' if args.write else ' (dry run; pass --write to apply)'}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
