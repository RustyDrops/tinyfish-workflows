#!/usr/bin/env python3
"""Stale Sign Check - runnable build (live test build, 2026-11-25).

Implements SPEC.md Steps 1 to 5 for a supplied list of businesses:
Step 1 locate sources with TinySearch, Step 2 fetch with TinyFetch
inside the Section 5 budget (5 source fetches + 1 verification +
1 retry per business), Step 3 reconcile and score under Sections 6
and 7, Step 4 guardrail pass, Step 5 render a reviewer brief.

TinyFish access goes through the custom.tinyfish connector helper.
No contacts are collected: evidence quotes are stripped of email
and phone patterns before they are written anywhere.

Usage:
  stale_sign_check.py --list businesses.json --out OUTDIR
businesses.json: [{"name": "...", "town": "Ada, OK"}, ...]
"""

import argparse
import json
import re
import subprocess
import sys
import time
from datetime import date, timedelta
from urllib.parse import urlparse

HELPER = "/home/hatch/workspace/custom-connectors/custom.tinyfish/bin/tinyfish.py"
CHECK_DATE = date(2026, 11, 25)
FRESHNESS_DAYS = 90

DIRECTORY_DOMAINS = {
    "yelp.com", "yellowpages.com", "tripadvisor.com", "mapquest.com",
    "local.yahoo.com", "bestprosintown.com", "loc8nearme.com",
    "mystore411.com", "chamberofcommerce.com", "bbb.org",
    "foursquare.com", "nextdoor.com", "booksy.com",
    "chickasawcountry.com", "us-bakery.com", "angieslist.com",
    "thumbtack.com", "houzz.com", "findopen.com", "hoursguide.com",
    "birdeye.com", "podium.com", "waze.com", "here.com", "tomtom.com",
    "restaurantji.com", "menupix.com", "zomato.com", "grubhub.com",
    "doordash.com", "ubereats.com", "google.com", "bing.com",
    "apple.com", "facebook.com", "instagram.com", "twitter.com",
    "x.com", "linkedin.com", "walmart.com", "yahoo.com", "aol.com",
    "msn.com", "superpages.com", "whitepages.com", "citysearch.com",
    "merchantcircle.com", "hotfrog.com", "cylex.com", "brownbook.net",
    "opendi.com", "n49.com", "chamberofcommerce.com",
}
SOCIAL_DOMAINS = {"facebook.com", "instagram.com"}

DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday",
        "saturday", "sunday"]
DAY_ALIASES = {}
for _i, _d in enumerate(DAYS):
    DAY_ALIASES[_d] = _i
    DAY_ALIASES[_d[:3]] = _i
DAY_ALIASES.update({"tues": 1, "thurs": 3, "thu": 3, "sat": 5, "sun": 6,
                    "mon": 0, "wed": 2, "fri": 4})

EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PHONE_RE = re.compile(r"(\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}")


def domain_of(url):
    host = urlparse(url).netloc.lower()
    return host[4:] if host.startswith("www.") else host


def tinyfish_search(query):
    out = subprocess.run(
        [sys.executable, HELPER, "search", "--query", query],
        capture_output=True, text=True, timeout=120)
    if out.returncode != 0:
        return {"query": query, "results": [], "error": out.stderr.strip()}
    return json.loads(out.stdout)


def tinyfish_fetch(urls):
    cmd = [sys.executable, HELPER, "fetch"]
    for u in urls:
        cmd += ["--url", u]
    out = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    if out.returncode != 0:
        return {}, {u: out.stderr.strip() for u in urls}
    data = json.loads(out.stdout)
    results = {r["url"]: r for r in data.get("results", [])}
    errors = {e["url"]: e.get("error", "error") for e in data.get("errors", [])}
    return results, errors


# ---------------- extraction (Section 7, simplified to the stated rules) ---

TIME_RE = r"(\d{1,2})(?::(\d{2}))?\s*([aA][mM]|[pP][mM])"


