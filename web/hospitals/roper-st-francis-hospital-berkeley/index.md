# Roper St. Francis Hospital-Berkeley charity care (Summerville, South Carolina, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Roper St. Francis Hospital-Berkeley in Summerville, SC reported $2.4M ($2,370,764) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $5.3M ($5,270,028) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $2.9M larger than the IRS Schedule H figure (55% of the larger figure).

On IRS Schedule H line 7a, Roper St. Francis Hospital-Berkeley reported $4,737,307 in gross expense (column c) minus $2,366,543 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $3,010,174 for uninsured patients (column 1) and $2,259,854 for insured patients (column 2).

The cost report also shows $2,949,894 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Roper St. Francis Hospital-Berkeley
- Location: Summerville, South Carolina
- EIN (IRS): 26-3710229
- CCN (CMS): 420110
- Ranked index position: #163 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $2,370,764
- IRS 990 Sch. H line 7a (c) gross: $4,737,307
- IRS 990 Sch. H line 7a (d) offset: $2,366,543
- IRS 990 Sch. H line 7b Medicaid (net): $2,025,983
- IRS 990 total community benefit: $4,432,659 (4.3% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $5,270,028
- CMS S-10 line 23 col 1 (uninsured): $3,010,174
- CMS S-10 line 23 col 2 (insured): $2,259,854
- CMS S-10 line 5 (DSH / provider tax): $2,949,894
- CMS S-10 line 30 (uncompensated care): $8,371,391
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$2,899,264 (55% of larger)
- Total expenses (IRS 990): $103,765,887
- Total operating expenses (CMS G-3): $103,532,271
- Home-county CDC SVI (2022): 54th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/263710229/202333149349305058/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=420110)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=263710229)

## Other ranked hospitals in South Carolina

- [Bon Secours St. Francis Xavier Hospi](https://troveproject.com/hospitals/bon-secours-st-francis-xavier-hospi/index.md) (Charleston): IRS $10.1M, CMS $15.1M
- [Roper Hospital  Inc.](https://troveproject.com/hospitals/roper-hospital-inc/index.md) (Charleston): IRS $15.7M, CMS $20.6M
- [Conway Hospital](https://troveproject.com/hospitals/conway-hospital/index.md) (Conway): IRS $11.2M, CMS $8.9M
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
WHERE ein = '263710229';
```

Page: https://troveproject.com/hospitals/roper-st-francis-hospital-berkeley/ (updated 2026-12-10). All South Carolina hospitals: https://troveproject.com/hospitals/south-carolina/. Not medical, legal, or financial advice.
