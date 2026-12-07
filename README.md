# job-feed-starter

A small Python job feed over 325 fictional posts: clean `data/jobs.json`
(normalize cities, drop duplicate listings) into a fresher-only feed, then
search it.

```bash
pip install pytest
pytest -q
```

## API

```bash
python app.py                                   # http://127.0.0.1:8000
curl "http://127.0.0.1:8000/jobs?city=Pune&q=analyst"
```

`GET /jobs` takes `city` (aliases and case are normalized), `q` (substring of
the title) and `fresher_only=0` to include posts that need experience. It
returns a JSON array sorted newest first.

**Live:** <https://job-feed-live-ckij48.freebuff.site/jobs?city=Pune&q=analyst>
— a small demo page sits at the same origin. Cloudflare Workers cannot run
Python, so that URL runs a JS port of `search` over the same `jobs.json`;
`app.py` is the reference implementation, and the numbers match (164 fresher
posts, 26 in Pune, 1 for Pune + analyst).

## Layout

| path | what |
| --- | --- |
| `jobfeed/feed.py` | `load`, `normalize_city`, `min_years`, `is_fresher`, `dedupe`, `fresher_feed`, `search` |
| `app.py` | stdlib HTTP endpoint (`http.server`, no dependencies) |
| `tests/` | the three original tests plus tests for `search` |
| `NOTES.md` | what broke and what changed |