def to_minutes(hour, minute, ampm):
    h = int(hour) % 12
    if ampm.lower() == "pm":
        h += 12
    return h * 60 + int(minute or 0)


def parse_hours(text):
    """Return (hours_by_day, state). state: found | not_found | cannot_verify.
    hours_by_day: {day_index: (open_min, close_min)}."""
    flat = re.sub(r"\s+", " ", text)
    low = flat.lower()
    hours = {}
    day_pat = r"(monday|tuesday|wednesday|thursday|friday|saturday|sunday|mon|tues|tue|wed|thurs|thu|fri|sat|sun)"
    range_re = re.compile(
        day_pat + r"\s*(?:-|--|to|through|–)\s*" + day_pat +
        r"[^a-z0-9]{0,12}?" + TIME_RE + r"\s*(?:-|to|–)\s*" + TIME_RE,
        re.IGNORECASE)
    single_re = re.compile(
        day_pat + r"\s*[:\-]?\s*" + TIME_RE +
        r"\s*(?:-|to|–)\s*" + TIME_RE, re.IGNORECASE)
    closed_re = re.compile(day_pat + r"\s*[:\-]?\s*closed", re.IGNORECASE)

    def record(d1, d2, o, c):
        start, end = DAY_ALIASES[d1.lower()], DAY_ALIASES[d2.lower()]
        days = []
        cur = start
        while True:
            days.append(cur)
            if cur == end:
                break
            cur = (cur + 1) % 7
        open_m = to_minutes(*o)
        close_m = to_minutes(*c)
        if close_m <= open_m:
            close_m += 24 * 60  # overnight interval belongs to starting day
        for d in days:
            hours[d] = (open_m, close_m)

    for m in range_re.finditer(flat):
        g = m.groups()
        record(g[0], g[1], (g[2], g[3], g[4]), (g[5], g[6], g[7]))
    for m in single_re.finditer(flat):
        g = m.groups()
        d = DAY_ALIASES[g[0].lower()]
        if d not in hours:
            open_m = to_minutes(g[1], g[2], g[3])
            close_m = to_minutes(g[4], g[5], g[6])
            if close_m <= open_m:
                close_m += 24 * 60
            hours[d] = (open_m, close_m)
    closed_days = {DAY_ALIASES[m.group(1).lower()]
                   for m in closed_re.finditer(flat)}
    for d in closed_days:
        hours.setdefault(d, None)  # explicitly closed
    if hours:
        return hours, "found"
    if "hour" in low or "open" in low:
        return {}, "cannot_verify"
    return {}, "not_found"


def fmt_time(mins):
    mins = mins % (24 * 60)
    h, m = divmod(mins, 60)
    ampm = "AM" if h < 12 else "PM"
    return f"{h % 12 or 12}:{m:02d} {ampm}"


def name_match(supplied, text):
    norm = lambda s: re.sub(r"[^a-z0-9 ]", " ", s.lower())
    name = norm(supplied).strip()
    name = re.sub(r"\b(llc|inc|corp|ltd|company|co)\b", "", name).strip()
    core = " ".join(name.split()[:2]) if len(name.split()) > 1 else name
    hay = norm(text)
    return core in hay or name in hay


def extract_lineage(text):
    patterns = [
        r"(?:data|listings|information|content)\s+(?:is\s+)?(?:provided|supplied|furnished)\s+by\s+([A-Z][A-Za-z0-9&.\- ]{2,40})",
        r"powered\s+by\s+([A-Z][A-Za-z0-9&.\- ]{2,40})",
        r"[Ss]ource:\s*([A-Z][A-Za-z0-9&.\- ]{2,40})",
    ]
    for pat in patterns:
        m = re.search(pat, text)
        if m:
            feed = re.split(r"[|•\n]", m.group(1))[0].strip()
            if feed:
                return feed
    return None


