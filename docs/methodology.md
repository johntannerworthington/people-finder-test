# Methodology

## The companies

1,200 US companies, in `data/companies.csv`.

- **400 local businesses:** 100 each of heating and air, dentists, law firms and property managers.
- **600 nationwide companies:** 100 each of software, agencies, manufacturing, staffing, finance and logistics.
- **200 big companies,** over 1,000 staff.

980 came from Google Maps and Google Search, and 220 from Apollo. Apollo is scored only on the 980. People Data Labs costs so much per company that it ran on every fifth one, 242 in all.

**The second search** used 400 of these companies: 100 each with 51–200, 201–1,000, 1,001–10,000, and over 10,000 staff. 281 of them didn't come from Apollo, and Apollo is scored on those.

## What each tool was asked

- The company website (or the name, when the tool only takes names), up to 10 job titles, and 3 people.
- The titles differ by niche. They are in `code/titles.py`, with the words to leave out.
- Every tool that accepts words to leave out got the same list. We removed those titles from everyone's answers too.
- The second search used one list of 10 sales and marketing titles for every company, in `code/second_search/titles.py`.
- **Openmart takes no job titles,** so it couldn't follow the same instructions.
- **ListMiner matches titles broadly by design.** Most tools need every title typed out.
- ListMiner has two sources, LinkedIn and the company's website. Its main row puts them together and still keeps 3 people per company.

## Who counts as right

Each person was checked once, whichever tools found them. The judge never saw which tool gave the name.

1. **Do they work there now?** We read the live LinkedIn profile. If there was none, we searched LinkedIn, Google and the company's own website.
2. **Is it a job we asked for?** Every title was judged once per niche.
3. **Is it believable?** Anyone can write "Owner at a big company" on LinkedIn. We compared those claims with what Google says about who runs the company.

Claude made these calls. We read about 90 by hand, and about 93% were correct. People we couldn't confirm don't count as right, and they're left out of the "names that were right" share.

## Who counts as reachable

Findymail looked up every right person once, and BounceBan checked the email. Deliverable and risky count as good. Emails that came from the tools themselves were ignored, so every tool got the same email step.

## Cost

The price to search these companies and get emails, divided by the right people with a working email.

- **Search:** what Treg charged us, or Clay credits at $0.05 each for Clay, Surfe, Forager and Openmart. Blitz, AI Ark and LeadMagic use Treg's listed price.
- **Emails:** $8.49 per 1,000, Findymail's list price.
- **ListMiner:** $0.02 per person, its public price. That already includes the email.
- We only looked up emails for right people, so the cost assumes wrong names are just as likely to have one.

## What this test can't tell you

- ListMiner ran from its own code, not the public app, and its app uses its own email finder.
- LinkedIn was one of our main checks. That helps tools built on LinkedIn data, ListMiner included.
- Findymail is both a tool in the ranking and the email finder for everyone.
- Apollo's search hides last names until you pay, so some of its people couldn't be checked or emailed. That cost it 46 of 980 companies at most.
- Everyone was capped at 3 people. Some tools can give more.
- Each niche has 100 companies. A gap of a few points there can be luck.
- The second search was for people who lead sales or marketing. Managers without a director, head, VP or chief title didn't count.
- The second search had no check for made-up job claims. The main search did, for owners and top executives.
- We didn't limit the country. 13% of the names in ListMiner's main row were outside the US, and most of those were wrong. Counting only people in the US, 74% of its names were right instead of 68%, and the top five stayed in the same order.
- **LocalPipe** gives one person per search, and so far we've only run the search for owners, so it isn't ranked. From that one try at 1,186 companies, it gave a right person with a working email at 33%, and 78% of its names were right.
- Nothing was sent.
