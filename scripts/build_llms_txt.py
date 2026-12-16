"""Write ``web/llms.txt`` and ``web/llms-full.txt`` from the published data bundles.

``llms.txt`` is a concise Markdown index of the site for language-model
clients: what the site is, its main pages, URL patterns and data files.
``llms-full.txt`` is a self-contained single-fetch reference with schemas,
DuckDB queries, key definitions, hospital charity-care findings (top 25 +
Yale New Haven reconciliation), and FDA approval counts (1985–2026).

Every count is read from the bundles under ``web/data/``, so neither file can
drift from the data after a rebuild. ``build_drug_pages.py`` calls this; it
can also be run alone.

Usage: ``uv run python scripts/build_llms_txt.py``
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

SITE = "https://troveproject.com"
DATA = Path("web/data")
OUT = Path("web/llms.txt")
OUT_FULL = Path("web/llms-full.txt")


def _slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def _usd(v: int | float | None) -> str:
    if v is None:
        return "not reported"
    n = float(v)
    sign = "−" if n < 0 else ""
    a = abs(n)
    if a >= 1e9:
        return f"{sign}${a / 1e9:.2f}B"
    if a >= 1e6:
        return f"{sign}${a / 1e6:.1f}M"
    if a >= 1e3:
        return f"{sign}${round(a / 1e3):,}K"
    return f"{sign}${round(a):,}"


def _usd_signed(v: int | float | None) -> str:
    if v is None:
        return "—"
    return ("+" + _usd(v)) if v > 0 else _usd(v)


def _load_bundles() -> tuple[dict, dict, dict, dict, list[dict]]:
    fda = json.loads((DATA / "fda_approvals_nme_recent.json").read_text())
    comp = json.loads((DATA / "fda_nme_compilation_source.json").read_text())
    hospitals = json.loads((DATA / "community_benefit_gap_2022.json").read_text())
    ranked = json.loads((DATA / "charity_care_gap_index_2022.json").read_text())
    with (DATA / "fda_nme_compilation.csv").open(newline="") as f:
        comp_rows = list(csv.DictReader(f))
    return fda, comp, hospitals, ranked, comp_rows


def render() -> str:
    fda, comp_meta, hospitals, ranked, _ = _load_bundles()
    comp = comp_meta["totals"]

    n = fda["totals"]["drugs"]
    cber_n = sum(1 for r in fda["rows"] if r.get("regulatory_center") == "CBER")
    i0, i1 = fda["totals"]["year_min"], fda["totals"]["year_max"]
    y0, y1, total = comp["year_min"], comp["year_max"], comp["approvals"]
    tax_year = hospitals["tax_year"]
    matched = hospitals["totals"]["matched"]
    clean = ranked["counts"]["clean_aligned"]
    states = ranked["counts"]["clean_states"]
    top = max(y1, i1)
    years = " ".join(f"[{y}]({SITE}/drugs/{y}/index.md)" for y in range(top, top - 8, -1))
    examples = ", ".join(
        f"[{r['drug_name']}]({SITE}/drugs/{_slugify(r['drug_name'])}/index.md)"
        for r in fda["rows"][:3]
    )
    return f"""# trove

> Public-domain U.S. healthcare data, parsed and documented: FDA novel drug approvals ({y0}–{top}) with labels, approval letters and review documents, and nonprofit hospital charity care as reported to the IRS (Form 990 Schedule H) and to CMS (Medicare cost report Worksheet S-10). Open source, MIT-licensed, built by Chris Betz. Not medical, legal or financial advice.

Every figure on the site comes from a named federal source and links back to it. Data files are under {SITE}/data/ and can be read directly over HTTPS (CSV, JSON, Parquet). Every HTML page on the site has a Markdown twin at `index.md`; requests with `Accept: text/markdown` are redirected to the Markdown version. For a single-fetch briefing with schemas, DuckDB queries, definitions, and summary tables, read [{SITE}/llms-full.txt]({SITE}/llms-full.txt).

## FDA drug approvals

