# Cox-Monett Hospital charity care (Monett, Missouri, TY2022)

For tax year 2022 (fiscal period ending 2023-09-30), Cox-Monett Hospital in Monett, MO reported $1.7M ($1,725,407) in net financial assistance at cost on IRS Form 990 Schedule H (Part I, line 7a, column e) and $1.5M ($1,473,676) in charity care cost on its CMS Medicare cost report (Worksheet S-10, line 23, column 3). Between the two filings, the IRS Schedule H figure is $252K larger than the CMS Worksheet S-10 figure (15% of the larger figure).

On CMS Worksheet S-10 line 23, the total splits into $1,341,757 for uninsured patients (column 1) and $131,919 for insured patients (column 2).

The two lines are defined differently, so they can differ even when both filings are completed according to their instructions. A difference is a reason to inspect the components of both filings, not by itself evidence that either filing is incorrect.

## Filing components (tax year 2022)

- Hospital: Cox-Monett Hospital
- Location: Monett, Missouri
- EIN (IRS): 43-1656689
- CCN (CMS): 261329
- Ranked index position: #434 of 493 by dollar difference (TY2022)
- IRS 990 Sch. H line 7a (e) net: $1,725,407
- IRS 990 Sch. H line 7a (c) gross: $1,725,407
- IRS 990 Sch. H line 7a (d) offset: $0
- IRS 990 Sch. H line 7b Medicaid (net): $881,943
- IRS 990 total community benefit: $9,075,998 (14.4% of 990 expenses)
- IRS 990 tax period: 2022-10-01 to 2023-09-30
- CMS S-10 line 23 col 3 (total): $1,473,676
- CMS S-10 line 23 col 1 (uninsured): $1,341,757
- CMS S-10 line 23 col 2 (insured): $131,919
- CMS S-10 line 30 (uncompensated care): $2,932,095
- CMS cost report period: 2022-10-01 to 2023-09-30
- CMS cost report status: settled without audit
- Difference (CMS − IRS): −$251,731 (15% of larger)
- Total expenses (IRS 990): $62,924,019
- Total operating expenses (CMS G-3): $62,690,307
- Home-county CDC SVI (2022): 58th national percentile

## Source filings

- [IRS Form 990 Schedule H on ProPublica Nonprofit Explorer](https://projects.propublica.org/nonprofits/organizations/431656689/202422279349303017/IRS990ScheduleH)
- [CMS Hospital Provider Cost Report record (FY2023, JSON)](https://data.cms.gov/data-api/v1/dataset/f08d4c46-c0e4-4bcb-a54a-c62c87d59251/data?filter[Provider%20CCN]=261329)
- [Interactive lookup card](https://troveproject.com/hospitals/#h=431656689)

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
WHERE ein = '431656689';
```

Page: https://troveproject.com/hospitals/cox-monett-hospital/ (updated 2026-12-10). All Missouri hospitals: https://troveproject.com/hospitals/missouri/. Not medical, legal, or financial advice.
