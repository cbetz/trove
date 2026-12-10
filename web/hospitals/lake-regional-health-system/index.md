# Lake Regional Health System charity care (Osage Beach, Missouri, TY2022)

For tax year 2022 (fiscal period ending 2023-04-30), Lake Regional Health System in Osage Beach, MO reported $4.9M ($4,948,568) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $4.6M ($4,578,381) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $370K larger than the CMS Worksheet S-10 figure (7% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $4,578,381 for uninsured patients (column 1) and not reported for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Lake Regional Health System
- Location: Osage Beach, Missouri
- EIN (IRS): 23-7339737
- CCN (CMS): 260186
- Ranked index position: #402 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $4,948,568
- IRS 990 Sch. H line 7a (c) gross: $4,948,568
- IRS 990 Sch. H line 7b Medicaid (net): $5,108,059
- IRS 990 total community benefit: $11,294,041 (4.8% of 990 expenses)
- IRS 990 tax period: 2022-05-01 to 2023-04-30
- CMS S-10 line 23 col 3 (total): $4,578,381
- CMS S-10 line 23 col 1 (uninsured): $4,578,381
- CMS S-10 line 30 (uncompensated care): $9,896,924
- CMS cost report period: 2022-05-01 to 2023-04-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$370,187 (7% of larger)
- Total expenses (IRS 990): $235,972,558
- Total operating expenses (CMS G-3): $232,860,465
- Home-county CDC SVI (2022): 35th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/237339737/202420719349300242/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2022, JSON)](https://data.cms.gov/data-api/v1/dataset/8457c184-a531-40db-8597-2497fec80c7a/data?filter[Provider%20CCN]=260186)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=237339737)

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
WHERE ein = '237339737';
```

Page: https://troveproject.com/hospitals/lake-regional-health-system/ (updated 2026-12-10). All Missouri hospitals: https://troveproject.com/hospitals/missouri/. Not medical, legal, or financial advice.
