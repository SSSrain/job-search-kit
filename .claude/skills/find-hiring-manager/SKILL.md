---
name: find-hiring-manager
description: Identify the likely hiring manager and recruiter for a specific job from public sources, check the user's network for a referral route, and draft a short note for the user to send. Use for "who's hiring for this", "find the hiring manager", "who should I message", "is there a referral".
---

# Find the hiring manager

A short note to the right person, sent within a day of applying, often gets the CV opened
by a human. A referral is better still.

## Steps

1. **Read the job.** Note the team, the level, "reports to" or "you'll work with" lines, and the
   location. The hiring manager is usually one or two levels above the role
   (Marketing Manager → Head of Marketing / Brand Director of that brand or region).
2. **Check the network first.** If `network.csv` or `referrals.csv` exists, look up the company and its parent
   or sister brands. A contact there is the best route: hand over to `/referral-scout` for the ask.
3. **Search public sources** (web search only, no logins):
   - `site:linkedin.com/in "<Company>" "<likely manager title>" <city>`
   - The company's team or press pages, recent launch press releases and trade press
     (they often quote the brand lead by name).
   - The recruiter: `site:linkedin.com/in "<Company>" "talent acquisition" marketing <city>`.
4. **Rank candidates.** For each person: name, title, profile link, and the evidence that they
   own this team (confidence: high / medium / low). A public listing is not proof they still work
   there; say so when the evidence is old.
5. **Draft the note** (under 300 characters, so it fits a LinkedIn connection request):
   - One line: the role and that you applied (or are about to).
   - One real, specific number from `profile.md` that matches the job's main need.
   - The job link. No "I'm passionate about", no CV attached, no ask for a call.
   Example shape: "Hi <name>, I've applied for the Brand Manager role in your team. I've run
   5 launches a month across email, paid social and creators, which looks close to this brief.
   <link>. Happy to share more if useful."
6. **Hand it over.** Show the candidates and the draft. **Never send** the message or request.
