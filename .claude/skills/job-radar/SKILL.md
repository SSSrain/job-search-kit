---
name: job-radar
description: Scan the user's target companies for new roles posted in the last day, score each one for fit against profile.md, and write a short daily digest. Use for "run the radar", "any new jobs?", "what should I apply to today", or as a scheduled weekday task.
---

# Job radar

1. Run the scanner from the kit root:
   `python3 radar/scan.py` (add `--hours 72` to look further back).
   It writes `radar/reports/<today>.json` with full descriptions of new roles at companies
   in `companies.txt` (or at any company, if `any_company` is true in `config.json`) and on the job
   boards in `boards.txt`, skipping anything reported before. Lines starting with `!` are warnings: tell the user. On Monday it covers the weekend.
   If it finds 0 roles, still write the digest (step 4).
2. Read `profile.md`. Use only facts from it.
3. For each role, read the description and score fit 0-100 against the anchors in `profile.md`.
   Note: required years, seniority, salary if stated, office days, applicant count, and any
   conflict with the hard skips. Do a quick legit / suspicious check on the employer.
   If `network.csv` or `referrals.csv` exists, look the company up (and its parent or sister brands) and note
   any contact. A role with a referral route moves up the list: referrals convert far better
   than cold applications.
4. Write the digest, in the user's language, in exactly this shape:
   - First line: how many new roles, and the single best one in a few words.
   - **Worth applying** (55+): numbered list. `[Title, Company](url)`, "about N/100", then two
     short sentences: why it fits (with a real fact from the profile), and the main gap.
     Add salary if stated, "200+ applicants" if so, and "contact: <name>" if there is one (say "listed, unverified" for public-list contacts).
   - **Stretch** (40-54): same format, one sentence each.
   - **Skipped** (under 40): one line, each title with a 3-5 word reason.
   - Last line, if anything is worth applying: suggest `/referral-scout` (if there's a contact), `/tailor-cv` and `/find-hiring-manager`
     for the top role.
5. Save the digest to `radar/reports/<today>.md`.
6. If running on a schedule and any role scores 55+, send a push notification naming the best one.

Never apply to anything or contact anyone. If the scanner fails (network error or blocking),
say so in one sentence and stop.

## Make it daily
In Claude Code, ask: "schedule /job-radar every weekday at 9am". The digest is then waiting
for you each morning.