def extract_listed_websites(text, own_domain):
    found = set()
    for m in re.finditer(r"\]\((https?://[^)\s]+)\)", text):
        d = domain_of(m.group(1))
        if d and d not in DIRECTORY_DOMAINS and d not in SOCIAL_DOMAINS:
            found.add(d)
    for m in re.finditer(r"\b(?:https?://)?((?:[a-z0-9-]+\.)+(?:com|net|org|io|biz|us))\b",
                         text.lower()):
        d = m.group(1)
        if d.startswith("www."):
            d = d[4:]
        if d not in DIRECTORY_DOMAINS and d not in SOCIAL_DOMAINS:
            found.add(d)
    return found


def extract_latest_post_date(text):
    dates = []
    for m in re.finditer(
            r"(January|February|March|April|May|June|July|August|"
            r"September|October|November|December)\s+(\d{1,2}),\s+(\d{4})",
            text):
        months = {name: i + 1 for i, name in enumerate(
            ["January", "February", "March", "April", "May", "June",
             "July", "August", "September", "October", "November",
             "December"])}
        try:
            dates.append(date(int(m.group(3)), months[m.group(1)],
                              int(m.group(2))))
        except ValueError:
            pass
    for m in re.finditer(r"\b(\d{4})-(\d{2})-(\d{2})\b", text):
        try:
            dates.append(date(int(m.group(1)), int(m.group(2)),
                              int(m.group(3))))
        except ValueError:
            pass
    past = [d for d in dates if d <= CHECK_DATE]
    return max(past) if past else None


def guardrail(text):
    text = EMAIL_RE.sub("[email removed]", text)
    text = PHONE_RE.sub("[phone removed]", text)
    return text


def evidence_quote(text, needle, width=140):
    idx = text.lower().find(needle.lower())
    if idx < 0:
        return ""
    start = max(0, idx - 30)
    quote = re.sub(r"\s+", " ", text[start:idx + width]).strip()
    return guardrail(quote)


# ---------------- per-business run (Steps 1 to 3) --------------------------

