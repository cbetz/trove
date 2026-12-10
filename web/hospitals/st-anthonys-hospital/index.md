# St. Anthonys Hospital charity care (St Petersburg, Florida, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), St. Anthonys Hospital in St Petersburg, FL reported $10.9M ($10,919,457) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $22.1M ($22,104,590) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $11.2M larger than the IRS Schedule H figure (51% of the larger figure).

On IRS Schedule H line 7a, St. Anthonys Hospital reported $19,052,596 in gross expense (column c) minus $8,133,139 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $20,048,065 for uninsured patients (column 1) and $2,056,525 for insured patients (column 2).

The cost report also shows $1,876,596 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: St. Anthonys Hospital
- Location: St Petersburg, Florida
- EIN (IRS): 59-2043026
- CCN (CMS): 100067
- Ranked index position: #34 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $10,919,457
- IRS 990 Sch. H line 7a (c) gross: $19,052,596
- IRS 990 Sch. H line 7a (d) offset: $8,133,139
- IRS 990 Sch. H line 7b Medicaid (net): $29,820,702
- IRS 990 total community benefit: $51,179,712 (11.8% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $22,104,590
- CMS S-10 line 23 col 1 (uninsured): $20,048,065
- CMS S-10 line 23 col 2 (insured): $2,056,525
- CMS S-10 line 5 (DSH / provider tax): $1,876,596
- CMS S-10 line 30 (uncompensated care): $28,630,743
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$11,185,133 (51% of larger)
- Total expenses (IRS 990): $435,195,486
- Total operating expenses (CMS G-3): $434,681,305
- Home-county CDC SVI (2022): 71st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/592043026/202313159349301211/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=100067)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=592043026)

## Other ranked hospitals in Florida

- [Tampa General Hospital](https://troveproject.com/hospitals/tampa-general-hospital/index.md) (Tampa): IRS $51.0M, CMS $102.2M
- [St. Josephs Hospital](https://troveproject.com/hospitals/st-josephs-hospital/index.md) (Tampa): IRS $24.3M, CMS $56.8M
- [Baptist Medical Center](https://troveproject.com/hospitals/baptist-medical-center/index.md) (Jacksonville): IRS $34.8M, CMS $52.6M
- [Bayfront Health St. Petersburg](https://troveproject.com/hospitals/bayfront-health-st-petersburg/index.md) (St Petersburg): IRS $4.4M, CMS $17.6M
- [Boca Raton Regional Hospital](https://troveproject.com/hospitals/boca-raton-regional-hospital/index.md) (Boca Raton): IRS $14.4M, CMS $4.3M
- [Winter Haven Hospital](https://troveproject.com/hospitals/winter-haven-hospital/index.md) (Winter Haven): IRS $10.8M, CMS $17.7M
- [Ascension St. Vincents Riverside](https://troveproject.com/hospitals/ascension-st-vincents-riverside/index.md) (Jacksonville): IRS $7.2M, CMS $14.0M
- [Ascension St. Vincents Southside Ho](https://troveproject.com/hospitals/ascension-st-vincents-southside-ho/index.md) (Jacksonville): IRS $5.5M, CMS $11.1M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '592043026';
```

Page: https://troveproject.com/hospitals/st-anthonys-hospital/ (updated 2026-12-10). All Florida hospitals: https://troveproject.com/hospitals/florida/. Not medical, legal, or financial advice.
