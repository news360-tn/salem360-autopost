# Salem 360 – Instagram news page (LIVE)

Copy of the Coimbatore 360 code, started on 12 Nov 2026. This repo is **live**: the `LIVE` file is present and posting runs on
GitHub Actions (status checked 26 Dec 2026). Owner rules, main files and recent changes: see `PROJECT_CONTEXT.md`.

## Already changed for Salem 360
- page id `salem`, hashtag `#Salem360`, label `சேலம் 360`, Instagram handle in `poster/comments.py`.
- post stories are switched off in `poster/config.json` (`post_stories`); the first comment is on (`first_comment`).

## Setup checklist used when the page was copied (Coimbatore-specific)
- Districts and place names: `poster/post.py` `DISTRICTS`, `research_free/allnews.py`, `research_free/names.py`.
- News sources: `research_free/sources.json` (Salem district pages of Dinamalar / Dinamani / Daily Thanthi).
- Power-cut sources and queries: `research_free/powercut.py` (`QUERIES`, `SITES`, `DISTRICT_URL`).
- Hashtags and search line: `poster/config.json` (`reach`, `district_tag`, `broad_tag`, `search_suffix`).
- Logo and footer: `kit/` (currently the Coimbatore logo).
- Learned insights: start empty (no `learned.json` yet).
- Apps Script bridge, Google Sheet and Instagram/Facebook tokens: new per page.

## How it runs
News is collected and written by `pick.yml` (6 rounds a day) and `powercut.yml` (every 30 minutes, 05:15-22:15 IST), and posted by `post.yml`
(every 5 minutes): at most 24 normal news a day on Instagram and 10 posts a day each on Facebook and YouTube; power cuts always go.
`research_free.yml` and `write_stories.yml` have no schedule here - they are started by hand.
