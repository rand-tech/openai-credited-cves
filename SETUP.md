# OpenAI CVE Tracker — Setup & Operation

End-to-end automation for tracking CVEs that credit OpenAI, OpenAI researchers, or known OpenAI collaborators, using only GitHub Actions (no external infrastructure).

---

## What this does

1. **Every 2 hours**, scans the official CVE feed (`CVEProject/cvelistV5`) for any new or updated CVE record that mentions a keyword you care about (OpenAI, researcher names, credit phrases, etc.).
2. For each match, opens a **Pull Request** that adds a structured YAML entry to `cves.yaml` and regenerates `README.md`.
3. You **merge** the PR to publish the entry, or **close** it to mark the CVE as "reviewed and skipped" forever.
4. You can also edit `cves.yaml` directly (or add/remove keywords in `keywords.yaml`) — README re-renders automatically.

The scanner uses `cves/deltaLog.json` (a 30-day history), so even multi-day outages catch up cleanly with no missed CVEs.

---

## File layout

Drop everything from this bundle into your repo, preserving paths exactly:

```
your-repo/
├── cves.yaml                                    # source-of-truth data (seeded with 99 OpenAI-credited CVEs)
├── keywords.yaml                                # what to look for (edit anytime)
├── state/
│   └── seen.json                                # bookkeeping (auto-maintained)
└── .github/
    ├── workflows/
    │   ├── scan-cves.yml                        # scheduled scanner
    │   └── render-readme.yml                    # README regenerator
    └── scripts/
        ├── scan_cves.py                         # the scanner
        ├── render_readme.py                     # YAML → README
        └── migrate_readme.py                    # one-shot README → YAML (already run)
```

Your existing `README.md` stays in place. The first time `render-readme.yml` runs, it will regenerate the README from `cves.yaml` and overwrite it. The content will be identical except for some minor whitespace normalization.

---

## Deployment (10 minutes)

### 1. Add the files to your repo

Either commit them via git, or upload them through the GitHub web UI. Make sure paths match the layout above.

### 2. Enable workflow permissions

GitHub Actions need permission to create branches, open PRs, and commit. In your repo:

**Settings → Actions → General → Workflow permissions**
- Select **"Read and write permissions"**
- Check **"Allow GitHub Actions to create and approve pull requests"**
- Click **Save**

### 3. (Optional) Create a label

The scanner labels its PRs `cve-candidate`. Create the label so filtering works nicely:

**Issues → Labels → New label** → name: `cve-candidate`, any color.

(If you skip this, the scanner falls back to creating PRs without the label — still works.)

### 4. Verify the renderer first

In the **Actions** tab, find **"Render README from cves.yaml"** and click **Run workflow**.

This regenerates `README.md` from the pre-seeded `cves.yaml`. Open the resulting commit and confirm the README looks right. If something's off, fix it before the scanner starts opening PRs.

### 5. Run the scanner

In the **Actions** tab, find **"Scan cvelistV5 and GHSAs for OpenAI-mentioned vulnerabilities"** and click **Run workflow**.

The first run only processes the most-recent batch (typically 3-15 CVEs, ~5 seconds). It will:
- Update `state/seen.json` with the timestamp
- Open a PR if it finds any matches (unlikely on first run unless one of those few CVEs happens to mention OpenAI)

After that, it runs automatically every 2 hours.

---

## Daily operation

### When the scanner finds a match
High-confidence matches are **merged automatically**: "OpenAI" / "Codex Security" in the record's credits, or an org-specific credit phrase such as "in collaboration with OpenAI" anywhere. Everything else stays open for review: a bare "OpenAI" in a description or product name is usually an app that calls the OpenAI API, and a researcher name alone may predate their time at OpenAI or merely mention them. GHSA enrichment and CVE-assignment PRs only touch already-accepted entries and are always merged. If a PR can't be created, the CVE/GHSA is kept in `pending_cve_ids` / `pending_ghsa_ids` in `state/seen.json` and retried every run.

A PR titled `[candidate] CVE-XXXX-XXXX — keyword match` appears in your repo. The PR body shows:
- Which keywords matched in which fields (e.g. "credits: openai, kyle zeng")
- Vendor, product, date, CVSS (if available)
- The full credit string from the record
- The description
- Links to CVE.org, NVD, and the raw record

