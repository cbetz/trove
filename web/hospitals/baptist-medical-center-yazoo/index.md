# Baptist Medical Center - Yazoo charity care (Yazoo City, Mississippi, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Baptist Medical Center - Yazoo in Yazoo City, MS reported $1.6M ($1,642,474) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.5M ($1,468,260) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $174K larger than the CMS Worksheet S-10 figure (11% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,467,599 for uninsured patients (column 1) and $661 for insured patients (column 2).

The cost report also shows $771,100 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Baptist Medical Center - Yazoo
- Location: Yazoo City, Mississippi
- EIN (IRS): 64-0844470
- CCN (CMS): 251313
- Ranked index position: #456 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,642,474
- IRS 990 Sch. H line 7a (c) gross: $1,642,474
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $501,212
- IRS 990 total community benefit: $3,903,497 (20.4% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $1,468,260
- CMS S-10 line 23 col 1 (uninsured): $1,467,599
- CMS S-10 line 23 col 2 (insured): $661
- CMS S-10 line 5 (DSH / provider tax): $771,100
- CMS S-10 line 30 (uncompensated care): $2,462,146
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$174,214 (11% of larger)
- Total expenses (IRS 990): $19,155,987
- Total operating expenses (CMS G-3): $19,155,988
- Home-county CDC SVI (2022): 100th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/640844470/202442279349303839/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=251313)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=640844470)

## Other ranked hospitals in Mississippi

- [North Mississippi Medical Center](https://troveproject.com/hospitals/north-mississippi-medical-center/index.md) (Tupelo): IRS $32.5M, CMS $27.0M
- [Baptist Mem Hospital Desoto](https://troveproject.com/hospitals/baptist-mem-hospital-desoto/index.md) (Southaven): IRS $14.0M, CMS $18.4M
- [Baptist Mem Hospital Union County](https://troveproject.com/hospitals/baptist-mem-hospital-union-county/index.md) (New Albany): IRS $7.1M, CMS $5.4M
- [Baptist Mem Hospital North Miss](https://troveproject.com/hospitals/baptist-mem-hospital-north-miss/index.md) (Oxford): IRS $9.5M, CMS $10.3M
- [Singing River Gulfport](https://troveproject.com/hospitals/singing-river-gulfport/index.md) (Gulfport): IRS $1.6M, CMS $1.2M
- [Pontotoc Health Services](https://troveproject.com/hospitals/pontotoc-health-services/index.md) (Pontotoc): IRS $1.9M, CMS $2.2M
- [Ms Baptist Medical Center](https://troveproject.com/hospitals/ms-baptist-medical-center/index.md) (Jackson): IRS $12.6M, CMS $13.0M
- [Monroe Health Services  Inc.](https://troveproject.com/hospitals/monroe-health-services-inc/index.md) (Amory): IRS $2.0M, CMS $2.2M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '640844470';
```

Page: https://troveproject.com/hospitals/baptist-medical-center-yazoo/ (updated 2026-12-10). All Mississippi hospitals: https://troveproject.com/hospitals/mississippi/. Not medical, legal, or financial advice.
