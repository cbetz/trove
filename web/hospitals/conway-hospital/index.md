# Conway Hospital charity care (Conway, South Carolina, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Conway Hospital in Conway, SC reported $11.2M ($11,188,511) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $8.9M ($8,873,540) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $2.3M larger than the CMS Worksheet S-10 figure (21% of the larger figure).

On IRS Schedule H line 7a, Conway Hospital reported $13,388,011 in gross expense (column c) minus $2,199,500 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $6,724,318 for uninsured patients (column 1) and $2,149,222 for insured patients (column 2).

The cost report also shows $5,258,837 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Conway Hospital
- Location: Conway, South Carolina
- EIN (IRS): 57-0314381
- CCN (CMS): 420049
- Ranked index position: #188 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $11,188,511
- IRS 990 Sch. H line 7a (c) gross: $13,388,011
- IRS 990 Sch. H line 7a (d) offset: $2,199,500
- IRS 990 Sch. H line 7b Medicaid (net): $9,577,432
- IRS 990 total community benefit: $20,822,576 (6.7% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $8,873,540
- CMS S-10 line 23 col 1 (uninsured): $6,724,318
- CMS S-10 line 23 col 2 (insured): $2,149,222
- CMS S-10 line 5 (DSH / provider tax): $5,258,837
- CMS S-10 line 30 (uncompensated care): $16,882,690
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled with audit
- Difference (CMS − IRS): −$2,314,971 (21% of larger)
- Total expenses (IRS 990): $309,085,981
- Total operating expenses (CMS G-3): $308,590,267
- Home-county CDC SVI (2022): 70th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/570314381/202442279349301144/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=420049)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=570314381)

## Other ranked hospitals in South Carolina

- [Bon Secours St. Francis Xavier Hospi](https://troveproject.com/hospitals/bon-secours-st-francis-xavier-hospi/index.md) (Charleston): IRS $10.1M, CMS $15.1M
- [Roper Hospital  Inc.](https://troveproject.com/hospitals/roper-hospital-inc/index.md) (Charleston): IRS $15.7M, CMS $20.6M
- [Roper St. Francis Hospital-Berkeley](https://troveproject.com/hospitals/roper-st-francis-hospital-berkeley/index.md) (Summerville): IRS $2.4M, CMS $5.3M
- [Roper St. Francis Mt Pleasant Hospit](https://troveproject.com/hospitals/roper-st-francis-mt-pleasant-hospit/index.md) (Mt Pleasant): IRS $2.4M, CMS $3.2M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '570314381';
```

Page: https://troveproject.com/hospitals/conway-hospital/ (updated 2026-12-10). All South Carolina hospitals: https://troveproject.com/hospitals/south-carolina/. Not medical, legal, or financial advice.
