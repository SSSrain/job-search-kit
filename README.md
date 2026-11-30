# Job Search Kit for marketers

**An AI job-search assistant you download as a folder.** Open it in Claude Code, describe yourself
once, and it finds new roles at the companies you want, scores your fit, finds someone who can
refer you, tailors your CV to pass screening, and tells you who the hiring manager probably is.

I'm a marketing manager, not an engineer. I built this for my own search in London because job
hunting turned into a funnel problem: too many listings, too little signal, and a cold application
converts at a few percent. So I treated it like any other funnel: automate the top, and spend human
time only where conversion is likely.

## What it does

| Command | What happens |
|---|---|
| `/job-radar` | Scans your target companies for roles posted since yesterday, scores each 0-100 against your real experience, flags anyone in your network there, and writes a 2-minute digest. Can run every weekday at 9am. |
| `/tailor-cv <job>` | Turns the job description into the screening rubric, maps every requirement to your true evidence, asks you about gaps instead of inventing, and writes a one-page CV with the exact title and keywords. Then checks the PDF the way an ATS parses it. |
| `/referral-scout <list or job>` | Turns public referral lists (community spreadsheets where employees offer to refer) into a clean pipeline: deduplicated, conflicts flagged, each person's restrictions kept. Matches them to your roles, drafts the ask, and logs who you contacted so you never double-message. |
| `/find-hiring-manager <job>` | Checks your network for a referral route, finds the likely hiring manager and recruiter from public sources, and drafts a note under 300 characters. You send it, not the bot. |

## How it works

```mermaid
flowchart LR
    P[profile.md<br/>your real experience] --> R
    C[companies.txt<br/>who you want to work for] --> S[radar/scan.py<br/>LinkedIn public jobs]
    S --> R["/job-radar<br/>score 0-100"]
    N[network.csv + referrals.csv<br/>people who can refer you] --> R
    R --> D[Daily digest]
    D --> F["/referral-scout<br/>referral ask"]
    D --> T["/tailor-cv<br/>rubric → CV → ATS check"]
    D --> H["/find-hiring-manager<br/>referral or HM note"]
```

## Results from my own search

| | |
|---|---|
| Running since | 16 Oct 2026, every weekday at 09:00 |
| Companies watched | ~280 (luxury, beauty, big tech, AI, consumer apps, big UK consumer brands) |
| New roles screened | 760 across 36 morning runs |
| My time per morning | about 2 minutes reading one digest, instead of an hour of searching |

What I learned about screening, with my own numbers, is in the [ATS playbook](playbook/ats-playbook.md).
Short version: the robot rarely eats your CV. People, AI rankings and form questions do the filtering,
and a referral or a note to the hiring manager beats another cold application.

**Referrals were the turning point.** I found four public referral lists and turned them into one
table: 355 rows, which is far fewer real people once duplicates, stale entries and
"engineering only" restrictions are removed. Treating it as a pipeline (verify, ask one person per
role, log everything) gave me my strongest interview process, where cold applications to the same
kind of company had stayed silent.

## Set up (10 minutes)

You need [Claude Code](https://claude.com/claude-code) and Python 3.

```bash
git clone https://github.com/SSSrain/job-search-kit && cd job-search-kit
cp profile.example.md profile.md          # who you are, what you want, what to skip
cp companies.example.txt companies.txt    # your target employers
cp network.example.csv network.csv        # optional: people you know
cp referrals.example.csv referrals.csv    # optional: or let /referral-scout build it
cp config.example.json config.json        # optional: city and keywords
claude
```

Or just open the folder in Claude Code and say *"help me set up this kit"*: it will interview
you and fill in `profile.md`. Put your master CV in `cv/`.

Then try `/job-radar`, and ask *"schedule /job-radar every weekday at 9am"*.

## Your data stays yours

`profile.md`, `companies.txt`, `network.csv`, `referrals.csv`, your CVs, reports and applications are all
git-ignored, so they never end up on GitHub. They are only read by Claude Code on your machine,
like any other file you work on with it. The assistant never
applies, emails or messages anyone: it drafts, you send.

## What I learned building it

- **Anchors beat rubrics.** "Score 0-100" gave random numbers. "This role was a 75, that one a 45"
  made scores consistent overnight. Put 4-5 real examples in `profile.md`.
- **The skip list is the product.** Most of the value is in what you never have to read.
- **Say why, not just how much.** "Fits because X, main gap is Y" tells you in 10 seconds whether
  to tailor a CV or move on.
- **A list is not a referral.** Half the value of `/referral-scout` is the cleaning: who's still there,
  who only refers engineers, who you already asked.
- **No invention, ever.** Every CV line will be questioned in the interview. The kit asks you about
  gaps instead of papering over them.

## Limits

- The scanner reads LinkedIn's public, logged-out job pages at a low, polite rate for personal use.
  Check LinkedIn's terms before running it at any larger scale. If LinkedIn changes its pages,
  `radar/scan.py` may need a fix.
- Defaults are tuned for marketing roles in London. Change the city and keywords in `config.json`
  and the title filter in `radar/scan.py` for other fields.

---

Built by [Sofya Sinkina](https://www.linkedin.com/in/sofya-sinkina), marketing manager in London,
with Claude Code. MIT licence. Issues and ideas welcome.
