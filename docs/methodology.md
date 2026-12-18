# Methodology

## The companies

1,200 US companies, in `data/companies.csv`.

- **400 local businesses:** 100 each of heating and air, dentists, law firms and property managers.
- **600 nationwide companies:** 100 each of software, agencies, manufacturing, staffing, finance and logistics.
- **200 big companies,** over 1,000 staff.

980 came from Google Maps and Google Search, and 220 from Apollo. Apollo is scored only on the 980. People Data Labs costs so much per company that it ran on every fifth one, 242 in all. LocalPipe ran on 1,186.

**The second search** used 400 of these companies: 100 each with 51–200, 201–1,000, 1,001–10,000, and over 10,000 staff. 281 of them didn't come from Apollo, and Apollo is scored on those.

## What each tool was asked

- The company website (or the name, when the tool only takes names), up to 10 job titles, and 3 people. The exact request per tool is in `how-each-tool-was-called.md`.
- **Two tools got the company name as well as the website:** ListMiner and Openmart, because their APIs take both. Wiza takes only the name. Every other tool got only the website. We have not yet rerun the others with the name added.
- The titles differ by niche. They are in `code/titles.py`, with the words to leave out.
- Every tool that accepts words to leave out got the same list. We removed those titles from everyone's answers too.
- The second search used one list of 10 sales and marketing titles for every company, in `code/second_search/titles.py`.
- **Openmart takes no job titles,** so it couldn't follow the same instructions.
- **ListMiner matches titles broadly by design.** Most tools need every title typed out.
- **ListMiner ran through its public API,** with both of its people sources on: LinkedIn and the company's website. It can return 3 people from each. We kept the first 3 in the order it gave them, like every other tool.

## Who counts as right

Each person was checked once, whichever tools found them. The judge never saw which tool gave the name.

1. **Do they work there now?** We read the live LinkedIn profile. If there was none, we searched LinkedIn, Google and the company's own website.
2. **Is it a job we asked for?** Every title was judged once per niche.
3. **Is it believable?** Anyone can write "Owner at a big company" on LinkedIn. We compared those claims with what Google says about who runs the company. A claim we doubted still counts when a work email is found for the person and it doesn't bounce. Same rule for every tool.

Claude made these calls. We read about 90 by hand, and about 93% were correct. People we couldn't confirm don't count as right, and they're left out of the "names that were right" share.

## Who counts as reachable

Findymail looked up every right person once, and BounceBan checked the email. Deliverable and risky count as good. Emails that came from the tools themselves were ignored, so every tool got the same email step.

## Cost

The price to search these companies and get emails, divided by the right people with a working email.

- **Search:** what Treg charged us, or Clay credits at $0.05 each for Clay, Surfe, Forager and Openmart. Blitz, AI Ark and LeadMagic use Treg's listed price.
- **Emails:** $8.49 per 1,000, Findymail's list price.
- **ListMiner:** $0.02 per person with an email, its public price. That already includes the email.
- We only looked up emails for right people, so the cost assumes wrong names are just as likely to have one.

## What this test can't tell you

- Title order can matter. Every tool got the titles in the same order, starting with Owner.
- ListMiner's numbers are from a second run, after an update we made once we had seen its first result on these same companies. The other tools were run once. See "When we tested" below.
- With its own emails instead of Findymail's, ListMiner reached 764 companies instead of 757. `data/own-emails.csv` has that score for 26 tools.
- LinkedIn was one of our main checks. That helps tools built on LinkedIn data, ListMiner included.
- Findymail is both a tool in the ranking and the email finder for everyone.
- Apollo's search hides last names until you pay, so some of its people couldn't be checked or emailed. That cost it 46 of 980 companies at most.
- Everyone was capped at 3 people. Some tools can give more.
- Each niche has 100 companies. A gap of a few points there can be luck.
- The second search was for people who lead sales or marketing. Managers without a director, head, VP or chief title didn't count.
- The second search had no check for made-up job claims. The main search did, for owners and top executives.
- We didn't limit the country for any tool.
- **LocalPipe** gives one person per search. We only ran the search for owners, at 1,186 companies, before we lost access. The other tools could return 3 people, so its place in the ranking understates it.
- Nothing was sent.

## When we tested

The test ran on December 17, 2026. That day ListMiner reached 54% of companies for owners (644 of 1,200) and 50% for sales and marketing leaders (200 of 400). We then updated ListMiner with what the test showed us and ran it again on December 18 through the same public API, with the same request, on the same companies. The ListMiner numbers here are from that second run. Every other tool's numbers are from December 17. The December 17 files are in this repo's history (commit `2c5f6cb`).

People from the second run who were not in the test before were checked the same way as everyone else, and the rest kept the check they already had.

## Earlier correction

The first version of this page showed ListMiner at 60% for owners, in first place. For that run we used ListMiner's matching code directly instead of its public API. We then ran the public API on the same companies on December 17, and it reached 52% (54% after the rule below was applied to every tool). That is what a customer gets, so it replaced the old number everywhere here.