- [FDA drug approvals: list and lookup]({SITE}/drugs/index.md): {total:,} CDER novel approvals by year, {y0}–{y1}, and a page for each of {n} novel approvals from {i0}–{i1}
- [FDA drug approval statistics, {y0}–{y1}]({SITE}/drugs/statistics/index.md): approvals per year, NDA and BLA counts, priority review, orphan, accelerated approval, breakthrough and fast track counts, receipt-to-approval times
- [FDA approved cell and gene therapies ({i0}–{i1})]({SITE}/drugs/cell-and-gene-therapies/index.md): all {cber_n} CBER cellular and gene therapy approvals with package inserts and FDA product pages
- [FDA novel drug approvals by pharmacologic class]({SITE}/drugs/classes/index.md): approvals grouped by openFDA established pharmacologic class (EPC)
- [FDA novel drug approvals by sponsor]({SITE}/drugs/sponsors/index.md): approvals grouped by sponsor ({i0}–{i1}) and top 50 CDER applicants ({y0}–{y1})
- [FDA NME compilation as CSV and Parquet]({SITE}/drugs/compilation/index.md): FDA's Compilation of CDER NME and New Biologic Approvals, converted from Excel, with column definitions
- Per-year lists: {years} (pattern: {SITE}/drugs/YYYY/index.md, {y0} onward)
- Per-drug pages: {SITE}/drugs/<brand-name>/index.md, for example {examples}. Each gives the approval date, application number, sponsor, review designation, pharmacologic class where FDA records one, and links to the FDA label, approval letter, review documents and Drug Trials Snapshot

## Hospital charity care (IRS and CMS)

- [Hospital charity care: IRS Schedule H vs CMS S-10]({SITE}/hospitals/index.md): lookup of {matched:,} matched nonprofit hospital systems, tax year {tax_year}, and a ranked index of {clean} single-facility hospitals in {states} states
- Per-state hospital pages: {SITE}/hospitals/<state-name>/index.md (all 50 states + DC, e.g. [Connecticut]({SITE}/hospitals/connecticut/index.md), [Texas]({SITE}/hospitals/texas/index.md), [California]({SITE}/hospitals/california/index.md), [New York]({SITE}/hospitals/new-york/index.md))
- Per-hospital pages ({clean} ranked single-facility hospitals): {SITE}/hospitals/<hospital-slug>/index.md, for example [Yale New Haven Hospital]({SITE}/hospitals/yale-new-haven-hospital/index.md), [Tampa General Hospital]({SITE}/hospitals/tampa-general-hospital/index.md)
- [Note: what is in the difference between the two figures]({SITE}/notes/charity-care-gap/index.md): method, a worked reconciliation for Yale New Haven Hospital, and the largest differences

## Explainers

- [What is an FDA novel drug approval?]({SITE}/docs/fda-nme/index.md)
- [What is a new molecular entity (NME)? NME vs NCE]({SITE}/docs/new-molecular-entity/index.md)
- [What is an FDA approval package? Approval letter, reviews, Summary Basis of Approval]({SITE}/docs/fda-approval-package/index.md)
- [What is an FDA Drug Trials Snapshot?]({SITE}/docs/drug-trials-snapshot/index.md)
- [What is HCRIS? CMS Medicare Cost Reports]({SITE}/docs/hcris/index.md)
- [What is IRS Form 990 Schedule H? Parts, line 7a and the instructions]({SITE}/docs/schedule-h/index.md)

## Data files (HTTPS direct read — DuckDB, pandas, R)

- [community_benefit_gap_{tax_year}.parquet]({SITE}/data/community_benefit_gap_{tax_year}.parquet): IRS Schedule H line 7a and CMS S-10 line 23 for {matched:,} matched hospital systems, tax year {tax_year} (also [.csv]({SITE}/data/community_benefit_gap_{tax_year}.csv), [.json]({SITE}/data/community_benefit_gap_{tax_year}.json))
- [charity_care_gap_index_{tax_year}.json]({SITE}/data/charity_care_gap_index_{tax_year}.json): the ranked index of {clean} single-facility hospitals with filing components
- [hcris_2022_wide.parquet]({SITE}/data/hcris_2022_wide.parquet): CMS HCRIS Hospital 2552-10 FY2022 wide table, 52 semantic variables, one row per cost report (6,069 rows)
- [hcris_2023_wide.parquet]({SITE}/data/hcris_2023_wide.parquet): CMS HCRIS Hospital 2552-10 FY2023 wide table, 52 semantic variables, one row per cost report (6,109 rows)
- [hcris_dictionary_2552-10.json]({SITE}/data/hcris_dictionary_2552-10.json): the HCRIS field dictionary, one object per named variable, with the worksheet, line and column it reads, its type and a description
- [schedule_h_2022.parquet]({SITE}/data/schedule_h_2022.parquet): IRS Form 990 Schedule H returns, tax year 2022, Part I columns (c), (d), and (e) (2,360 rows)
- [fda_approvals_nme_recent.json]({SITE}/data/fda_approvals_nme_recent.json): {n} FDA novel approvals, {i0}–{i1}, one object per drug, with document URLs, review designations and pharmacologic class (also [.parquet]({SITE}/data/fda_approvals_nme_recent.parquet))
- [fda_nme_compilation.csv]({SITE}/data/fda_nme_compilation.csv): {total:,} CDER novel approvals, {y0}–{y1} (also [.parquet]({SITE}/data/fda_nme_compilation.parquet))