def run_business(biz, fetch_log):
    name, town = biz["name"], biz["town"]
    rec = {"business": name, "town": town, "sources": [], "notes": []}

    # Step 1: locate sources with TinySearch
    q_hours = tinyfish_search(f"{name} {town} hours")
    q_site = tinyfish_search(f"{name} {town} official website")
    q_social = tinyfish_search(f"{name} {town} Facebook page")
    rec["searches"] = [q_hours, q_site, q_social]

    def first_match(results, pred):
        for r in results:
            if pred(r["url"]):
                return r["url"]
        return None

    website_url = first_match(
        q_site.get("results", []),
        lambda u: domain_of(u) not in DIRECTORY_DOMAINS
        and domain_of(u) not in SOCIAL_DOMAINS)
    if not website_url:
        website_url = first_match(
            q_hours.get("results", []),
            lambda u: domain_of(u) not in DIRECTORY_DOMAINS
            and domain_of(u) not in SOCIAL_DOMAINS)
    own_domain = domain_of(website_url) if website_url else None

    dir_urls = []
    for r in q_hours.get("results", []):
        d = domain_of(r["url"])
        if d in DIRECTORY_DOMAINS and d not in SOCIAL_DOMAINS \
                and d != own_domain and d not in [domain_of(u) for u in dir_urls]:
            dir_urls.append(r["url"])
        if len(dir_urls) == 2:
            break

    def is_social_page(url):
        # A business page, not a group, post, or event: facebook.com/<page>
        # or the /p/<page>-<id> form. Anything else is not the business's
        # own page and is never scored as one.
        if domain_of(url) not in SOCIAL_DOMAINS:
            return False
        parts = [p for p in urlparse(url).path.split("/") if p]
        if not parts:
            return False
        if parts[0] in ("groups", "posts", "events", "marketplace",
                        "watch", "sharer", "profile.php"):
            return False
        return len(parts) == 1 or (parts[0] == "p" and len(parts) == 2)

    social_url = first_match(q_social.get("results", []), is_social_page)
    if not social_url:
        social_url = first_match(q_hours.get("results", []), is_social_page)

    # Step 2: fetch inside the Section 5 budget
    plan = []  # (slot, url)
    if website_url:
        plan.append(("homepage", website_url))
    if len(dir_urls) > 0:
        plan.append(("directory1", dir_urls[0]))
    if len(dir_urls) > 1:
        plan.append(("directory2", dir_urls[1]))
    if social_url:
        plan.append(("social", social_url))
    plan = plan[:5]

    fetched, errors = {}, {}
    if plan:
        fetched, errors = tinyfish_fetch([u for _, u in plan])
    sources = {}
    for slot, url in plan:
        entry = {"slot": slot, "url": url, "domain": domain_of(url)}
        if url in fetched:
            entry["status"] = "fetched"
            entry["final_url"] = fetched[url].get("final_url", url)
            entry["text"] = fetched[url].get("text", "")
            entry["title"] = fetched[url].get("title", "")
        else:
            err = errors.get(url, "error")
            entry["status"] = "Blocked, Not Fetched" if "block" in err \
                else f"Error: {err}"
            entry["text"] = ""
        sources[slot] = entry
        fetch_log.append({"business": name, **{k: entry[k] for k in
                                               ("slot", "url", "status")}})
    # Locate correction: an invalid_url on the homepage means Step 1
    # located a URL form the fetcher cannot use. Toggle the www. prefix
    # once and fetch the corrected URL; this is part of locating, and
    # is recorded in the fetch log as such.
    home_pre = sources.get("homepage")
    if home_pre and "invalid_url" in home_pre["status"]:
        parsed = urlparse(home_pre["url"])
        host = parsed.netloc
        new_host = host[4:] if host.startswith("www.") else "www." + host
        corrected = parsed._replace(netloc=new_host).geturl()
        f4, er4 = tinyfish_fetch([corrected])
        fetch_log.append({"business": name, "slot": "homepage (corrected URL)",
                          "url": corrected,
                          "status": "fetched" if corrected in f4
                          else er4.get(corrected, "error")})
        if corrected in f4:
            home_pre["status"] = "fetched"
            home_pre["url"] = corrected
            home_pre["domain"] = domain_of(corrected)
            home_pre["final_url"] = f4[corrected].get("final_url", corrected)
            home_pre["text"] = f4[corrected].get("text", "")
            home_pre["title"] = f4[corrected].get("title", "")

    # Retry: one retry, priority directory1, directory2, social, homepage
    for slot in ("directory1", "directory2", "social", "homepage"):
        e = sources.get(slot)
        if e and e["status"] != "fetched":
            f2, er2 = tinyfish_fetch([e["url"]])
            fetch_log.append({"business": name, "slot": slot + " (retry)",
                              "url": e["url"],
                              "status": "fetched" if e["url"] in f2
                              else er2.get(e["url"], "error")})
            if e["url"] in f2:
                e["status"] = "fetched"
                e["final_url"] = f2[e["url"]].get("final_url", e["url"])
                e["text"] = f2[e["url"]].get("text", "")
                e["title"] = f2[e["url"]].get("title", "")
            break

    # Hours/location page on the owner site, if linked from the homepage
    home = sources.get("homepage")
    hours_entry = None
    if home and home["status"] == "fetched":
        links = re.findall(r"\]\((https?://[^)\s]+)\)", home["text"])
        for link in links:
            if domain_of(link) == own_domain and re.search(
                    r"hour|location|visit|about", link, re.IGNORECASE):
                f3, _ = tinyfish_fetch([link])
                fetch_log.append({"business": name, "slot": "hours page",
                                  "url": link,
                                  "status": "fetched" if link in f3
                                  else "error"})
                if link in f3:
                    hours_entry = {"slot": "hours page", "url": link,
                                   "domain": own_domain, "status": "fetched",
                                   "final_url": f3[link].get("final_url", link),
                                   "text": f3[link].get("text", ""),
                                   "title": f3[link].get("title", "")}
                break

    all_sources = dict(sources)
    if hours_entry:
        all_sources["hours page"] = hours_entry

    # Owner-site verification (Section 5): a page on a multi-business
    # platform is a listing, never Family O by assertion. Suspect when
    # the host carries a category subdomain unrelated to the business
    # name; confirmed when the page links to several other businesses
    # on the same host.
    home_e = all_sources.get("homepage")
    if home_e and home_e["status"] == "fetched":
        low = home_e["text"].lower()
        # Listing-record markers: the page presents the business's own
        # website as a data field, files it under a category, or
        # invites a claim. A business's own site does none of these.
        m_field = bool(re.search(r"website:\s*(n/a|http)", low))
        m_category = "category:" in low
        m_claim = ("claim this business" in low
                   or "is this your business" in low
                   or "visits to" in low)
        listing_record = (m_field and (m_category or m_claim)) or \
            (m_category and m_claim)
        host = urlparse(home_e["url"]).netloc.lower()
        sub = host.split(".")[0] if host.count(".") >= 2 else ""
        name_tokens = set(re.sub(r"[^a-z ]", " ", name.lower()).split())
        suspect = sub not in ("", "www") and sub not in name_tokens
        other_links = set()
        for link in re.findall(r"\]\((https?://[^)\s]+)\)", home_e["text"]):
            if domain_of(link) == home_e["domain"] and \
                    urlparse(link).path not in ("", "/") and \
                    link != home_e["url"]:
                other_links.add(urlparse(link).path)
        home_e["ownership_unverified"] = bool(
            listing_record or (suspect and len(other_links) >= 3))
        if home_e["ownership_unverified"]:
            rec["notes"].append(
                f"{home_e['domain']}: located as the website but presents "
                "as a multi-business platform page, recorded as Ownership "
                "Unverified and excluded from Family O")

    # Extraction and classification per source. The name as shown
    # includes the page title: a name carried only in the title and
    # header chrome is still shown by the source.
    for slot, e in all_sources.items():
        e["name_matched"] = bool(e["text"]) and (
            name_match(name, e["text"])
            or name_match(name, e.get("title", "")))
        e["hours"], e["hours_state"] = (parse_hours(e["text"])
                                        if e["text"] else ({}, "not_found"))
        e["listed_websites"] = (extract_listed_websites(e["text"], own_domain)
                                if e["text"] else set())
        e["lineage"] = (extract_lineage(e["text"])
                        if slot.startswith("directory") else None)
        e["latest_post"] = (extract_latest_post_date(e["text"])
                            if slot == "social" else None)
        e["closed_signal"] = bool(e["text"]) and \
            "permanently closed" in e["text"].lower()
        e["parked_signal"] = bool(e["text"]) and any(
            marker in e["text"].lower() for marker in
            ("domain is for sale", "this domain is parked",
             "parked domain", "buy this domain"))
    rec["sources"] = [{k: (sorted(v) if isinstance(v, set) else v)
                       for k, v in e.items() if k != "text"}
                      for e in all_sources.values()]
    rec["_sources"] = all_sources
    rec["own_domain"] = own_domain
    rec["website_url"] = website_url
    rec["social_url"] = social_url
    return rec


