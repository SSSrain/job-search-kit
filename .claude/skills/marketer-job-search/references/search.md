# Finding and scoring jobs

## Search widely
Use several routes; each one misses jobs the others have.
1. **Target companies**: their own careers pages first. An ad there is the best proof it's open.
2. **Company job systems**, by web search:
   `site:boards.greenhouse.io`, `site:job-boards.greenhouse.io`, `site:jobs.lever.co`,
   `site:jobs.ashbyhq.com`, `site:apply.workable.com`, `site:myworkdayjobs.com`, `site:jobs.smartrecruiters.com`
   plus `"<role>" "<city>"`.
3. **LinkedIn and local boards** for the market (`markets.md`).
4. **Agencies and specialist recruiters** in marketing for that city.
5. **Signals before the ad**: a brand opening in the city, new funding, a new marketing head.
   Label these "no open role yet", separate from jobs.

Search each target role under 3-5 titles. "Marketing Manager" is also Brand Manager, Integrated
Marketing Manager, Campaign Manager, Growth Manager. Add seniority and industry variants.

**In the kit folder**, first run `python3 radar/scan.py` (`--hours 168` for the first run). It covers
LinkedIn's public listings and the boards in `boards.txt`. Add web search for the rest.

## Check before you list
- Search summaries are leads, not proof: they often show removed ads as live. Open the page.
- Closed or removed: leave it out. Blocked or not loading: it can go under "Check these yourself", unscored.
- Same job on several sites: keep the company's own link.
- Posting date: prefer the last 14 days; older than 30 can only be "worth applying" if the
  company's own site still lists it, with "check it's live before tailoring anything". Not shown: say so.
- **Is the employer real?** One phrase: legit / small but real / recruiter, client unnamed / suspicious,
  with the evidence. Red flags: any fee to the candidate, contact only by WhatsApp or Telegram, no
  site or named people, pay far above market, passport or bank details before an offer, long unpaid "test" work.
- Skip anything in the profile's hard skips or decisions log.

## When web search comes up thin
Common in the Claude app: many job sites block it. After about 8 searches with fewer than three confirmed
jobs, stop digging. Say so plainly, then:
- give 2-3 exact searches to run on LinkedIn and the local board (title, city, last 14 days);
- ask them to paste any ads they like, as text or screenshots, and score those;
- mention that the Claude Code version of this kit has a scanner that finds more:
  https://github.com/SSSrain/job-search-kit

## Score fit, 0-100
Start from the closest anchor in the profile and adjust. No anchors yet: score from the ad and the profile,
and call it a first guess. Look at:
- the work itself vs what they've really done (most weight);
- level and years; industry and customer type;
- must-haves: language, right to work, tools, location;
- salary vs floor; what they said they want.

A missed hard requirement (language, visa, licence) caps the score at 30, however nice the rest.
Cap at 45 when the ad asks for 3+ years more than they have. Salary not stated: don't change the score;
write "not stated, ask before interviewing". A known contact doesn't change fit,
but moves the role up the list. The score is your judgement, so say "about 70", not "71.5".

## Report
First line: how many you checked, how many are worth it, the best one.

**Worth applying (60+)**, at most 7, best first:
> 1. [Title, Company](link), about 72. Legit (listed retailer). Posted 3 days ago.
>    Fits: <a real fact of theirs that matches the main need>. Gap: <the main one>.
>    Salary: <stated, or "not stated">. Way in: <contact, or "find hiring manager">.

**Stretch (45-59)**, at most 3, one line each.
**Check these yourself**, at most 3: relevant, but you couldn't open the page. Link and what the search showed, no score.
**Skipped**: one line with reasons.

Fewer than three good ones? Say so, don't pad. Suggest what to widen: title, industry, city, remote.
End by asking which to go for, and whether any score feels wrong. Update the anchors from the answer.

## Repeat
Two or three times a week is enough. In Claude Code they can say "schedule /job-radar every weekday at 9am".
