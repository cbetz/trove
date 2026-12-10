"""Generate the hospital section's static pages from the published data bundles.

Writes:
- ``web/hospitals/<state-slug>/`` — one page per U.S. state + DC (51 pages),
  listing every matched nonprofit hospital system in that state: first the
  ranked single-facility hospitals (linking to their dedicated pages), then all
  other matched systems (multi-hospital systems, non-aligned periods, smaller
  filers, and systems missing one line).
- ``web/hospitals/<hospital-slug>/`` — one page for each of the 493 ranked
  single-facility hospitals, opening with a plain-language side-by-side summary
  of IRS Form 990 Schedule H line 7a and CMS Worksheet S-10 line 23, followed by
  the filing components, direct links to ProPublica and data.cms.gov, same-state
  peers, a DuckDB query, and Claude skill prompts.
- Each generated page has a Markdown twin at ``index.md``.
- Splices the static top-25 ranked table and 51 state links into
  ``web/hospitals/index.html`` so crawlers and no-JS readers see real content.
- Updates every ``/hospitals/<slug>/`` entry in ``web/sitemap.xml`` (leaving
  ``/hospitals/`` itself and all other entries untouched).

Usage: ``uv run python scripts/build_hospital_pages.py``
"""

from __future__ import annotations

import json
import re
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

from fda_site_common import (
    PERSON,
    PUBLISHER,
    REPO_URL,
    SITE,
    breadcrumbs,
    esc,
    fmt_date_long,
    page_shell,
    slugify,
    splice,
    title_case,
    update_sitemap_section,
    url_attr,
    write_page,
)

INDEX_SRC = Path("web/data/charity_care_gap_index_2022.json")
FULL_SRC = Path("web/data/community_benefit_gap_2022.json")
OUT_DIR = Path("web/hospitals")
HOSPITALS_INDEX = OUT_DIR / "index.html"

PLUGIN_INSTALL = """/plugin marketplace add anthropics/claude-plugins-community
/plugin install trove@claude-community"""

CMS_DATASET = {
    2022: "8457c184-a531-40db-8597-2497fec80c7a",
    2023: "f08d4c46-c0e4-4bcb-a54a-c62c87d59251",
}

STATUS_LABELS = {
    "as_submitted": "as submitted",
    "settled_without_audit": "settled without audit",
    "settled_with_audit": "settled with audit",
    "amended": "amended",
    "reopened": "reopened",
}

STATES: dict[str, str] = {
    "AL": "Alabama",
    "AK": "Alaska",
    "AZ": "Arizona",
    "AR": "Arkansas",
    "CA": "California",
    "CO": "Colorado",
    "CT": "Connecticut",
    "DE": "Delaware",
    "DC": "District of Columbia",
    "FL": "Florida",
    "GA": "Georgia",
    "HI": "Hawaii",
    "ID": "Idaho",
    "IL": "Illinois",
    "IN": "Indiana",
    "IA": "Iowa",
    "KS": "Kansas",
    "KY": "Kentucky",
    "LA": "Louisiana",
    "ME": "Maine",
    "MD": "Maryland",
    "MA": "Massachusetts",
    "MI": "Michigan",
    "MN": "Minnesota",
    "MS": "Mississippi",
    "MO": "Missouri",
    "MT": "Montana",
    "NE": "Nebraska",
    "NV": "Nevada",
    "NH": "New Hampshire",
    "NJ": "New Jersey",
    "NM": "New Mexico",
    "NY": "New York",
    "NC": "North Carolina",
    "ND": "North Dakota",
    "OH": "Ohio",
    "OK": "Oklahoma",
    "OR": "Oregon",
    "PA": "Pennsylvania",
    "RI": "Rhode Island",
    "SC": "South Carolina",
    "SD": "South Dakota",
    "TN": "Tennessee",
    "TX": "Texas",
    "UT": "Utah",
    "VT": "Vermont",
    "VA": "Virginia",
    "WA": "Washington",
    "WV": "West Virginia",
    "WI": "Wisconsin",
    "WY": "Wyoming",
}

STATE_SLUGS: dict[str, str] = {code: slugify(name) for code, name in STATES.items()}
MAX_PEERS = 8


def ein_key(ein: str) -> str:
    return str(int(str(ein)))


def ein_fmt(ein: str) -> str:
    s = str(ein).zfill(9)
    return f"{s[:2]}-{s[2:]}"


def money(v: int | float | None) -> str:
    if v is None:
        return "not reported"
    n = round(float(v))
    return f"−${abs(n):,}" if n < 0 else f"${n:,}"


def money_signed(v: int | float | None) -> str:
    if v is None:
        return "—"
    n = round(float(v))
    if n > 0:
        return f"+${n:,}"
    if n < 0:
        return f"−${abs(n):,}"
    return "$0"


def usd_short(v: int | float | None) -> str:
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


