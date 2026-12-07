from jobfeed.feed import search

JOBS = [
    {"id": "J1", "title": "Data Analyst", "company": "Acme", "city": "pune",
     "experience": "0-2 yrs", "posted_on": "2026-11-01", "url": "https://x/1"},
    {"id": "J2", "title": "DATA ANALYST", "company": "Acme", "city": "Pune",
     "experience": "Fresher", "posted_on": "2026-11-05", "url": "https://x/1?utm_source=feed"},
    {"id": "J3", "title": "Senior Data Analyst", "company": "Beta", "city": "bangalore",
     "experience": "4-6 years", "posted_on": "2026-11-09", "url": "https://x/3"},
    {"id": "J4", "title": "Backend Intern", "company": "Gamma", "city": "Bengaluru",
     "experience": "Internship", "posted_on": "2026-11-20", "url": "https://x/4"},
]


def test_search_dedupes_filters_freshers_and_sorts_newest_first():
    assert [j["id"] for j in search(JOBS)] == ["J4", "J1"]


def test_search_matches_city_through_aliases_and_case():
    assert [j["id"] for j in search(JOBS, city="pune", role_contains="analyst")] == ["J1"]
    assert [j["id"] for j in search(JOBS, city="Bangalore")] == ["J4"]


def test_search_without_fresher_filter_keeps_senior_posts():
    assert [j["id"] for j in search(JOBS, fresher_only=False)] == ["J4", "J3", "J1"]


def test_search_normalizes_the_returned_city():
    assert search(JOBS, city="pune")[0]["city"] == "Pune"
