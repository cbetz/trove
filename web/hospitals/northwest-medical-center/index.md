# Northwest Medical Center charity care (Albany, Missouri, TY2022)

For tax year 2022 (fiscal period ending 2023-06-30), Northwest Medical Center in Albany, MO reported $1.5M ($1,455,729) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.4M ($1,350,490) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $105K larger than the CMS Worksheet S-10 figure (7% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $623,884 for uninsured patients (column 1) and $726,606 for insured patients (column 2).

The cost report also shows $752,866 on Worksheet S-10 line 5 (Medicaid DSH and supplemental payments net of provider taxes), which CMS keeps separate from line 23 charity care.

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Northwest Medical Center
- Location: Albany, Missouri
- EIN (IRS): 44-0580870
- CCN (CMS): 261328
- Ranked index position: #464 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,455,729
- IRS 990 Sch. H line 7a (c) gross: $1,455,729
- IRS 990 Sch. H line 7b Medicaid (net): $1,584,014
- IRS 990 total community benefit: $3,117,994 (12.1% of 990 expenses)
- IRS 990 tax period: 2022-07-01 to 2023-06-30
- CMS S-10 line 23 col 3 (total): $1,350,490
- CMS S-10 line 23 col 1 (uninsured): $623,884
- CMS S-10 line 23 col 2 (insured): $726,606
- CMS S-10 line 5 (DSH / provider tax): $752,866
- CMS S-10 line 30 (uncompensated care): $1,512,126
- CMS cost report period: 2022-07-01 to 2023-06-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$105,239 (7% of larger)
- Total expenses (IRS 990): $25,713,236
- Total operating expenses (CMS G-3): $24,993,937
- Home-county CDC SVI (2022): 41st national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/440580870/202411299349303521/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=261328)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=440580870)

## Other ranked hospitals in Missouri

- [Ssm Saint Louis University Hospital](https://troveproject.com/hospitals/ssm-saint-louis-university-hospital/index.md) (St Louis): IRS $11.3M, CMS $20.5M
- [Heartland Regional Medical Center](https://troveproject.com/hospitals/heartland-regional-medical-center/index.md) (St Joseph): IRS $17.8M, CMS $26.1M
- [Coxhealth](https://troveproject.com/hospitals/coxhealth/index.md) (Springfield): IRS $25.5M, CMS $20.9M
- [Ssm Health-St. Marys-Jefferson City](https://troveproject.com/hospitals/ssm-health-st-marys-jefferson-city/index.md) (Jefferson City): IRS $1.3M, CMS $3.0M
- [St. Lukes Hospital](https://troveproject.com/hospitals/st-lukes-hospital/index.md) (Chesterfield): IRS $3.0M, CMS $4.2M
- [Boone Hospital Center](https://troveproject.com/hospitals/boone-hospital-center/index.md) (Columbia): IRS $1.7M, CMS $2.9M
- [Cox Medical Center Branson](https://troveproject.com/hospitals/cox-medical-center-branson/index.md) (Branson): IRS $6.0M, CMS $5.0M
- [Capital Region Medical Center](https://troveproject.com/hospitals/capital-region-medical-center/index.md) (Jefferson City): IRS $4.5M, CMS $5.2M

## DuckDB query

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_gross::BIGINT AS irs_7a_c,
       sched_h_financial_assistance_offset_revenue::BIGINT AS irs_7a_d,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_e,
       hcris_charity_care_cost::BIGINT AS s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT AS s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE ein = '440580870';
```

Page: https://troveproject.com/hospitals/northwest-medical-center/ (updated 2026-12-10). All Missouri hospitals: https://troveproject.com/hospitals/missouri/. Not medical, legal, or financial advice.