def usd_short_signed(v: int | float | None) -> str:
    if v is None:
        return "—"
    n = float(v)
    if n > 0:
        return "+" + usd_short(n)
    return usd_short(n)


def pct_txt(p: float | None) -> str:
    if p is None:
        return "—"
    return f"{round(abs(p) * 100)}%"


def ordinal(n: int) -> str:
    if 11 <= n % 100 <= 13:
        return f"{n}th"
    return f"{n}{ ({1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')) }"


def status_txt(s: str | None) -> str:
    if not s:
        return "—"
    parts = list(dict.fromkeys(str(s).split(";")))
    return ", ".join(STATUS_LABELS.get(p, p.replace("_", " ")) for p in parts)


def fmt_period(begin: str | None, end: str | None) -> str:
    if begin and end:
        return f"{begin} to {end}"
    if end:
        return f"ending {end}"
    return "—"


def clean_name(raw: str | None) -> str:
    s = re.sub(r"\s+", " ", (raw or "").strip())
    return title_case(s)


def assign_hospital_slugs(rows: list[dict]) -> dict[str, str]:
    """Return ``{ein: slug}`` for every ranked hospital, disambiguating duplicates."""
    reserved = set(STATE_SLUGS.values())
    base_counts = Counter(slugify(r["name"]) for r in rows)
    used: set[str] = set()
    out: dict[str, str] = {}
    for r in rows:
        base = slugify(r["name"])
        if base_counts[base] > 1 or base in reserved:
            candidate = f"{base}-{r['state'].lower()}"
        else:
            candidate = base
        if candidate in used or candidate in reserved:
            candidate = f"{base}-{slugify(r.get('city') or '')}-{r['state'].lower()}"
        if candidate in used or candidate in reserved:
            candidate = f"{base}-{r['ein']}"
        used.add(candidate)
        out[r["ein"]] = candidate
    return out


def cms_fy(fy_begin: str | None) -> int:
    return 2022 if fy_begin and fy_begin < "2022-10-01" else 2023


def cms_api_url(ccn: str, fy: int) -> str:
    return (
        f"https://data.cms.gov/data-api/v1/dataset/{CMS_DATASET[fy]}/data"
        f"?filter[Provider%20CCN]={ccn}"
    )


def propublica_url(ein: str, object_id: str | None) -> str:
    base = f"https://projects.propublica.org/nonprofits/organizations/{ein_key(ein)}"
    if object_id:
        return f"{base}/{object_id}/IRS990ScheduleH"
    return base


def hospital_footer(modified: str, state_code: str | None = None) -> str:
    st_link = (
        f'<a href="/hospitals/{STATE_SLUGS[state_code]}/">{esc(STATES[state_code])} hospitals</a> · '
        if state_code and state_code in STATE_SLUGS
        else ""
    )
    return (
        f'    <p><a href="/hospitals/">← All hospital reporting</a> · {st_link}'
        f'<a href="/notes/charity-care-gap/">Method note</a> · '
        f'<a href="/docs/hcris/">What is HCRIS?</a> · '
        f'<a href="/docs/schedule-h/">What is Schedule H?</a> · '
        f'<a href="{REPO_URL}">★ Star on GitHub</a></p>\n'
        f"    <p>Page updated {esc(fmt_date_long(modified))}. Built by "
        f'<a href="https://github.com/cbetz">Chris Betz</a> on personal time. '
        f"Not medical, legal, or financial advice. Corrections: "
        f'<a href="{REPO_URL}/issues">github.com/cbetz/trove/issues</a>.</p>\n'
        "    <p>Sources: CMS HCRIS Hospital Cost Reports (form 2552-10, FY2022–FY2023), "
        "IRS Form 990 e-file (Schedule H, TY2022), Community Benefit Insight CCN↔EIN crosswalk, "
        "and CDC/ATSDR Social Vulnerability Index 2022.</p>"
    )


# --- per-hospital page ------------------------------------------------------


