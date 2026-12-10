# St. Anthony Regional Hospital charity care (Carroll, Iowa, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), St. Anthony Regional Hospital in Carroll, IA reported $1.4M ($1,427,000) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.1M ($1,100,379) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $327K larger than the CMS Worksheet S-10 figure (23% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $318,126 for uninsured patients (column 1) and $782,253 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: St. Anthony Regional Hospital
- Location: Carroll, Iowa
- EIN (IRS): 42-0733472
- CCN (CMS): 160005
- Ranked index position: #414 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,427,000
- IRS 990 Sch. H line 7a (c) gross: $1,427,000
- IRS 990 Sch. H line 7b Medicaid (net): $3,502,703
- IRS 990 total community benefit: $10,336,632 (10.3% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $1,100,379
- CMS S-10 line 23 col 1 (uninsured): $318,126
- CMS S-10 line 23 col 2 (insured): $782,253
- CMS S-10 line 30 (uncompensated care): $1,576,441
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$326,621 (23% of larger)
- Total expenses (IRS 990): $100,659,213
- Total operating expenses (CMS G-3): $101,657,418
- Home-county CDC SVI (2022): 8th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/420733472/202401349349301410/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=160005)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=420733472)

## Other ranked hospitals in Iowa

- [Mercy Medical Center](https://troveproject.com/hospitals/mercy-medical-center-ia/index.md) (Cedar Rapids): IRS $21.6M, CMS $9.0M
- [Southeast Iowa Regional Medical Ctr](https://troveproject.com/hospitals/southeast-iowa-regional-medical-ctr/index.md) (West Burlington): IRS $4.6M, CMS $4.1M
- [Trinity Regional Medical Center](https://troveproject.com/hospitals/trinity-regional-medical-center/index.md) (Fort Dodge): IRS $1.0M, CMS $1.4M
- [Mercyone Clinton Medical Center](https://troveproject.com/hospitals/mercyone-clinton-medical-center/index.md) (Clinton): IRS $1.0M, CMS $1.1M
- [Jennie Edmundson Memorial](https://troveproject.com/hospitals/jennie-edmundson-memorial/index.md) (Council Bluffs): IRS $2.3M, CMS $2.3M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '420733472';
```

Page: https://troveproject.com/hospitals/st-anthony-regional-hospital/ (updated 2026-12-10). All Iowa hospitals: https://troveproject.com/hospitals/iowa/. Not medical, legal, or financial advice.