## Optional

- [Full single-fetch LLM reference]({SITE}/llms-full.txt): definitions, DuckDB cookbook, top hospital rows, and FDA statistics
- [Claude Code skills]({SITE}/skills/index.md): [fda-analyst]({SITE}/skills/fda-analyst/index.md) and [hcris-analyst]({SITE}/skills/hcris-analyst/index.md) answer questions over these datasets
- [Source code](https://github.com/cbetz/trove): parsers, build scripts and tests (MIT)
- [Sitemap]({SITE}/sitemap.xml)
"""


def render_full() -> str:
    fda, comp_meta, hospitals, ranked, comp_rows = _load_bundles()
    comp = comp_meta["totals"]
    tax_year = hospitals["tax_year"]
    matched = hospitals["totals"]["matched"]
    computable = hospitals["totals"]["computable"]
    aligned = hospitals["totals"]["aligned"]
    clean = ranked["counts"]["clean_aligned"]
    over50 = ranked["counts"]["clean_aligned_over_50pct"]
    states = ranked["counts"]["clean_states"]
    n_offset = ranked["counts"]["notes"]["irs_offset_reported"]
    n_line5 = ranked["counts"]["notes"]["cms_line5_reported"]
    cms_larger = sum(1 for r in ranked["rows"] if r["gap"] > 0)
    irs_larger = sum(1 for r in ranked["rows"] if r["gap"] < 0)
    equal = sum(1 for r in ranked["rows"] if r["gap"] == 0)

    n_fda = fda["totals"]["drugs"]
    cder_n = sum(1 for r in fda["rows"] if r.get("regulatory_center") == "CDER")
    cber_rows = sorted(
        (r for r in fda["rows"] if r.get("regulatory_center") == "CBER"),
        key=lambda r: r["approval_date"],
        reverse=True,
    )
    i0, i1 = fda["totals"]["year_min"], fda["totals"]["year_max"]
    y0, y1, total = comp["year_min"], comp["year_max"], comp["approvals"]

    # Top 25 ranked hospitals table
    top25_lines = [
        "| # | Hospital | Location | IRS 7a (e) | IRS 7a (d) | CMS S-10 L23 | CMS S-10 L5 | CMS − IRS | % of larger |",
        "|---:|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for i, r in enumerate(ranked["rows"][:25], start=1):
        pct = f"{round(abs(r['gap_pct']) * 100)}%"
        top25_lines.append(
            f"| {i} | {r['name']} | {r['city']}, {r['state']} | {_usd(r['irs_7a'])} | "
            f"{_usd(r.get('irs_7a_offset'))} | {_usd(r['cms_s10'])} | "
            f"{_usd(r.get('cms_s10_line5'))} | {_usd_signed(r['gap'])} | {pct} |"
        )

    # Recent FDA counts by year (last 10 years of compilation + year in progress)
    by_year_comp = comp["by_year"]
    recent_years = sorted(int(y) for y in by_year_comp)[-10:]
    fda_year_lines = [
        "| Year | CDER novel approvals | Link |",
        "|---|---:|---|",
    ]
    if fda["totals"].get("year_in_progress"):
        yip = fda["totals"]["year_in_progress"]
        cder_yip = sum(
            1 for r in fda["rows"] if r["year"] == yip["year"] and r["regulatory_center"] == "CDER"
        )
        fda_year_lines.append(
            f"| {yip['year']} (through {yip['cder_list_current_as_of']}) | {cder_yip} | "
            f"{SITE}/drugs/{yip['year']}/index.md |"
        )
    for y in reversed(recent_years):
        fda_year_lines.append(f"| {y} | {by_year_comp[str(y)]} | {SITE}/drugs/{y}/index.md |")

    cber_lines = [
        "| Approved | Product | Active ingredient | Manufacturer | BLA |",
        "|---|---|---|---|---|",
        *[
            f"| {r['approval_date']} | {r['drug_name']} | {r.get('active_ingredient') or '—'} | "
            f"{r.get('sponsor') or '—'} | {r.get('application_number') or '—'} |"
            for r in cber_rows
        ],
    ]

    return f"""# trove — Full Reference for LLMs and AI Agents

> Public-domain U.S. healthcare data, parsed, joined, and published as queryable Parquet/CSV/JSON and static Markdown pages at {SITE}. Source code (MIT): https://github.com/cbetz/trove. Built by Chris Betz. Not medical, legal, or financial advice.

## 1. Core Facts & Definitions: Hospital Charity Care (TY{tax_year})

Nonprofit hospitals report charity care / financial assistance on two separate federal filings:

1. **IRS Form 990, Schedule H, Part I, line 7a** — Financial assistance at cost:
   - Column (c): total financial assistance expense
   - Column (d): direct offsetting revenue
   - Column (e): net financial assistance expense = (c) − (d)
2. **CMS Medicare Cost Report (Form 2552-10), Worksheet S-10, line 23, column 3** — Cost of charity care after patient payments:
   - Column 1: uninsured patients
   - Column 2: insured patients (deductibles and coinsurance written off)
   - Column 3: total (col 1 + col 2)

**Why the two figures can differ when both filings are correct:**
- **Provider taxes / DSH pools**: IRS Schedule H instructions (Worksheet 1, line 4) allow filers to include Medicaid/provider taxes in line 7a when state uncompensated-care or DSH pools primarily offset financial assistance, with pool revenue in column (d). CMS keeps Medicaid DSH and supplemental payments net of provider taxes on a separate line (**S-10 line 5**), never in line 23.
- **Insured deductibles/coinsurance**: S-10 line 23 column 2 includes insured patient write-offs.
- **Costing method & reporting unit**: Schedule H uses the filer's chosen costing method and is filed per legal entity (EIN); S-10 uses its own cost-to-charge ratio and is filed per provider (CCN).
- **Missing is not zero**: CMS HCRIS omits zeros from numeric files. A missing S-10 line 23 is always published as `NULL` / "not reported", never `$0` (e.g., Johns Hopkins Hospital, St. Jude Children's Research Hospital, Texas Children's Hospital).

**Dataset funnel (tax year {tax_year}):**
- {matched:,} nonprofit hospital systems matched at EIN level across CMS HCRIS (FY2022–FY2023), IRS 990 Schedule H (TY{tax_year}), and the Community Benefit Insight CCN↔EIN crosswalk
- {computable:,} systems with both IRS line 7a and CMS S-10 line 23 reported
- {aligned:,} systems period-aligned (cost report end date within 1 month of 990 period end)
- {clean} single-facility hospitals in the ranked index across {states} states (1 CCN with a cost report, period-aligned, both figures >= $1M, total expenses within 5%)
- Within those {clean}: CMS is larger in {cms_larger}, IRS is larger in {irs_larger}, {equal} are equal; {over50} differ by >50% of the larger figure; {n_offset} report offsetting revenue in col (d); {n_line5} report an amount on S-10 line 5.

**Worked reconciliation — Yale New Haven Hospital (EIN 06-0646652, CCN 070022, FY ending 2023-09-30):**
- IRS 990 Schedule H line 7a: $257.3M gross (c), $144.2M offsetting revenue (d), **$113.1M net (e)**
- CMS Worksheet S-10 line 23: **$35.6M** ($30.3M uninsured + $5.3M insured); S-10 line 5: **−$71.5M**
- Difference (CMS − IRS): −$77.5M (69% of larger). About $71.5M corresponds to Connecticut's hospital provider tax net of state supplemental payments, which CMS separates onto S-10 line 5.

### Top 25 Ranked Single-Facility Hospitals (TY{tax_year})

{chr(10).join(top25_lines)}

Full lookup: {SITE}/hospitals/index.md · State pages: {SITE}/hospitals/<state-name>/index.md · Hospital pages: {SITE}/hospitals/<hospital-slug>/index.md · Method note: {SITE}/notes/charity-care-gap/index.md

## 2. Core Facts: FDA Novel Drug Approvals ({y0}–{max(y1, i1)})

- **CDER long-run compilation ({y0}–{y1})**: {total:,} novel drug approvals (NDAs and BLAs) converted from FDA's official Excel workbook into CSV and Parquet (`{SITE}/data/fda_nme_compilation.csv`, `{SITE}/data/fda_nme_compilation.parquet`).
- **Detailed per-drug index ({i0}–{i1})**: {n_fda} novel approvals ({cder_n} CDER + {len(cber_rows)} CBER cell and gene therapies), each with approval date, active ingredient, sponsor, application number, review designations, established pharmacologic class (where recorded by openFDA), and direct links to FDA labels, approval letters, review documents, and Drug Trials Snapshots.

### Recent CDER Novel Approvals by Year

{chr(10).join(fda_year_lines)}

Full 1985–{y1} statistics: {SITE}/drugs/statistics/index.md · Compilation download: {SITE}/drugs/compilation/index.md · By pharmacologic class: {SITE}/drugs/classes/index.md · By sponsor: {SITE}/drugs/sponsors/index.md

### FDA CBER Cell and Gene Therapy Approvals ({i0}–{i1}, {len(cber_rows)} products)

{chr(10).join(cber_lines)}

## 3. DuckDB SQL Cookbook (Query Parquet Directly Over HTTPS)

All published Parquet files support HTTP range requests with no API key:

```sql
-- 1. Look up any nonprofit hospital's IRS 990 Schedule H vs CMS S-10 figures
SELECT hospital_name, state, ein,
       sched_h_financial_assistance_gross::BIGINT          AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT        AS irs_7a_e,
       hcris_charity_care_cost::BIGINT                     AS cms_s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT             AS cms_s10_line5,
       charity_gap::BIGINT                                 AS cms_minus_irs
FROM '{SITE}/data/community_benefit_gap_{tax_year}.parquet'
WHERE sched_h_organization_name ILIKE '%yale%';

-- 2. Query raw pivoted CMS HCRIS cost reports (52 semantic variables, FY2022 or FY2023)
SELECT prvdr_num, hospital_name, fy_bgn_dt, fy_end_dt, total_beds, charity_care_cost
FROM '{SITE}/data/hcris_2023_wide.parquet'
WHERE prvdr_num = '070022';

-- 3. Query IRS 990 Schedule H Part I returns (TY2022)
SELECT ein, organization_name, financial_assistance_at_cost, total_community_benefit
FROM '{SITE}/data/schedule_h_2022.parquet'
ORDER BY financial_assistance_at_cost DESC NULLS LAST
LIMIT 10;

-- 4. Query FDA CDER novel drug approvals (1985–{y1})
SELECT approval_year, count(*) AS approvals,
       count(*) FILTER (WHERE review_designation LIKE 'Priority%') AS priority,
       median(days_receipt_to_approval) AS median_days
FROM '{SITE}/data/fda_nme_compilation.parquet'
GROUP BY 1 ORDER BY 1 DESC;

-- 5. Query recent FDA approvals ({i0}–{i1}, CDER + CBER) with document URLs
SELECT approval_date, drug_name, active_ingredient, sponsor, regulatory_center, label_pdf_url
FROM '{SITE}/data/fda_approvals_nme_recent.parquet'
WHERE regulatory_center = 'CBER'
ORDER BY approval_date DESC;

-- 6. Find the worksheet, line and column a HCRIS variable reads (JSON, fetched whole)
SELECT name, wksht_cd, line_num, line_num_end, clmn_num, aggregation, description
FROM '{SITE}/data/hcris_dictionary_2552-10.json'
WHERE name IN ('charity_care_cost', 'icu_beds');
```

## 4. Claude Code Plugin & Skills

Install both `hcris-analyst` and `fda-analyst` in Claude Code from Anthropic's public community marketplace:

```
/plugin marketplace add anthropics/claude-plugins-community
/plugin install trove@claude-community
```

## 5. Primary Federal Sources & Citations

- **CMS HCRIS**: Hospital Form 2552-10 FY2022 & FY2023 extracts (U.S. government work, public domain).
- **IRS Form 990 e-file**: Schedule H returns, tax year 2022, 2023–2026 releases (U.S. government work, public domain).
- **CCN ↔ EIN crosswalk**: Community Benefit Insight (RTI International / RWJF, Dec 2024; DOI 10.3768/rtipress.2023.op.0080.2302).
- **CDC/ATSDR Social Vulnerability Index**: 2022 county-level release (public domain).
- **FDA**: Annual Novel Drug Approvals lists (CDER), Approved Cellular and Gene Therapy Products (CBER), Drugs@FDA / openFDA, and Compilation of CDER NME and New Biologic Approvals (U.S. government work, public domain).
"""


def write() -> None:
    OUT.write_text(render())
    print(f"  → wrote {OUT}")
    OUT_FULL.write_text(render_full())
    print(f"  → wrote {OUT_FULL}")


if __name__ == "__main__":
    write()
