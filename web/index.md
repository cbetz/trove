# trove

Public healthcare data that's usually unusable — parsed, joined, and queryable. Look it up, or ask Claude.

trove builds open-source lookup tools, parsers, and Claude skills on top of public-domain healthcare datasets that are widely cited but rarely usable in their raw form. The full data, parsers, and skills are MIT-licensed at [github.com/cbetz/trove](https://github.com/cbetz/trove). [Note · hospital reporting · tax year 2022 Hospital charity care: the IRS figure and the CMS figure, side by side IRS Schedule H line 7a and CMS Worksheet S-10 line 23 for 2,099 matched nonprofit hospital systems, tax year 2022, with the components from each filing that show what is in the difference. The two lines are defined differently, so they can differ when both are filed correctly. The note works through one hospital line by line. Read the note →](https://troveproject.com/notes/charity-care-gap/)

## Datasets covered
[CMS × IRS · charity care Hospital reporting A lookup of 2,099 matched nonprofit hospital systems showing the financial-assistance figure on the IRS Form 990 (Schedule H line 7a) next to the charity-care figure on the CMS cost report (Worksheet S-10 line 23), with the components of each and links to both filings. A ranked index covers the 493 hospitals, in 48 states, where one facility files both for the same fiscal period.](https://troveproject.com/hospitals/) [FDA · 1985–2026 FDA drug approvals Look up any of 332 FDA novel drug approvals from 2021–2026 (296 from CDER, 36 from CBER) and find the approval package — sponsor, application number, key dates, review designation, the FDA-approved label, the approval letter and FDA's review documents. Every CDER novel approval since 1985 is listed by year, with approval statistics and a CSV download. Then ask Claude to read them.](https://troveproject.com/drugs/)

More areas coming. [Suggestions welcome.](https://github.com/cbetz/trove/issues) Write-ups from the published tables: [notes](https://troveproject.com/notes/).

## Claude Code skills

Each area ships with a [Claude Code skill](https://troveproject.com/skills/) that translates natural-language questions into queries over the area's published data. The skills are bundled as a single Claude Code plugin in Anthropic's community marketplace:

```
/plugin marketplace add anthropics/claude-plugins-community
/plugin install trove@claude-community
```

Listed in Anthropic's community plugin marketplace.

Skill details and example prompts:

- [fda-analyst](https://troveproject.com/skills/fda-analyst/) — reads FDA approval-package documents to answer questions about the basis for approval, trials, endpoints, and regulatory pathway.
- [hcris-analyst](https://troveproject.com/skills/hcris-analyst/) — queries CMS Worksheet S-10 and IRS Form 990 Schedule H side-by-side for U.S. nonprofit hospitals, with home-county SVI context.

## What makes this useful

Public-domain healthcare data is famously messy. CMS publishes 100,000+ row long-skinny CSVs; the IRS publishes 990s as XML in bulk ZIPs; the FDA scatters approval reviews across hundreds of PDF directories. trove's job is to do the parsing, joining, and packaging so the data is browsable and queryable rather than something only people with a Python environment and free time can use.

Each area is also a Claude skill — meaning you can install it, ask questions in natural language, and get answers grounded in the actual underlying data rather than what an LLM half-remembers from training.

## Docs

Plain-language explainers for the datasets:

- [What is HCRIS?](https://troveproject.com/docs/hcris/) — CMS Medicare Cost Reports, Form 2552-10, Worksheet S-10 charity care.
- [What is IRS Form 990 Schedule H?](https://troveproject.com/docs/schedule-h/) — nonprofit hospital community-benefit reporting.
- [What is an FDA novel drug approval?](https://troveproject.com/docs/fda-nme/) — NMEs, novel BLAs, and the approval package.
- [What is a new molecular entity (NME)?](https://troveproject.com/docs/new-molecular-entity/) — FDA's definition, and NME vs NCE.
- [What is an FDA approval package?](https://troveproject.com/docs/fda-approval-package/) — approval letter, label, reviews, Summary Basis of Approval.
- [What is an FDA Drug Trials Snapshot?](https://troveproject.com/docs/drug-trials-snapshot/) — who took part in the trials behind an approval.
- [FDA drug approval statistics, 1985–2025](https://troveproject.com/drugs/statistics/) — approvals per year, designations and review times.

---

Canonical HTML: https://troveproject.com/. Overview for LLMs: https://troveproject.com/llms.txt · Full briefing: https://troveproject.com/llms-full.txt. Source code (MIT): https://github.com/cbetz/trove. Not medical, legal, or financial advice.
