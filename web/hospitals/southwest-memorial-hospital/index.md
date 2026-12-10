# Southwest Memorial Hospital charity care (Cortez, Colorado, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Southwest Memorial Hospital in Cortez, CO reported $3.2M ($3,192,631) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.4M ($1,423,240) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $1.8M larger than the CMS Worksheet S-10 figure (55% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $898,524 for uninsured patients (column 1) and $524,716 for insured patients (column 2).

The cost report also shows $11,437,245 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Southwest Memorial Hospital
- Location: Cortez, Colorado
- EIN (IRS): 84-1337350
- CCN (CMS): 061327
- Ranked index position: #230 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $3,192,631
- IRS 990 Sch. H line 7a (c) gross: $3,192,631
- IRS 990 Sch. H line 7b Medicaid (net): $1,753,761
- IRS 990 total community benefit: $6,175,382 (7.9% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $1,423,240
- CMS S-10 line 23 col 1 (uninsured): $898,524
- CMS S-10 line 23 col 2 (insured): $524,716
- CMS S-10 line 5 (DSH / provider tax): $11,437,245
- CMS S-10 line 30 (uncompensated care): $2,407,750
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$1,769,391 (55% of larger)
- Total expenses (IRS 990): $78,166,858
- Total operating expenses (CMS G-3): $77,976,738
- Home-county CDC SVI (2022): 61st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/841337350/202332579349301203/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=061327)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=841337350)

## Other ranked hospitals in Colorado

- [Saint Joseph Hospital](https://troveproject.com/hospitals/saint-joseph-hospital/index.md) (Denver): IRS $17.5M, CMS $15.4M
- [Valley View Hospital](https://troveproject.com/hospitals/valley-view-hospital/index.md) (Glenwood Springs): IRS $7.3M, CMS $6.3M
- [Platte Valley Medical Center](https://troveproject.com/hospitals/platte-valley-medical-center/index.md) (Brighton): IRS $3.6M, CMS $3.1M
- [Boulder Community Hospital](https://troveproject.com/hospitals/boulder-community-hospital/index.md) (Boulder): IRS $3.0M, CMS $3.2M
- [Montrose Memorial Hospital](https://troveproject.com/hospitals/montrose-memorial-hospital/index.md) (Montrose): IRS $1.9M, CMS $1.9M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '841337350';
```

Page: https://troveproject.com/hospitals/southwest-memorial-hospital/ (updated 2026-12-10). All Colorado hospitals: https://troveproject.com/hospitals/colorado/. Not medical, legal, or financial advice.
