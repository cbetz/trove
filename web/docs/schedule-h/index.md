# What is IRS Form 990 Schedule H?

The community-benefit schedule that nonprofit hospitals attach to their annual tax return.

**Schedule H** is a schedule of **IRS Form 990**, the annual information return tax-exempt organizations file with the IRS. An organization that operates one or more hospital facilities files a Schedule H with its return, reporting the financial assistance and other community benefit it provided that tax year, along with bad debt, Medicare and facility information. Returns filed electronically are public, and the IRS publishes them in bulk.

## Where Schedule H comes from

Tax-exempt hospitals do not pay federal income tax and can issue tax-exempt bonds, and they are expected to provide benefit to their communities. Schedule H was introduced with the redesigned Form 990 for tax year 2008 as the place where that benefit is reported in a standard form. The Affordable Care Act in 2010 added section 501(r) of the tax code: a community health needs assessment (CHNA) every three years, a written financial assistance policy, limits on charges to patients eligible for financial assistance, and limits on extraordinary collection actions. Schedule H asks about each.

## Structure of Schedule H

Schedule H has six parts; the last is narrative:

- **Part I — Financial Assistance and Certain Other Community Benefits at Cost.** The main table. Line 7 has a row for financial assistance (7a), Medicaid (7b), other means-tested government programs (7c), community health improvement (7e), health professions education (7f), subsidized health services (7g), research (7h) and cash and in-kind contributions (7i), with totals on 7d, 7j and 7k. Each row has columns for (a) number of activities, (b) persons served, (c) total community benefit expense, (d) direct offsetting revenue, (e) net community benefit expense, which is (c) − (d), and (f) percent of total expense.
- **Part II — Community Building Activities.** Housing, economic development, environmental improvements, workforce development and similar activities.
- **Part III — Bad Debt, Medicare, and Collection Practices.** Bad debt expense, Medicare revenue and allowable cost, and the collection policy.
- **Part IV — Management Companies and Joint Ventures.**
- **Part V — Facility Information.** One section per hospital facility: CHNA, financial assistance policy, billing and collections.
- **Part VI — Supplemental Information.** Narrative explanations for lines in the other parts.

## Line 7a: financial assistance at cost

Line 7a is the cost of free or discounted care provided under the hospital's financial assistance policy. It has three dollar columns: (c) total expense, (d) direct offsetting revenue, and (e) net, which is (c) − (d). Trove publishes all three.

Under the Schedule H instructions (Worksheet 1), a filer enters Medicaid or provider taxes in the line 7a cost when payments from an uncompensated care pool or DSH program in its state are intended primarily to offset the cost of financial assistance, and reports the pool revenue as offsetting revenue in column (d). When the payments are primarily to offset the cost of Medicaid services, both go to line 7b instead; when state law does not make the purpose clear, the instructions allow a proportional split. This is a classification the instructions permit, and it depends on the state. The worksheet itself is not part of the public return.

## Form 990 Schedule H instructions: where they are and how they are organized

