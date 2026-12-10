# Newport Hospital charity care (Newport, Rhode Island, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Newport Hospital in Newport, RI reported $1.0M ($1,022,873) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.8M ($1,779,560) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $757K larger than the IRS Schedule H figure (43% of the larger figure).

On IRS Schedule H line 7a, Newport Hospital reported $2,309,102 in gross expense (column c) minus $1,286,229 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $1,677,091 for uninsured patients (column 1) and $102,469 for insured patients (column 2).

The cost report also shows −$2,374,614 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Newport Hospital
- Location: Newport, Rhode Island
- EIN (IRS): 05-0258914
- CCN (CMS): 410006
- Ranked index position: #342 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,022,873
- IRS 990 Sch. H line 7a (c) gross: $2,309,102
- IRS 990 Sch. H line 7a (d) offset: $1,286,229
- IRS 990 Sch. H line 7b Medicaid (net): $4,835,851
- IRS 990 total community benefit: $10,145,517 (7.1% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $1,779,560
- CMS S-10 line 23 col 1 (uninsured): $1,677,091
- CMS S-10 line 23 col 2 (insured): $102,469
- CMS S-10 line 5 (DSH / provider tax): −$2,374,614
- CMS S-10 line 30 (uncompensated care): $3,112,544
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$756,687 (43% of larger)
- Total expenses (IRS 990): $143,736,247
- Total operating expenses (CMS G-3): $138,342,000
- Home-county CDC SVI (2022): 28th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/50258914/202432279349301828/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=410006)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=50258914)

## Other ranked hospitals in Rhode Island

- [The Miriam Hospital](https://troveproject.com/hospitals/the-miriam-hospital/index.md) (Providence): IRS $8.7M, CMS $6.7M
- [Women & Infants Hospital](https://troveproject.com/hospitals/women-infants-hospital/index.md) (Providence): IRS $2.2M, CMS $3.6M
- [Rhode Island Hospital](https://troveproject.com/hospitals/rhode-island-hospital/index.md) (Providence): IRS $20.3M, CMS $20.9M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '050258914';
```

Page: https://troveproject.com/hospitals/newport-hospital/ (updated 2026-12-10). All Rhode Island hospitals: https://troveproject.com/hospitals/rhode-island/. Not medical, legal, or financial advice.
