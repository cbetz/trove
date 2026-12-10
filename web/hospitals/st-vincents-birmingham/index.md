# St Vincents Birmingham charity care (Birmingham, Alabama, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), St Vincents Birmingham in Birmingham, AL reported $1.9M ($1,921,708) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $14.1M ($14,134,951) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $12.2M larger than the IRS Schedule H figure (86% of the larger figure).

On IRS Schedule H line 7a, St Vincents Birmingham reported $8,072,381 in gross expense (column c) minus $6,150,673 in direct offsetting revenue (column d).

On CMS Worksheet S-10 line 23, the total splits into $11,953,107 for uninsured patients (column 1) and $2,181,844 for insured patients (column 2).

The cost report also shows $26,726,179 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: St Vincents Birmingham
- Location: Birmingham, Alabama
- EIN (IRS): 63-0288864
- CCN (CMS): 010056
- Ranked index position: #29 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,921,708
- IRS 990 Sch. H line 7a (c) gross: $8,072,381
- IRS 990 Sch. H line 7a (d) offset: $6,150,673
- IRS 990 Sch. H line 7b Medicaid (net): $0
- IRS 990 total community benefit: $4,754,274 (0.9% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $14,134,951
- CMS S-10 line 23 col 1 (uninsured): $11,953,107
- CMS S-10 line 23 col 2 (insured): $2,181,844
- CMS S-10 line 5 (DSH / provider tax): $26,726,179
- CMS S-10 line 30 (uncompensated care): $16,904,930
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: amended
- Difference (CMS − IRS): +$12,213,243 (86% of larger)
- Total expenses (IRS 990): $506,896,181
- Total operating expenses (CMS G-3): $506,220,499
- Home-county CDC SVI (2022): 73rd national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/630288864/202421359349308892/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=010056)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=630288864)

## Other ranked hospitals in Alabama

- [St. Vincents East](https://troveproject.com/hospitals/st-vincents-east/index.md) (Birmingham): IRS $9.0M, CMS $17.8M
- [Providence Hospital](https://troveproject.com/hospitals/providence-hospital/index.md) (Mobile): IRS $5.7M, CMS $13.6M
- [Russell Medical Center](https://troveproject.com/hospitals/russell-medical-center/index.md) (Alexander City): IRS $3.0M, CMS $2.2M
- [Cullman Regional](https://troveproject.com/hospitals/cullman-regional/index.md) (Cullman): IRS $1.9M, CMS $2.3M
- [Marion Regional Medical Center](https://troveproject.com/hospitals/marion-regional-medical-center/index.md) (Hamilton): IRS $1.1M, CMS $1.3M
- [Jackson Hospital And Clinic  Inc](https://troveproject.com/hospitals/jackson-hospital-and-clinic-inc/index.md) (Montgomery): IRS $8.8M, CMS $8.9M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '630288864';
```

Page: https://troveproject.com/hospitals/st-vincents-birmingham/ (updated 2026-12-10). All Alabama hospitals: https://troveproject.com/hospitals/alabama/. Not medical, legal, or financial advice.
