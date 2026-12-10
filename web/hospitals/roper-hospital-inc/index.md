# Roper Hospital  Inc. charity care (Charleston, South Carolina, TY2022)

For tax year 2022 (fiscal period ending 2022-12-31), Roper Hospital  Inc. in Charleston, SC reported $15.7M ($15,701,866) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $20.6M ($20,647,469) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $4.9M larger than the IRS Schedule H figure (24% of the larger figure).

On IRS Schedule H line 7a, Roper Hospital  Inc. reported $19,239,607 in gross expense (column c) minus $3,537,741 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $11,776,231 for uninsured patients (column 1) and $8,871,238 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Roper Hospital  Inc.
- Location: Charleston, South Carolina
- EIN (IRS): 57-0828733
- CCN (CMS): 420087
- Ranked index position: #105 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $15,701,866
- IRS 990 Sch. H line 7a (c) gross: $19,239,607
- IRS 990 Sch. H line 7a (d) offset: $3,537,741
- IRS 990 Sch. H line 7b Medicaid (net): $7,269,033
- IRS 990 total community benefit: $23,645,488 (5.7% of 990 expenses)
- IRS 990 tax period: 2022-01-01 to 2022-12-31
- CMS S-10 line 23 col 3 (total): $20,647,469
- CMS S-10 line 23 col 1 (uninsured): $11,776,231
- CMS S-10 line 23 col 2 (insured): $8,871,238
- CMS S-10 line 30 (uncompensated care): $29,247,360
- CMS cost report period: 2022-01-01 to 2022-12-31
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$4,945,603 (24% of larger)
- Total expenses (IRS 990): $417,648,411
- Total operating expenses (CMS G-3): $412,732,544
- Home-county CDC SVI (2022): 43rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/570828733/202303149349303995/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=420087)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=570828733)

## Other ranked hospitals in South Carolina

- [Bon Secours St. Francis Xavier Hospi](https://troveproject.com/hospitals/bon-secours-st-francis-xavier-hospi/index.md) (Charleston): IRS $10.1M, CMS $15.1M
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
WHERE ein = '570828733';
```

Page: https://troveproject.com/hospitals/roper-hospital-inc/ (updated 2026-12-10). All South Carolina hospitals: https://troveproject.com/hospitals/south-carolina/. Not medical, legal, or financial advice.