The IRS publishes the official **Instructions for Schedule H (Form 990)** each year, as a [web page](https://www.irs.gov/instructions/i990sh) and a [PDF](https://www.irs.gov/pub/irs-pdf/i990sh.pdf). The blank form is [f990sh.pdf](https://www.irs.gov/pub/irs-pdf/f990sh.pdf), and the IRS page [About Schedule H (Form 990)](https://www.irs.gov/forms-pubs/about-schedule-h-form-990) links the current revision and prior years. The instructions are the authority; this page is a guide to them.

**Who must file.** Under the instructions, an organization that answered "Yes" on Form 990, Part IV, line 20a must complete and attach Schedule H. That is a hospital organization that operated at least one hospital facility at any time during the tax year, a hospital facility being one a state requires to be licensed, registered or similarly recognized as a hospital. The organization files one Schedule H that combines its hospital facilities.

**The worksheets behind Part I, line 7.** The instructions include eight worksheets that filers can use to calculate the amounts in the Part I table. They are working papers: they are not filed with the return and are not public.

- Worksheet 1. Financial Assistance at Cost (Part I, line 7a)
- Worksheet 2. Ratio of Patient Care Cost to Charges (feeds the other worksheets)
- Worksheet 3. Medicaid and Other Means-Tested Government Health Programs (Part I, lines 7b and 7c)
- Worksheet 4. Community Health Improvement Services and Community Benefit Operations (Part I, line 7e)
- Worksheet 5. Health Professions Education (Part I, line 7f)
- Worksheet 6. Subsidized Health Services (Part I, line 7g)
- Worksheet 7. Research (Part I, line 7h)
- Worksheet 8. Cash and In-Kind Contributions for Community Benefit (Part I, line 7i)

The instructions describe Worksheet 1 as the way to calculate financial assistance "(sometimes referred to as 'charity care')" at cost for line 7a. The section on line 7a above explains the choice that worksheet gives a filer about provider taxes and uncompensated care pool payments, which is the main reason line 7a can differ from the charity-care line on the same hospital's Medicare cost report.

## Where the data lives

The IRS publishes Form 990 e-file submissions as XML, in ZIP files grouped by the year of release. A hospital's tax year 2022 return (a fiscal period that began in 2022) can be in the 2023, 2024, 2025 or 2026 release, depending on when it was filed. Trove's tax year 2022 ingest opens every ZIP in those four releases, 51 in all, and reads each return's own tax year, without relying on the IRS index files to locate returns. It found 2,360 returns with a Schedule H: 849 in the 2023 release, 1,464 in 2024, 47 in 2025 and none in 2026.

More than one return can exist for one EIN and tax year: an amended return, or a short-year return next to a full-year one. Trove's Schedule H file keeps every return found. Where one return per EIN is needed, trove takes a full-year return over a short-year one, then the latest period end, then the latest e-file timestamp, so an amended return is used over the original.

## Line 7a next to CMS Worksheet S-10 line 23

Hospitals also report a charity-care figure to CMS, on their Medicare cost report: [Worksheet S-10](https://troveproject.com/docs/hcris/), line 23, column 3, the cost of charity care after patient payments. Trove puts the two public figures side by side for every hospital it can match. They are not two measurements of one thing:

- **Provider taxes and state pool payments.** Line 7a can include provider taxes in cost, with pool revenue in column (d), under the condition above. The cost report keeps Medicaid DSH and supplemental payments, "net of associated provider taxes or assessments", on S-10 line 5, which is not part of line 23.
- **Insured patients.** S-10 line 23 column 2 counts deductibles and coinsurance written off for insured patients.
- **Costing method.** Schedule H asks for the filer's most accurate costing methodology (a cost accounting system, a cost-to-charge ratio, or another method). S-10 derives cost from charges with the worksheet's own cost-to-charge ratio.
- **Reporting unit.** A 990 is filed by a legal entity (an EIN), a cost report by a provider (a CCN). One EIN can cover several CCNs.
- **Fiscal period.** CMS groups cost reports into fiscal-year files by the date the reporting period begins. Trove takes, for each provider, the cost report whose period ends closest to the end of the 990's tax period, and marks a row period-aligned when the two end within one month.

The two lines are defined differently, so they can differ when both are filed correctly. A difference is a reason to open both filings and read the components; it does not, by itself, say anything about either filing. The [hospitals page](https://troveproject.com/hospitals/#how-to-read) walks through one hospital.

## How to use Schedule H data

- **Query trove's published Parquet file** with DuckDB over HTTPS. It has one row per tax year 2022 return with a Schedule H (2,360 returns, 2,295 EINs):

```
SELECT organization_name, tax_period_end,
       financial_assistance_at_cost_gross          AS line_7a_c,
       financial_assistance_at_cost_offset_revenue AS line_7a_d,
       financial_assistance_at_cost                AS line_7a_e
FROM read_parquet(
  'https://troveproject.com/data/schedule_h_2022.parquet')
WHERE ein = '060646652';
```
The [hospitals page](https://troveproject.com/hospitals/) shows line 7a next to the cost report figure for 2,099 matched nonprofit hospital systems, 1,904 of which have both figures.
- **Install the [hcris-analyst Claude Code skill](https://troveproject.com/skills/hcris-analyst/)** to ask questions in plain language about a specific hospital.
- **Download the XML from the IRS** via [irs.gov](https://www.irs.gov/charities-non-profits/form-990-series-downloads). The trove repository ([github.com/cbetz/trove](https://github.com/cbetz/trove)) has the parser.

## Columns in trove's Schedule H file

- **Identity and period:** `ein`, `organization_name`, `filer_city`, `filer_state`, `tax_period_begin`, `tax_period_end`, `tax_year`, `return_version`.
- **Provenance:** `object_id` (the IRS e-file object id, which identifies the exact return), `return_ts` (e-file timestamp), `amended_return`, `release_year`, `batch_id` (the ZIP it was found in).
- **Form 990 totals:** `total_revenue`, `total_expenses`.
- **Part I line 7, rows 7a to 7k:** for each row, column (e) under the row's name (for example `financial_assistance_at_cost`, `unreimbursed_medicaid`, `total_community_benefit`), column (c) with the suffix `_gross`, and column (d) with the suffix `_offset_revenue`.
- **Other:** `total_community_benefit_pct` (line 7k column (f), as a fraction), `bad_debt_expense` (Part III), `hospital_facility_count` (Part V).

A blank cell on the return is missing in the file; a reported 0 is 0. The full field list is in the [Schedule H field reference on GitHub](https://github.com/cbetz/trove/blob/main/plugin/skills/hcris-analyst/references/schedule_h.md).

## Citations

- IRS, [About Schedule H (Form 990)](https://www.irs.gov/forms-pubs/about-schedule-h-form-990) and the [Instructions for Schedule H](https://www.irs.gov/instructions/i990sh), including Worksheet 1 for line 7a.
- IRS, [Form 990 Series Downloads](https://www.irs.gov/charities-non-profits/form-990-series-downloads).
- Affordable Care Act, Section 9007 — additional requirements for charitable hospitals (26 U.S.C. § 501(r)).
- Returns used by trove: tax year 2022, from IRS e-file releases 2023 through 2026.
- CCN↔EIN crosswalk via Community Benefit Insight (RTI International / RWJF): RTI Press DOI 10.3768/rtipress.2023.op.0080.2302.

---

Canonical HTML: https://troveproject.com/docs/schedule-h/ (updated 2026-11-26). Overview for LLMs: https://troveproject.com/llms.txt · Full briefing: https://troveproject.com/llms-full.txt. Source code (MIT): https://github.com/cbetz/trove. Not medical, legal, or financial advice.
