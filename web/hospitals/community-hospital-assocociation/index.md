# Community Hospital Assocociation charity care (Mccook, Nebraska, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Community Hospital Assocociation in Mccook, NE reported $1.3M ($1,279,549) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.5M ($1,527,471) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the CMS Worksheet S-10 figure is $248K larger than the IRS Schedule H figure (16% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $448,894 for uninsured patients (column 1) and $1,078,577 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Community Hospital Assocociation
- Location: Mccook, Nebraska
- EIN (IRS): 47-0533373
- CCN (CMS): 281363
- Ranked index position: #435 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,279,549
- IRS 990 Sch. H line 7a (c) gross: $1,279,549
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $1,056,848
- IRS 990 total community benefit: $2,659,801 (4.4% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $1,527,471
- CMS S-10 line 23 col 1 (uninsured): $448,894
- CMS S-10 line 23 col 2 (insured): $1,078,577
- CMS S-10 line 30 (uncompensated care): $2,729,454
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): +$247,922 (16% of larger)
- Total expenses (IRS 990): $60,120,323
- Total operating expenses (CMS G-3): $60,120,323
- Home-county CDC SVI (2022): 35th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/470533373/202411359349307496/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=281363)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=470533373)

## Other ranked hospitals in Nebraska

- [Bryan Medical Center](https://troveproject.com/hospitals/bryan-medical-center/index.md) (Lincoln): IRS $13.3M, CMS $20.2M
- [Chi Health Immanuel](https://troveproject.com/hospitals/chi-health-immanuel/index.md) (Omaha): IRS $3.4M, CMS $5.4M
- [Chi Health St. Elizabeth](https://troveproject.com/hospitals/chi-health-st-elizabeth/index.md) (Lincoln): IRS $3.8M, CMS $5.5M
- [Great Plains Health](https://troveproject.com/hospitals/great-plains-health/index.md) (North Platte): IRS $2.4M, CMS $3.9M
- [Chi Health Good Samaritan](https://troveproject.com/hospitals/chi-health-good-samaritan/index.md) (Kearney): IRS $2.8M, CMS $4.0M
- [Chi Health St. Francis](https://troveproject.com/hospitals/chi-health-st-francis/index.md) (Grand Island): IRS $2.2M, CMS $3.4M
- [Nebraska Methodist Hospital](https://troveproject.com/hospitals/nebraska-methodist-hospital/index.md) (Omaha): IRS $9.5M, CMS $9.2M
- [Fremont Health](https://troveproject.com/hospitals/fremont-health/index.md) (Fremont): IRS $3.6M, CMS $3.6M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '470533373';
```

Page: https://troveproject.com/hospitals/community-hospital-assocociation/ (updated 2026-12-10). All Nebraska hospitals: https://troveproject.com/hospitals/nebraska/. Not medical, legal, or financial advice.