**To accept:** click **Merge**. The entry lands in `cves.yaml`. The `render-readme.yml` workflow regenerates `README.md` and commits it within a minute.

**To reject:** click **Close**. The CVE is recorded in `state/seen.json` and won't be proposed again.

**To tweak before merging:** edit `cves.yaml` directly in the PR's "Files changed" tab (CVSS, vendor name, notes, etc.), commit on the branch, then merge.

### Adding a CVE you found independently
Edit `cves.yaml` directly. Two ways:

**On github.com:** open the file → pencil icon ✏️ → paste a new entry at the top → commit (directly to main, or via PR).

**Locally:**
```bash
git pull
$EDITOR cves.yaml          # add an entry, copy the format from an existing one
git add cves.yaml
git commit -m "add CVE-XXXX-XXXX (manual)"
git push
```

Either way, the `render-readme.yml` workflow fires automatically and updates `README.md`. You don't touch README directly.

Entry format:
```yaml
- cve: CVE-2026-XXXXX
  date: 2026-01-15           # or null for reserved
  vendor: Vendor Name
  product: Product Name
  cvss: 9.8                  # or null if unknown
  credit: >-
    Researcher Name of OpenAI
  status: published          # published | reserved
  cve_link: null             # optional override URL for the CVE column
  notes: null                # e.g. "NOT IN CVE TABLE"
  auto_discovered: false
```

### Editing the keyword list
Open `keywords.yaml` on github.com, edit, commit. The next scheduled scan uses the new list. No deploy step needed.

The current list includes OpenAI, four credit phrases ("OpenAI Security Research", "Codex Security", "in collaboration with OpenAI", "in partnership with OpenAI"), 12 researcher names, and the `kylebot` handle used in Chrome credits. Add more whenever you discover a new researcher who should trigger the alarm.

Do not add the `openai.com` email domain: `scan_lore.py` treats it as a domain and would open an issue for every ordinary kernel/git patch signed off by an OpenAI engineer. Add the researcher's name instead.

### Daily snapshot audit (and Linux kernel credits)
`.github/workflows/audit-snapshot.yml` runs daily at 03:41 UTC (or via **Run workflow**). It used to run monthly, which let a stalled delta scanner hide misses for weeks; the full pass costs a few minutes. It downloads the full cvelistV5 snapshot, searches every record for the keywords, and queues any match that isn't in `cves/`, `seen_cve_ids`, `pending_cve_ids` or `state/audit_baseline.json` into `pending_cve_ids`, then starts the scanner. Missed CVEs then get auto-merged or a review PR like any other hit. The baseline lists historical matches that were excluded when `cves/` was seeded; regenerate it with `AUDIT_WRITE_BASELINE=1 python .github/scripts/audit_snapshot.py <cves.zip>`.

