# The interview

Goal: enough to start searching after two or three messages, then a fuller picture. It should feel like
a chat with a friend in marketing, not a form.

## How to ask
- Open with one friendly line on what will happen, then ask for the CV: upload, paste, or a
  LinkedIn profile saved as PDF. No CV? Build the facts through questions.
- Read the CV **before** asking anything else. Never ask what it already answers; confirm instead:
  "Looks like about five years, mostly beauty. Right?"
- Ask 2-3 questions per message, in rounds. Offer examples to pick from. If there is a tool
  for multiple-choice questions, use it.
- React to answers and follow the interesting thread. "I don't know" is a fine answer: suggest
  a default and move on.
- If they want to skip ahead, search with what you have and state your assumptions.

## Quick start (before the first search)
Rounds 1 and 2, spread over two or three messages. Then save a first `profile.md`, give a short CV review
and search. Rounds 3-5 and calibration come after the first shortlist, when real jobs make them easier.

## Round 1: where and what
- Which city or country? Open to others, to remote, to relocating?
- What kind of marketing do you do most days, and what do you **want** to do next? Offer:
  brand, product marketing, growth/performance, CRM/lifecycle, social/content,
  influencer/creator, PR/comms, events/partnerships, e-commerce, generalist marketing manager.
- What level now, and what level next? Do you manage people?

## Round 2: deal-breakers
- Lowest salary you'd accept (monthly or yearly, gross or net, base or package)?
- Right to work there: citizen, own visa, or needs sponsorship? Any date it runs out?
- Office, hybrid or remote? Notice period? Languages, and how well?
- Is the search confidential? If yes: "Which companies belong to your employer's group?"
- Anything you refuse: industries, agencies, types of work?

## Round 3: taste
- 5-10 companies you'd love to work for. Stuck? Ask which brands they buy or envy, then suggest
  similar employers with a team in that city.
- Big name or startup? Industries you love?
- What do you never want to do again?

## Round 4: the hidden wins
CVs undersell people. Ask 3-5 questions **based on their CV**, such as:
- "You ran launches at X. How many, and what happened to sales, sign-ups or traffic?"
- "What did you change that people still use?"
- "What budget, how many markets, how many creators or partners?"
- "Any side project, community or AI workflow that isn't on the CV?"
No number? Help them find an honest one (before/after, volume, time saved), or keep it without one.

## Round 5: search so far
- How long, roughly how many applications, how many replies?
- Where does it stall? No replies: targeting, CV or channel. Calls but no next round: pitch.
  Final rounds but no offer: cases or level. Put effort there first.
- Who do you know at companies you'd like? Friends and ex-colleagues count.

## Calibrate
Show 4-5 short job examples (a dream, a solid one, a stretch, a "right company, wrong job") and ask
for a gut score out of 100 and why. These anchors make later scoring match their taste.
Label them as examples, not live jobs.

## Save the profile
Write `profile.md` with this shape, show a short summary, and ask what's wrong:

```
# Candidate profile
## Who I am          city, right to work, languages, notice, confidentiality
## Salary            floor and target, currency, period, base or package
## Experience        per company: role, dates, scope, results (facts only)
## Hidden wins       confirmed facts missing from the CV
## Target roles      first choice; acceptable but not a dream
## Target companies  by group
## Hard skips        levels, functions, industries, companies
## Scoring anchors   example role = score, why
## Search so far     applications, replies, where it stalls, contacts by company
## Decisions log     date, job, applied / skipped / rejected
```

In the kit folder, also write:
- `config.json`: `location` as LinkedIn writes it ("Dubai, United Arab Emirates"), `location_ok` as a
  regex (`"dubai|united arab emirates$|\\bmena\\b|\\bemea\\b|remote"`), `keywords` from the target roles, `any_company: true`
  if they want jobs beyond their list, and `title_skip` / `title_keep` if the defaults hide
  roles they want (someone ready for "Head of" needs `"title_keep": "head of"`).
- `companies.txt`: their targets plus similar employers they approved, aliases after `|`.
- `boards.txt` (optional): see `boards.example.txt`.
- `network.csv`: people they named.