def render_hospital(
    r: dict,
    full_row: dict | None,
    rank: int,
    total_ranked: int,
    slug: str,
    state_peers: list[tuple[int, dict, str]],
    tax_year: int,
    modified: str,
) -> tuple[str, str]:
    """Return ``(html, markdown)`` for one ranked single-facility hospital page."""
    name = r["name"]
    city = r.get("city") or ""
    st = r["state"]
    state_name = STATES.get(st, st)
    state_slug = STATE_SLUGS[st]
    ein = r["ein"]
    ccn = r["ccn"]
    path = f"/hospitals/{slug}/"

    irs = r["irs_7a"]
    irs_gross = r.get("irs_7a_gross")
    irs_offset = r.get("irs_7a_offset")
    cms = r["cms_s10"]
    cms_unins = r.get("cms_s10_uninsured")
    cms_ins = r.get("cms_s10_insured")
    line5 = r.get("cms_s10_line5")
    gap = r["gap"]
    gap_pct = r["gap_pct"]

    if gap > 0:
        direction = f"the CMS Worksheet S-10 figure is {usd_short(gap)} larger than the IRS Schedule H figure ({pct_txt(gap_pct)} of the larger figure)"
    elif gap < 0:
        direction = f"the IRS Schedule H figure is {usd_short(-gap)} larger than the CMS Worksheet S-10 figure ({pct_txt(gap_pct)} of the larger figure)"
    else:
        direction = "the two filings report the same amount"

    lead = (
        f"For tax year {tax_year} (fiscal period ending {r['period_end']}), {name} in "
        f"{city}, {st} reported {usd_short(irs)} ({money(irs)}) in net financial assistance "
        f"at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and {usd_short(cms)} "
        f"({money(cms)}) in charity care cost on its CMS Medicare cost report (Worksheet S-10, "
        f"line 23, column 3). Between the two filings, {direction}."
    )

    comp_bits: list[str] = []
    if irs_offset is not None and irs_offset > 0:
        comp_bits.append(
            f"On IRS Schedule H line 7a, {name} reported {money(irs_gross)} in gross expense "
            f"(column c) minus {money(irs_offset)} in direct offsetting revenue (column d)."
        )
    if cms_unins is not None or cms_ins is not None:
        comp_bits.append(
            f"On CMS Worksheet S-10 line 23, the total splits into {money(cms_unins)} for "
            f"uninsured patients (column 1) and {money(cms_ins)} for insured patients (column 2)."
        )
    if line5 is not None:
        comp_bits.append(
            f"The cost report also shows {money(line5)} on Worksheet S-10 line 5 (Medicaid DSH "
            f"and supplemental payments net of provider taxes), which CMS keeps separate from "
            f"line 23 charity care."
        )
    caveat = (
        "The two lines are defined differently, so they can differ even when both filings are "
        "completed according to their instructions. A difference is a reason to inspect the "
        "components of both filings, not by itself evidence that either filing is incorrect."
    )

    # Facts table
    facts: list[tuple[str, str, str]] = []

    def add(label: str, text: object, markup: str | None = None) -> None:
        if text not in (None, ""):
            facts.append((label, str(text), markup if markup is not None else esc(text)))

    add("Hospital", name)
    add(
        "Location",
        f"{city}, {state_name}",
        f'{esc(city)}, <a href="/hospitals/{state_slug}/">{esc(state_name)}</a>',
    )
    add("EIN (IRS)", ein_fmt(ein))
    add("CCN (CMS)", ccn)
    add("Ranked index position", f"#{rank} of {total_ranked} by dollar difference (TY{tax_year})")
    add("IRS 990 Sch. H line 7a (e) net", money(irs))
    if irs_gross is not None:
        add("IRS 990 Sch. H line 7a (c) gross", money(irs_gross))
    if irs_offset is not None:
        add("IRS 990 Sch. H line 7a (d) offset", money(irs_offset))
    if r.get("irs_7b") is not None:
        add("IRS 990 Sch. H line 7b Medicaid (net)", money(r["irs_7b"]))
    if full_row and full_row.get("cb_990") is not None:
        cb_str = money(full_row["cb_990"])
        if full_row.get("cb_pct") is not None:
            cb_str += f" ({full_row['cb_pct']:.1f}% of 990 expenses)"
        add("IRS 990 total community benefit", cb_str)
    add("IRS 990 tax period", fmt_period(r.get("period_begin"), r.get("period_end")))
    add("CMS S-10 line 23 col 3 (total)", money(cms))
    if cms_unins is not None:
        add("CMS S-10 line 23 col 1 (uninsured)", money(cms_unins))
    if cms_ins is not None:
        add("CMS S-10 line 23 col 2 (insured)", money(cms_ins))
    if line5 is not None:
        add("CMS S-10 line 5 (DSH / provider tax)", money(line5))
    if full_row and full_row.get("hcris_uncomp") is not None:
        add("CMS S-10 line 30 (uncompensated care)", money(full_row["hcris_uncomp"]))
    add("CMS cost report period", fmt_period(r.get("hcris_fy_begin"), r.get("hcris_fy_end")))
    add("CMS cost report status", status_txt(r.get("hcris_status")))
    add("Difference (CMS − IRS)", f"{money_signed(gap)} ({pct_txt(gap_pct)} of larger)")
    if full_row and full_row.get("exp_990") is not None:
        add("Total expenses (IRS 990)", money(full_row["exp_990"]))
    if full_row and full_row.get("hcris_opex") is not None:
        add("Total operating expenses (CMS G-3)", money(full_row["hcris_opex"]))
    if r.get("svi_overall_pct") is not None:
        add(
            "Home-county CDC SVI (2022)",
            f"{ordinal(round(r['svi_overall_pct']))} national percentile",
        )

    fy = cms_fy(r.get("hcris_fy_begin"))
    pp_url = propublica_url(ein, r.get("object_id"))
    cms_url = cms_api_url(ccn, fy)

    title = f"{name} ({city}, {st}) charity care: IRS 990 vs CMS S-10 | trove"
    description = (
        f"{name} ({city}, {st}) TY{tax_year} charity care: {usd_short(irs)} on IRS Form 990 "
        f"Schedule H line 7a vs {usd_short(cms)} on CMS Worksheet S-10 line 23, with filing "
        f"components and direct links to both federal filings."
    )

    fact_html = "\n".join(
        f"    <div><dt>{esc(label)}</dt><dd>{markup}</dd></div>" for label, _, markup in facts
    )

    peers_html = ""
    peers_md: list[str] = []
    other_peers = [(rk, p, ps) for rk, p, ps in state_peers if p["ein"] != ein][:MAX_PEERS]
    if other_peers:
        items = "\n".join(
            f'    <li><a href="/hospitals/{ps}/">{esc(p["name"])}</a> '
            f'<span class="when">({esc(p["city"])}) · IRS {esc(usd_short(p["irs_7a"]))} · '
            f"CMS {esc(usd_short(p['cms_s10']))}</span></li>"
            for _, p, ps in other_peers
        )
        peers_html = (
            f"\n  <h2>Other ranked hospitals in {esc(state_name)}</h2>\n"
            f'  <ul class="related">\n{items}\n  </ul>\n'
        )
        peers_md = [
            "",
            f"## Other ranked hospitals in {state_name}",
            "",
            *[
                f"- [{p['name']}]({SITE}/hospitals/{ps}/index.md) ({p['city']}): "
                f"IRS {usd_short(p['irs_7a'])}, CMS {usd_short(p['cms_s10'])}"
                for _, p, ps in other_peers
            ],
        ]

    sql = (
        "SELECT hospital_name, ein,\n"
        "       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,\n"
        "       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,\n"
        "       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,\n"
        "       hcris_charity_care_cost::BIGINT AS s10_line23,\n"
        "       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5\n"
        f"FROM '{SITE}/data/community_benefit_gap_{tax_year}.parquet'\n"
        f"WHERE ein = '{ein}';"
    )

    body = f"""  <header>
    <h1>{esc(name)} charity care</h1>
    <p class="subtitle">{esc(city)}, {esc(state_name)} · EIN {esc(ein_fmt(ein))} · CCN {esc(ccn)} · tax year {tax_year}</p>
  </header>

  <p class="lead">{esc(lead)}</p>
{"".join(f"  <p>{esc(p)}</p>{chr(10)}" for p in comp_bits)}  <p class="callout">{esc(caveat)}</p>

  <h2>Filing components (tax year {tax_year})</h2>
  <dl class="facts">
{fact_html}
  </dl>
  <p class="note">See <a href="/notes/charity-care-gap/">how to read a difference</a>, <a href="/docs/schedule-h/">what IRS Form 990 Schedule H measures</a>, and <a href="/docs/hcris/">what CMS HCRIS Worksheet S-10 measures</a>.</p>

  <h2>Source filings</h2>
  <ul class="links">
    <li><a href="{url_attr(pp_url)}" rel="noopener">IRS Form 990 Schedule H on ProPublica Nonprofit Explorer ↗</a><span class="what">The tax year {tax_year} return filed under EIN {esc(ein_fmt(ein))}.</span></li>
    <li><a href="{url_attr(cms_url)}" rel="noopener">CMS Hospital Provider Cost Report record (FY{fy}, JSON) ↗</a><span class="what">CMS data.cms.gov record for CCN {esc(ccn)}; “Cost of Charity Care” is S-10 line 23 col 3.</span></li>
    <li><a href="/hospitals/#h={ein_key(ein)}">Open {esc(name)} in the interactive lookup →</a><span class="what">Compare alongside all 2,099 matched nonprofit hospital systems.</span></li>
  </ul>
{peers_html}  <p><a href="/hospitals/{state_slug}/">All matched nonprofit hospitals in {esc(state_name)} →</a> · <a href="/hospitals/">Full U.S. lookup &amp; ranked index →</a></p>

  <h2>Query with DuckDB or Claude Code</h2>
<pre><code>{esc(sql)}</code></pre>
  <p>Or install the <a href="/skills/hcris-analyst/"><code>hcris-analyst</code> Claude Code skill</a> and ask: <em>"Show IRS Schedule H line 7a and CMS S-10 line 23 side by side for {esc(name)}."</em></p>
<pre><code>{esc(PLUGIN_INSTALL)}</code></pre>"""

    nodes = [
        {
            "@context": "https://schema.org",
            "@type": "Hospital",
            "name": name,
            "url": f"{SITE}{path}",
            "taxID": ein_fmt(ein),
            "identifier": [
                {"@type": "PropertyValue", "name": "EIN", "value": ein_fmt(ein)},
                {"@type": "PropertyValue", "name": "CMS CCN", "value": ccn},
            ],
            "address": {
                "@type": "PostalAddress",
                "addressLocality": city,
                "addressRegion": st,
                "addressCountry": "US",
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": f"{name} charity care: IRS 990 Schedule H vs CMS S-10",
            "description": description,
            "url": f"{SITE}{path}",
            "isPartOf": {"@type": "WebSite", "name": "trove", "url": f"{SITE}/"},
            "author": PERSON,
            "publisher": PUBLISHER,
            "dateModified": modified,
            "isBasedOn": [pp_url, cms_url],
        },
        breadcrumbs(
            [
                ("trove", "/"),
                ("Hospital reporting", "/hospitals/"),
                (state_name, f"/hospitals/{state_slug}/"),
                (name, path),
            ]
        ),
    ]

    html_out = page_shell(
        title=title,
        description=description,
        path=path,
        og_title=f"{name} ({city}, {st}) — IRS 990 Schedule H vs CMS S-10 charity care",
        nodes=nodes,
        crumbs_html=(
            f'<a href="/">trove</a> / <a href="/hospitals/">Hospital reporting</a> / '
            f'<a href="/hospitals/{state_slug}/">{esc(state_name)}</a> / {esc(name)}'
        ),
        body=body,
        footer=hospital_footer(modified, st),
        markdown_path=f"{path}index.md",
    )

    md = [
        f"# {name} charity care ({city}, {state_name}, TY{tax_year})",
        "",
        lead,
        "",
        *[p + "\n" for p in comp_bits],
        caveat,
        "",
        f"## Filing components (tax year {tax_year})",
        "",
        *[f"- {label}: {text}" for label, text, _ in facts],
        "",
        "## Source filings",
        "",
        f"- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer]({pp_url})",
        f"- [CMS Hospital Provider Cost Report record (FY{fy}, JSON)]({cms_url})",
        f"- [Interactive lookup card]({SITE}/hospitals/#h={ein_key(ein)})",
        *peers_md,
        "",
        "## DuckDB query",
        "",
        "```sql",
        sql,
        "```",
        "",
        f"Page: {SITE}{path} (updated {modified}). All {state_name} hospitals: "
        f"{SITE}/hospitals/{state_slug}/. Not medical, legal, or financial advice.",
        "",
    ]
    return html_out, "\n".join(md)


# --- per-state page ---------------------------------------------------------


def render_state(
    st: str,
    ranked_in_state: list[tuple[int, dict, str]],
    all_in_state: list[dict],
    tax_year: int,
    modified: str,
) -> tuple[str, str]:
    """Return ``(html, markdown)`` for one state's nonprofit hospital page."""
    state_name = STATES[st]
    slug = STATE_SLUGS[st]
    path = f"/hospitals/{slug}/"

    ranked_eins = {r["ein"] for _, r, _ in ranked_in_state}
    n_total = len(all_in_state)
    n_both = sum(1 for r in all_in_state if r.get("computable"))
    n_ranked = len(ranked_in_state)
    n_offset = sum(1 for _, r, _ in ranked_in_state if (r.get("irs_7a_offset") or 0) > 0)
    n_line5 = sum(1 for _, r, _ in ranked_in_state if r.get("cms_s10_line5") is not None)

    lead = (
        f"trove matches <strong>{n_total:,} nonprofit hospital "
        f"{'system' if n_total == 1 else 'systems'} in {esc(state_name)}</strong> across IRS Form 990 "
        f"Schedule H (tax year {tax_year}) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). "
        f"{n_both:,} have both figures reported"
        + (
            f", and {n_ranked:,} {'meets' if n_ranked == 1 else 'meet'} the single-facility, "
            f"same-period criteria for the ranked index"
            if n_ranked
            else "; none meet all four single-facility, same-period criteria for the ranked index"
        )
        + "."
    )
    comp_note = (
        f"Among the {n_ranked} ranked single-facility hospitals in {state_name}, {n_offset} list "
        f"direct offsetting revenue in IRS line 7a column (d) and {n_line5} report an amount on "
        f"CMS Worksheet S-10 line 5. "
        if n_ranked
        else ""
    ) + (
        "The two lines are defined differently, so they can differ even when both filings are "
        "completed correctly. A missing figure is published as not reported, never $0."
    )

    # Table 1: ranked hospitals in state
    ranked_section_html = ""
    ranked_md: list[str] = []
    if ranked_in_state:
        r_rows = "\n".join(
            "        <tr>"
            f'<td class="num">{rk}</td>'
            f'<td><a href="/hospitals/{hslug}/">{esc(r["name"])}</a><br>'
            f'<span class="when">{esc(r["city"])} · EIN {esc(ein_fmt(r["ein"]))}</span></td>'
            f'<td class="num">{esc(usd_short(r["irs_7a"]))}</td>'
            f'<td class="num">{esc(usd_short(r["cms_s10"]))}</td>'
            f'<td class="num">{esc(usd_short_signed(r["gap"]))}</td>'
            f'<td class="num">{esc(pct_txt(r["gap_pct"]))}</td>'
            "</tr>"
            for rk, r, hslug in ranked_in_state
        )
        ranked_section_html = f"""  <h2>Ranked single-facility hospitals in {esc(state_name)} ({n_ranked})</h2>
  <p class="note">One cost report under the EIN, fiscal periods ending within one month of each other, both figures at least $1M, and total expenses within 5%. Click any hospital for filing components and source links.</p>
  <div class="scroll">
    <table>
      <caption>{esc(state_name)} hospitals in the TY{tax_year} ranked index, ordered by national dollar-difference rank.</caption>
      <thead><tr><th class="num">#</th><th>Hospital</th><th class="num">IRS 7a (net)</th><th class="num">CMS S-10 L23</th><th class="num">CMS − IRS</th><th class="num">% of larger</th></tr></thead>
      <tbody>
{r_rows}
      </tbody>
    </table>
  </div>"""
        ranked_md = [
            f"## Ranked single-facility hospitals in {state_name} ({n_ranked})",
            "",
            "| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |",
            "|---:|---|---|---:|---:|---:|---:|",
            *[
                f"| {rk} | [{r['name']}]({SITE}/hospitals/{hslug}/index.md) | {r['city']} | "
                f"{usd_short(r['irs_7a'])} | {usd_short(r['cms_s10'])} | "
                f"{usd_short_signed(r['gap'])} | {pct_txt(r['gap_pct'])} |"
                for rk, r, hslug in ranked_in_state
            ],
            "",
        ]

    # Table 2: other matched systems in state
    others = [r for r in all_in_state if r["ein"] not in ranked_eins]
    others.sort(
        key=lambda r: (
            -(max(r.get("fa_990") or 0, r.get("hcris_charity") or 0, r.get("exp_990") or 0)),
            (r.get("system") or r.get("facility") or ""),
        )
    )
    other_section_html = ""
    other_md: list[str] = []
    if others:
        o_rows = []
        o_md_rows = []
        for r in others:
            n_ccn = r.get("ccns") or len(r.get("ccn_list") or []) or 1
            disp = clean_name(
                r["facility"]
                if n_ccn == 1 and r.get("facility")
                else r.get("system") or r.get("facility")
            )
            note_bits = []
            if n_ccn > 1:
                note_bits.append(f"{n_ccn} CCNs")
            if not r.get("computable"):
                note_bits.append("one line missing")
            elif not r.get("aligned"):
                note_bits.append("different periods")
            city = r.get("city") or ""
            sub = " · ".join(x for x in (city, f"EIN {ein_fmt(r['ein'])}", *note_bits) if x)
            o_rows.append(
                "        <tr>"
                f'<td><a href="/hospitals/#h={ein_key(r["ein"])}">{esc(disp)}</a><br>'
                f'<span class="when">{esc(sub)}</span></td>'
                f'<td class="num">{esc(usd_short(r.get("fa_990")))}</td>'
                f'<td class="num">{esc(usd_short(r.get("hcris_charity")))}</td>'
                f'<td class="nowrap">{esc(r.get("period_end") or "—")}</td>'
                "</tr>"
            )
            o_md_rows.append(
                f"| [{disp}]({SITE}/hospitals/#h={ein_key(r['ein'])}) | {city} | "
                f"{ein_fmt(r['ein'])} | {n_ccn} | {usd_short(r.get('fa_990'))} | "
                f"{usd_short(r.get('hcris_charity'))} | {r.get('period_end') or '—'} |"
            )
        other_section_html = f"""
  <h2>Other matched nonprofit hospital systems in {esc(state_name)} ({len(others)})</h2>
  <p class="note">Multi-hospital systems filed under one EIN, facilities under $1M on either line, non-aligned fiscal periods, or systems with one line not reported. Select any row to open its full breakdown in the interactive lookup.</p>
  <div class="scroll">
    <table>
      <caption>Additional matched nonprofit hospital systems in {esc(state_name)} (TY{tax_year}).</caption>
      <thead><tr><th>Hospital or system</th><th class="num">IRS 7a (net)</th><th class="num">CMS S-10 L23</th><th>990 period end</th></tr></thead>
      <tbody>
{chr(10).join(o_rows)}
      </tbody>
    </table>
  </div>"""
        other_md = [
            f"## Other matched nonprofit hospital systems in {state_name} ({len(others)})",
            "",
            "| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |",
            "|---|---|---|---:|---:|---:|---|",
            *o_md_rows,
            "",
        ]

    state_nav = "\n".join(
        f'    <li><a href="/hospitals/{STATE_SLUGS[code]}/">{code}</a></li>'
        if code != st
        else f"    <li><strong>{code}</strong></li>"
        for code in sorted(STATES)
    )
    sql = (
        "SELECT hospital_name, ein,\n"
        "       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,\n"
        "       hcris_charity_care_cost::BIGINT AS cms_s10_line23,\n"
        "       charity_gap::BIGINT AS cms_minus_irs\n"
        f"FROM '{SITE}/data/community_benefit_gap_{tax_year}.parquet'\n"
        f"WHERE state = '{st}' AND period_aligned\n"
        "ORDER BY abs(charity_gap) DESC NULLS LAST;"
    )

    title = f"{state_name} nonprofit hospital charity care: IRS 990 vs CMS S-10 | trove"
    description = (
        f"Compare IRS Form 990 Schedule H line 7a and CMS Worksheet S-10 line 23 charity care "
        f"for all {n_total} matched nonprofit hospital systems in {state_name} (tax year {tax_year})."
    )

    body = f"""  <header>
    <h1>{esc(state_name)} nonprofit hospital charity care</h1>
    <p class="subtitle">{n_total:,} matched nonprofit hospital systems · {n_ranked:,} in the ranked single-facility index · tax year {tax_year}</p>
  </header>

  <p class="lead">{lead}</p>
  <p class="callout">{esc(comp_note)}</p>

{ranked_section_html}
{other_section_html}

  <h2>Query {esc(state_name)} hospitals with DuckDB</h2>
<pre><code>{esc(sql)}</code></pre>
  <p>Or install the <a href="/skills/hcris-analyst/"><code>hcris-analyst</code> Claude Code skill</a> and ask: <em>"Which {esc(state_name)} hospitals have the largest difference between IRS Schedule H 7a and CMS S-10 line 23?"</em></p>

  <h2>Browse another state</h2>
  <ul class="yearnav">
{state_nav}
  </ul>"""

    nodes = [
        {
            "@context": "https://schema.org",
            "@type": "Dataset",
            "name": f"{state_name} nonprofit hospital charity care: IRS Schedule H vs CMS S-10 (TY{tax_year})",
            "description": description,
            "url": f"{SITE}{path}",
            "license": "https://opensource.org/licenses/MIT",
            "isAccessibleForFree": True,
            "creator": PERSON,
            "publisher": PUBLISHER,
            "temporalCoverage": f"{tax_year}/{tax_year + 1}",
            "spatialCoverage": f"{state_name}, United States",
            "dateModified": modified,
            "distribution": [
                {
                    "@type": "DataDownload",
                    "encodingFormat": "text/csv",
                    "contentUrl": f"{SITE}/data/community_benefit_gap_{tax_year}.csv",
                },
                {
                    "@type": "DataDownload",
                    "encodingFormat": "application/vnd.apache.parquet",
                    "contentUrl": f"{SITE}/data/community_benefit_gap_{tax_year}.parquet",
                },
            ],
        },
        breadcrumbs(
            [
                ("trove", "/"),
                ("Hospital reporting", "/hospitals/"),
                (state_name, path),
            ]
        ),
    ]

    html_out = page_shell(
        title=title,
        description=description,
        path=path,
        og_title=f"{state_name} nonprofit hospital charity care (TY{tax_year}) — IRS 990 vs CMS S-10",
        nodes=nodes,
        crumbs_html=(
            f'<a href="/">trove</a> / <a href="/hospitals/">Hospital reporting</a> / '
            f"{esc(state_name)}"
        ),
        body=body,
        footer=hospital_footer(modified),
        markdown_path=f"{path}index.md",
        wide=True,
    )

    lead_plain = re.sub(r"<[^>]+>", "", lead)
    md = [
        f"# {state_name} nonprofit hospital charity care (TY{tax_year})",
        "",
        lead_plain,
        "",
        comp_note,
        "",
        *ranked_md,
        *other_md,
        f"## Query {state_name} hospitals with DuckDB",
        "",
        "```sql",
        sql,
        "```",
        "",
        f"Page: {SITE}{path} (updated {modified}). Full U.S. lookup: {SITE}/hospitals/. "
        "Not medical, legal, or financial advice.",
        "",
    ]
    return html_out, "\n".join(md)


# --- static blocks spliced into web/hospitals/index.html --------------------


def render_static_top25(ranked_rows: list[dict], slugs: dict[str, str]) -> str:
    """Static HTML rows for the first 25 ranked hospitals so crawlers see real content."""
    out: list[str] = []
    for i, r in enumerate(ranked_rows[:25], start=1):
        hslug = slugs[r["ein"]]
        cls = "pos" if r["gap"] > 0 else "neg" if r["gap"] < 0 else ""
        out.append(
            f'<tr role="row" data-ein="{ein_key(r["ein"])}">'
            f'<td role="cell" class="l b-rank">{i}</td>'
            f'<td role="cell" class="l b-name"><a href="/hospitals/{hslug}/">{esc(r["name"])}</a>'
            f'<span class="b-place">{esc(r["city"])}, {esc(r["state"])}</span></td>'
            f'<td role="cell" data-label="IRS 7a (net)">{esc(usd_short(r["irs_7a"]))}</td>'
            f'<td role="cell" data-label="CMS S-10 L23">{esc(usd_short(r["cms_s10"]))}</td>'
            f'<td role="cell" class="{cls}" data-label="CMS − IRS">{esc(usd_short_signed(r["gap"]))}</td>'
            f'<td role="cell" class="b-pct" data-label="% of larger">{esc(pct_txt(r["gap_pct"]))}</td>'
            "</tr>"
        )
    return "\n".join(out)


def render_state_links(all_rows: list[dict]) -> str:
    counts = Counter(r.get("state") for r in all_rows if r.get("state") in STATES)
    items = "\n".join(
        f'      <li><a href="/hospitals/{STATE_SLUGS[st]}/">{esc(STATES[st])}</a> '
        f'<span class="when">({counts[st]})</span></li>'
        for st in sorted(STATES, key=lambda c: STATES[c])
    )
    return f"""  <section class="narrow" id="by-state">
    <h2>Browse nonprofit hospitals by state</h2>
    <p>Every matched nonprofit hospital system grouped by state (counts in parentheses), with links to each ranked single-facility hospital's filing breakdown.</p>
    <ul class="state-links">
{items}
    </ul>
  </section>"""


def prune_stale_pages(keep: set[str]) -> list[str]:
    removed = []
    for d in sorted(OUT_DIR.iterdir()):
        if not d.is_dir() or d.name in keep:
            continue
        if not {f.name for f in d.iterdir()} <= {"index.html", "index.md"}:
            continue
        for f in d.iterdir():
            f.unlink()
        d.rmdir()
        removed.append(d.name)
    return removed


def main() -> None:
    index_data = json.loads(INDEX_SRC.read_text())
    full_data = json.loads(FULL_SRC.read_text())
    tax_year = index_data["tax_year"]
    ranked_rows = index_data["rows"]
    all_rows = full_data["rows"] + full_data.get("rows_not_computable", [])
    full_by_ein = {r["ein"]: r for r in all_rows}
    slugs = assign_hospital_slugs(ranked_rows)
    today = datetime.now(UTC).strftime("%Y-%m-%d")

    by_state_ranked: dict[str, list[tuple[int, dict, str]]] = {st: [] for st in STATES}
    for rank, r in enumerate(ranked_rows, start=1):
        by_state_ranked[r["state"]].append((rank, r, slugs[r["ein"]]))

    by_state_all: dict[str, list[dict]] = {st: [] for st in STATES}
    for r in all_rows:
        st = r.get("state")
        if st in by_state_all:
            by_state_all[st].append(r)

    entries: list[tuple[str, str, str, str]] = []

    # 1. Per-hospital pages (493 ranked)
    for rank, r in enumerate(ranked_rows, start=1):
        hslug = slugs[r["ein"]]
        out = OUT_DIR / hslug
        peers = by_state_ranked[r["state"]]

        def render_h(
            d: str,
            r: dict = r,
            rank: int = rank,
            hslug: str = hslug,
            peers: list[tuple[int, dict, str]] = peers,
        ) -> tuple[str, str]:
            return render_hospital(
                r,
                full_by_ein.get(r["ein"]),
                rank,
                len(ranked_rows),
                hslug,
                peers,
                tax_year,
                d,
            )

        modified = write_page(out / "index.html", lambda d, fn=render_h: fn(d)[0], today)
        (out / "index.md").write_text(render_h(modified)[1])
        entries.append((f"/hospitals/{hslug}/", modified, "yearly", "0.7"))

    # 2. Per-state pages (51 states + DC)
    for st in sorted(STATES):
        sslug = STATE_SLUGS[st]
        out = OUT_DIR / sslug

        def render_s(d: str, st: str = st) -> tuple[str, str]:
            return render_state(st, by_state_ranked[st], by_state_all[st], tax_year, d)

        modified = write_page(out / "index.html", lambda d, fn=render_s: fn(d)[0], today)
        (out / "index.md").write_text(render_s(modified)[1])
        entries.append((f"/hospitals/{sslug}/", modified, "yearly", "0.8"))

    # 3. Splice crawlable top-25 + state directory into web/hospitals/index.html
    page_text = HOSPITALS_INDEX.read_text()
    page_text = splice(page_text, "hospitals-static-board", render_static_top25(ranked_rows, slugs))
    page_text = splice(page_text, "hospitals-state-links", render_state_links(all_rows))
    HOSPITALS_INDEX.write_text(page_text)

    # 4. Prune stale directories & update sitemap
    keep = set(slugs.values()) | set(STATE_SLUGS.values())
    removed = prune_stale_pages(keep)
    if removed:
        print(f"  → removed {len(removed)} stale hospital page(s): {', '.join(removed)}")
    n_sitemap = update_sitemap_section("/hospitals/", entries)
    print(
        f"  → wrote {len(ranked_rows)} hospital pages + {len(STATES)} state pages under {OUT_DIR}/ "
        f"({n_sitemap} URLs updated in web/sitemap.xml)"
    )


if __name__ == "__main__":
    main()