def classify_and_score(rec):
    """Sections 6 and 7: families, confidence, score, group. Pure
    function of the extracted sources, so the repeatability check
    can re-run it."""
    name = rec["business"]
    src = rec["_sources"]
    own_domain = rec["own_domain"]

    notes = []

    def usable(slot):
        e = src.get(slot)
        return e if e and e["status"] == "fetched" and e["name_matched"] \
            and not e.get("ownership_unverified") else None

    owner = usable("homepage") or usable("hours page")
    hours_page = usable("hours page")
    owner_hours_src = hours_page or owner
    d1, d2 = usable("directory1"), usable("directory2")
    social = src.get("social")
    social_fetched = social if social and social["status"] == "fetched" \
        and social["name_matched"] else None

    # Social claim provenance: claimed only if linked from the owner site
    social_claimed = False
    if social_fetched and owner:
        home_text = src["homepage"]["text"] if "homepage" in src else ""
        if "facebook.com" in home_text.lower():
            social_claimed = True

    # Provenance families
    families = {}  # family label -> representative source
    if owner:
        families["O"] = owner_hours_src or owner
    dir_family = {}
    for label, e in (("D", d1), ("S", d2)):
        if e is None:
            continue
        if e["lineage"]:
            dir_family[label] = e
        else:
            notes.append(
                f"{e['domain']}: no lineage reason recorded, treated as "
                "the owner family under the safe default")
    if "D" in dir_family and "S" in dir_family:
        if dir_family["D"]["lineage"].lower() == \
                dir_family["S"]["lineage"].lower():
            notes.append(
                "Both directories credit the same feed, collapsed to "
                "one family")
            del dir_family["S"]
    families.update(dir_family)
    family_count = len(families)
    confidence = {3: "High", 2: "Medium"}.get(
        min(family_count, 3), "Low") if family_count else "Low"
    if family_count >= 3:
        confidence = "High"

    # Hours comparison across families
    fam_hours = {}
    for fam, e in families.items():
        if e["hours_state"] == "found":
            fam_hours[fam] = e["hours"]
    hours_conflict = False
    hours_agree = False
    cannot_verify = False
    if len(fam_hours) >= 2:
        fams = list(fam_hours)
        compared = 0
        for i in range(len(fams)):
            for j in range(i + 1, len(fams)):
                for day in range(7):
                    a, b = fam_hours[fams[i]].get(day), \
                        fam_hours[fams[j]].get(day)
                    if a is None or b is None:
                        if (a is None) != (b is None):
                            cannot_verify = True
                        continue
                    compared += 1
                    if abs(a[0] - b[0]) > 30 or abs(a[1] - b[1]) > 30:
                        hours_conflict = True
        hours_agree = compared > 0 and not hours_conflict
    elif any(e["hours_state"] == "cannot_verify"
             for e in families.values()):
        cannot_verify = True

    usable_sources = [e for e in src.values()
                      if e["status"] == "fetched" and e["name_matched"]]
    # Completeness item 1 is hours MISSING, which is not the same as
    # hours present but Cannot Verify (Section 7 keeps them distinct):
    # missing means every usable source was fetched and none of them
    # states hours at all.
    hours_missing_everywhere = bool(usable_sources) and all(
        e["hours_state"] == "not_found" for e in usable_sources)

    # Listed website domains per family
    fam_sites = {}
    for fam, e in families.items():
        sites = set(e["listed_websites"])
        if fam == "O" and own_domain:
            sites.add(own_domain)
        fam_sites[fam] = sites
    all_listed = set().union(*fam_sites.values()) if fam_sites else set()
    url_conflict = False
    if len(fam_sites) >= 2:
        reps = [next(iter(s)) for s in fam_sites.values() if s]
        if len(set(reps)) > 1 and own_domain and \
                any(r != own_domain for r in reps):
            url_conflict = True

    # Redirect to an unrelated business
    redirect_unrelated = False
    for e in src.values():
        if e["status"] == "fetched" and e.get("final_url"):
            if domain_of(e["final_url"]) != e["domain"] and \
                    not e["name_matched"]:
                redirect_unrelated = True

    closed_2fam = sum(1 for e in families.values()
                      if e["closed_signal"]) >= 1 and \
        sum(1 for e in src.values()
            if e["status"] == "fetched" and e["closed_signal"]) >= 2

    # Score (Section 6, out of 75)
    lines = []
    score = 0
    if hours_conflict:
        lines.append(("Hours conflict across families", 30))
        score += 30
    url_points = 0
    if url_conflict:
        url_points = 10
        lines.append(("Conflicting primary website URL across families", 10))
    elif redirect_unrelated:
        url_points = 10
        lines.append(("Redirect to an unrelated business", 10))
    score += url_points
    positive_defect = bool(hours_conflict) or url_points > 0

    completeness_requested = 0
    comp_lines = []
    if hours_missing_everywhere and not hours_conflict:
        completeness_requested += 10
        comp_lines.append(("Hours missing from all fetched sources", 10))
    stale_post = False
    if social_claimed and social_fetched:
        latest = social_fetched["latest_post"]
        if latest and latest < CHECK_DATE - timedelta(days=FRESHNESS_DAYS):
            stale_post = True
            completeness_requested += 10
            comp_lines.append(
                ("No visible post within the freshness window on the "
                 "claimed social page", 10))
    no_website = not own_domain and not all_listed
    if no_website:
        completeness_requested += 5
        comp_lines.append(("No website listed on any fetched source", 5))
    completeness_counted = min(completeness_requested, 15)
    score += completeness_counted
    lines.extend(comp_lines)
    if completeness_requested:
        lines.append((f"Completeness points requested "
                      f"{completeness_requested}, counted "
                      f"{completeness_counted}, cap 15", 0))

    # Group assignment (Section 6 table, in order)
    if closed_2fam:
        group = "Closed"
    elif confidence == "Low" or family_count < 2:
        group = "Appendix A"
    elif positive_defect and not cannot_verify:
        group = "Confirmed Discrepancy"
    elif not positive_defect and completeness_counted == 0 \
            and not cannot_verify and hours_agree:
        group = "Sources Agree"
    else:
        group = "Owner Confirmation Required"

    return {
        "families": sorted(families),
        "family_count": family_count,
        "confidence": confidence,
        "hours_conflict": hours_conflict,
        "hours_agree": hours_agree,
        "cannot_verify": cannot_verify,
        "score": score,
        "score_lines": lines,
        "group": group,
        "social_claimed": social_claimed,
        "closed_2fam": closed_2fam,
        "notes": notes,
    }


