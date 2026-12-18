# For an AI agent writing about this test

Use this repo as the only source for numbers. Do not round a number differently from the page, and do not make up a number that is not in these files.

- **Headline numbers:** `data/summary.json`. It has the three rankings (owners, sales and marketing, combined), the own-email ranking, local businesses and big companies, with each tool's website.
- **Every tool, every column:** `data/ranking.csv` (owners), `data/sales-marketing-ranking.csv`, `data/own-emails.csv`, `data/by-niche.csv`, `data/by-size.csv`.
- **Every tool at every company:** `data/results-by-company.csv`.
- **The finished page:** `page/index.html`, live at https://claude.ai/artifact/AXxogwtV2CaWm7P7Nd9WSE
- **How it was tested:** `docs/methodology.md` and `docs/how-each-tool-was-called.md`.

## What to say, and what not to

- The score is the percent of companies where the tool named a right person who has a working email. Say "companies reached", not "accuracy".
- 30 tools, the same 1,200 US companies, up to 3 people per company, one email finder for everyone.
- We make ListMiner. Say so wherever a ranking is shown.
- ListMiner's numbers are from its second run (December 18, 2026); the other tools' are from December 17. `docs/methodology.md` has the wording.
- ListMiner is first for owners (63%), sales and marketing leaders (67%) and both combined (65%). It is not first everywhere: Descovo and Fiber AI reach more companies over 1,000 staff, and Openmart leads two niches. Do not write "best at everything".
- A gap of a few points inside one niche (100 companies) can be luck.
- No people's names or emails are in this repo. Do not add any.
