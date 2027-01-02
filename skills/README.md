# trove skills

The skills live in [`plugin/skills/`](../plugin/skills/), inside the plugin folder. This page covers installing and writing them.

Claude skill bundles that wrap trove's data so an agent can answer natural-language questions about it. Two skills ship today, one per area at troveproject.com. Both are in the `trove-healthcare` plugin, version 1.3.1.

| Skill | Domain | Source data | When to invoke |
|-------|--------|-------------|----------------|
| [`hcris-analyst/`](../plugin/skills/hcris-analyst/) | Hospital reporting | CMS cost reports (HCRIS form 2552-10, FY2022 and FY2023 files, incl. Worksheet S-10), IRS 990 Schedule H (tax year 2022), CCN↔EIN crosswalk, CDC SVI | A hospital's IRS line 7a and CMS S-10 line 23 side by side with the components each filing publishes; the ranked index; a hospital's cost-report profile; glossary lookups (worksheet/line/column); NL→SQL over the published Parquet bundles |
| [`fda-analyst/`](../plugin/skills/fda-analyst/) | FDA drug approvals | Index of 332 FDA novel drug approvals 2021–2026 (296 CDER + 36 CBER); reads approval-package PDFs at query time | "What was the basis for [drug] approval?", "What adverse events did the FDA flag?", "Was this drug approved via accelerated approval?" |

Each skill is self-contained: a `SKILL.md` (frontmatter + instructions), a `references/` directory (data layout, glossary, examples, etc.), and no Python dependencies. The skills query trove's published bundles at `https://troveproject.com/data/` with DuckDB (or `curl` and the Python standard library), and fetch FDA PDFs at runtime. No local trove install is required.

Every query in `plugin/skills/hcris-analyst/references/` is run against the current bundles before a release. The skill checks that the bundle it reaches has the current columns and says so if it meets an older build.

## Install (Claude Code, plugin path)

trove is packaged as a Claude Code plugin in this repo (`plugin/.claude-plugin/plugin.json`, listed by `.claude-plugin/marketplace.json`). Inside Claude Code:

```
/plugin marketplace add cbetz/trove
/plugin install trove-healthcare@trove
```

The repo is its own plugin marketplace, named `trove`. Plugin install gives you versioning and namespaced commands (`/trove-healthcare:hcris-analyst`, `/trove-healthcare:fda-analyst`).

**Updating.** Claude Code does not update plugins from third-party marketplaces on its own unless you turn that on. In `/plugin`, open the **Marketplaces** tab, select `trove` and choose **Update marketplace**, or turn on auto-update there. The version is set in `plugin/.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`; bump both together.

**Installed as `trove@trove`?** The plugin was named `trove` through 1.3.0. Choose **Update marketplace** as above and Claude Code moves you to `trove-healthcare`.

**Installed from Anthropic's community marketplace?** Anthropic has deprecated that marketplace and plans to delete it, and the trove there is version 1.0.1. Run the two commands above, then `/plugin uninstall trove@claude-community`.

## Install (Claude Code, filesystem path)

If you'd rather copy the skill directories directly (bypasses the plugin layer, useful for development or for environments without the plugin command):

```bash
git clone https://github.com/cbetz/trove
cp -r trove/plugin/skills/hcris-analyst ~/.claude/skills/
cp -r trove/plugin/skills/fda-analyst ~/.claude/skills/
```

Restart Claude Code and the skills load. Each skill's `description` field tells Claude when to invoke — no need to call them by name.

To install just one skill, copy only that subdirectory. To install for a single project rather than user-wide, use `.claude/skills/` inside the project root instead of `~/.claude/skills/`.

## Install (Claude.ai)

Claude.ai supports skills via uploaded skill bundles. Zip the skill directory you want and upload through the Claude.ai skills UI:

```bash
cd plugin/skills && zip -r hcris-analyst.zip hcris-analyst
```

## What each skill needs

Both skills read trove's public bundles served from troveproject.com. No local trove repo or Python environment is required.

- **Network.** The skills need to reach `troveproject.com`; `fda-analyst` also needs `www.accessdata.fda.gov` and `www.fda.gov`. Some sandboxes (claude.ai and Cowork code execution among them) only reach allow-listed domains. The fallback for the data bundles is the copy on GitHub, at `https://raw.githubusercontent.com/cbetz/trove/main/web/data/`; FDA documents have no mirror.
- **A query engine.** DuckDB (`duckdb` CLI, or `uv run --with duckdb python`). Without it, `hcris-analyst` falls back to the JSON bundles with `curl` and `python3`.
- **Local data.** With the repo cloned, both skills can read `web/data/` by path instead of over HTTPS.

## Authoring conventions

If you want to add a new skill (matching trove's pattern):

- One skill per area. Narrow scope = better invocation accuracy.
- `SKILL.md` frontmatter has `name` and `description`. The description should describe both the domain and the type of question — Claude uses it to decide when to invoke.
- `references/` for data layout, glossary, examples. Keep them readable as standalone Markdown.
- Put query examples in `references/examples.md` rather than inline in `SKILL.md`. The skill loader doesn't always pull example content into context, but the references directory is browsable.
- Cite sources for any data the skill outputs.
- Do not advertise data the bundles do not hold. Check each claimed column against the published schema.
- Everything in `plugin/` has to pass the Claude directory's checks: Markdown, JSON and images only, and no commands that install packages or clone repositories.
- Test every query in the skill against the current bundles, in both bash and zsh for shell snippets, before bumping the plugin version.
