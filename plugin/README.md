# trove-healthcare

Two Claude skills for looking things up in U.S. public healthcare data. They come from the [trove project](https://troveproject.com), which publishes the data files they query.

| Skill | What it answers |
|---|---|
| `hcris-analyst` | What a nonprofit hospital reports on its CMS Medicare cost report (HCRIS, including Worksheet S-10) and its IRS Form 990 Schedule H: both charity-care figures side by side, the components each filing publishes, beds, revenue, and what a worksheet line means. |
| `fda-analyst` | What is in the FDA record for a novel drug approved since 2021: the trials and endpoints behind the approval, the adverse events FDA reviewers flagged, and the regulatory pathway. |

## Try it

- "Show Yale New Haven Hospital's charity care on its IRS filing and its Medicare cost report."
- "What does Worksheet S-10 line 23 mean?"
- "What was the basis for FDA's approval of Tryngolza?"
- "Which 2024 approvals used accelerated approval?"

## What it reads and runs

The plugin is instructions and reference text. It has no hooks, no MCP server, no bundled programs, and it needs no account or key. When you ask a question, Claude follows the skill and runs read-only queries and downloads with tools already on your computer.

- **Hospital and drug data:** Parquet and JSON files from `troveproject.com`, or the same files from `raw.githubusercontent.com/cbetz/trove` if the site can't be reached.
- **FDA review documents:** PDFs from `www.accessdata.fda.gov` and `www.fda.gov`, saved to your working folder when Claude needs to read one. Requests to FDA carry the User-Agent `trove-fda-analyst/1.0`, because FDA's server turns away unidentified clients.
- **Links to the original filings:** ProPublica's Nonprofit Explorer and `data.cms.gov`.

These are ordinary web requests. They can include the drug application number or hospital identifier being looked up. The plugin doesn't send your files or your conversation to trove, and trove gets no usage reports from it.

[DuckDB](https://duckdb.org/docs/installation/) gives the best results. Without it, the skills use Python's standard library. FDA documents are fetched with `curl`.

## Limits

- Hospital data covers tax year 2022 Schedule H filings and the CMS fiscal year 2022 and 2023 cost report files. There are no trends, quality measures or staffing figures.
- The IRS and CMS charity-care lines are defined differently. A difference between them is not evidence that either filing is wrong.
- Drug data covers FDA's novel approvals from 2021 on, and FDA's cell and gene therapies. It is not medical advice.

## Source and license

The plugin is MIT-licensed. Source, methods and issues: [github.com/cbetz/trove](https://github.com/cbetz/trove). trove is an independent project and is not affiliated with FDA, CMS or the IRS.