The same workflow also runs `scan_kernel_git.py`. The Linux CNA strips credits from its CVE records, but every Linux record lists the fixing commits (`git.kernel.org/stable/c/<sha>`), including the mainline sha. The script walks a blobless, messages-only clone of `torvalds/linux` (commits since 2025), keeps commits whose trailers (`Reported-by:`, the author's own `Signed-off-by:`, `Co-developed-by:`, ...) or body credit a researcher or org phrase from `keywords.yaml`, and joins them to Linux CNA records on the exact commit sha. Reviewed-by, Acked-by and AI-assist trailers (`Assisted-by: OpenAI Codex`) never count. Matches are committed straight to `cves/`, and an empty `credit` on an already-tracked Linux entry is filled in. To run it locally:

```bash
python .github/scripts/scan_kernel_git.py --linux <linux clone> --cves <cvelistV5 dir or snapshot zip> [--write]
```

Without `--write` it only prints what it would add; `--no-nvd` skips the NVD CVSS lookup.

### Vendor advisories (Chrome, Microsoft)
Chrome and Microsoft publish CVE records with no `credits`, so the cvelistV5 scan can never see an OpenAI credit for them. `scan-cves.yml` therefore also runs:

- `scan_chrome_releases.py` reads the Chrome Releases blog feed (posts matching "OpenAI" plus the newest posts) and parses each "Security Fixes and Rewards" line (`[bug] Severity CVE-...: title. Reported by ... on date`). Fixes whose "Reported by" credit matches `keywords.yaml` (or the `kylebot` / `amyb` handles) are written to `cves/`. `--max-results N` sets how many posts to read (default 50).
- `scan_msrc.py` reads the newest monthly CVRF documents from the MSRC Security Update Guide API (no key needed) and writes every CVE whose acknowledgements match `keywords.yaml`. `--months N` sets how many monthly documents to read (default 3).

Both pass `--write` in CI, write high-confidence matches directly (the credit itself names OpenAI or a listed researcher), and no-op with a warning when their source is unreachable. CVSS is filled later by `backfill_cvss.py`.

### Changing the schedule
Edit `.github/workflows/scan-cves.yml`. The cron line is:

```yaml
- cron: "17 */2 * * *"   # every 2 hours at :17
```

Common alternatives:
- Hourly: `"17 * * * *"`
- Every 30 min: `"*/30 * * * *"` (fine, the script is cheap)
- Daily 8am UTC: `"0 8 * * *"`

---

## Backfill on first deploy

By default, the first scanner run only processes the most-recent batch (~3-15 CVEs). If you want to backfill more history on the first run — say, the past 24 hours — set the `FIRST_RUN_BATCHES` environment variable.

To do this once, edit `.github/workflows/scan-cves.yml` and temporarily add it under the scanner step:

```yaml
- name: Run scanner
  env:
    GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
    GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
    GITHUB_REPOSITORY: ${{ github.repository }}
    FIRST_RUN_BATCHES: "100"     # ← add this; remove after first run
  run: python .github/scripts/scan_cves.py
```

Each batch is one cvelistV5 commit, ~3-30 CVEs. `100` batches typically covers ~6-12 hours of activity. Remove the variable after the first run completes so subsequent runs use the resume-from-state behavior.

---

## Troubleshooting

### "The scanner ran but no PR was opened, even though I expected one"
Check the Actions log. Common reasons:
- The CVE record genuinely has no keyword in its JSON (this is the Linux-kernel / Ghost-CMS scenario discussed earlier — those credits live outside cvelistV5).
- The CVE is already in `cves.yaml` (it's skipped silently as "already curated").
- A PR was already opened previously and closed; the CVE is now in `state/seen.json`.

### "I closed a PR and now I want it back"
Edit `state/seen.json` and remove the CVE ID from `seen_cve_ids`. Then run the scanner manually (set `FIRST_RUN_BATCHES` high if needed, or re-set `last_fetch_timestamp` to `null` to redo from scratch).

### "The README looks wrong / I want to change the prose around the table"
The renderer uses a built-in default template. To override, create `.github/templates/README.template.md` containing your preferred prose with these two markers somewhere in it:

```
<!-- BEGIN_CVE_TABLE -->
<!-- END_CVE_TABLE -->
```

The renderer replaces everything between the markers with the generated table. Use `{count}` anywhere in the template to inject the current entry count.

### "I want to re-migrate from the current README"
Don't — `cves.yaml` is now the source of truth. If you really need to, the migration script is in `.github/scripts/migrate_readme.py` and can be re-run, but it'll overwrite any structured edits you've made.

### "I'm getting Linux kernel CVEs missed"
The Linux CNA leaves credits out of cvelistV5, so the delta scanner cannot see them. `scan_kernel_git.py` (run daily by `audit-snapshot.yml`) covers this by joining fix-commit trailers to Linux CNA records on the commit sha. If a kernel CVE is still missed, check that the credited name is in `keywords.yaml` and that the CVE record references the mainline fix commit; then run the script locally (see "Daily snapshot audit") without `--write` to see what it matches.

---

## Known coverage gaps (recap)

The scanner sees only what's in the cvelistV5 record JSON. It will catch:
- Anything where the CNA put credit info in the record (most vendors)
- Anything mentioning OpenAI / known researchers / credit phrases in description, references, etc.

Separate scanners cover sources whose CVE records carry no credits:
- Linux kernel CVEs: `scan_kernel_git.py` (fix-commit trailers joined on the commit sha)
- Chrome: `scan_chrome_releases.py` (Chrome Releases blog)
- Microsoft: `scan_msrc.py` (MSRC Security Update Guide acknowledgements)

It will miss:
- Apple CVEs (credits live only in Apple's security notes on support.apple.com; add them by hand)
- Other vendors whose credits exist only outside the CVE record
- Vendor advisories not yet assigned a CVE
- GHSA advisories that haven't been pushed upstream to MITRE

For these, manual addition via `cves.yaml` edit (see above) remains the fallback.
