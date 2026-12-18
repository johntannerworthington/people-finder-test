# How each tool was called

This is the exact request every tool got. The code is `code/tools.py` (most tools), `code/clay_build.py` (tools reached through Clay) and `code/listminer.py`. If a call here looks unfair to a tool, this is the file to quote.

## The same for every tool

- **Companies:** the 1,200 in `data/companies.csv`. One request per company.
- **Titles:** up to 10 per company, by niche, always in the same order, starting with Owner, Founder, President, CEO. They are in `code/titles.py`.
- **Words to leave out:** one list per niche (`EXC` in `code/titles.py`), sent to every tool that has a field for it. We also removed those titles from every tool's answer ourselves, so a tool without the field was not punished for it.
- **People:** 3 per company. Where a tool has no way to ask for 3, we asked for its smallest page (10) and kept the first 3 in the order it gave them.
- **Country:** no limit, for any tool.
- **Settings:** each tool's defaults. We did not tune any request to get a better score.
- **Retries:** a failed request (timeout, 429, 5xx) was tried again up to 7 times. A company a tool answered with no people counts as not found.
- **Scoring:** the first 3 people in the tool's own order, checked blind, then one email finder for everyone. See `methodology.md`.

## Where the calls were not identical

| Difference | Tools | Why |
|---|---|---|
| Got the company name and the website | ListMiner, Openmart | Their APIs take both. Every other tool got only the website. We have not yet rerun the others with a name added, where they accept one. |
| Got only the company name | Wiza | Its search has no website filter. |
| No job titles | Openmart | Its search does not take titles. |
| No words to leave out | Apollo, Crawl4AI, Hunter, Findymail, LeadMagic, CompanyEnrich, GetLeads, Surfe, Forager, LeadOcean | No field for it in the search we used. We removed those titles from the answers ourselves. |
| One title per request | LeadOcean | Its search takes one title. We went down the list until we had people. |
| One person per request | Wiza, LocalPipe | Wiza: 3 requests per company. LocalPipe: 1 request per company, for the owner, at 1,186 companies, before we lost access. |
| Two requests per company | Blitz | Website to LinkedIn company page first, then the people search. |
| Fewer companies | People Data Labs (242), Apollo (scored on 980) | Price for People Data Labs. 220 companies came from Apollo, so Apollo is not scored on those. |
| Two sources of people | ListMiner | LinkedIn and the company's own website, 3 people from each. That is how its API works. Still only the first 3 it returned were scored. |
| Run twice | ListMiner | See "When we tested" in `methodology.md`. |

## How each tool was reached

- **Through [Treg](https://treg.to)**, a service that resells these APIs with one key. The request body is passed to the tool unchanged: Leadsforge, Dropleads, Apollo, Crawl4AI, Hunter, Crustdata, Data Legion, Ocean.io, Findymail, Descovo, Fiber AI, ContactOut, LeadMagic, CompanyEnrich, Lusha, People Data Labs, Icypeas, Prospeo, LeadOcean, Wiza, GetLeads.
- **Through Clay**, as a workflow with one step per tool: Clay people search, Surfe, Forager, Openmart.
- **On the tool's own API with our own key:** ListMiner, QuickEnrich, AI Ark, Blitz.

A reseller could in theory answer differently from the tool's own API. We did not test that.

## The request, tool by tool

`D` is the company website, `N` the company name, `T` the title list, `X` the words to leave out.

| Tool | Request |
|---|---|
| ListMiner | `POST /batch/super` `{items:[{url:D, company_name:N}], sources:[LINKEDIN, TEAM_PAGE], titles:T, exclude_titles:X, people_per_company:3, team_people_per_site:3}` |
| Openmart | Clay `openmart-find-smb-decision-makers` `{domain:D, company_name:N, max_k:3}` |
| Clay people search | Clay `cpj-find-lists-of-people-v2` `{company_identifier:D (company_domain), job_title_keywords:T, job_title_exclude_keywords:X, limit:3}` |
| Surfe | Clay `surfe-find-people-at-company` `{company_domain:D, job_titles:T, limit:3}` |
| Forager | Clay `forager-find-people-at-company` `{domain:D, job_title:"T1 OR T2 ...", max_results:3}` |
| Descovo, Fiber AI | `{currentCompanies:[{domain:D}], searchParams:{jobTitleV2:{anyOf:T, noneOf:X}}, pageSize:3}` |
| Lusha | `{filters:{companies:{include:{domains:[D]}}, contacts:{include:{jobTitles:T}, exclude:{jobTitles:X}}}, pagination:{page:0,size:10}}` |
| Apollo | `{q_organization_domains_list:[D], person_titles:T, per_page:10}` |
| ContactOut | `{domain:[D], job_title:T, exclude_job_titles:X, current_titles_only:true, page_size:3}` |
| Ocean.io | `{companiesFilters:{includeDomains:[D]}, peopleFilters:{jobTitleKeywords:{anyOf:T, noneOf:X}}, size:3}` |
| Findymail | `{website:D, job_titles:T, count:3}` |
| Data Legion | SQL: `company_domain = D AND (job_title LIKE each of T) AND job_title NOT LIKE each of X`, limit 3 |
| People Data Labs | SQL: `job_company_website = D AND (job_title LIKE each of T) AND job_title NOT LIKE each of X`, size 3 |
| Crustdata | current company website = D, current title contains any of T and none of X, limit 3 |
| Icypeas | `{query:{currentCompanyWebsite:{include:[D]}, currentJobTitle:{include:T, exclude:X}}, pagination:{size:3}}` |
| Prospeo | `{filters:{company:{websites:{include:[D]}}, person_job_title:{include:T, exclude:X, match_mode:CONTAINS}}}` |
| Leadsforge | `{companyDomains:{include:[D]}, leadJobTitles:{include:T, exclude:X}, limit:3}` |
| Dropleads | `{filters:{companyDomains:[D], jobTitles:T, jobTitlesExclude:X}, pagination:{page:1,limit:3}}` |
| Crawl4AI | `{where:{company:{domain:D}, person:{title:T}}, limit:10}` |
| Hunter | `{domain:D, job_titles:T, type:personal, limit:10}` |
| LeadMagic | `{company_domain:D, titles:T, limit:10}` |
| CompanyEnrich | `{filter:{domain:[D], position:T}, pageSize:3}` |
| GetLeads | `{filters:{domains:[D], job_titles:T}, limit:10}` |
| QuickEnrich | `{title:{include:T, exclude:X}, company_url:{include:[D]}}` |
| AI Ark | account domain = D, current title: include T (mode SMART), exclude X (mode WORD), size 3 |
| Blitz | `domain-to-linkedin {domain:D}`, then `waterfall-icp-keyword {company_linkedin_url, cascade:[{include_title:T, exclude_title:X}], max_results:3}` |
| LeadOcean | `{domain:D, title:one of T, limit:3}`, one request per title |
| Wiza | `{filters:{job_company:[N], job_title: T included, X excluded}, size:1}`, up to 3 requests |

The second search (sales and marketing leaders) used the same requests with the titles in `code/second_search/titles.py`.
