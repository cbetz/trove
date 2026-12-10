# Bon Secours St. Francis Xavier Hospi charity care (Charleston, South Carolina, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Bon Secours St. Francis Xavier Hospi in Charleston, SC reported $10.1M ($10,069,882) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $15.1M ($15,075,929) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $5.0M larger than the IRS Schedule H figure (33% of the larger figure).

On IRS Schedule H line 7a, Bon Secours St. Francis Xavier Hospi reported $13,572,898 in gross expense (column c) minus $3,503,016 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $7,895,345 for uninsured patients (column 1) and $7,180,584 for insured patients (column 2).

The cost report also shows $174,396 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Bon Secours St. Francis Xavier Hospi
- Location: Charleston, South Carolina
- EIN (IRS): 57-1067254
- CCN (CMS): 420065
- Ranked index position: #102 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $10,069,882
- IRS 990 Sch. H line 7a (c) gross: $13,572,898
- IRS 990 Sch. H line 7a (d) offset: $3,503,016
- IRS 990 Sch. H line 7b Medicaid (net): $2,567,252
- IRS 990 total community benefit: $12,849,488 (4.8% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $15,075,929
- CMS S-10 line 23 col 1 (uninsured): $7,895,345
- CMS S-10 line 23 col 2 (insured): $7,180,584
- CMS S-10 line 5 (DSH / provider tax): $174,396
- CMS S-10 line 30 (uncompensated care): $21,355,567
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$5,006,047 (33% of larger)
- Total expenses (IRS 990): $267,859,029
- Total operating expenses (CMS G-3): $267,600,368
- Home-county CDC SVI (2022): 43rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/571067254/202333149349304823/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=420065)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=571067254)

## Other ranked hospitals in South Carolina

- [Roper Hospital  Inc.](https://troveproject.com/hospitals/roper-hospital-inc/index.md) (Charleston): IRS $15.7M, CMS $20.6M
- [Roper St. Francis Hospital-Berkeley](https://troveproject.com/hospitals/roper-st-francis-hospital-berkeley/index.md) (Summerville): IRS $2.4M, CMS $5.3M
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
WHERE ein = '571067254';
```

Page: https://troveproject.com/hospitals/bon-secours-st-francis-xavier-hospi/ (updated 2026-12-10). All South Carolina hospitals: https://troveproject.com/hospitals/south-carolina/. Not medical, legal, or financial advice.
