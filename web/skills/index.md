# Claude Code skills

Two skills for asking natural-language questions over real public-domain healthcare data.

trove ships two [Claude Code skills](https://docs.claude.com/en/docs/claude-code/skills) packaged as a single plugin. Each skill teaches Claude how to query a specific healthcare dataset, how to interpret the fields, and how to cite the source documents.

## Install the trove Claude Code plugin

Add trove's GitHub repository as a plugin marketplace, then install the plugin:

```
/plugin marketplace add cbetz/trove
/plugin install trove-healthcare@trove
```

The current plugin version is 1.3.1; both skills ship in it.

If you installed trove from Anthropic's community marketplace, switch to this copy. Anthropic has deprecated that marketplace and plans to delete it, and the trove there is version 1.0.1. Run the two commands above, then `/plugin uninstall trove@claude-community`.

The plugin was named `trove` through version 1.3.0. If you have `trove@trove`, update the `trove` marketplace in `/plugin` and Claude Code moves you to the new name.

The skills' source, and instructions for installing them without the plugin, are at [github.com/cbetz/trove/tree/main/skills](https://github.com/cbetz/trove/tree/main/skills).

## The two healthcare data skills
[plugin 1.3.1 · 332 FDA approvals indexed (296 CDER + 36 CBER) fda-analyst Answer questions about FDA novel drug approvals (2021–2026) — the basis for approval, the trials, the endpoints, the regulatory pathway, adverse events the FDA flagged in the medical review. The skill fetches the actual approval-package PDFs at query time rather than relying on training data. - *What was the basis for Lenmeldy's approval?* - *What adverse events did the FDA flag in the Elahere medical review?* - *What regulatory pathway did Krazati use?*](https://troveproject.com/skills/fda-analyst/) [plugin 1.3.1 · 2,099 hospital systems · tax year 2022 hcris-analyst Look up what a U.S. nonprofit hospital reports on IRS Form 990 Schedule H line 7a and on CMS cost report Worksheet S-10 line 23, side by side for the same fiscal period, with the components from each filing that show what is in the difference. Also answers questions about cost-report figures such as beds, revenue, expenses and uncompensated care. - *Show S-10 line 23 and Schedule H line 7a side by side for Yale New Haven Hospital.* - *Which Florida hospitals in the index differ by more than 50%?* - *What does Worksheet S-10 line 23 column 1 mean?*](https://troveproject.com/skills/hcris-analyst/)

## What is a Claude Code skill?

### Skill vs. tool vs. agent — the short version

A **Claude Code skill** is a folder of instructions and reference documents that teaches Claude how to do a specific task. Each skill has a `SKILL.md` file describing when to invoke it, plus a `references/` folder with deeper docs Claude reads as needed. Skills don't add new code execution capabilities to Claude — they steer how Claude uses tools it already has (file system, bash, web fetch, etc.).

The trove skills don't bundle their own data or query engine. They tell Claude where the published Parquet files live (on troveproject.com), how to query them with DuckDB (a CLI most engineers already have), how to read the fields, and how to cite back to the right source document. The data itself is public; the skill is the operating manual.

### Why ship data as a skill instead of a chatbot?

A skill runs inside the user's own Claude Code or Claude Desktop session. That means: their context, their conversation, their data flow — no server in the middle. It also means the user can install one skill or both, use them alongside whatever else they're working on, and audit exactly what's being read and queried.

This shape is good for reference data. The user knows their question better than a generic chatbot does, and Claude is good at translating natural-language questions into structured queries when it has the right field map.

### What if I don't use Claude Code?

The data is the same regardless of how you access it. The published Parquet and JSON bundles work in any environment that speaks DuckDB or HTTP: `duckdb -c "SELECT … FROM read_parquet('https://troveproject.com/data/…')"` from a terminal, or fetch the JSON in Python or JavaScript directly. The skill format just makes the data convenient inside a Claude session.

## Browse the underlying data without installing the skills

If you want to see the underlying data without installing a skill:

- [Browse the FDA drug approvals index](https://troveproject.com/drugs/) — search any of 332 CDER + CBER novel approvals by name, see the approval package.
- [Browse the hospital figures](https://troveproject.com/hospitals/) — two public figures side by side, financial assistance on IRS Schedule H line 7a and charity care on CMS Worksheet S-10 line 23, for 2,099 matched nonprofit hospital systems, with a ranked index of 493 single hospitals.
- [Read the source on GitHub](https://github.com/cbetz/trove) — parsers, build scripts, raw artifacts, MIT-licensed.

## Dataset explainers

Plain-language docs for the datasets these skills query:

- [What is an FDA novel drug approval?](https://troveproject.com/docs/fda-nme/) — NMEs, novel BLAs, and the approval package.
- [What is HCRIS?](https://troveproject.com/docs/hcris/) — CMS Medicare Cost Reports and Worksheet S-10.
- [What is IRS Form 990 Schedule H?](https://troveproject.com/docs/schedule-h/) — nonprofit hospital community benefit.

---

Canonical HTML: https://troveproject.com/skills/. Overview for LLMs: https://troveproject.com/llms.txt · Full briefing: https://troveproject.com/llms-full.txt. Source code (MIT): https://github.com/cbetz/trove. Not medical, legal, or financial advice.