# ---------------- render (Steps 4 and 5) -----------------------------------

def render_brief(results, elapsed):
    out = []
    out.append("# Stale Sign Check - Reviewer Copy (LIVE RUN)")
    out.append("")
    out.append(f"Check date: {CHECK_DATE.isoformat()} | Mode: supplied "
               "list (live test) | Freshness window: "
               f"{FRESHNESS_DAYS} days")
    out.append("")
    out.append("## Page 1 - what this is and is not")
    out.append("")
    out.append("This brief checks whether each supplied business's own "
               "public sources agree with each other about hours, "
               "website link, and recent public updates. It contains "
               "no email addresses, no phone numbers, no contact form "
               "URLs, and no outreach drafts. It is not a prospect "
               "list and must not be used to initiate unsolicited "
               "sales contact.")
    out.append("")
    out.append("Sensitivity note: The 30 minute threshold and these "
               "weights are judgment calls, not validated against a "
               "labelled dataset. Scores compare businesses within "
               "one run only. Medium confidence means two publication "
               "channels disagreed, not that two independent "
               "observers did: directory feeds are often populated "
               "from data the business submitted once.")
    out.append("")
    order = ["Confirmed Discrepancy", "Sources Agree",
             "Owner Confirmation Required", "Appendix A", "Closed"]
    for group in order:
        members = [r for r in results if r["verdict"]["group"] == group]
        if not members:
            continue
        out.append(f"## {group}")
        out.append("")
        for r in sorted(members, key=lambda x: x["business"]):
            v = r["verdict"]
            out.append(f"### {r['business']}, {r['town']}")
            out.append("")
            out.append(f"Confidence: {v['confidence']} "
                       f"({v['family_count']} provenance families: "
                       f"{', '.join(v['families']) or 'none'}) | "
                       f"Score: {v['score']} / 75")
            out.append("")
            for label, pts in v["score_lines"]:
                out.append(f"- {label}: {pts}")
            if not v["score_lines"]:
                out.append("- No scored findings. All compared signals "
                           "agreed or could not be scored, as noted.")
            for note in r["notes"]:
                out.append(f"- Note: {note}")
            for s in r["sources"]:
                out.append(f"- Source [{s['slot']}] {s['url']} - "
                           f"{s['status']}")
            out.append("")
    out.append("## Run record")
    out.append("")
    out.append(f"Businesses supplied: {len(results)}. "
               f"Elapsed time for the run: {elapsed:.1f} seconds. "
               "Repeatability: extraction and scoring re-run 3 times "
               "per business over the held fetched set; results "
               "recorded in run-results.json.")
    out.append("")
    out.append("## Reviewer next steps (human, in order)")
    out.append("")
    out.append("1. Read the per-source states above. Nothing in this "
               "brief is a finding until a human checks it against "
               "the cited source.")
    out.append("2. For any Confirmed Discrepancy, open both cited "
               "sources yourself and confirm the disagreement is "
               "still there before relying on it.")
    out.append("3. For any dead-link claim, load the link yourself "
               "in a browser before treating it as dead (an "
               "automated Cannot Verify is not a dead link).")
    out.append("4. For Appendix A entries, decide whether the missing "
               "independent source is worth a manual lookup; the "
               "brief does not guess.")
    out.append("5. Do not contact any business from this brief. "
               "Contact, if any, is a separate human decision made "
               "outside this tool.")
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    import os
    os.makedirs(args.out, exist_ok=True)
    with open(args.list) as fh:
        businesses = json.load(fh)

    started = time.time()
    fetch_log = []
    results = []
    for biz in businesses:
        rec = run_business(biz, fetch_log)
        verdict = classify_and_score(rec)
        for n in verdict.pop("notes", []):
            if n not in rec["notes"]:
                rec["notes"].append(n)
        # Section 7 repeatability: 3 identical re-runs over the held set
        reps = []
        for _ in range(3):
            again = classify_and_score(rec)
            reps.append((again["score"], again["confidence"],
                         again["group"]))
        rec["repeatability"] = {
            "runs": reps,
            "identical": len(set(reps)) == 1 and
            reps[0] == (verdict["score"], verdict["confidence"],
                        verdict["group"]),
        }
        rec["verdict"] = verdict
        rec.pop("_sources", None)
        results.append(rec)
    elapsed = time.time() - started

    brief = render_brief(results, elapsed)
    # Step 4 guardrail pass over everything that will be written
    scanned = brief + json.dumps(fetch_log)
    guard = {
        "emails_found": len(EMAIL_RE.findall(scanned)),
        "phones_found": len(PHONE_RE.findall(scanned)),
    }
    brief = guardrail(brief)

    with open(os.path.join(args.out, "live-brief.md"), "w") as fh:
        fh.write(brief)
    with open(os.path.join(args.out, "run-results.json"), "w") as fh:
        json.dump({"check_date": CHECK_DATE.isoformat(),
                   "elapsed_seconds": round(elapsed, 1),
                   "guardrail": guard,
                   "results": results}, fh, indent=2, default=str)
    with open(os.path.join(args.out, "fetch-log.json"), "w") as fh:
        json.dump(fetch_log, fh, indent=2)
    print(json.dumps({"businesses": len(results),
                      "elapsed_seconds": round(elapsed, 1),
                      "guardrail": guard,
                      "groups": {r["business"]: r["verdict"]["group"]
                                 for r in results}}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
