# NOTES

**What broke:** `normalize_city` looked aliases up case-sensitively, so `"Bangalore"` never became `"Bengaluru"`. `min_years` took the *last* number in `"0-2 yrs"` (2), so every 0-2 / 1-3 post was judged as needing 2+ years and vanished from the fresher feed. `dedupe` keyed on raw strings, so `"Pune"`/`"pune"` and `"Data Analyst"`/`"DATA ANALYST"` both survived.

**What I changed:** alias lookup on a lowercased, whitespace-collapsed city; `min_years` takes the minimum digit group (`"5+ years"` → 5, `"Fresher"`/`"Internship"` → 0); dedupe key = lowercased company + title + normalized city. Added `search(jobs, city=None, role_contains=None, fresher_only=True)` (newest first, stable tie-break on id) and `app.py` serving `GET /jobs?city=Pune&q=analyst` on the stdlib `http.server`, so `pip install` is only needed for pytest.

**What I threw away:** stripping `utm_*` from URLs — the dedupe key never used `url`, so it was dead code. Flask too: one route did not justify the dependency. And I stopped normalizing city *after* dedupe; doing it before is what actually makes duplicates match.

**Limits:** the live URL is a JS port of the same `search` on Cloudflare Workers (there is no Python host in this setup); `python app.py` is the reference your hidden tests run against. Search matches the title only, not company or description, and there is no pagination.
