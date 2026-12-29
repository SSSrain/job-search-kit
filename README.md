# Job Search Kit for marketers

**An AI job-search partner for marketers, in any city.** It interviews you first (where you're looking,
what you do, what you want next, your deal-breakers), reads your CV, finds open roles, scores your fit,
and helps you apply: tailored CV, referral ask, hiring-manager note, interview prep.

## Pick your version

| | **Claude app** (no code) | **Claude Code** (full kit) |
|---|---|---|
| Best for | CV review, scoring jobs you paste, applications, interview prep | Finding jobs, every day |
| You get | Interview, CV review, a light web search for jobs, scoring, CV and letter drafts, interview prep | All of that, plus the LinkedIn and company-board scanner, a daily 9am digest and a referral pipeline |
| Install | Upload one zip | Download one zip, open the folder |

### Claude Code (recommended, no coding)
You need the Claude desktop app and a plan that includes Claude Code.

1. Download [`job-search-kit-claude-code.zip`](https://github.com/SSSrain/job-search-kit/raw/main/dist/job-search-kit-claude-code.zip) and double-click to unzip it.
2. Open the Claude app on your computer and go to the **Code** tab.
3. Choose the `job-search-kit` folder.
4. Attach your CV and write: *"Help me find a marketing job in Dubai"* (or your city).

It interviews you and sets everything up. If it asks permission to run something, that's the job search.
Then say *"schedule /job-radar every weekday at 9am"* to get new jobs every morning.

### Claude app
1. Download [`marketer-job-search.zip`](https://github.com/SSSrain/job-search-kit/raw/main/dist/marketer-job-search.zip). Don't unzip it.
2. In Claude, turn on **Settings > Capabilities > Code execution and file creation**.
3. Open **Plugins > Add > Upload plugin** and choose the zip. If your sidebar shows **Customize** instead:
   **Customize > Skills > + > Create skill > Upload a skill**.
4. Start a new chat, attach your CV and write: *"Help me find a marketing job."*

It will ask where you're looking and go from there. Save the `profile.md` it gives you in a Project, so
the next chat remembers you.

## Why it exists

I'm a marketing manager, not an engineer. I built this for my own search in London because job
hunting turned into a funnel problem: too many listings, too little signal, and a cold application
converts at a few percent. So I treated it like any other funnel: automate the top, and spend human
time only where conversion is likely.

## What it does

| Command | What happens |
|---|---|
| `/marketer-job-search` | **Start here.** Interviews you, reviews your CV, sets up your search for your city and roles, and guides you from first shortlist to interview. |
| `/job-radar` | Scans your target companies for roles posted since yesterday, scores each 0-100 against your real experience, flags anyone in your network there, and writes a 2-minute digest. Can run every weekday at 9am. |
| `/tailor-cv <job>` | Turns the job description into the screening rubric, maps every requirement to your true evidence, asks you about gaps instead of inventing, and writes a one-page CV with the exact title and keywords. Then checks the PDF the way an ATS parses it. |
| `/referral-scout <list or job>` | Turns public referral lists (community spreadsheets where employees offer to refer) into a clean pipeline: deduplicated, conflicts flagged, each person's restrictions kept. Matches them to your roles, drafts the ask, and logs who you contacted so you never double-message. |
| `/find-hiring-manager <job>` | Checks your network for a referral route, finds the likely hiring manager and recruiter from public sources, and drafts a note under 300 characters. You send it, not the bot. |

## How it works

```mermaid
flowchart LR
    I["/marketer-job-search<br/>interview + CV review"] --> P
    P[profile.md<br/>your real experience] --> R
    C[companies.txt<br/>who you want to work for] --> S[radar/scan.py<br/>LinkedIn + company job boards]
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

## Set up from the terminal

Prefer git? You need [Claude Code](https://claude.com/claude-code) and Python 3.

```bash
git clone https://github.com/SSSrain/job-search-kit && cd job-search-kit
claude
```

Put your CV in `cv/` and run `/marketer-job-search`. It interviews you and writes `profile.md`,
`config.json` and `companies.txt` for you. Prefer to do it by hand? Copy the `*.example.*` files and drop
".example" from the name. For Dubai, start from `config.dubai.example.json`.

Then try `/job-radar`, and ask *"schedule /job-radar every weekday at 9am"*.

## Your data stays yours

`profile.md`, `config.json`, `companies.txt`, `boards.txt`, `network.csv`, `referrals.csv`, your CVs, reports and
applications are all git-ignored, so they don't end up on GitHub. They are only read by Claude Code on your machine,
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
- Built for marketers. The city, keywords and title filter are all in `config.json`; without one, it searches London.
- **The Claude app version finds far fewer jobs.** Many job sites block web search, so in testing most ads couldn't
  be opened. It works best when you paste ads you've found and let it score them and prepare the application.
  For finding jobs, use the Claude Code version.

---

Built by [Sofya Sinkina](https://www.linkedin.com/in/sofya-sinkina), marketing manager in London,
with Claude Code. MIT licence. Issues and ideas welcome.
