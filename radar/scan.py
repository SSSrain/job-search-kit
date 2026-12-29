#!/usr/bin/env python3
"""Job radar scanner.

Pulls new roles from LinkedIn's public (logged-out) job search, plus any company
job boards listed in boards.txt (Greenhouse, Lever, Ashby public APIs). Keeps roles at
companies in companies.txt, or at any company if "any_company" is true in config.json.
Drops ones already reported and writes reports/YYYY-MM-DD.json.

The job-radar skill (.claude/skills/job-radar) then reads that JSON plus profile.md,
scores each role for fit and writes a short daily digest.

Usage: python3 radar/scan.py [--hours N]
Default window: 26h on Tue-Fri, 74h on Monday (covers the weekend).
Settings live in config.json: location, location_ok, keywords, max_pages, any_company,
max_jobs, title_skip (replaces the default skip list), title_keep (exceptions to it).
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
    "any_company": False,  # True: don't limit LinkedIn results to companies.txt
    "max_jobs": 60,  # most LinkedIn descriptions to fetch per run; the rest wait for the next run
    "title_skip": "",
    "title_keep": "",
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


def title_ok(title, cfg):
    if cfg["title_keep"] and re.search(cfg["title_keep"], title, re.I):
        return True
    skip = re.compile(cfg["title_skip"], re.I) if cfg["title_skip"] else TITLE_SKIP
    return not skip.search(title)


def plain(markup):
    text = re.sub(r"<li[^>]*>", "\n- ", html.unescape(markup or ""))
    text = re.sub(r"<br\s*/?>|</p>|</ul>|</div>", "\n", text)
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    return re.sub(r"\n\s*\n+", "\n", text).strip()


def board_jobs(system, name):
    """All open roles on one company job board, in one common shape."""
    urls = {
        "greenhouse": f"https://boards-api.greenhouse.io/v1/boards/{name}/jobs?content=true",
        "lever": f"https://api.lever.co/v0/postings/{name}?mode=json",
        "ashby": f"https://api.ashbyhq.com/posting-api/job-board/{name}",
    }
    if system not in urls:
        raise ValueError(f"unknown system '{system}'")
    data = json.loads(fetch(urls[system]) or "null")
    if data is None:
        raise ValueError("board not found or not reachable")
    if system == "greenhouse":
        return [{"id": j["id"], "title": j["title"], "url": j["absolute_url"],
                 "location": (j.get("location") or {}).get("name") or "",
                 "description": plain(j.get("content")),
                 "posted": j.get("first_published") or j.get("updated_at") or ""}
                for j in data["jobs"]]
    if system == "lever":
        return [{"id": j["id"], "title": j["text"], "url": j["hostedUrl"],
                 "location": "; ".join((j.get("categories") or {}).get("allLocations")
                                       or [(j.get("categories") or {}).get("location") or ""]),
                 "description": "\n".join([j.get("descriptionPlain") or ""] + [
                     x.get("text", "") + "\n" + plain(x.get("content")) for x in j.get("lists") or []]),
                 "posted": dt.datetime.fromtimestamp(j["createdAt"] / 1000).date().isoformat()
                           if j.get("createdAt") else ""}
                for j in data]
    return [{"id": j["id"], "title": j["title"], "url": j["jobUrl"],
             "location": "; ".join([j.get("location") or ""] + [
                 x.get("location") or "" for x in j.get("secondaryLocations") or []]),
             "description": j.get("descriptionPlain") or "",
             "posted": j.get("publishedAt") or ""}
            for j in data["jobs"]]


def board_location_ok(location, location_ok):
    """'Remote' alone counts; 'Remote in the US' doesn't, unless location_ok names that place."""
    rest = re.sub(r"\b(remote|hybrid|anywhere|worldwide|global)\b", " ", location, flags=re.I)
    return not re.search(r"\w", rest) or any(
        location_ok.search(part.strip()) for part in re.split(r"[;,]", rest) if part.strip())


def scan_boards(cfg, location_ok, seen):
    """New matching roles from boards.txt. Not limited by date: 'seen' removes repeats."""
    path = os.path.join(ROOT, "boards.txt")
    if not os.path.exists(path):
        return []
    # any word from the keywords, e.g. "brand manager" -> brand (generic words dropped)
    generic = {"manager", "senior", "lead", "specialist", "executive", "head", "of", "to", "go", "and", "product"}
    words = {w for k in cfg["keywords"] for w in re.findall(r"\w+", k.lower())} - generic
    title_match = re.compile(r"\b(" + "|".join(map(re.escape, sorted(words))) + r")", re.I) if words else None
    out = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [x.strip() for x in line.split("|")]
        if len(parts) < 2:
            print(f"! boards.txt: can't read line: {line}")
            continue
        system, name, company = parts[0].lower(), parts[1], parts[-1]
        try:
            jobs = board_jobs(system, name)
        except Exception as e:
            print(f"! {company} ({system}): skipped, {e}")
            continue
        if not jobs:
            print(f"! {company} ({system}): the board is empty, they may have moved to another system")
        for j in jobs:
            j["id"] = f"{system}:{j['id']}"
            if j["id"] in seen or not title_ok(j["title"], cfg):
                continue
            if title_match and not title_match.search(j["title"]):
                continue
            if not board_location_ok(j["location"], location_ok):
                continue
            j.update(company=company, target_company=company, source=system,
                     description=j["description"][:6000])
            out.append(j)
        time.sleep(1)
    return out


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
    linkedin_answered = False
    for kw in cfg["keywords"]:
        for page in range(cfg["max_pages"]):
            q = urllib.parse.urlencode({
                "keywords": kw, "location": cfg["location"],
                "f_TPR": f"r{hours * 3600}", "start": page * 25})
            cards = parse_cards(fetch(
                "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?" + q))
            if not cards:
                break
            linkedin_answered = True
            for card in cards:
                canon = match_company(card["company"], entries)
                if not (canon or cfg["any_company"]) or card["id"] in seen or card["id"] in found:
                    continue
                if not title_ok(card["title"], cfg):
                    continue
                if card["location"] and not location_ok.search(card["location"]):
                    continue
                card["target_company"] = canon  # None: not on the target list
                card["source"] = "linkedin"
                card["url"] = f"https://www.linkedin.com/jobs/view/{card['id']}"
                found[card["id"]] = card
            time.sleep(1.5)  # be polite

    # target companies first, then the rest, up to max_jobs
    picked = sorted(found.items(), key=lambda kv: kv[1]["target_company"] is None)
    waiting = len(picked) - cfg["max_jobs"]
    picked = picked[:cfg["max_jobs"]]
    jobs = scan_boards(cfg, location_ok, seen)
    for jid, card in picked:
        card.update(job_details(jid))
        jobs.append(card)
        time.sleep(2.5)

    os.makedirs(REPORTS, exist_ok=True)
    today = dt.date.today().isoformat()
    out = os.path.join(REPORTS, f"{today}.json")
    earlier = json.load(open(out, encoding="utf-8"))["jobs"] if os.path.exists(out) else []
    json.dump({"date": today, "window_hours": hours, "jobs": earlier + jobs},
              open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(sorted(seen | {j["id"] for j in jobs}), open(SEEN, "w"))
    print(f"{len(jobs)} new roles -> {out}")
    if not linkedin_answered:
        print("! LinkedIn returned nothing at all: it may be blocking, or the location name is wrong.")
    if waiting > 0:
        print(f"! {waiting} more roles found but not fetched (max_jobs). Run again to get them.")
    for j in jobs:
        print(f"- {j['title']} | {j['company']} | {j['url']}")


if __name__ == "__main__":
    main()
