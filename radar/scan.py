#!/usr/bin/env python3
"""Job radar scanner.

Pulls new roles from LinkedIn's public (logged-out) job search, keeps only
roles at companies listed in companies.txt, drops ones already reported,
fetches each job's description and writes reports/YYYY-MM-DD.json.

The job-radar skill (.claude/skills/job-radar) then reads that JSON plus profile.md,
scores each role for fit and writes a short daily digest.

Usage: python3 radar/scan.py [--hours N]
Default window: 26h on Tue-Fri, 74h on Monday (covers the weekend).
Settings (location, keywords) live in config.json.
"""
import datetime as dt
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # kit root: companies.txt, config.json, profile.md
REPORTS = os.path.join(HERE, "reports")
SEEN = os.path.join(HERE, "seen.json")
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/128.0 Safari/537.36")

DEFAULT_CONFIG = {
    "location": "London, England, United Kingdom",
    "location_ok": r"london|greater london|united kingdom$|remote",
    "keywords": ["marketing", "brand", "product marketing", "go to market",
                 "consumer", "communications", "campaign", "influencer"],
    "max_pages": 8,  # 25 results per page
}

# Titles that are never relevant (seniority or function outside the target corridor).
TITLE_SKIP = re.compile(
    r"\b(intern|internship|graduate|apprentice|chief|vp|vice president|"
    r"svp|evp|director|head of|principal|engineer|developer|scientist|"
    r"recruiter|sales executive|account executive|accountant|legal counsel|"
    r"data analyst|software|designer|consultant|counter|boutique|expert|"
    r"assistant|sales|account manager|partner manager|partner success|"
    r"partner development|client partner|merchandiser|merchandising|"
    r"store|retail associate|skin pro|beauty advisor|finance|operations lead|"
    r"enablement|isv|franchise|cashier|advisor|ambassador|supervisor|field sales)\b", re.I)


def load_config():
    cfg = dict(DEFAULT_CONFIG)
    path = os.path.join(ROOT, "config.json")
    if os.path.exists(path):
        cfg.update(json.load(open(path, encoding="utf-8")))
    return cfg


def fetch(url, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8", "ignore")
        except Exception:
            time.sleep(4 * (i + 1))
    return ""


def load_companies():
    path = os.path.join(ROOT, "companies.txt")
    if not os.path.exists(path):
        path = os.path.join(ROOT, "companies.example.txt")
    entries = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            names = [n.strip() for n in line.split("|") if n.strip()]
            entries.append((names[0], [n.lower() for n in names]))
    return entries


def match_company(company, entries):
    c = company.lower()
    for canon, aliases in entries:
        for a in aliases:
            # word-boundary match so "Meta" doesn't hit "Metaview"
            if re.search(r"(?<![a-z0-9])" + re.escape(a) + r"(?![a-z0-9])", c):
                return canon
    return None


def parse_cards(page):
    out = []
    for c in re.split(r"<li>", page):
        t = re.search(r'base-search-card__title">\s*(.*?)\s*<', c, re.S)
        co = re.search(r'base-search-card__subtitle">.*?>\s*(.*?)\s*<', c, re.S)
        jid = re.search(r"jobs/view/[^\"?]*?-(\d{9,})", c)
        loc = re.search(r'job-search-card__location">\s*(.*?)\s*<', c, re.S)
        if t and co and jid:
            out.append({
                "id": jid.group(1),
                "title": html.unescape(t.group(1)).strip(),
                "company": html.unescape(co.group(1)).strip(),
                "location": html.unescape(loc.group(1)).strip() if loc else "",
            })
    return out


def job_details(jid):
    s = fetch(f"https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/{jid}")
    g = lambda p: (re.search(p, s, re.S).group(1).strip() if re.search(p, s, re.S) else "")
    desc = g(r"show-more-less-html__markup[^>]*>(.*?)</div>")
    desc = re.sub(r"<li>", "\n- ", desc)
    desc = re.sub(r"<br\s*/?>|</p>|</ul>", "\n", desc)
    desc = html.unescape(re.sub(r"<[^>]+>", "", desc))
    desc = re.sub(r"\n\s*\n+", "\n", desc).strip()
    crit = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip()
            for x in re.findall(r"description__job-criteria-text[^>]*>(.*?)</span>", s, re.S)]
    applicants = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "",
                        g(r"num-applicants__caption[^>]*>(.*?)</")))).strip()
    posted = g(r"posted-time-ago__text[^>]*>(.*?)<")
    return {"description": desc[:6000], "criteria": crit,
            "applicants": applicants, "posted": posted}


def main():
    cfg = load_config()
    location_ok = re.compile(cfg["location_ok"], re.I)
    hours = None
    if "--hours" in sys.argv:
        hours = int(sys.argv[sys.argv.index("--hours") + 1])
    if hours is None:
        hours = 74 if dt.date.today().weekday() == 0 else 26
    entries = load_companies()
    seen = set(json.load(open(SEEN))) if os.path.exists(SEEN) else set()

    found = {}
    for kw in cfg["keywords"]:
        for page in range(cfg["max_pages"]):
            q = urllib.parse.urlencode({
                "keywords": kw, "location": cfg["location"],
                "f_TPR": f"r{hours * 3600}", "start": page * 25})
            cards = parse_cards(fetch(
                "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?" + q))
            if not cards:
                break
            for card in cards:
                canon = match_company(card["company"], entries)
                if not canon or card["id"] in seen or card["id"] in found:
                    continue
                if TITLE_SKIP.search(card["title"]):
                    continue
                if card["location"] and not location_ok.search(card["location"]):
                    continue
                card["target_company"] = canon
                card["url"] = f"https://www.linkedin.com/jobs/view/{card['id']}"
                found[card["id"]] = card
            time.sleep(1.5)  # be polite

    jobs = []
    for jid, card in found.items():
        card.update(job_details(jid))
        jobs.append(card)
        time.sleep(2.5)

    os.makedirs(REPORTS, exist_ok=True)
    today = dt.date.today().isoformat()
    out = os.path.join(REPORTS, f"{today}.json")
    json.dump({"date": today, "window_hours": hours, "jobs": jobs},
              open(out, "w"), ensure_ascii=False, indent=1)
    json.dump(sorted(seen | set(found)), open(SEEN, "w"))
    print(f"{len(jobs)} new roles at target companies -> {out}")
    for j in jobs:
        print(f"- {j['title']} | {j['company']} | {j['url']}")


if __name__ == "__main__":
    main()
