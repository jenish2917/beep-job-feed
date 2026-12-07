"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def _squash(text):
    """Lowercase and collapse whitespace so 'Pune', 'PUNE' and ' pune ' match."""
    return " ".join(str(text or "").split()).lower()

def normalize_city(city):
    c = _squash(city)
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = str(experience).lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = [int(n) for n in re.findall(r"\d+", e)]
    return min(nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (_squash(j.get("company")), _squash(j.get("title")), normalize_city(j.get("city")).lower())
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter the feed and return posts newest first.

    city matches the normalized city name, role_contains is a case-insensitive
    substring of the title, fresher_only keeps posts that accept 0-1 years.
    """
    rows = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    if fresher_only:
        rows = [j for j in rows if is_fresher(j)]
    if city:
        want = normalize_city(city).lower()
        rows = [j for j in rows if j["city"].lower() == want]
    if role_contains:
        q = role_contains.strip().lower()
        rows = [j for j in rows if q in j["title"].lower()]
    return sorted(rows, key=lambda j: (j.get("posted_on") or "", j.get("id") or ""), reverse=True)
