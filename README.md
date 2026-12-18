# People finder test

You have a company's website and the job titles you want. Which tool gives you the right person? We gave 30 tools the same 1,200 US companies, checked every name, and looked up a work email for the right ones. Run December 17 and 18, 2026.

**We own ListMiner, one of the tools in this test.** Its results are here next to everyone else's. Run the test yourself if you want to check us.

## What we found

A company counts as reached when the tool named a right person there and that person has a working email.

| Tool | Companies reached | Names that were right | Cost per 1,000 people you can email |
|---|---|---|---|
| ListMiner | 63% | 77% | $25 |
| Openmart | 58% | 78% | $96 |
| Clay people search | 53% | 84% | $45 |
| Descovo | 52% | 85% | $38 |
| Fiber AI | 52% | 85% | $38 |
| Surfe | 51% | 63% | $23 |
| ContactOut | 50% | 77% | $47 |

- **Both searches combined** (owners, and sales and marketing leaders, averaged): ListMiner 65%, Descovo and Fiber AI 58%, Lusha 57%, Surfe 55%.
- **All 30 tools sell emails,** some in the same step as the person and some as a second step. The main score ignores their own emails and uses Findymail for everyone. `data/own-emails.csv` has the score with each tool's own emails.
- **Lowest cost with good reach: QuickEnrich.** Check its names before you send.
- **Cleanest names: Descovo and Fiber AI.** They also reach the most companies over 1,000 staff (162 and 161 of 200, ListMiner 159).
- **Local businesses are hard.** The best two, ListMiner and Openmart, reach about a third of them (134 and 131 of 400).

### Sales and marketing leaders

The table above is for owners and top executives. We ran a second search at 400 of the same companies, all with more than 50 staff, for titles like VP of Sales and Director of Marketing.

| Tool | Companies reached | Names that were right | Cost per 1,000 people you can email |
|---|---|---|---|
| ListMiner | 67% | 84% | $25 |
| Lusha | 64% | 82% | $87 |
| Descovo | 64% | 87% | $38 |
| Fiber AI | 64% | 87% | $39 |
| Data Legion | 60% | 83% | $26 |
| Surfe | 60% | 73% | $21 |

### When we tested

The test ran on December 17, 2026. That day ListMiner reached 54% of companies for owners and 50% for sales and marketing leaders. We then updated ListMiner with what the test showed us and ran it again on December 18, on the same companies. The ListMiner numbers here are from that second run. Every other tool's numbers are from December 17. The December 17 results are in this repo's history (commit `2c5f6cb`).

The full ranking is in `data/ranking.csv`, and `page/index.html` is the results page. Open it in a browser.

## What's in here

| Folder | What it holds |
|---|---|
| `data/companies.csv` | The 1,200 companies, with niche, size and where each came from |
| `data/ranking.csv`, `by-niche.csv`, `by-size.csv`, `pairs.csv` | The results |
| `data/sales-marketing-ranking.csv`, `companies-sales-marketing.json` | The second search: results and its 400 companies |
| `data/results-by-company.csv` | Each tool at each company: how many people it named, how many were right, how many had a working email |
| `data/own-emails.csv` | The owners search again, each tool using its own emails |
| `data/summary.json` | The headline numbers in one file, for scripts and agents |
| `docs/methodology.md` | How we tested, how we counted, and what the test can't tell you |
| `docs/how-each-tool-was-called.md` | The exact request every tool got, and where the calls were not identical |
| `AGENTS.md` | Where to find each number, for an AI agent writing about this test |
| `code/` | The scripts |

There are no people in here, apart from businesses named after their owner. Names, emails and LinkedIn profiles stay on your own computer when you run it.

## Will you get the same numbers?

Close, not identical. Every tool's data changes daily, some tools answer the same request differently from one hour to the next, and the name checks are made by an AI model. To compare your run with ours, line by line, use `data/results-by-company.csv`: it has every tool at every company. The exact request each tool got is in `docs/how-each-tool-was-called.md`. If you think a tool was called unfairly, that file is the place to check, and we would like to hear it.

## Run it yourself

You need Python 3, [Claude Code](https://claude.com/claude-code) signed in (it reads the evidence about each person), and the keys in `.env.example`. Copy that file to `.env` and fill it in. No Python packages to install.

```bash
set -a; source .env; set +a
cd code
export CAP=5                       # stop after $5 on Treg

python3 tools.py 6 apollo,icypeas,fiber   # 6 companies, 3 tools. Use "all" for all 1,200
python3 people.py                  # first 3 people per tool and company
python3 persons.py                 # one row per person, whoever found them
python3 check/li2.py               # live LinkedIn profiles
python3 check/find.py              # people without a profile: LinkedIn and Google search
python3 check/judge.py             # do they work there now?
python3 check/title_ok.py          # is it a job we asked for?
python3 check/believable.py        # catches fake "owners" of big companies
python3 check/status.py
python3 check/emails.py right      # Findymail, then BounceBan
python3 reach.py                   # the ranking
```

All of it on 1,200 companies cost us about $540 on Treg, 3,100 Clay credits, and 3,500 Findymail emails. People Data Labs and Lusha were $250 of that, so leave them out if money is tight. The scripts save as they go, so you can stop and start again.

**ListMiner** runs on its [public API](https://listminer.com/docs/api). Run `python3 listminer.py 6` before `people.py`. All 1,200 companies used about 3,300 tokens, about $33.

**Clay tools** (Clay, Surfe, Forager, Openmart) need the Clay command line tool. Run `python3 clay_build.py` once, then `python3 clay_run.py 6`. `CCAP` is the most credits it may spend.

**The second search** (sales and marketing leaders) runs in its own folder, so the answers don't mix:

```bash
bash code/second_search/setup.sh   # from the top folder of this repo
export V=second                    # makes Treg treat these as new searches
cd second-search/code              # then the same steps as above
```

It cost us about $155 on Treg and 555 Clay credits, plus about $9 to check the names. We left out Openmart, which takes no job titles, and People Data Labs, which costs too much.

**To test another tool,** write its people to `code/extra.json` as a list of `{"tool","domain","name","title","li","co"}` and start from `people.py`.

The sister test ranks tools that find the email once you have the name: [email-finder-test](https://github.com/johntannerworthington/email-finder-test).
